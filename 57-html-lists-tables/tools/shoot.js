// Opens every page in tools/pages with Chromium and saves what the browser draws (tools/img/NAME.png, 2x).
// The pages have no CSS: what you see is the browser's own default look (lang="ko", so Korean and Latin share one font).
// tools/img/rects.json: where each table cell, list item and caption sits on the page (CSS px), so the slides
// can point at the exact cell and draw the DevTools hover box with the real size.
// Usage: node tools/shoot.js tools/pages tools/img
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [src, out] = process.argv.slice(2);
const W = 640;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ channel: 'chromium' });
  const ctx = await browser.newContext({ viewport: { width: W, height: 900 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();
  const rects = {};
  const files = fs.readdirSync(src).filter(f => f.endsWith('.html') && f !== 'messy.html').sort();
  for (const f of files) {
    const name = f.replace('.html', '');
    await page.goto('file://' + path.resolve(src, f));
    const h = await page.evaluate(() => Math.ceil(document.documentElement.getBoundingClientRect().height));
    await page.setViewportSize({ width: W, height: Math.max(h + 8, 60) });
    await page.screenshot({ path: path.join(out, name + '.png') });
    rects[name] = await page.evaluate(() => [...document.querySelectorAll('td, th, li, caption, table, ul, ol, h1, h2, p, a, strong')].map(el => {
      const r = el.getBoundingClientRect();
      return { tag: el.tagName.toLowerCase(), text: el.textContent.trim().split('\n')[0].trim(), x: +r.x.toFixed(2), y: +r.y.toFixed(2), w: +r.width.toFixed(2), h: +r.height.toFixed(2) };
    }).concat([...document.body.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => {
      // bare text right inside body (for example text the browser moved out of a table)
      const rg = document.createRange(); rg.selectNodeContents(n);
      const r = rg.getBoundingClientRect();
      return { tag: 'text', text: n.textContent.trim(), x: +r.x.toFixed(2), y: +r.y.toFixed(2), w: +r.width.toFixed(2), h: +r.height.toFixed(2) };
    })));
    console.log(name, W, h + 8);
  }
  fs.writeFileSync(path.join(out, 'rects.json'), JSON.stringify(rects, null, 1));
  await browser.close();
})();
