import asyncio
import json
from urllib.parse import urlsplit

import httpx
import pytest
from vindex.connectors.careersitecloud import CareerSiteCloudConnector
from vindex.connectors.registry import create_connector, detect
from vindex.connectors.robots import RobotsPolicy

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


def sitemap(ids: list[str]) -> bytes:
    items = "".join(f"<url><loc>{ORIGIN}/job-{i}-analyst-mumbai</loc></url>" for i in ids)
    return (
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + items + "</urlset>"
    ).encode()


def homepage() -> bytes:
    return (
        f'<html><div class="job-listing"><a href="{URL}">Analyst</a>'
        '<a href="/search">Load more</a></div></html>'
    ).encode()


def test_sitemap_rejects_unsafe_duplicate_or_empty_rosters():
    c = CareerSiteCloudConnector(HOST, httpx.AsyncClient())
    assert c.sitemap(sitemap([ID])) == {ID: URL}
    extra = f"<url><loc>{ORIGIN}/media</loc></url>" * 2
    assert c.sitemap(sitemap([ID]).replace(b"</urlset>", (extra + "</urlset>").encode())) == {
        ID: URL
    }
    assert c.identifier(URL.replace("analyst-mumbai", "s%c3%a3o-paulo")) == ID
    for suffix in ["%2fadmin", "%0a", "%zz", "../x"]:
        with pytest.raises(ValueError):
            c.identifier(URL.replace("analyst-mumbai", suffix))
    for body in [
        sitemap([]),
        sitemap([ID, ID]),
        sitemap([ID]).replace(HOST.encode(), b"localhost"),
        sitemap([ID])[:-5],
        b'<!DOCTYPE x [<!ENTITY e SYSTEM "file:///etc/passwd">]><urlset>&e;</urlset>',
    ]:
        with pytest.raises(ValueError):
            c.sitemap(body)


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


def test_fetch_failure_and_roster_change_never_return_complete(monkeypatch):
    monkeypatch.setattr("vindex.connectors.robots.RobotsPolicy.delay", lambda self: 0)

    async def run(changed: bool):
        reads = 0

        def respond(request):
            nonlocal reads
            if request.url.path == "/robots.txt":
                return httpx.Response(200, text="User-agent: *\nAllow: /")
            if request.url.path == "/sitemap.xml":
                reads += 1
                if not changed:
                    return httpx.Response(404)
                return httpx.Response(200, content=sitemap([ID if reads == 1 else "f" * 24]))
            if request.url.path == "/":
                return httpx.Response(200, content=homepage())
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
            if request.url.path == "/sitemap.xml":
                return httpx.Response(200, content=sitemap([ID]))
            if request.url.path == "/":
                return httpx.Response(200, content=homepage())
            return httpx.Response(200, content=detail())

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            batch = await CareerSiteCloudConnector(HOST, client).discover()
        assert batch.complete and len(batch.jobs) == 1
        assert paths == [
            "/robots.txt",
            "/sitemap.xml",
            "/",
            urlsplit(URL).path,
            "/sitemap.xml",
            "/",
        ]

    asyncio.run(run())


def test_homepage_missing_id_rejected_but_stale_slug_uses_sitemap(monkeypatch):
    monkeypatch.setattr("vindex.connectors.robots.RobotsPolicy.delay", lambda self: 0)

    async def run(missing: bool):
        def respond(request):
            if request.url.path == "/robots.txt":
                return httpx.Response(200, text="User-agent: *\nAllow: /")
            if request.url.path == "/sitemap.xml":
                return httpx.Response(200, content=sitemap([ID]))
            body = homepage().replace(b"analyst-mumbai", b"analyst-andheri")
            if missing:
                body = body.replace(ID.encode(), b"f" * 24)
            return httpx.Response(200, content=body)

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            c = CareerSiteCloudConnector(HOST, client)
            policy = await RobotsPolicy.load(c.http, ORIGIN)
            if missing:
                with pytest.raises(ValueError, match="lags"):
                    await c.roster(policy)
            else:
                assert await c.roster(policy) == {ID: URL}

    asyncio.run(run(False))
    asyncio.run(run(True))
