// Opens every example page of the deck (74) the way the class does and saves what the student sees.
// 1. tools/pages.py wrote each ~/js-web state into tools/pages/NAME/. Each folder is copied to tools/out/www/NAME/
//    and Prettier formats its .html, .css and .js the way VS Code does on save.
// 2. A small server answers http://127.0.0.1:3000/ from that folder, like Live Preview (404 answers "Not Found").
// 3. Chromium (Playwright, Korean locale) opens each page at 440 x 460 and takes a screenshot at 2x.
//    Console calls, uncaught errors and network errors come from the DevTools protocol (Runtime.consoleAPICalled,
//    Runtime.exceptionThrown, Log.entryAdded). A logged element is turned into its outerHTML, the way DevTools shows it.
//    The page's DOM after the script ran is saved as a tree for the Elements drawing.
//    "evals" are lines typed into the Console after the page loaded (Runtime.evaluate), then a second screenshot.
// 4. `node main.js` is run once in /Users/haneul/js-web with a DOM line, for the "document is not defined" slide.
// Saves tools/out/res.json and tools/out/shots/*.png. Usage (chapter folder): python3 tools/pages.py && node tools/demo.js
const { chromium } = require('playwright');
const { execFileSync, spawnSync } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');
const PAGES = path.join(__dirname, 'pages');
const OUT = path.join(__dirname, 'out');
const WWW = path.join(OUT, 'www');
const SHOTS = path.join(OUT, 'shots');
fs.rmSync(WWW, { recursive: true, force: true });
fs.mkdirSync(SHOTS, { recursive: true });
const SC = JSON.parse(fs.readFileSync(path.join(PAGES, 'scenarios.json'), 'utf8'));
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8' };

let root = WWW;
const srv = http.createServer((req, res) => {
  const p = decodeURIComponent(req.url.split('?')[0]);
  const f = path.join(root, p === '/' ? 'index.html' : p);
  if (!fs.existsSync(f)) { res.writeHead(404, 'Not Found', { 'Content-Type': 'text/plain' }); res.end('File not found'); return; }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
  res.end(fs.readFileSync(f));
});

function domTree() {
  const walk = n => {
    if (n.nodeType === 3) { const t = n.textContent; return t.trim() ? { text: t } : null; }
    if (n.nodeType !== 1) return null;
    const kids = [...n.childNodes].map(walk).filter(Boolean);
    const b = n.getBoundingClientRect();
    const out = { tag: n.tagName.toLowerCase(), attrs: [...n.attributes].map(a => [a.name, a.value]), kids, rect: [b.x, b.y, b.width, b.height] };
    if (n.childNodes.length === 1 && n.firstChild.nodeType === 3) {
      const rg = document.createRange(); rg.selectNodeContents(n); const t = rg.getBoundingClientRect();
      out.trect = [t.x, t.y, t.width, t.height];
    }
    return out;
  };
  return walk(document.documentElement);
}

(async () => {
  await new Promise(r => srv.listen(3000, '127.0.0.1', r));
  const browser = await chromium.launch();
  const res = { prettier: execFileSync('prettier', ['--version']).toString().trim(), chromium: browser.version(), node: process.version, pages: {} };
  for (const [name, sc] of Object.entries(SC)) {
    const dir = path.join(WWW, name);
    fs.cpSync(path.join(PAGES, name), dir, { recursive: true });
    const files = {};
    for (const f of fs.readdirSync(dir).sort()) {
      execFileSync('prettier', ['--write', path.join(dir, f)], { stdio: 'pipe' });
      files[f] = fs.readFileSync(path.join(dir, f), 'utf8');
    }
    root = dir;
    const out = { files, pages: {} };
    for (const pg of sc.pages) {
      const ctx = await browser.newContext({ viewport: { width: 440, height: 460 }, deviceScaleFactor: 2, locale: 'ko-KR', javaScriptEnabled: !sc.nojs });
      const page = await ctx.newPage();
      const cdp = await ctx.newCDPSession(page);
      const logs = [];
      const html = async a => (a.subtype === 'node' && a.objectId)
        ? (await cdp.send('Runtime.callFunctionOn', { objectId: a.objectId, functionDeclaration: 'function(){return this.outerHTML}', returnByValue: true })).result.value
        : null;
      cdp.on('Runtime.consoleAPICalled', async ev => {
        const fr = (ev.stackTrace && ev.stackTrace.callFrames[0]) || {};
        const item = { kind: 'log', line: fr.lineNumber + 1, url: fr.url, args: ev.args };
        logs.push(item);
        for (const a of ev.args) a.html = await html(a);
      });
      cdp.on('Runtime.exceptionThrown', ev => {
        const d = ev.exceptionDetails;
        logs.push({ kind: 'error', text: d.exception ? d.exception.description : d.text, line: d.lineNumber + 1, col: d.columnNumber + 1, url: d.url });
      });
      cdp.on('Log.entryAdded', ev => logs.push({ kind: 'net', level: ev.entry.level, text: ev.entry.text, url: ev.entry.url }));
      await cdp.send('Runtime.enable');
      await cdp.send('Log.enable');
      await page.goto('http://127.0.0.1:3000/' + pg);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(300);
      const shot = `${name}-${pg.replace('.html', '')}.png`;
      await page.screenshot({ path: path.join(SHOTS, shot) });
      const r = { shot, logs, dom: await page.evaluate(domTree), evals: [] };
      for (const ex of sc.evals) {
        const ev = await cdp.send('Runtime.evaluate', { expression: ex, generatePreview: true, replMode: true });
        const a = ev.result;
        a.html = await html(a);
        r.evals.push({ expr: ex, result: a });
      }
      if (sc.evals.length) {
        await page.waitForTimeout(200);
        r.shotAfter = `${name}-${pg.replace('.html', '')}-after.png`;
        await page.screenshot({ path: path.join(SHOTS, r.shotAfter) });
        r.domAfter = await page.evaluate(domTree);
      }
      out.pages[pg] = r;
      await ctx.close();
      const say = logs.map(l => l.kind === 'log' ? l.args.map(a => a.html || a.value || a.description || a.type).join(' ') : l.kind.toUpperCase() + ' ' + l.text.split('\n')[0]);
      console.log(name.padEnd(14), pg.padEnd(10), say.join(' | ').slice(0, 150), r.evals.map(e => e.result.html || e.result.value).join(' | '));
    }
    res.pages[name] = out;
  }
  await browser.close();
  srv.close();

  // node main.js in ~/js-web: the same DOM line without a browser
  const HOME = '/Users/haneul', DIR = path.join(HOME, 'js-web');
  fs.mkdirSync(DIR, { recursive: true });
  fs.writeFileSync(path.join(DIR, 'main.js'), res.pages.small.files['main.js']);
  const r = spawnSync('node', ['main.js'], { cwd: DIR, encoding: 'utf8', env: { ...process.env, HOME, FORCE_COLOR: '1' } });
  res.nodeRun = { code: res.pages.small.files['main.js'], stdout: r.stdout, stderr: r.stderr, status: r.status };
  console.log('node main.js', r.stderr.split('\n').slice(0, 6).join(' / '));
  fs.writeFileSync(path.join(OUT, 'res.json'), JSON.stringify(res, null, 1));
})();
