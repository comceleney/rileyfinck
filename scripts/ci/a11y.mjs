// Accessibility and layout checks, in light and dark mode, at phone and desktop widths.
//   node scripts/ci/a11y.mjs [baseUrl]
// Fails on any axe WCAG 2.1 A/AA violation, any horizontal overflow, or any
// console error.
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const base = process.argv[2] || 'http://localhost:8080/rileyfinck/';
const pages = ['', 'links/', 'does-not-exist/'];
const schemes = ['light', 'dark'];
const widths = [320, 375, 768, 1280];

// CHROME_PATH lets you point at an already-installed Chrome instead of Playwright's download.
const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
let failures = 0;

for (const scheme of schemes) {
  for (const width of widths) {
    const context = await browser.newContext({
      viewport: { width, height: 900 }, colorScheme: scheme, reducedMotion: 'reduce',
    });
    for (const path of pages) {
      const page = await context.newPage();
      const errors = [];
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', (e) => errors.push(String(e)));
      await page.goto(base + path, { waitUntil: 'networkidle' });
      const label = `${scheme} ${width}px /${path}`;

      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (overflow > 0) { failures++; console.log(`FAIL ${label}: page is ${overflow}px wider than the viewport`); }

      // Console errors from blocked third-party fonts in offline CI are not page bugs.
      // The missing-page check is supposed to get a 404 for the page itself.
      const real = errors.filter((e) => !/fonts\.(googleapis|gstatic)\.com|ERR_(NAME|INTERNET|CONNECTION|TUNNEL)/.test(e))
        .filter((e) => !(path.startsWith('does-not-exist') && /status of 404/.test(e)));
      if (real.length) { failures++; console.log(`FAIL ${label}: console errors\n  ${real.join('\n  ')}`); }

      // axe runs once per page and scheme; contrast doesn't change with width.
      if (width === 1280 || width === 375) {
        const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze();
        for (const v of violations) {
          failures++;
          console.log(`FAIL ${label}: ${v.id} (${v.impact}) ${v.help}`);
          for (const n of v.nodes.slice(0, 5)) console.log(`  ${n.target.join(' ')}: ${n.failureSummary.split('\n').slice(1).join(' ').trim()}`);
        }
      }
      await page.close();
    }
    await context.close();
  }
}

await browser.close();
if (failures) { console.log(`\n${failures} problem(s) found.`); process.exit(1); }
console.log('Accessibility and layout checks passed.');
