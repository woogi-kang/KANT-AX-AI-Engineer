// Opens the chapter's pages in Chromium the way Live Preview serves them (http://127.0.0.1:3000/...)
// and saves what the deck shows: screenshots, element boxes, computed styles, and the console message of a missing file.
// Usage (in the chapter folder): node tools/shots.js tools/out
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || 'tools/out';
fs.mkdirSync(out, { recursive: true });
const ROOT = path.resolve(__dirname, '..');
const W = 900;
const TYPES = { '.html': 'text/html; charset=UTF-8', '.css': 'text/css; charset=UTF-8', '.png': 'image/png' };

// a tiny static server on port 3000 like Live Preview: a missing file answers 404 Not Found
const srv = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; res.statusMessage = 'Not Found'; res.end('Not Found'); return; }
  res.setHeader('Content-Type', TYPES[path.extname(f)] || 'application/octet-stream');
  res.end(fs.readFileSync(f));
});

(async () => {
  await new Promise(r => srv.listen(3000, '127.0.0.1', r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: 700 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const log = [];
  const boxes = {};
  const url = p => 'http://127.0.0.1:3000/' + p;
  const SEL = { header: 'body > header', nav: 'nav', nava: 'nav a', main: 'main', section: 'main > section', article: 'article', aside: 'aside', footer: 'body > footer',
    h1: 'h1', h2: 'h2', h3: 'h3', p: 'p', hello: '.hello', contact: '#contact', img: 'img', menuname: '.menu-name', price: '.price', th: 'th' };

  async function shot(name, p, sels = SEL) {
    page.removeAllListeners('console');
    const msgs = [];
    page.on('console', m => msgs.push(m.text()));
    const resp = [];
    page.on('response', r => { if (r.status() >= 400) resp.push(r.status() + ' ' + r.statusText() + ' ' + r.url().replace('http://127.0.0.1:3000/', '')); });
    await page.goto(url(p));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(out, name + '.png'), fullPage: true });
    const size = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]);
    const b = { size };
    for (const [key, sel] of Object.entries(sels)) {
      b[key] = await page.$$eval(sel, els => els.map(e => { const r = e.getBoundingClientRect(); return [r.x, r.y + scrollY, r.width, r.height].map(v => Math.round(v * 10) / 10); }));
    }
    boxes[name] = b;
    if (msgs.length || resp.length) log.push(`\n### console ${name}\n` + msgs.join('\n') + '\n' + resp.join('\n'));
  }

  const steps = fs.readdirSync(path.join(ROOT, 'tools/steps')).sort();
  for (const s of steps) await shot(s, `tools/steps/${s}/index.html`);
  await shot('profile', 'examples/profile/index.html');
  await shot('cafe', 'examples/cafe-site/index.html');

  // computed values the deck quotes
  await page.goto(url('examples/profile/index.html'));
  const comp = await page.evaluate(() => {
    const g = (s, ...ps) => ps.map(p => p + ': ' + getComputedStyle(document.querySelector(s))[p]).join('; ');
    return ['h1', '.hello', 'body > header', 'nav a', '#contact', 'footer'].map(s => s + ' -> ' + g(s, 'color', 'font-size', 'font-weight', 'background-color', 'text-align', 'text-decoration-line')).join('\n');
  });
  log.push('\n### computed (examples/profile)\n' + comp);
  await page.goto(url('examples/cafe-site/index.html'));
  const comp2 = await page.evaluate(() => ['.menu-name', '.price', 'h1'].map(s => s + ' -> color: ' + getComputedStyle(document.querySelector(s)).color).join('\n'));
  log.push('\n### computed (examples/cafe-site)\n' + comp2);
  // the clash samples: which rule wins
  const sc = [];
  for (const [f, sels] of [['later1', ['p']], ['later2', ['p']], ['clash', ['p']], ['inherit', ['h1', 'header p', 'main p', 'main a']]]) {
    await page.goto(url('tools/samples/' + f + '.html'));
    for (const s of sels) sc.push(f + ' ' + s + ' -> color: ' + await page.$eval(s, el => getComputedStyle(el).color + '; font-family: ' + getComputedStyle(el).fontFamily));
  }
  log.push('\n### samples\n' + sc.join('\n'));
  fs.writeFileSync(path.join(out, 'boxes.json'), JSON.stringify(boxes, null, 1));
  fs.writeFileSync(path.join(out, 'shots.log'), log.join('\n') + '\n');
  await browser.close();
  srv.close();
  console.log('saved to', out);
})();
