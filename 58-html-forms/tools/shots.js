// Takes every browser picture in the deck from a real Chromium window (not headless), so the address bar,
// the tab and Chrome's own check bubbles ("이 입력란을 작성하세요.") are what a student sees.
// Run through demo.sh: it starts a file server at 127.0.0.1:3000 (the address Live Preview uses) and xvfb.
// Every picture is the whole window, cut to H css pixels tall, at device scale 2.
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const SRV = process.env.SRV;            // the folder the server serves
const IMG = path.join(HERE, 'img');
fs.mkdirSync(IMG, { recursive: true });
const LOG = [];
const BOX = {};
const S = 2;                            // device scale
const WIN_W = 600;                      // window width in css px

function serve(shot) {
  for (const f of fs.readdirSync(SRV)) fs.rmSync(path.join(SRV, f), { recursive: true, force: true });
  const d = path.join(HERE, 'pages', shot);
  for (const f of fs.readdirSync(d)) fs.copyFileSync(path.join(d, f), path.join(SRV, f));
}

async function snap(page, name, h, blur = false) {
  if (blur) await page.evaluate(() => document.activeElement && document.activeElement.blur());
  await page.waitForTimeout(700);
  const tmp = path.join(IMG, '_root.png');
  execSync(`import -window root ${tmp}`);
  execSync(`convert ${tmp} -crop ${WIN_W * S}x${h * S}+0+0 +repage ${path.join(IMG, name + '.png')}`);
  fs.rmSync(tmp);
  LOG.push(`[${name}] ${page.url()}`);
  BOX[name] = await page.evaluate(() => ({
    top: window.outerHeight - window.innerHeight,
    els: [...document.querySelectorAll('input, select, textarea, button, label, h1, a')].map(e => {
      const r = e.getBoundingClientRect();
      return { tag: e.tagName.toLowerCase(), type: e.type || '', name: e.name || '', value: e.value || '', id: e.id || '',
               text: (e.innerText || '').trim().slice(0, 20), x: r.x, y: r.y, w: r.width, h: r.height };
    }),
  }));
}

function note(name, text) { LOG.push(`[${name}] ${text}`); }

