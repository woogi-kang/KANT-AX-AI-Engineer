// Real output for the 66 deck. Serves each practice folder at http://127.0.0.1:3000/ the way Live Preview does,
// opens it in Chromium and records what the F12 Console would show: console.log values (with their types, through
// the DevTools protocol), uncaught errors with file and line, and failed file loads. Also evaluates the lines the
// deck types straight into the Console (REPL mode, as DevTools does) and takes the page screenshots.
// Usage (in the chapter folder): NODE_PATH=$(npm root -g) node tools/demo.js tools/out
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || 'tools/out';
fs.mkdirSync(out, { recursive: true });
const CH = path.resolve(__dirname, '..');
const STEPS = path.join(__dirname, 'steps');
const TYPES = { '.html': 'text/html; charset=UTF-8', '.css': 'text/css; charset=UTF-8', '.js': 'text/javascript; charset=UTF-8' };
let root = STEPS;   // the folder served at /, changed for every step

const srv = http.createServer((req, res) => {
  let rel = decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '');
  let f = path.resolve(root, rel);
  // a step folder without its own index.html uses the shared one (tools/steps/_index.html)
  if (rel === 'index.html' && !fs.existsSync(f) && root.startsWith(STEPS)) f = path.join(STEPS, '_index.html');
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.statusCode = 404; res.statusMessage = 'Not Found'; res.end('Not Found'); return; }
  res.setHeader('Content-Type', TYPES[path.extname(f)] || 'application/octet-stream');
  res.end(fs.readFileSync(f));
});

// how DevTools prints one console.log argument
function fmt(a) {
  if (a.type === 'string') return { t: 'str', s: a.value };
  if (a.type === 'number' || a.type === 'boolean') return { t: 'num', s: String(a.value ?? a.description) };
  if (a.type === 'undefined') return { t: 'undef', s: 'undefined' };
  if (a.type === 'object' && a.subtype === 'null') return { t: 'undef', s: 'null' };
  if (a.type === 'function') return { t: 'fn', s: a.description.replace(/^function /, 'ƒ ') };
  if (a.type === 'object' && a.subtype === 'array') {
    const items = a.preview.properties.map(p => p.type === 'string' ? `'${p.value}'` : p.value);
    return { t: 'arr', s: `(${items.length}) [${items.join(', ')}]` };
  }
  return { t: 'other', s: a.description || String(a.value) };
}
// how DevTools prints the value an expression typed in the Console gives back
function fmtResult(r) {
  if (r.type === 'string') return { t: 'str', s: `'${r.value}'` };
  return fmt(r);
}

