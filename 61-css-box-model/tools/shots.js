// Opens the chapter's example pages in Chromium the way Live Preview serves them (http://127.0.0.1:3000/...)
// and saves what the deck shows: screenshots of each CSS stage, element boxes, and the computed values F12 shows.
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
  const srv = spawn('python3', ['-m', 'http.server', '3000', '--bind', '127.0.0.1', '-d', ROOT], { stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1200));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: 700 }, deviceScaleFactor: 2, locale: 'ko-KR' });
  const log = [];
  const boxes = {};
  const url = p => 'http://127.0.0.1:3000/' + p;
  const SEL = { header: 'body > header', nav: 'nav', main: 'main', section: 'main > section', article: 'article', aside: 'aside', footer: 'body > footer', h1: 'h1', h2: 'h2', p: 'p', img: 'img', ul: 'ul', div: 'div', span: 'span' };

  async function shot(name, p, sels, stage) {
    // a CSS stage replaces examples/profile/style.css for this load only (the deck shows the stage a slide is about)
    await page.unroute('**/style.css').catch(() => {});
    if (stage) {
      const css = fs.readFileSync(path.join(ROOT, 'tools/stages', stage + '.css'), 'utf8');
      await page.route('**/examples/profile/style.css', r => r.fulfill({ contentType: 'text/css', body: css }));
    }
    await page.goto(url(p));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(out, name + '.png'), fullPage: true });
    const size = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]);
    const b = { size };
    for (const [key, sel] of Object.entries(sels || SEL)) {
      b[key] = await page.$$eval(sel, els => els.map(e => { const r = e.getBoundingClientRect(); return [r.x, r.y + scrollY, r.width, r.height].map(v => Math.round(v * 10) / 10); }));
    }
    boxes[name] = b;
  }
  for (const s of ['s0', 's1', 's2', 's3', 's4a', 's4', 's5', 's6']) await shot('profile-' + s, 'examples/profile/index.html', null, s);
  await shot('profile', 'examples/profile/index.html');
  await shot('cafe', 'examples/cafe-site/index.html');
  for (const n of ['one-border', 'pad-margin', 'values', 'span-margin', 'collapse', 'no-solid', 'border-box', 'auto-center'])
    await shot(n, `tools/samples/${n}.html`);

  // the numbers F12's box diagram shows, read from the browser (computed style), not typed by hand
  await page.unroute('**/style.css').catch(() => {});
  await page.goto(url('examples/profile/index.html'));
  const cs = await page.evaluate(() => {
    const pick = (sel, i = 0) => {
      const el = document.querySelectorAll(sel)[i]; const c = getComputedStyle(el); const r = el.getBoundingClientRect();
      const f = k => ['Top', 'Right', 'Bottom', 'Left'].map(d => c[k.replace('X', d)]);
      return { w: r.width, h: r.height, margin: f('marginX'), border: f('borderXWidth'), padding: f('paddingX'), content: [parseFloat(c.width), parseFloat(c.height)], boxSizing: c.boxSizing };
    };
    return { article: pick('article'), main: pick('main'), header: pick('header') };
  });
  log.push('### computed final profile\n' + JSON.stringify(cs));
  // browser default values (no CSS at all), shown on the "browser already gave margins" slide
  const bare = await (async () => {
    await page.route('**/examples/profile/style.css', r => r.fulfill({ contentType: 'text/css', body: '' }));
    await page.goto(url('examples/profile/index.html'));
    return page.evaluate(() => {
      const g = (sel, props) => { const c = getComputedStyle(document.querySelector(sel)); return Object.fromEntries(props.map(k => [k, c[k]])); };
      return { body: g('body', ['marginTop', 'marginLeft']), h1: g('h1', ['marginTop', 'marginBottom', 'fontSize']), h2: g('h2', ['marginTop', 'marginBottom']), p: g('p', ['marginTop', 'marginBottom']), ul: g('ul', ['paddingLeft', 'marginTop']), img: g('img', ['display']), a: g('a', ['display']), article: g('article', ['display']), span: null };
    });
  })();
  log.push('### browser defaults (no CSS)\n' + JSON.stringify(bare));
  await page.unroute('**/style.css').catch(() => {});
  await page.goto(url('examples/profile/index.html'));
  await page.setViewportSize({ width: W, height: 700 });
  fs.writeFileSync(path.join(out, 'boxes.json'), JSON.stringify(boxes, null, 1));
  fs.writeFileSync(path.join(out, 'shots.log'), log.join('\n') + '\n');
  await browser.close();
  srv.kill();
  console.log('saved to', out);
})();
