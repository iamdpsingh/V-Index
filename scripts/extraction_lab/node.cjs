// Opt-in comparison only: no index writes, cookies, proxy rotation or stealth.
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const { performance } = require('node:perf_hooks');
const root = path.resolve('.cache/extraction-options');
const requireExtra = createRequire(path.join(root, 'node/package.json'));
const baseline = JSON.parse(fs.readFileSync(path.join(root, 'baseline.json')));
const url = baseline.source;
const tool = process.argv[2];
const agent = 'V-Index/0.1 public-job-indexer';
const expression = /^\/jobs\/([1-9][0-9]*)-[a-z0-9-]+$/;
const ids = (links) => [...new Set(links.map(x => String(x).match(expression)?.[1]).filter(Boolean))].sort();
const started = performance.now();
async function run() {
  let links, scope, version, dynamic = null;
  if (tool === 'cheerio' || tool === 'axios') {
    let html = fs.readFileSync(path.join(root, 'input.html'), 'utf8');
    scope = 'Parse identical cached fresh native HTML';
    if (tool === 'axios') {
      const axios = requireExtra('axios');
      const response = await axios.get(url, {
        headers: { 'User-Agent': agent }, timeout: 25000, maxRedirects: 0,
        proxy: false, maxContentLength: 2000000, maxBodyLength: 2000000,
        validateStatus: code => code === 200,
      });
      html = response.data;
      scope = 'Independent live HTTP read followed by Cheerio parsing';
    }
    const $ = requireExtra('cheerio').load(html);
    links = $('a[href]').map((_, e) => $(e).attr('href')).get();
    version = JSON.parse(fs.readFileSync(path.join(root, 'node/node_modules', tool, 'package.json'))).version;
  } else if (tool === 'playwright' || tool === 'puppeteer') {
    const playwright = require(path.resolve('apps/web/node_modules/playwright'));
    const executablePath = playwright.chromium.executablePath();
    let browser;
    try {
      let page;
      if (tool === 'playwright') {
        browser = await playwright.chromium.launch({ executablePath, headless: true });
        page = await browser.newPage({ userAgent: agent, serviceWorkers: 'block' });
        await page.route('**/*', route => route.request().url() === url ? route.continue() : route.abort());
        version = require(path.resolve('apps/web/node_modules/playwright/package.json')).version;
      } else {
        browser = await requireExtra('puppeteer-core').launch({ executablePath, headless: true });
        page = await browser.newPage();
        await page.setUserAgent(agent);
        await page.setRequestInterception(true);
        page.on('request', request => request.url() === url ? request.continue() : request.abort());
        version = JSON.parse(fs.readFileSync(path.join(root, 'node/node_modules/puppeteer-core/package.json'))).version;
      }
      const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 25000 });
      if (response.status() !== 200) throw new Error('Native HTTP read failed');
      await page.waitForSelector('a[href^="/jobs/"]', { timeout: 5000 });
      links = await page.$$eval('a[href]', all => all.map(a => a.getAttribute('href')));
      await page.setContent('<html><body><script>setTimeout(()=>document.body.innerHTML="<h1 id=ready>Rendered</h1>",150)</script></body></html>');
      await page.waitForSelector('#ready', { timeout: 5000 });
      dynamic = true;
      scope = 'Live native roster rendered; all other network requests blocked. Separate synthetic JS waiting check is not coverage.';
    } finally {
      if (browser) await browser.close();
    }
  } else throw new Error('Unknown comparison tool');
  const found = ids(links);
  const matches = JSON.stringify(found) === JSON.stringify(baseline.ids);
  return { tool, version, source: url, scope, status: matches && found.length ? 'PASS' : 'FAIL',
    job_links: found.length, matches_native_roster: matches, dynamic_fixture_passed: dynamic };
}
run().catch(error => ({ tool, status: 'ERROR', error_kind: error.constructor.name }))
  .then(result => {
    result.at = new Date().toISOString();
    result.seconds = Math.round((performance.now() - started) / 10) / 100;
    result.platform_coverage_granted = false;
    fs.writeFileSync(path.join(root, `${tool}.json`), JSON.stringify(result, null, 2) + '\n');
    console.log(JSON.stringify(result));
    if (result.status !== 'PASS') process.exitCode = 1;
  });
