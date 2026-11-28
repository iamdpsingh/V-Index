import asyncio
import json
from datetime import timedelta

from fastapi.testclient import TestClient
from sqlalchemy import event, select
from sqlalchemy.exc import OperationalError
from test_lifecycle import posting
from vindex import api, worker
from vindex.db import Job, Observation, now
from vindex.ingest import ingest
from vindex.public_queries import public_data
from vindex.schemas import Enumeration


def test_public_queries_drop_raw_inside_database_and_preserve_originals(database, source):
    raw = {"large_native_payload": "X" * 1_000_000}
    with database() as session:
        ingest(session, source, Enumeration(jobs=[posting(raw=raw)], complete=True))
        session.commit()
    for model in (Job, Observation):
        with database() as session:
            original = session.scalar(select(model.data))
        with database() as session:
            projected = session.scalar(select(model).options(public_data(session, model)))
            assert projected.data == {k: v for k, v in original.items() if k != "raw"}
            assert len(json.dumps(projected.data)) < len(json.dumps(original)) / 100
        with database() as session:
            assert session.scalar(select(model.data))["raw"] == raw


def test_refresh_uses_metadata_without_rereading_large_job_json(database, source):
    checked = now()
    with database() as session:
        ingest(
            session, source, Enumeration(jobs=[posting(raw={"v": "old"})], complete=True), checked
        )
        session.commit()
    statements = []
    with database() as session:
        engine = session.get_bind()

        def capture(connection, cursor, statement, parameters, context, many):
            if statement.lstrip().upper().startswith("SELECT"):
                statements.append(statement.lower().split("from", 1)[0])

        event.listen(engine, "before_cursor_execute", capture)
        try:
            ingest(
                session,
                source,
                Enumeration(jobs=[posting(raw={"v": "new"})], complete=True),
                checked + timedelta(hours=1),
            )
            session.commit()
        finally:
            event.remove(engine, "before_cursor_execute", capture)
    assert statements
    assert not any("jobs.data" in s or "observations.data" in s for s in statements)
    with database() as session:
        observation = session.scalar(select(Observation))
        assert observation.data["raw"] == {"v": "new"}
        assert observation.missing_count == 0 and observation.status == "open"


def test_database_outage_is_retryable_and_private_parameters_are_redacted(monkeypatch, caplog):
    def failed():
        raise OperationalError(
            "PRIVATE_SQL", {"password": "PRIVATE_CREDENTIAL"}, Exception("PRIVATE_DRIVER")
        )

    monkeypatch.setattr(api, "Session", failed)
    response = TestClient(api.app).get("/api/v1/jobs")
    assert response.status_code == 503 and response.headers["retry-after"] == "60"
    assert response.headers["cache-control"] == "no-store"
    assert "PRIVATE_" not in response.text and "PRIVATE_" not in caplog.text


def test_scheduler_backs_off_database_outages_and_recovers_without_restart(monkeypatch):
    async def check():
        attempts = 0
        delays = []
        refreshed = asyncio.Event()
        real_sleep = asyncio.sleep

        def due(limit, active):
            nonlocal attempts
            attempts += 1
            if attempts <= 2:
                raise OperationalError("query", {}, Exception("unavailable"))
            return [1] if not active else []

        async def sleep(seconds):
            delays.append(seconds)
            await real_sleep(0)

        async def refresh(*args, **kwargs):
            refreshed.set()
            await asyncio.Event().wait()

        monkeypatch.setattr(worker, "due_source_ids", due)
        monkeypatch.setattr(worker, "refresh", refresh)
        monkeypatch.setattr(worker.asyncio, "sleep", sleep)
        task = asyncio.create_task(worker.schedule(1))
        await asyncio.wait_for(refreshed.wait(), 2)
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
        assert attempts >= 3 and delays[:2] == [30, 60]

    asyncio.run(check())
