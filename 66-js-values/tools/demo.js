// The two browser pages on the 66 "why" slide: 우리 카페 with a button that does nothing (HTML and CSS only), and the
// same page with a little JavaScript, each pressed three times. Serves tools/pages at http://127.0.0.1:3000/ the way
// Live Preview does and takes Chromium screenshots. Everything else in the deck runs in Node.js (tools/node_demo.py).
// Usage (in the chapter folder): NODE_PATH=$(npm root -g) node tools/demo.js tools/out
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || 'tools/out';
fs.mkdirSync(out, { recursive: true });
const root = path.join(__dirname, 'pages');
const TYPES = { '.html': 'text/html; charset=UTF-8', '.css': 'text/css; charset=UTF-8', '.js': 'text/javascript; charset=UTF-8' };

const srv = http.createServer((req, res) => {
  const f = path.resolve(root, decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, ''));
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; res.end('Not Found'); return; }
  res.setHeader('Content-Type', TYPES[path.extname(f)] || 'application/octet-stream');
  res.end(fs.readFileSync(f));
});

(async () => {
  await new Promise(r => srv.listen(3000, '127.0.0.1', r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 640, height: 520 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const result = {};
  const press3 = async () => { for (let i = 0; i < 3; i++) await page.click('button'); };
  await page.goto('http://127.0.0.1:3000/cafe-nojs/index.html');
  await page.evaluate(() => document.fonts.ready);
  await press3();
  await page.screenshot({ path: path.join(out, 'cafe-nojs.png') });
  result.nojs = await page.textContent('#count');
  await page.goto('http://127.0.0.1:3000/cafe-js/index.html');
  await press3();
  await page.screenshot({ path: path.join(out, 'cafe-js.png') });
  result.js = await page.textContent('#count');
  result.button = await page.$eval('button', b => { const r = b.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; });
  result.countBox = await page.$eval('#count', b => { const r = b.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; });
  result.browser = browser.version();
  fs.writeFileSync(path.join(out, 'demo.json'), JSON.stringify(result, null, 1));
  await browser.close();
  srv.close();
  console.log(`Chromium ${result.browser}\n버튼 세 번: JS 없음 ${result.nojs}, JS 있음 ${result.js}`);
})();
