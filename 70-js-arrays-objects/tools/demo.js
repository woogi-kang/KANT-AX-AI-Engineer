// Runs every snippet the deck shows and saves what the student would see.
// 1. Prettier formats each tools/snippets/NAME.js the way VS Code does on save (tools/out/NAME.js).
// 2. Chromium opens index.html + main.js at http://127.0.0.1:3000 (like Live Preview), and the console calls
//    and uncaught errors are read through the DevTools protocol (Runtime.consoleAPICalled / exceptionThrown).
//    The "preview" in each call is the same data DevTools uses to draw a collapsed line like (3) ['a', 'b', 'c'].
// 3. The counter example (examples/js-basics) is opened, its button pressed three times, screenshots saved.
// Usage (in the chapter folder): node tools/demo.js
const { chromium } = require('playwright');
const { execFileSync, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SN = path.join(__dirname, 'snippets');
const OUT = path.join(__dirname, 'out');
const WWW = path.join(OUT, 'www');
fs.mkdirSync(WWW, { recursive: true });

const PAGE = `<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>JS 연습</title>
  </head>
  <body>
    <h1>JS 연습</h1>
    <script src="main.js"></script>
  </body>
</html>
`;

(async () => {
  const prettier = execFileSync('prettier', ['--version']).toString().trim();
  const srv = spawn('python3', ['-m', 'http.server', '3000', '--bind', '127.0.0.1', '-d', WWW], { stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1200));
  const browser = await chromium.launch();
  const result = { prettier, chromium: browser.version(), snippets: {} };
  fs.writeFileSync(path.join(WWW, 'index.html'), PAGE);
  for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
    const name = f.replace(/\.js$/, '');
    const raw = fs.readFileSync(path.join(SN, f), 'utf8');
    fs.copyFileSync(path.join(SN, f), path.join(OUT, f));
    execFileSync('prettier', ['--write', path.join(OUT, f)], { stdio: 'pipe' });
    const code = fs.readFileSync(path.join(OUT, f), 'utf8');
    fs.writeFileSync(path.join(WWW, 'main.js'), code);
    const page = await browser.newPage();
    const cdp = await page.context().newCDPSession(page);
    const logs = [];
    cdp.on('Runtime.consoleAPICalled', ev => {
      const fr = (ev.stackTrace && ev.stackTrace.callFrames[0]) || {};
      logs.push({ kind: 'log', type: ev.type, line: fr.lineNumber + 1, args: ev.args });
    });
    cdp.on('Runtime.exceptionThrown', ev => {
      const d = ev.exceptionDetails;
      logs.push({ kind: 'error', text: d.exception ? d.exception.description : d.text, line: d.lineNumber + 1, col: d.columnNumber + 1 });
    });
    await cdp.send('Runtime.enable');
    await page.goto('http://127.0.0.1:3000/index.html?' + name);
    await page.waitForTimeout(300);
    await page.close();
    result.snippets[name] = { raw, code, changed: raw !== code, logs };
    console.log(name.padEnd(10), logs.map(l => l.kind === 'error' ? 'ERR ' + l.text.split('\n')[0] : (l.args.map(a => a.preview ? a.preview.description : (a.value !== undefined ? JSON.stringify(a.value) : a.type)).join(' '))).join(' | '));
  }

  // the counter: real page, real clicks
  const page = await browser.newPage({ viewport: { width: 900, height: 420 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const cdp = await page.context().newCDPSession(page);
  const clicks = [];
  cdp.on('Runtime.consoleAPICalled', ev => clicks.push({ line: ev.stackTrace.callFrames[0].lineNumber + 1, args: ev.args }));
  await cdp.send('Runtime.enable');
  for (const f of ['index.html', 'main.js']) fs.copyFileSync(path.join(ROOT, 'examples/js-basics', f), path.join(WWW, f));
  await page.goto('http://127.0.0.1:3000/index.html');
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(OUT, 'counter-0.png') });
  const btn = await page.$('#add');
  const bb = await btn.boundingBox();
  for (let i = 1; i <= 3; i++) {
    await btn.click();
    await page.waitForTimeout(100);
    await page.screenshot({ path: path.join(OUT, `counter-${i}.png`) });
  }
  result.counter = { button: bb, text: await page.$eval('#count', e => e.textContent), logs: clicks };
  console.log('counter', result.counter.text, clicks.map(c => c.args[0].preview.description).join(' | '));
  fs.writeFileSync(path.join(OUT, 'console.json'), JSON.stringify(result, null, 1));
  await browser.close();
  srv.kill();
})();
