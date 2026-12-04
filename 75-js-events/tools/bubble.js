// Chrome's own "please fill in" bubble is not part of a page screenshot, so this takes it from a real Chromium
// window (not headless) the way 58 does: xvfb, a Korean browser, the whole window grabbed with ImageMagick.
// Usage (in the chapter folder, after demo.js): xvfb-run -a -s "-screen 0 1800x1300x24" node tools/bubble.js
const { chromium } = require('playwright');
const { execSync, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, 'out');
const WWW = path.join(OUT, 'www');
(async () => {
  for (const f of ['index.html', 'main.js']) fs.copyFileSync(path.join(OUT, 'required', f), path.join(WWW, f));
  const srv = spawn('python3', ['-m', 'http.server', '3000', '--bind', '127.0.0.1', '-d', WWW], { stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const browser = await chromium.launch({
    headless: false, executablePath: '/opt/pw-browsers/chromium',
    args: ['--lang=ko', '--window-position=0,0', '--window-size=900,600', '--force-device-scale-factor=2', '--hide-crash-restore-bubble'],
    env: { ...process.env, LANG: 'ko_KR.UTF-8', LANGUAGE: 'ko' },
  });
  const ctx = await browser.newContext({ locale: 'ko-KR', viewport: null });
  const page = await ctx.newPage();
  await page.goto('http://127.0.0.1:3000/index.html');
  await page.click('button');
  await page.waitForTimeout(900);
  const top = await page.evaluate(() => window.outerHeight - window.innerHeight);
  const msg = await page.$eval('#qty', e => e.validationMessage);
  const tmp = path.join(OUT, '_root.png');
  execSync(`import -window root ${tmp}`);
  execSync(`convert ${tmp} -crop 1800x${(top + 330) * 2}+0+0 +repage ${path.join(OUT, 'required', 'bubble.png')}`);
  fs.rmSync(tmp);
  fs.writeFileSync(path.join(OUT, 'required', 'bubble.json'), JSON.stringify({ top, msg }));
  console.log('bubble', top, msg);
  await browser.close();
  srv.kill();
})();
