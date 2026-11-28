import asyncio
import json
from urllib.parse import urlsplit

import httpx
import pytest
from vindex.connectors.careersitecloud import CareerSiteCloudConnector
from vindex.connectors.registry import create_connector, detect

HOST = "wpp.careersitecloud.com"
ORIGIN = "https://" + HOST
ID = "6b02d9bd6f0c362170f683fd"
URL = f"{ORIGIN}/job-{ID}-analyst-mumbai"


def detail() -> bytes:
    row = {
        "@type": "JobPosting",
        "url": URL,
        "title": "Analyst",
        "description": "<p>Build things.</p>",
        "hiringOrganization": {"name": "WPP"},
        "jobLocation": [{"address": {"addressLocality": "Mumbai", "addressCountry": "-"}}],
        "datePosted": "2026-11-22T12:02:05.212Z",
        "employmentType": "FULL_TIME",
    }
    return f"""<html><h1 class="page-header">Analyst, Mumbai</h1>
    <script type="application/ld+json">{json.dumps(row)}</script>
    <div class="job-view"><table class="job-view-fields"><tr>
    <td class="job-field">Agency</td><td class="job-field-value">WPP</td></tr></table>
    <div class="description-info"><p>Build things.</p></div></div>
    <div id="apply-box"><script>var applyRedirect = 'https://example.org/apply?src=Job Board' ;</script>
    <div class="form-apply"><button type="submit">Apply</button></div></div></html>""".encode()


def page(count: int, ids: list[str], next_path: str | None = None) -> bytes:
    items = "".join(f'<li><h3><a href="/job-{i}-analyst-mumbai">Analyst</a></h3></li>' for i in ids)
    pager = f'<a href="{next_path}">2</a>' if next_path else ""
    return f"""<html><h1 class="total-jobs">{count}<span> jobs</span></h1>
    <div class="job-listing-full"><ul>{items}</ul></div>
    <div class="pager">{pager}</div></html>""".encode()


def test_native_fields_and_safe_registry():
    c = create_connector("careersitecloud", HOST, "Ignored label", httpx.AsyncClient())
    job = c.parse((URL, detail()))[0]
    assert job.title == "Analyst" and job.company == "WPP"
    assert job.description == "Build things." and job.location == "Mumbai"
    assert job.employment_type == "FULL_TIME" and job.published_at is not None
    assert job.application_url == "https://example.org/apply?src=Job%20Board"
    assert detect(ORIGIN) == ("careersitecloud", HOST)
    for url in [ORIGIN + "/wpp", ORIGIN + "/?page=1"]:
        with pytest.raises(ValueError):
            detect(url)


@pytest.mark.parametrize(
    ("old", "new"),
    [
        (b">Analyst, Mumbai</h1>", b">Other role, Mumbai</h1>"),
        (b">WPP</td>", b">Other employer</td>"),
        (b"<p>Build things.</p></div>", b"<p>Truncated.</p></div>"),
        (b"https://example.org/apply?src=Job Board", b"javascript:alert(1)"),
        (b"</html>", b""),
    ],
)
def test_conflicting_or_unsafe_detail_rejected(old, new):
    c = CareerSiteCloudConnector(HOST, httpx.AsyncClient())
    with pytest.raises(ValueError):
        c.parse((URL, detail().replace(old, new)))


def test_pagination_requires_full_pages_and_advertised_next():
    c = CareerSiteCloudConnector(HOST, httpx.AsyncClient())
    ids = [f"{i:024x}" for i in range(20)]
    total, rows, next_url = c.page(page(21, ids, "/search/1"), 0)
    assert total == 21 and len(rows) == 20 and next_url == ORIGIN + "/search/1"
    assert c.page(page(21, [ID]), 1)[2] is None
    for body in [
        page(21, ids),
        page(21, ids[:-1], "/search/1"),
        page(21, ids, "/wpp/1"),
        page(21, ids[:-1] + [ids[0]], "/search/1"),
    ]:
        with pytest.raises(ValueError):
            c.page(body, 0)


def test_fetch_failure_and_roster_change_never_return_complete(monkeypatch):
    monkeypatch.setattr("vindex.connectors.robots.RobotsPolicy.delay", lambda self: 0)

    async def run(changed: bool):
        reads = 0

        def respond(request):
            nonlocal reads
            if request.url.path == "/robots.txt":
                return httpx.Response(200, text="User-agent: *\nAllow: /")
            if request.url.path == "/search":
                reads += 1
                if not changed:
                    return httpx.Response(404)
                return httpx.Response(200, content=page(1, [ID if reads == 1 else "f" * 24]))
            return httpx.Response(200, content=detail())

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            with pytest.raises(ValueError):
                await CareerSiteCloudConnector(HOST, client).discover()

    asyncio.run(run(False))
    asyncio.run(run(True))


def test_complete_snapshot_requires_successful_details_and_final_roster(monkeypatch):
    monkeypatch.setattr("vindex.connectors.robots.RobotsPolicy.delay", lambda self: 0)

    async def run():
        paths = []

        def respond(request):
            paths.append(request.url.path)
            if request.url.path == "/robots.txt":
                return httpx.Response(200, text="User-agent: *\nAllow: /")
            if request.url.path == "/search":
                return httpx.Response(200, content=page(1, [ID]))
            return httpx.Response(200, content=detail())

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            batch = await CareerSiteCloudConnector(HOST, client).discover()
        assert batch.complete and len(batch.jobs) == 1
        assert paths == ["/robots.txt", "/search", urlsplit(URL).path, "/search"]

    asyncio.run(run())
