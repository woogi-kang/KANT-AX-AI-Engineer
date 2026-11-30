// Opens every page in tools/pages with Chromium and saves what the browser draws (tools/img/NAME.png).
// The page gets no CSS from us: what you see is the browser's own default look.
// hl-NAME.png: the same page with Chrome DevTools' element highlight on one table cell (CDP Overlay.highlightNode).
// Usage: node tools/shoot.js tools/pages tools/img
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [src, out] = process.argv.slice(2);
const W = 640;
const HL = { 'table-3x3': 'tr:nth-child(2) td:nth-child(2)', 'table-min': 'tr:nth-child(1) td:nth-child(2)', 'colspan': 'td[colspan]', 'rowspan': 'td[rowspan]', 'e-short': 'tr:nth-child(3) td:nth-child(4)' };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ channel: 'chromium', args: ['--force-device-scale-factor=2'] });
  const ctx = await browser.newContext({ viewport: { width: W, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const files = fs.readdirSync(src).filter(f => f.endsWith('.html') && f !== 'messy.html').sort();
  for (const f of files) {
    const name = f.replace('.html', '');
    await page.goto('file://' + path.resolve(src, f));
    const h = await page.evaluate(() => Math.ceil(document.documentElement.getBoundingClientRect().height));
    await page.setViewportSize({ width: W, height: Math.max(h + 8, 60) });
    await page.screenshot({ path: path.join(out, name + '.png') });
    console.log(name, W, h + 8);
    if (HL[name]) {
      const cdp = await ctx.newCDPSession(page);
      await cdp.send('DOM.enable'); await cdp.send('Overlay.enable');
      const { root } = await cdp.send('DOM.getDocument');
      const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector: HL[name] });
      await cdp.send('Overlay.highlightNode', { nodeId, highlightConfig: { showInfo: true, showStyles: false, contentColor: { r: 111, g: 168, b: 220, a: 0.66 }, paddingColor: { r: 147, g: 196, b: 125, a: 0.55 }, borderColor: { r: 255, g: 229, b: 153, a: 0.66 }, marginColor: { r: 246, g: 178, b: 107, a: 0.66 } } });
      await page.setViewportSize({ width: W, height: Math.max(h + 120, 200) });
      await page.waitForTimeout(300);
      await page.screenshot({ path: path.join(out, 'hl-' + name + '.png') });
      await cdp.send('Overlay.hideHighlight');
      console.log('hl-' + name);
    }
  }
  await browser.close();
})();
