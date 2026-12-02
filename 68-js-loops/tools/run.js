// Runs every tools/samples/*.js as main.js of ~/js-basics/index.html in real Chromium (like Live Preview at 127.0.0.1:3000)
// and keeps what the F12 Console would show: each console.log line with its source line, and uncaught errors.
// Samples named in HANG never finish (infinite loops): the page is given a few seconds, then closed.
// Usage: node tools/run.js tools/out/console.json
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const OUT = process.argv[2] || path.join(HERE, 'out', 'console.json');
const HANG = new Set(['infinite', 'e-wrong']);
const INDEX = `<!doctype html>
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
  const browser = await chromium.launch();
  const result = { chromium: browser.version(), samples: {} };
  const names = fs.readdirSync(path.join(HERE, 'samples')).filter(f => f.endsWith('.js')).map(f => f.slice(0, -3)).sort();
  for (const name of names) {
    const code = fs.readFileSync(path.join(HERE, 'samples', name + '.js'), 'utf8');
    const ctx = await browser.newContext();
    const page = await ctx.newPage();
    await page.route('http://127.0.0.1:3000/**', route => {
      const u = new URL(route.request().url());
      if (u.pathname === '/main.js') return route.fulfill({ contentType: 'text/javascript; charset=utf-8', body: code });
      return route.fulfill({ contentType: 'text/html; charset=utf-8', body: INDEX });
    });
    const cdp = await ctx.newCDPSession(page);
    const lines = [];
    let total = 0;
    cdp.on('Runtime.consoleAPICalled', ev => {
      total++;
      if (lines.length >= 40) return;
      const f = (ev.stackTrace && ev.stackTrace.callFrames[0]) || {};
      const text = ev.args.map(a => (a.type === 'string' ? a.value : a.value !== undefined ? String(a.value) : a.description)).join(' ');
      lines.push({ kind: 'log', text, args: ev.args.map(a => ({ type: a.type, value: a.value })), line: (f.lineNumber ?? -1) + 1 });
    });
    cdp.on('Runtime.exceptionThrown', ev => {
      const d = ev.exceptionDetails;
      const desc = d.exception ? d.exception.description : d.text;
      lines.push({ kind: 'error', text: d.text + ' ' + desc.split('\n')[0], full: desc, line: d.lineNumber + 1 });
    });
    await cdp.send('Runtime.enable');
    const t0 = Date.now();
    let hung = false;
    if (HANG.has(name)) {
      page.goto('http://127.0.0.1:3000/index.html').catch(() => {});
      await new Promise(r => setTimeout(r, 3000));
      // the page's only thread is still inside the loop: any script we send never returns
      hung = await Promise.race([page.evaluate(() => 1).then(() => false), new Promise(r => setTimeout(() => r(true), 2000))]);
    } else {
      await page.goto('http://127.0.0.1:3000/index.html');
      await page.waitForTimeout(300);
    }
    result.samples[name] = { code, lines, total, hung, ms: Date.now() - t0 };
    console.log(name.padEnd(14), hung ? `HUNG after ${total} logs` : '', lines.map(l => (l.kind === 'error' ? '!! ' : '') + l.text + ' @' + l.line).join(' | '));
    await ctx.close().catch(() => {});
  }
  await browser.close();
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  fs.writeFileSync(OUT, JSON.stringify(result, null, 1));
})();
