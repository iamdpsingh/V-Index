"""Reviewed CareerSiteCloud public HTML; incomplete snapshots never publish."""

import asyncio
import json
import re
from urllib.parse import quote, urljoin, urlsplit
from xml.etree.ElementTree import ParseError

import httpx
from defusedxml import ElementTree
from defusedxml.common import DefusedXmlException
from vindex.connectors.http import PublicHTTP, SnapshotChangedError
from vindex.connectors.jobboardio import document
from vindex.connectors.public import text
from vindex.connectors.robots import RobotsPolicy
from vindex.schemas import Enumeration, JobInput

HOSTS = frozenset({"wpp.careersitecloud.com"})
JOB_PATH = re.compile(r"/job-([a-f0-9]{24})-(?:[a-z0-9-]|%[89a-fA-F][a-fA-F0-9]){1,500}")
MAX_JOBS = 5_000


class CareerSiteCloudConnector:
    def __init__(self, host: str, client: httpx.AsyncClient):
        if host not in HOSTS:
            raise ValueError("Unreviewed CareerSiteCloud host")
        self.host = host
        self.origin = "https://" + host
        self.http = PublicHTTP(client, {host})

    def scope(self, url: str) -> str:
        p = urlsplit(url)
        if p.scheme != "https" or p.netloc != self.host or p.query or p.fragment:
            raise ValueError("Unscoped CareerSiteCloud URL")
        return p.path

    def identifier(self, url: str) -> str:
        match = JOB_PATH.fullmatch(self.scope(url))
        if not match:
            raise ValueError("Invalid CareerSiteCloud job URL")
        return match[1]

    async def read(self, url: str, policy: RobotsPolicy) -> bytes:
        self.scope(url)
        policy.check(url)
        await asyncio.sleep(policy.delay())
        return await self.http.read(url)

    async def fetch(self, cursor: int = 0) -> bytes:
        if cursor:
            raise ValueError("CareerSiteCloud uses advertised HTML pagination")
        policy = await RobotsPolicy.load(self.http, self.origin)
        return await self.read(self.origin + "/sitemap.xml", policy)

    async def roster(self, policy: RobotsPolicy) -> dict[str, str]:
        # The reviewed tenant's empty search route returns 502. Its public
        # sitemap is a native alternative, not a filtered search or API alias.
        body = await self.read(self.origin + "/sitemap.xml", policy)
        rows = self.sitemap(body)
        home = document(await self.read(self.origin + "/", policy))
        preview: dict[str, str] = {}
        for anchor in home.select(".job-listing a[href]"):
            url = urljoin(self.origin, str(anchor["href"]))
            if not urlsplit(url).path.startswith("/job-"):
                continue
            identifier = self.identifier(url)
            if identifier in preview and preview[identifier] != url:
                raise SnapshotChangedError("Conflicting CareerSiteCloud homepage job URLs")
            preview[identifier] = url
        if not preview or not preview.keys() <= rows.keys():
            raise SnapshotChangedError("CareerSiteCloud sitemap lags the public homepage")
        # Homepage slugs can be stale (e.g. Andheri renamed to Mumbai). Keep
        # the current sitemap URL for the same immutable ID; never follow the
        # stale homepage redirect. Detail JSON-LD must still match that URL.
        return rows

    def sitemap(self, body: bytes) -> dict[str, str]:
        try:
            root = ElementTree.fromstring(body)
        except (ParseError, DefusedXmlException) as error:
            raise ValueError("Malformed or unsafe CareerSiteCloud sitemap") from error
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        if root.tag != ns + "urlset" or not 0 < len(root) <= MAX_JOBS + 500:
            raise ValueError("Unsupported CareerSiteCloud sitemap shape or size")
        rows: dict[str, str] = {}
        for entry in root:
            locations = entry.findall(ns + "loc")
            if entry.tag != ns + "url" or len(locations) != 1 or not locations[0].text:
                raise ValueError("Missing CareerSiteCloud sitemap URL")
            url = locations[0].text
            path = self.scope(url)
            if not path.startswith("/job-"):
                continue  # Public agency/location/site pages are not jobs.
            identifier = self.identifier(url)
            if identifier in rows:
                raise ValueError("Repeated CareerSiteCloud sitemap job identity")
            rows[identifier] = url
        if not rows or len(rows) > MAX_JOBS:
            raise ValueError("Empty or oversized CareerSiteCloud job sitemap")
        return rows

    def parse(self, payload: tuple[str, bytes]) -> list[JobInput]:
        url, body = payload
        identifier = self.identifier(url)
        soup = document(body)
        scripts = soup.select('script[type="application/ld+json"]')
        postings = [json.loads(s.get_text()) for s in scripts]
        postings = [r for r in postings if isinstance(r, dict) and r.get("@type") == "JobPosting"]
        if len(postings) != 1:
            raise ValueError("Missing or ambiguous CareerSiteCloud JobPosting")
        row = postings[0]
        if row.get("url") != url:
            raise ValueError("CareerSiteCloud detail identity mismatch")
        title = text(row.get("title") or "")
        company = text((row.get("hiringOrganization") or {}).get("name") or "")
        headings = soup.select("h1.page-header")
        descriptions = soup.select(".job-view .description-info")
        metadata = {}
        for tr in soup.select("table.job-view-fields tr"):
            key, value = tr.select_one(".job-field"), tr.select_one(".job-field-value")
            if key is not None and value is not None:
                label = key.get_text(" ", strip=True)
                if label in metadata:
                    raise ValueError("Duplicate CareerSiteCloud detail field")
                metadata[label] = value.get_text(" ", strip=True)
        if (
            not title
            or not company
            or len(headings) != 1
            or not headings[0].get_text(" ", strip=True).startswith(title + ",")
            or metadata.get("Agency") != company
            or len(descriptions) != 1
        ):
            raise ValueError("CareerSiteCloud native detail mismatch")
        description = text(str(descriptions[0]))
        # The source JSON-LD contains literal backslash-n separators.
        published = text(row.get("description", "").replace("\\n", " "))
        if not description or "".join(description.split()) != "".join(published.split()):
            raise ValueError("CareerSiteCloud full description mismatch")
        controls = soup.select('#apply-box .form-apply button[type="submit"]')
        targets = []
        for script in soup.select("#apply-box script"):
            match = re.fullmatch(r"\s*var applyRedirect = '([^'\r\n]+)'\s*;\s*", script.get_text())
            if match:
                targets.append(quote(match[1], safe=":/?&=_%+~.-#"))
        if len(controls) != 1 or len(targets) != 1:
            raise ValueError("Missing CareerSiteCloud application destination")
        locations = row.get("jobLocation")
        if not isinstance(locations, list) or not locations:
            raise ValueError("Missing CareerSiteCloud locations")
        places = []
        for place in locations:
            address = place["address"]
            parts = [address.get(k) for k in ("addressLocality", "addressRegion", "addressCountry")]
            places.append(", ".join(dict.fromkeys(p for p in parts if p and p != "-")))
        return [
            JobInput(
                external_id=identifier,
                title=title,
                company=company,
                description=description,
                location="; ".join(places),
                source_url=url,
                application_url=targets[0],
                published_at=row.get("datePosted"),
                employment_type=row.get("employmentType"),
                remote_status="Remote" if row.get("jobLocationType") == "TELECOMMUTE" else None,
                salary=row.get("baseSalary"),
                raw={"job_posting": row, "native_fields": metadata},
            )
        ]

    async def discover(self) -> Enumeration:
        policy = await RobotsPolicy.load(self.http, self.origin)
        roster = await self.roster(policy)
        jobs = []
        for url in roster.values():
            jobs.extend(self.parse((url, await self.read(url, policy))))
        if await self.roster(policy) != roster:
            raise SnapshotChangedError("CareerSiteCloud roster changed during extraction")
        return Enumeration(jobs=jobs, complete=True)
