// Render HTML figures to PNG at 2x. Called by figures.py.
// Usage: node render.js '<json list of {html, png}>' <width> <height>
const { chromium } = require('playwright');

(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const width = Number(process.argv[3]);
  const height = Number(process.argv[4]);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
  for (const job of jobs) {
    await page.goto('file://' + job.html);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: job.png, clip: { x: 0, y: 0, width, height } });
    console.log('Wrote', job.png);
  }
  await browser.close();
})();