(async () => {
  const browser = await chromium.launch({
    headless: false, executablePath: '/opt/pw-browsers/chromium',
    args: ['--lang=ko', '--window-position=0,0', `--window-size=${WIN_W},700`, `--force-device-scale-factor=${S}`, '--hide-crash-restore-bubble'],
    env: { ...process.env, LANG: 'ko_KR.UTF-8', LANGUAGE: 'ko' },
  });
  const ctx = await browser.newContext({ locale: 'ko-KR', viewport: null });
  const page = await ctx.newPage();
  const go = async (shot, file) => { serve(shot); await page.goto(`http://127.0.0.1:3000/${file}`); };
  const msg = async (name, sel) => note(name, 'validationMessage: ' + await page.$eval(sel, e => e.validationMessage));

  // why: a page that only shows words
  await go('why-about', 'about.html'); await snap(page, 'why-about', 330);

  // the smallest form
  await go('min', 'contact.html'); await snap(page, 'min-0', 220);
  await page.fill('input[name=nickname]', 'haneul'); await snap(page, 'min-1', 220);
  await page.click('button'); await snap(page, 'min-2', 220);

  // name: two boxes
  await go('name', 'contact.html');
  await page.fill('input[name=nickname]', 'haneul'); await page.fill('input[name=city]', 'seoul'); await snap(page, 'name-1', 200);
  await page.click('button'); await snap(page, 'name-2', 200);

  // placeholder and value
  await go('ph', 'contact.html'); await snap(page, 'ph-1', 260);
  await page.click('button'); await snap(page, 'ph-2', 200);

  // password
  await go('pw', 'contact.html');
  await page.fill('input[name=id]', 'haneul'); await page.fill('input[name=pw]', 'sky1234'); await snap(page, 'pw-1', 260);
  await page.click('button'); await snap(page, 'pw-2', 200);

  // email
  await go('email', 'contact.html');
  await page.fill('input[name=email]', 'haneul'); await page.click('button'); await snap(page, 'email-1', 250);
  await msg('email-1', 'input[name=email]');
  await page.fill('input[name=email]', 'haneul@example.com'); await page.click('button'); await snap(page, 'email-2', 200);

  // number and date
  await go('numdate', 'order.html');
  await page.fill('input[name=qty]', '20'); await page.click('button'); await snap(page, 'num-1', 300);
  await msg('num-1', 'input[name=qty]');
  await page.fill('input[name=qty]', '2');
  { const b = await page.locator('input[name=day]').boundingBox(); await page.mouse.click(b.x + b.width - 12, b.y + b.height / 2); } await snap(page, 'date-1', 560);
  await page.keyboard.press('Escape');
  await page.fill('input[name=day]', '2026-12-05'); await snap(page, 'date-1b', 230, true); await page.click('button'); await snap(page, 'date-2', 200);

  // label
  await go('label', 'contact.html'); await snap(page, 'label-0', 230);
  await page.click('label'); await snap(page, 'label-1', 230);
  note('label-1', 'focused: ' + await page.evaluate(() => document.activeElement.id));

  // checkbox
  await go('check', 'contact.html');
  await page.check('input[value=ai]'); await page.check('input[value=web]'); await snap(page, 'check-1', 260);
  await page.click('button'); await snap(page, 'check-2', 200);

  // radio
  await go('radio', 'order.html'); await snap(page, 'radio-0', 260);
  await page.check('input[value=large]'); await snap(page, 'radio-1', 260);
  await page.click('button'); await snap(page, 'radio-2', 200);

  // select
  await go('select', 'order.html'); await page.click('select'); await snap(page, 'select-1', 300);
  await page.keyboard.press('Escape');
  await page.selectOption('select', 'latte'); await snap(page, 'select-2', 220);
  await page.click('button'); await snap(page, 'select-3', 200);

  // textarea
  await go('textarea', 'contact.html');
  await page.fill('textarea', '안녕하세요\n같이 공부해요'); await snap(page, 'textarea-1', 330);
  await page.click('button'); await snap(page, 'textarea-2', 200);

  // required
  await go('required', 'contact.html'); await page.click('button'); await snap(page, 'req-1', 280);
  await msg('req-1', 'input[name=nickname]');
  await page.fill('input[name=nickname]', 'haneul'); await page.click('button'); await snap(page, 'req-2', 280);
  await msg('req-2', 'input[value=email]');
  await page.check('input[value=email]'); await page.click('button'); await snap(page, 'req-3', 200);

  // get: Korean and spaces in the address
  await go('get', 'contact.html');
  await page.fill('input[name=nickname]', '하늘'); await page.fill('input[name=city]', 'new york'); await snap(page, 'get-1', 230);
  await page.click('button'); await snap(page, 'get-2', 200);

  // errors
  await go('e-radio', 'order.html');
  await page.check('input[value=small]'); await page.check('input[value=large]'); await snap(page, 'e-radio', 250);
  await go('e-label', 'contact.html'); await page.click('label'); await snap(page, 'e-label', 230);
  note('e-label', 'focused: ' + await page.evaluate(() => document.activeElement.tagName));
  await go('e-name', 'contact.html');
  await page.fill('input:not([name])', 'haneul'); await page.fill('input[name=city]', 'seoul'); await snap(page, 'e-name-1', 200);
  await page.click('button'); await snap(page, 'e-name-2', 200);
  await go('e-value', 'contact.html');
  await page.check('input >> nth=0'); await page.click('button'); await snap(page, 'e-value', 200);
  await go('e-outside', 'contact.html');
  await page.fill('input[name=nickname]', 'haneul'); await page.click('button'); await snap(page, 'e-outside', 200);

  // real examples
  await go('x-contact', 'contact.html');
  await page.fill('#name', '박지수'); await page.fill('#email', 'jisu@example.com');
  await page.selectOption('#topic', 'study'); await page.fill('#msg', '같이 HTML 공부해요');
  await snap(page, 'x-contact-1', 560, true);
  await page.click('button'); await snap(page, 'x-contact-2', 200);
  await go('x-cafe', 'order.html'); await snap(page, 'x-cafe-0', 520);
  await page.click('button'); await snap(page, 'x-cafe-req', 520);
  await msg('x-cafe-req', '#day');
  await page.selectOption('#menu', 'latte'); await page.check('input[value=large]'); await page.check('input[value=shot]');
  await page.fill('#qty', '2'); await page.fill('#day', '2026-12-05'); await snap(page, 'x-cafe-1', 520, true);
  await page.click('button'); await snap(page, 'x-cafe-2', 200);

  await browser.close();
  fs.writeFileSync(path.join(HERE, 'demo.log'), LOG.join('\n') + '\n');
  fs.writeFileSync(path.join(HERE, 'boxes.json'), JSON.stringify(BOX, null, 1));
})();
