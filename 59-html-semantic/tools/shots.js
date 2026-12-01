// Opens the chapter's example pages in Chromium the way Live Preview serves them (http://127.0.0.1:3000/...)
// and saves what the deck shows: screenshots, element boxes, the accessibility tree a screen reader reads,
// and the DOM the browser builds from broken HTML.
// Usage (in the chapter folder): node tools/shots.js tools/out   (needs python3 for the little web server)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || 'tools/out';
fs.mkdirSync(out, { recursive: true });
const ROOT = path.resolve(__dirname, '..');
const W = 900;

(async () => {
  // examples/ and tools/samples/ served from one root, port 3000 like Live Preview
  const srv = spawn('python3', ['-m', 'http.server', '3000', '--bind', '127.0.0.1', '-d', ROOT], { stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1200));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: 700 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const log = [];
  const boxes = {};
  const url = p => 'http://127.0.0.1:3000/' + p;

  async function shot(name, p, sels, full = true) {
    await page.goto(url(p));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(out, name + '.png'), fullPage: full });
    const size = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]);
    const b = { size };
    for (const [key, sel] of Object.entries(sels || {})) {
      b[key] = await page.$$eval(sel, els => els.map(e => { const r = e.getBoundingClientRect(); return [r.x, r.y + scrollY, r.width, r.height].map(v => Math.round(v * 10) / 10); }));
    }
    boxes[name] = b;
  }
  async function aria(name, p) {
    await page.goto(url(p));
    const t = await page.locator('body').ariaSnapshot();
    log.push(`\n### aria ${name} (${p})\n${t}`);
  }

  const semSel = { header: 'body > header', nav: 'nav', main: 'main', section: 'main > section', article: 'article', aside: 'aside', footer: 'body > footer', h1: 'h1', h2: 'h2', img: 'img' };
  await shot('profile-start', 'examples/profile-start/index.html', { h1: 'h1', h2: 'h2', ul: 'ul' });
  await shot('profile-div', 'examples/profile-div/index.html', { h1: 'h1', h2: 'h2', ul: 'ul', img: 'img', p: 'body p' });
  await shot('profile', 'examples/profile/index.html', semSel);
  await shot('cafe', 'examples/cafe-site/index.html', semSel);
  await shot('blockinline', 'tools/samples/blockinline.html', { h2: 'h2', p: 'body > p', div: 'body > div', strong: 'strong', a: 'a', span: 'span' });
  await shot('mini', 'tools/samples/mini.html', { header: 'header', main: 'main', footer: 'footer' });
  await shot('e-div-in-p', 'tools/samples/e-div-in-p.html', { p: 'p', div: 'div' });
  await shot('e-two-main', 'tools/samples/e-two-main.html', { main: 'main' });
  await page.goto(url('tools/samples/e-div-in-p.html'));
  log.push('\n### dom e-div-in-p (document.body.innerHTML after parsing)\n' + await page.evaluate(() => document.body.innerHTML));
  await aria('profile-start', 'examples/profile-start/index.html');
  await aria('profile-div', 'examples/profile-div/index.html');
  await aria('profile', 'examples/profile/index.html');
  await aria('cafe', 'examples/cafe-site/index.html');
  await aria('mini', 'tools/samples/mini.html');
  await aria('e-div-in-p', 'tools/samples/e-div-in-p.html');
  // the page title the tab shows, and the id link moving the page
  await page.goto(url('examples/profile/index.html'));
  log.push('\n### title\n' + await page.title());
  await page.setViewportSize({ width: W, height: 700 });
  await page.click('text=연락처 >> nth=0');
  await page.waitForTimeout(300);
  log.push('\n### after clicking 연락처\nurl ' + page.url() + '\nscrollY ' + await page.evaluate(() => scrollY));
  await page.screenshot({ path: path.join(out, 'profile-contact.png') });
  fs.writeFileSync(path.join(out, 'boxes.json'), JSON.stringify(boxes, null, 1));
  fs.writeFileSync(path.join(out, 'shots.log'), log.join('\n') + '\n');
  await browser.close();
  srv.kill();
  console.log('saved to', out);
})();
