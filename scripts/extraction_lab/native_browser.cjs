// Reviewed public wrappers only. Every browser request is checked before sending.
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const root = path.resolve('.cache/extraction-options');
const extras = createRequire(path.join(root, 'node/package.json'));
const robotsParser = extras('robots-parser');
const { chromium } = require(path.resolve('apps/web/node_modules/playwright'));
const agent = 'V-Index/0.1 public-job-indexer';
const reviewedHosts = new Set([
  'jobs.dover.com', 'www.paycomonline.net',
  'portal-applicant-tracking.us-cent.paycomonline.net',
]);
const policies = new Map();
async function policy(origin) {
  if (!policies.has(origin)) policies.set(origin, (async () => {
    const response = await fetch(origin + '/robots.txt', {
      headers: { 'User-Agent': agent }, redirect: 'error', signal: AbortSignal.timeout(15000),
    });
    if (response.status === 404) return robotsParser(origin + '/robots.txt', '');
    if (response.status !== 200) throw new Error('Policy lookup failed');
    let text = '';
    for await (const chunk of response.body) {
      text += Buffer.from(chunk).toString('utf8');
      if (Buffer.byteLength(text) > 500000) throw new Error('Policy body too large');
    }
    return robotsParser(origin + '/robots.txt', text);
  })());
  return policies.get(origin);
}
async function main() {
  const browser = await chromium.launch({ headless: true });
  const results = [];
  try {
    for (const [platform, url] of [
      ['Dover', 'https://jobs.dover.com/salsa'],
      ['Paycom', 'https://www.paycomonline.net/v4/ats/web.php/portal/5FDAD4C9F20D7D00310983697A309125'],
    ]) {
      const blocked = [];
      const result = { platform, url, at: new Date().toISOString(), platform_coverage_granted: false, complete_enumeration_proven: false };
      let requests = 0;
      const context = await browser.newContext({ userAgent: agent, serviceWorkers: 'block', acceptDownloads: false });
      try {
        await context.route('**/*', async route => {
          const request = route.request();
          const address = new URL(request.url());
          let reason;
          if (++requests > 60) reason = 'request_budget';
          else if (address.protocol !== 'https:' || !reviewedHosts.has(address.hostname)) reason = 'unreviewed_origin';
          else if (['image', 'font', 'media'].includes(request.resourceType())) reason = 'nonessential_resource';
          else {
            try {
              const parser = await policy(address.origin);
              if (parser.isAllowed(address.href, agent) !== true) reason = 'robots_disallowed';
              else if ((parser.getCrawlDelay(agent) || 0) > 0) reason = 'requires_serial_crawl_pacing';
            } catch { reason = 'policy_unavailable'; }
          }
          if (reason) {
            blocked.push({ host: address.hostname, path: reason === 'unreviewed_origin' ? '[not requested]' : address.pathname, reason });
            await route.abort();
          } else await route.continue();
        });
        const page = await context.newPage();
        const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 25000 });
        result.http_status = response?.status();
        if (response?.status() === 200) {
          try {
            await page.waitForFunction(() => document.querySelectorAll('main a[href*="/jobs/"], main a[href*="jobId="]').length > 0, null, { timeout: 8000 });
          } catch { /* No roster is a recorded result, never empty-success coverage. */ }
          result.heading = (await page.locator('h1').allTextContents()).map(x => x.trim().slice(0, 120)).slice(0, 3);
          result.visible_text_characters = await page.locator('body').evaluate(e => e.innerText.length);
          result.jobposting_blocks = await page.locator('script[type="application/ld+json"]').count();
          result.observed_job_link_candidates = await page.locator('main a[href*="/jobs/"], main a[href*="jobId="]').count();
        }
        result.status = 'INVESTIGATED_NOT_VERIFIED';
      } catch (error) {
        result.status = 'BROWSER_PROBE_FAILED';
        result.error_kind = error.constructor.name;
      } finally {
        await context.close();
        result.request_count = requests;
        result.blocked_requests = [...new Map(blocked.map(x => [JSON.stringify(x), x])).values()].slice(0, 60);
        results.push(result);
        console.log(JSON.stringify(result));
      }
    }
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(root, 'native-browser.json'), JSON.stringify({
    scope: 'Fresh isolated Playwright inspection of reviewed wrappers; not full coverage. Policy-denied and unreviewed requests blocked before sending.',
    results,
  }, null, 2) + '\n');
}
main().catch(error => { console.log(JSON.stringify({ error_kind: error.constructor.name })); process.exitCode = 1; });
