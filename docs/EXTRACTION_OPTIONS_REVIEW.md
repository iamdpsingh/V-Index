# Extraction options review

Started November 28, 2026 at the owner's request. Extraction experiments are the
current priority; production quota recovery and final policy changes follow.
No production connector, coverage count, billing plan or closure rule changes
merely because a library experiment succeeds.

## Experiment design

`scripts/extraction_lab/probe.py prepare` reads the reviewed JobKit board at
https://jobs.rubyonrails.org/ after its robots check. The existing connector
validates the visible board count, posting IDs and one full native detail.
The raw public HTML stays in ignored `.cache/extraction-options`; committed
evidence contains counts, hashes, scoped results and public links only.

Comparisons use the same posting-ID set, not invented fixtures. Browser engines
also perform a separately labelled synthetic JavaScript waiting check. This
checks rendering capability, not another live employer or platform. Parser tests
on cached HTML do not demonstrate a complete crawler, pagination or deployment.
Single-trial timings are diagnostic only and are not a performance benchmark.

## Every named option

| Option | Experiment / gate |
| --- | --- |
| Playwright | Live native roster rendered in an isolated headless browser; separate synthetic JS waiting check |
| Puppeteer | Same browser executable, isolated process, live roster and separate synthetic JS waiting check |
| Selenium | Fresh native HTML rendered with browser network blocked; separate synthetic JS waiting check; not a live browser navigation |
| Scrapy | Native HTML selector check plus a one-page live robots-aware crawler with redirects/proxies/retries disabled |
| Beautiful Soup | Parse identical fresh native HTML and compare the exact posting-ID set |
| Cheerio | Same native HTML and posting-ID comparison |
| Crawlee | Live BeautifulSoupCrawler and PlaywrightCrawler tests; robots pacing manager enabled, fingerprint generator disabled; adaptive switching itself not tested |
| Colly | Disposable GitHub runner; crawler reads a loopback server serving the fresh native HTML; no external Go crawl claim |
| jsoup | Disposable GitHub runner; parse the fresh native HTML with Java |
| Html Agility Pack | Disposable GitHub runner; parse the fresh native HTML with .NET |
| Octoparse | No account available; actual extraction not executed |
| ParseHub | No account available; actual extraction not executed |
| Browse AI | No account available; actual extraction not executed |
| WebHarvy | Windows runtime unavailable; actual extraction not executed |
| HTTPX | Additional HTTP-client control: independent permitted native read plus shared parsing |
| Requests | Additional HTTP-client control: independent permitted native read plus shared parsing |
| Axios | Additional HTTP-client control: independent permitted native read plus Cheerio parsing |

The owner explicitly requested recording the account blockers, rather than
creating accounts. No credentials were shared, no trial/subscription was
activated and no proxy rotation, CAPTCHA handling or identity spoofing is used.
[Octoparse setup](https://helpcenter.octoparse.com/en/articles/6470909-download-installation-login),
[ParseHub setup](https://www.parsehub.com/quickstart),
[Browse AI setup/limits](https://www.browse.ai/pricing),
[WebHarvy system requirements](https://www.webharvy.com/download.html).

## Coverage implications

Fresh policy checks must precede browser requests, including browser-generated
API requests. The reviewed native roster routes for Dover, Paycom, Paycor and
UltiPro remain disallowed at the fresh check. A permitted wrapper page or the
earlier incorrect UltiPro candidate path does not grant access to the real
roster. No disallowed target was requested by this experiment.

Talenetic's inconsistent second-board roster, unknown CareerSiteCloud/eJobBoard
installations and hosting-specific denials need source-specific investigation.
They are not established as JavaScript-rendering failures. Complete reusable
multi-site enumeration, required fields and original/apply links remain gates.
Existing historical platform verification stays at 71/78.

## Reproduce

From the repository root:

```sh
PYTHONPATH=backend uv run python scripts/extraction_lab/probe.py prepare
uv run --with scrapy --with selenium --with 'crawlee[beautifulsoup,playwright]' --with requests python scripts/extraction_lab/probe.py scrapy
```

For Selenium, set EXTRACTION_BROWSER to an existing compatible test-browser
executable. Its driver manager may download a matching driver. Each experiment
closes its browser; no worker or local service remains running.

The Node experiment resolves optional dependencies from the ignored directory:

```sh
PUPPETEER_SKIP_DOWNLOAD=true npm install --prefix .cache/extraction-options/node --no-package-lock --ignore-scripts --no-audit --no-fund cheerio puppeteer-core axios robots-parser
node scripts/extraction_lab/node.cjs playwright
```

The manual `Extraction options lab` workflow tests Java, Go and .NET without
installing their runtimes on the owner's computer. Its temporary public input
is not uploaded; result JSON artifacts expire after seven days. Actual run
outcomes and versions must be attached before claiming those tests passed.

## Recorded results, November 28

All ten runnable libraries in the main list passed their stated extraction
experiments; the three additional HTTP-client controls also passed. Each matched
the same eleven native posting IDs. Crawlee passed both HTTP and browser modes.
The Java/Go/.NET [actual disposable-runner job](https://github.com/iamdpsingh/V-Index/actions/runs/46162783085)
passed, as did [repository CI](https://github.com/iamdpsingh/V-Index/actions/runs/46162723862).
These are fourteen subexperiments covering thirteen distinct tools, not fourteen
new platforms or proof that every crawler feature works.

The fresh Dover browser inspection returned HTTP 200 but no demonstrated roster;
its `/api/v1/users/auth_context` request was robots-disallowed and blocked before
sending. Unreviewed telemetry, challenge, font and asset origins were also blocked.
This constrained experiment does not establish what a fully authorised browser
session would show. The previously reviewed Paycom wrapper returned HTTP 404;
its posting-search API remains robots-disallowed. None of these observations is
an empty-success enumeration or permission to close existing listings.

Four no-code options were not executed: three require accounts the owner does
not have; WebHarvy requires an unavailable Windows environment. No signup,
payment, integration or trial activation was fabricated. Current platform count
is unchanged at 71/78, with zero new verified platforms from these experiments.

[Complete scoped results](../evidence/20261128-extraction-options-comparison.json).

Temporary Node packages and the downloaded Selenium driver were removed after
testing (about 62 MiB reclaimed). No Java/Go/.NET runtime was installed locally.
The shared pre-existing browser and shared package caches were preserved.