(async () => {
  await new Promise(r => srv.listen(3000, '127.0.0.1', r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 640, height: 520 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Runtime.enable');
  await cdp.send('Log.enable');
  let rows = [];
  cdp.on('Runtime.consoleAPICalled', e => {
    const fr = e.stackTrace && e.stackTrace.callFrames[0];
    rows.push({ kind: 'log', parts: e.args.map(fmt), src: fr && fr.url ? `${path.basename(fr.url)}:${fr.lineNumber + 1}` : '' });
  });
  cdp.on('Runtime.exceptionThrown', e => {
    const d = e.exceptionDetails;
    const msg = d.exception ? d.exception.description.split('\n')[0] : d.text;
    rows.push({ kind: 'error', text: `Uncaught ${msg}`, src: d.url ? `${path.basename(d.url)}:${d.lineNumber + 1}` : '' });
  });
  cdp.on('Log.entryAdded', e => {
    const x = e.entry;
    if (x.level === 'error') rows.push({ kind: 'net', text: x.text, url: (x.url || '').replace('http://', ''), src: path.basename(x.url || '') });
  });
  const failed = [];
  page.on('response', r => { if (r.status() >= 400) failed.push(`GET ${r.url()} ${r.status()} (${r.statusText()})`); });

  const result = { steps: {}, repl: [], prettier: {} };
  const steps = fs.readdirSync(STEPS).filter(s => fs.statSync(path.join(STEPS, s)).isDirectory()).sort();
  for (const s of steps) {
    root = path.join(STEPS, s);
    rows = [];
    failed.length = 0;
    await page.goto('http://127.0.0.1:3000/index.html');
    await page.waitForTimeout(250);
    result.steps[s] = { code: fs.readFileSync(path.join(root, 'main.js'), 'utf8'), rows: rows.slice(), failed: failed.slice() };
  }

  // the practice page as the browser shows it
  root = path.join(CH, 'examples', 'js-basics');
  await page.goto('http://127.0.0.1:3000/index.html');
  await page.waitForTimeout(250);
  await page.screenshot({ path: path.join(out, 'practice.png') });
  // lines typed straight into the Console, on a page whose main.js only says hello
  root = path.join(STEPS, 'hello');
  await page.goto('http://127.0.0.1:3000/index.html');
  await page.waitForTimeout(250);
  const REPL = ['"안녕"', '4500', 'console.log("안녕")', 'let menu = "라떼"', 'menu', 'typeof menu', 'typeof 4500', 'typeof true',
    'typeof undefined', 'typeof null', '"라떼".length', 'True', '"latte".toUpperCase()', 'menu = "모카"', 'menu', '"LATTE".toLowerCase()', '"아메리카노"[0]'];
  for (const expr of REPL) {
    rows = [];
    const r = await cdp.send('Runtime.evaluate', { expression: expr, replMode: true, generatePreview: true, includeCommandLineAPI: true });
    await page.waitForTimeout(60);
    const entry = { expr, logs: rows.filter(x => x.kind === 'log').map(x => x.parts) };
    if (r.exceptionDetails) entry.error = 'Uncaught ' + r.exceptionDetails.exception.description.split('\n')[0];
    else entry.result = fmtResult(r.result);
    result.repl.push(entry);
  }

  // the "button that does nothing" page, and the same page with a little JavaScript (pressed three times)
  root = path.join(__dirname, 'pages');
  await page.goto('http://127.0.0.1:3000/cafe-nojs/index.html');
  await page.evaluate(() => document.fonts.ready);
  await page.click('button'); await page.click('button'); await page.click('button');
  await page.screenshot({ path: path.join(out, 'cafe-nojs.png') });
  result.nojs = await page.textContent('#count');
  await page.goto('http://127.0.0.1:3000/cafe-js/index.html');
  await page.click('button'); await page.click('button'); await page.click('button');
  await page.screenshot({ path: path.join(out, 'cafe-js.png') });
  result.js = await page.textContent('#count');
  result.button = await page.$eval('button', b => { const r = b.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; });
  result.countBox = await page.$eval('#count', b => { const r = b.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; });
  result.browser = browser.version();
  fs.writeFileSync(path.join(out, 'demo.json'), JSON.stringify(result, null, 1));
  await browser.close();
  srv.close();
  // a readable log of the same values
  const lines = [`Chromium ${result.browser}`];
  for (const [s, v] of Object.entries(result.steps)) {
    lines.push('', `### ${s}`);
    for (const r of v.rows) lines.push(r.kind === 'log' ? r.parts.map(p => p.s).join(' ') + `    (${r.src})` : `${r.text}    (${r.src})`);
    for (const f of v.failed) lines.push(f.replace(/http:\/\//, ''));
  }
  lines.push('', '### Console에 직접 친 줄');
  for (const r of result.repl) {
    lines.push(`> ${r.expr}`);
    for (const l of r.logs) lines.push('  ' + l.map(p => p.s).join(' '));
    lines.push(r.error ? '  ' + r.error : `← ${r.result.s}`);
  }
  lines.push('', `### 버튼 세 번: JS 없음 ${result.nojs}, JS 있음 ${result.js}`);
  console.log(lines.join('\n'));
})();
