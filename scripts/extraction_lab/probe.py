"""Opt-in extraction experiments. Never writes the index or grants platform coverage."""

import argparse
import asyncio
import hashlib
import importlib.metadata
import json
import os
import re
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

HOST = "jobs.rubyonrails.org"
URL = f"https://{HOST}/"
AGENT = "V-Index/0.1 public-job-indexer"
BOUND = 2_000_000
ROOT = Path(".cache/extraction-options")
JOB = re.compile(r"^/jobs/([1-9][0-9]*)-[a-z0-9-]+$")


def save(name: str, result: dict) -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    result.update(at=datetime.now(UTC).isoformat(), platform_coverage_granted=False)
    (ROOT / f"{name}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)


def identifiers(links) -> list[str]:
    return sorted({match[1] for link in links if (match := JOB.fullmatch(str(link)))})


def report(name: str, ids: list[str], scope: str, **extra) -> None:
    baseline = json.loads((ROOT / "baseline.json").read_text())
    save(
        name,
        {
            "tool": name,
            "scope": scope,
            "source": URL,
            "status": "PASS" if ids == baseline["ids"] and ids else "FAIL",
            "job_links": len(ids),
            "matches_native_roster": ids == baseline["ids"],
            **extra,
        },
    )


async def prepare() -> None:
    import httpx
    from vindex.connectors.jobkit import JobKitConnector
    from vindex.connectors.robots import RobotsPolicy

    ROOT.mkdir(parents=True, exist_ok=True)
    async with httpx.AsyncClient(
        timeout=25, trust_env=False, follow_redirects=False, headers={"User-Agent": AGENT}
    ) as client:
        connector = JobKitConnector(HOST, client)
        policy = await RobotsPolicy.load(connector.http, connector.origin)
        policy.check(URL)
        await asyncio.sleep(policy.delay())
        body = await connector.http.read(URL)
        if len(body) > BOUND:
            raise ValueError("Experiment body too large")
        rows = connector.roster(body)
        (ROOT / "input.html").write_bytes(body)
        (ROOT / "expected-ids.txt").write_text("\n".join(sorted(rows)) + "\n")
        first_id, detail_url = next(iter(rows.items()))
        policy.check(detail_url)
        await asyncio.sleep(policy.delay())
        detail = await connector.http.read(detail_url)
        parsed = connector.parse((first_id, detail_url, detail))[0]
        (ROOT / "detail.html").write_bytes(detail)
        save(
            "baseline",
            {
                "scope": "Native single-page roster plus one validated detail; not full collection",
                "source": URL,
                "ids": sorted(rows),
                "job_links": len(rows),
                "html_sha256": hashlib.sha256(body).hexdigest(),
                "sample_detail": {
                    "title": parsed.title,
                    "company": parsed.company,
                    "location": parsed.location,
                    "description_characters": len(parsed.description),
                    "source_url": parsed.source_url,
                    "application_url": parsed.application_url,
                },
            },
        )
        checks = []
        targets = json.loads(Path("evidence/20261120-remaining-roster-policies.json").read_text())
        targets += json.loads(Path("evidence/20261120-paycom-portal-policy.json").read_text())
        policies = {}
        for target in targets:
            url = target["url"]
            origin = "https://" + str(urlsplit(url).hostname)
            try:
                if origin not in policies:
                    response = await client.get(origin + "/robots.txt")
                    response.raise_for_status()
                    if len(response.content) > BOUND:
                        raise ValueError("Robots document too large")
                    parser = RobotFileParser()
                    parser.parse(response.text.splitlines())
                    policies[origin] = parser
                allowed = policies[origin].can_fetch(AGENT, url)
                checks.append(
                    {
                        "platform": target.get("provider", target.get("platform")),
                        "url": url,
                        "robots_allowed": allowed,
                        "target_requested": False,
                        "native_route": target.get("native_route_from_public_page", False),
                    }
                )
            except Exception as error:
                checks.append({"url": url, "error_kind": type(error).__name__})
        save("remaining-policies", {"checks": checks})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "tool",
        choices=[
            "prepare",
            "httpx",
            "requests",
            "beautifulsoup",
            "scrapy",
            "crawlee",
            "crawlee-browser",
            "selenium",
        ],
    )
    args = parser.parse_args()
    started = time.monotonic()
    try:
        if args.tool == "prepare":
            asyncio.run(prepare())
            return
        body = (ROOT / "input.html").read_bytes()
        scope = "Parse the identical cached, fresh native HTML; no crawler completeness claim"
        if args.tool in ("httpx", "requests"):
            if args.tool == "httpx":
                import httpx

                with httpx.Client(trust_env=False, follow_redirects=False, timeout=25) as client:
                    response = client.get(URL, headers={"User-Agent": AGENT})
                    response.raise_for_status()
                    body = response.content
            else:
                import requests

                with requests.Session() as client:
                    client.trust_env = False
                    with client.get(
                        URL,
                        headers={"User-Agent": AGENT},
                        timeout=25,
                        allow_redirects=False,
                        stream=True,
                    ) as response:
                        if response.status_code != 200:
                            raise ValueError("Native HTTP read failed")
                        parts = bytearray()
                        for chunk in response.iter_content(65536):
                            parts.extend(chunk)
                            if len(parts) > BOUND:
                                raise ValueError("Experiment body too large")
                        body = bytes(parts)
            scope = "Independent live HTTP read followed by the same HTML parser"
        if len(body) > BOUND:
            raise ValueError("Experiment body too large")
        if args.tool == "scrapy":
            import scrapy
            from scrapy.crawler import CrawlerProcess
            from scrapy.http import HtmlResponse

            cached_ids = identifiers(
                HtmlResponse(URL, body=body, encoding="utf-8").css("a::attr(href)").getall()
            )
            links = []

            class NativeProbe(scrapy.Spider):
                name = "rolewisp-extraction-option"

                async def start(self):
                    yield scrapy.Request(URL)

                def parse(self, response):
                    if response.status == 200:
                        links.extend(response.css("a::attr(href)").getall())

            crawler = CrawlerProcess(
                {
                    "USER_AGENT": AGENT,
                    "ROBOTSTXT_USER_AGENT": AGENT,
                    "ROBOTSTXT_OBEY": True,
                    "REDIRECT_ENABLED": False,
                    "RETRY_ENABLED": False,
                    "HTTPPROXY_ENABLED": False,
                    "COOKIES_ENABLED": False,
                    "DOWNLOAD_TIMEOUT": 25,
                    "DOWNLOAD_MAXSIZE": BOUND,
                    "CONCURRENT_REQUESTS": 1,
                    "LOG_LEVEL": "ERROR",
                }
            )
            crawler.crawl(NativeProbe)
            crawler.start()
            if cached_ids != identifiers(links):
                raise ValueError("Live and cached Scrapy inputs disagree")
            scope = "One live robots-aware Scrapy crawl and cached native HTML parser check"
        elif args.tool in ("crawlee", "crawlee-browser"):
            os.environ["CRAWLEE_STORAGE_DIR"] = str(ROOT / "crawlee-storage")
            from crawlee import ConcurrencySettings, Request
            from crawlee.crawlers import BeautifulSoupCrawler, PlaywrightCrawler
            from crawlee.request_loaders import ThrottlingRequestManager
            from crawlee.storages import RequestQueue

            async def crawl():
                links = []
                queue = await RequestQueue.open()
                options = {
                    "max_requests_per_crawl": 1,
                    "max_request_retries": 0,
                    "respect_robots_txt_file": True,
                    "use_session_pool": False,
                    "request_manager": ThrottlingRequestManager(
                        inner=queue, domains=[HOST], request_manager_opener=RequestQueue.open
                    ),
                    "concurrency_settings": ConcurrencySettings(max_concurrency=1),
                }
                if args.tool == "crawlee-browser":
                    crawler = PlaywrightCrawler(
                        **options,
                        browser_launch_options={
                            "executable_path": os.environ["EXTRACTION_BROWSER"]
                        },
                        browser_new_context_options={
                            "user_agent": AGENT,
                            "service_workers": "block",
                        },
                        fingerprint_generator=None,
                        headless=True,
                    )

                    @crawler.pre_navigation_hook
                    async def network_scope(context):
                        async def route_request(route):
                            if route.request.url == URL:
                                await route.continue_()
                            else:
                                await route.abort()

                        await context.page.route("**/*", route_request)
                else:
                    crawler = BeautifulSoupCrawler(**options)

                @crawler.router.default_handler
                async def handle(context):
                    if args.tool == "crawlee-browser":
                        links.extend(
                            await context.page.locator("a[href]").evaluate_all(
                                "all => all.map(a => a.getAttribute('href'))"
                            )
                        )
                    else:
                        links.extend(a.get("href", "") for a in context.soup.select("a[href]"))

                await crawler.run([Request.from_url(URL, headers={"User-Agent": AGENT})])
                return links

            links = asyncio.run(crawl())
            scope = (
                "One live robots-aware PlaywrightCrawler render; fingerprint generation disabled, other network requests blocked"
                if args.tool == "crawlee-browser"
                else "One live robots-aware BeautifulSoupCrawler request; adaptive fallback not tested"
            )
        elif args.tool == "selenium":
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait

            options = Options()
            options.binary_location = os.environ["EXTRACTION_BROWSER"]
            options.add_argument("--headless=new")
            options.add_argument("--disable-background-networking")
            driver = webdriver.Chrome(options=options)
            try:
                driver.set_page_load_timeout(25)
                driver.execute_cdp_cmd("Network.enable", {})
                driver.execute_cdp_cmd(
                    "Network.setBlockedURLs", {"urls": ["http://*", "https://*"]}
                )
                driver.get("about:blank")
                driver.execute_script(
                    "document.documentElement.innerHTML=arguments[0]", body.decode()
                )
                links = [
                    e.get_attribute("href") or ""
                    for e in driver.find_elements(By.CSS_SELECTOR, "a[href]")
                ]
                links = [str(link).removeprefix(URL.rstrip("/")) for link in links]
                driver.execute_script(
                    "document.body.innerHTML='';setTimeout(()=>{document.body.innerHTML='<h1 id=ready>Rendered</h1>'},150)"
                )
                WebDriverWait(driver, 5).until(lambda d: d.find_elements(By.ID, "ready"))
            finally:
                driver.quit()
            scope = (
                "Render cached native HTML plus synthetic JS waiting check; browser network blocked"
            )
        else:
            from bs4 import BeautifulSoup

            links = [
                a.get("href", "") for a in BeautifulSoup(body, "html.parser").select("a[href]")
            ]
        report(
            args.tool,
            identifiers(links),
            scope,
            seconds=round(time.monotonic() - started, 3),
            version=importlib.metadata.version(
                "beautifulsoup4"
                if args.tool == "beautifulsoup"
                else "crawlee"
                if args.tool == "crawlee-browser"
                else args.tool
            ),
        )
    except Exception as error:
        save(
            args.tool,
            {
                "tool": args.tool,
                "status": "ERROR",
                "error_kind": type(error).__name__,
                "seconds": round(time.monotonic() - started, 3),
            },
        )
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
