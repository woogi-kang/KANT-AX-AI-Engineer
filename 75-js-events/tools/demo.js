// Runs every example of the events deck (75) and saves what the student would see.
// 1. Prettier formats each samples/NAME/index.html and main.js the way VS Code does on save (out/NAME/).
// 2. Chromium opens the page at http://127.0.0.1:3000/index.html (the address Live Preview uses), the steps in
//    ACTIONS press buttons, type and send forms like a student, and screenshots are taken after the steps.
// 3. Console calls and uncaught errors are read through the DevTools protocol (Runtime.consoleAPICalled and
//    exceptionThrown), the same data DevTools draws its Console from. A page move (form send) is recorded too,
//    because the Console is cleared then unless "Preserve log" is on.
// A real (not headless) Korean Chromium is used so the page fonts match what bubble.js grabs.
// Usage (in the chapter folder): xvfb-run -a -s "-screen 0 1800x1300x24" node tools/demo.js
const { chromium } = require('playwright');
const { execFileSync, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const SAM = path.join(__dirname, 'samples');
const OUT = path.join(__dirname, 'out');
const WWW = path.join(OUT, 'www');
fs.mkdirSync(WWW, { recursive: true });

const click = (sel, shot) => ({ click: sel, shot });
const ACTIONS = {
  why: [{ shot: 'load' }, click('#add'), click('#add'), click('#add', 'after3')],
  smallest: [{ shot: 'load' }, click('#add', 'c1'), click('#add'), click('#add', 'c3')],
  order: [click('#add'), click('#add', 'c2')],
  counter: [{ shot: 'c0' }, click('#add', 'c1'), click('#add', 'c2'), click('#add', 'c3')],
  minus: [click('#add'), click('#add', 'a2'), click('#sub', 's1'), click('#sub'), click('#sub', 's3')],
  named: [click('#add'), click('#add', 'c2')],
  eventobj: [click('#add', 'c1')],
  target: [{ shot: 'load' }, click('.menu:nth-of-type(2)', 'latte'), click('.menu:nth-of-type(3)', 'mocha')],
  input: [{ type: ['#nick', 'han'], shot: 'han' }, { type: ['#nick', 'eul'], shot: 'haneul' }],
  submitwhy: [{ select: ['#menu', '모카'] }, { fill: ['#qty', '2'], shot: 'filled' }, { click: 'button', nav: true, shot: 'after' }],
  prevent: [{ select: ['#menu', '모카'] }, { fill: ['#qty', '2'], shot: 'filled' }, { click: 'button', shot: 'after' }],
  required: [{ click: 'button', shot: 'empty', valid: '#qty' }, { fill: ['#qty', '2'] }, { press: ['#qty', 'Enter'], shot: 'enter' }],
  onclick: [click('#add'), click('#add', 'c2')],
  eparen: [{ shot: 'load' }, click('#add'), click('#add'), click('#add', 'c3')],
  enull: [{ shot: 'load' }, click('#add', 'c1')],
  ename: [click('#add'), click('#add'), click('#add', 'c3')],
  eprevent: [{ select: ['#menu', '모카'] }, { fill: ['#qty', '2'] }, { click: 'button', nav: true, shot: 'after' }],
  estring: [{ shot: 'load' }, click('#add', 'c1')],
  estringfix: [click('#add', 'c1')],
  xcart: [click('.add:nth-of-type(1)'), click('.add:nth-of-type(2)'), click('.add:nth-of-type(3)', 'three'), click('#undo', 'undo')],
  xorder: [{ select: ['#menu', '모카'] }, { fill: ['#qty', '2'] }, { click: 'button', shot: 'one' }, { select: ['#menu', '녹차'] }, { fill: ['#qty', '1'] }, { click: 'button', shot: 'two' }],
  xsearch: [{ shot: 'load' }, { type: ['#search', '라'], shot: 'ra' }, { fill: ['#search', ''] }, { type: ['#search', '카'], shot: 'ka' }],
};

async function argOut(cdp, a) {
  if (a.subtype === 'node' && a.objectId) {
    const r = await cdp.send('Runtime.callFunctionOn', { objectId: a.objectId, functionDeclaration: 'function(){return this.outerHTML}', returnByValue: true });
    return { type: 'node', html: r.result.value, description: a.description };
  }
  return { type: a.type, subtype: a.subtype, value: a.value, description: a.description, className: a.className, preview: a.preview };
}

(async () => {
  const result = { prettier: execFileSync('prettier', ['--version']).toString().trim(), samples: {} };
  const srv = spawn('python3', ['-m', 'http.server', '3000', '--bind', '127.0.0.1', '-d', WWW], { stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1200));
  const browser = await chromium.launch({ headless: false, executablePath: '/opt/pw-browsers/chromium', args: ['--lang=ko', '--hide-crash-restore-bubble'], env: { ...process.env, LANG: 'ko_KR.UTF-8', LANGUAGE: 'ko' } });
  result.chromium = browser.version();
  const only = process.argv[2];
  for (const name of fs.readdirSync(SAM).sort()) {
    if (only && name !== only) continue;
    const od = path.join(OUT, name);
    fs.mkdirSync(od, { recursive: true });
    for (const f of ['index.html', 'main.js']) {
      fs.copyFileSync(path.join(SAM, name, f), path.join(od, f));
      execFileSync('prettier', ['--write', path.join(od, f)], { stdio: 'pipe' });
      fs.copyFileSync(path.join(od, f), path.join(WWW, f));
    }
    fs.copyFileSync(path.join(__dirname, 'style.css'), path.join(WWW, 'style.css'));
    const page = await browser.newPage({ viewport: { width: 900, height: 520 }, deviceScaleFactor: 2, locale: 'ko-KR' });
    const cdp = await page.context().newCDPSession(page);
    const logs = [];
    const pending = [];
    cdp.on('Runtime.consoleAPICalled', ev => {
      const fr = (ev.stackTrace && ev.stackTrace.callFrames[0]) || {};
      const item = { kind: 'log', type: ev.type, line: fr.lineNumber + 1, args: [] };
      logs.push(item);
      pending.push(Promise.all(ev.args.map(a => argOut(cdp, a))).then(x => { item.args = x; }));
    });
    cdp.on('Runtime.exceptionThrown', ev => {
      const d = ev.exceptionDetails;
      logs.push({ kind: 'error', text: d.exception ? d.exception.description : d.text, line: d.lineNumber + 1, col: d.columnNumber + 1 });
    });
    page.on('framenavigated', fr => { if (fr === page.mainFrame() && logs.length + 1 && fr.url() !== 'about:blank') logs.push({ kind: 'nav', url: decodeURIComponent(fr.url()) }); });
    await cdp.send('Runtime.enable');
    await page.goto('http://127.0.0.1:3000/index.html');
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(200);
    const shots = {}, extra = {};
    for (const a of ACTIONS[name] || []) {
      if (a.select) await page.selectOption(a.select[0], a.select[1]);
      if (a.fill) await page.fill(a.fill[0], a.fill[1]);
      if (a.type) await page.type(a.type[0], a.type[1], { delay: 60 });
      if (a.press) await page.press(a.press[0], a.press[1]);
      if (a.click) {
        if (a.nav) await Promise.all([page.waitForNavigation(), page.click(a.click)]);
        else await page.click(a.click);
      }
      if (a.valid) extra.validation = await page.$eval(a.valid, el => el.validationMessage);
      await page.waitForTimeout(250);
      if (a.shot) {
        await page.screenshot({ path: path.join(od, a.shot + '.png') });
        shots[a.shot] = { url: decodeURIComponent(page.url()) };
      }
    }
    await Promise.all(pending);
    // where the buttons are, for the cursor on the slides
    extra.boxes = await page.$$eval('button, input, select', els => els.map(el => { const r = el.getBoundingClientRect(); return { tag: el.tagName, id: el.id, text: el.textContent, x: r.x, y: r.y, w: r.width, h: r.height }; }));
    extra.url = decodeURIComponent(page.url());
    result.samples[name] = { html: fs.readFileSync(path.join(od, 'index.html'), 'utf8'), js: fs.readFileSync(path.join(od, 'main.js'), 'utf8'), logs, shots, ...extra };
    console.log(name.padEnd(11), logs.map(l => l.kind === 'error' ? 'ERR ' + l.text.split('\n')[0] : l.kind === 'nav' ? 'NAV ' + l.url : l.args.map(x => x.type === 'node' ? x.html : (x.value !== undefined ? JSON.stringify(x.value) : x.description)).join(' ')).join(' | '), extra.validation || '');
    await page.close();
  }
  const prev = only && fs.existsSync(path.join(OUT, 'console.json')) ? JSON.parse(fs.readFileSync(path.join(OUT, 'console.json'))) : null;
  if (prev) { prev.samples[only] = result.samples[only]; Object.assign(result, prev, { samples: prev.samples }); }
  fs.writeFileSync(path.join(OUT, 'console.json'), JSON.stringify(result, null, 1));
  await browser.close();
  srv.kill();
})();
