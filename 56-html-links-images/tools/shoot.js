// Takes every browser shot in the deck from the real example pages in ../example.
// For each scene it copies the example folder to /Users/haneul/<folder> (the address Live Preview would show
// on a Mac is http://127.0.0.1:3000/..., the folder path only shows on the 404 page), changes the files the scene
// needs, serves the folder with tools/lpserver.js on port 3000 and opens pages in Playwright Chromium.
// Writes shots/<name>.png (960x560 page at 2x) and shots/shots.json (title, address, console lines per shot).
// Usage: node tools/shoot.js
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const HERE = __dirname;
const EX = path.join(HERE, '..', 'example');
const OUT = path.join(HERE, 'shots');
fs.mkdirSync(OUT, { recursive: true });
const W = 960, H = 560;

const page = (title, body) => `<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>${title}</title>
  </head>
  <body>
${body.trim().split('\n').map((l) => '    ' + l).join('\n')}
  </body>
</html>
`;
const T = '김하늘의 프로필';
const INTRO = '<h1>김하늘</h1>\n<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>';
const SCENES = [
  { name: 'before', files: { 'index.html': page(T, `${INTRO}\n<h2>연락처</h2>\n<p>메일: haneul@example.com</p>\n<p>GitHub: https://github.com/</p>`) },
    shots: [['before', 'index.html']] },
  { name: 'min', files: { 'index.html': page(T, `${INTRO}\n<p><a href="about.html">소개 보기</a></p>`),
                          'about.html': page('김하늘 소개', '<h1>소개</h1>\n<p>KANT AX/AI 엔지니어 트랙에서 웹과 AI를 배우고 있어요.</p>') },
    shots: [['min-index', 'index.html'], ['min-about', 'index.html', { click: 'text=소개 보기' }]] },
  { name: 'final', files: {},
    shots: [['final-index', 'index.html'], ['final-contact', 'index.html#contact'], ['final-about', 'about.html'],
            ['final-about-click', 'about.html', { click: 'text=연락처' }], ['final-first', 'blog/first.html'],
            ['final-first-home', 'blog/first.html', { click: 'text=홈으로' }]] },
  { name: 'img', files: {
      'nat.html': page(T, '<img src="images/me.png" alt="김하늘 얼굴 그림" />'),
      'w.html': page(T, '<img src="images/me.png" alt="김하늘 얼굴 그림" width="200" />'),
      'wh.html': page(T, '<img src="images/me.png" alt="김하늘 얼굴 그림" width="200" height="100" />'),
      'fig.html': page(T, '<figure>\n  <img src="images/me.png" alt="김하늘 얼굴 그림" width="200" />\n  <figcaption>직접 그린 제 얼굴이에요</figcaption>\n</figure>\n<p>figure 밖의 글이에요.</p>') },
    shots: [['img-nat', 'nat.html'], ['img-w', 'w.html'], ['img-wh', 'wh.html'], ['img-fig', 'fig.html']] },
  { name: 'err', files: {
      'broken.html': page(T, '<h1>김하늘</h1>\n<img src="img/me.png" alt="김하늘 얼굴 그림" width="200" />'),
      'noalt.html': page(T, '<h1>김하늘</h1>\n<img src="img/me.png" width="200" />'),
      'case.html': page(T, '<h1>김하늘</h1>\n<img src="images/Me.png" alt="김하늘 얼굴 그림" width="200" />'),
      'cpath.html': page(T, '<h1>김하늘</h1>\n<img src="C:/Users/haneul/Pictures/me.png" alt="김하늘 얼굴 그림" width="200" />'),
      'space.html': page(T, '<h1>김하늘</h1>\n<p><a href="images/my photo.png">사진 크게 보기</a></p>\n<img src="images/my photo.png" alt="김하늘 얼굴 그림" width="200" />'),
      'typo.html': page(T, '<h1>김하늘</h1>\n<p><a href="abuot.html">소개 보기</a></p>'),
      'noclose.html': page(T, '<h1>김하늘</h1>\n<p><a href="about.html">소개 보기</p>\n<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>\n<h2>연락처</h2>\n<p>메일: haneul@example.com</p>') },
    copy: [['images/me.png', 'images/my photo.png']],
    shots: [['err-broken', 'broken.html'], ['err-noalt', 'noalt.html'], ['err-case', 'case.html'], ['err-cpath', 'cpath.html'],
            ['err-space', 'space.html'], ['err-space-open', 'space.html', { click: 'text=사진 크게 보기' }],
            ['err-404', 'typo.html', { click: 'text=소개 보기' }], ['err-noclose', 'noclose.html']] },
];
const CAFE = { name: 'cafe', dir: 'cafe-site', files: {},
  shots: [['cafe-index', 'index.html'], ['cafe-menu', 'index.html', { click: 'text=메뉴 >> nth=0' }], ['cafe-location', 'location.html']] };

function prepare(scene) {
  const dir = scene.dir || 'profile';
  const dst = path.join('/Users/haneul', dir);
  fs.rmSync(dst, { recursive: true, force: true });
  fs.cpSync(path.join(EX, dir), dst, { recursive: true });
  for (const [f, body] of Object.entries(scene.files)) fs.writeFileSync(path.join(dst, f), body);
  for (const [a, b] of scene.copy || []) fs.copyFileSync(path.join(dst, a), path.join(dst, b));
  return dst;
}

(async () => {
  const browser = await chromium.launch();
  const info = {};
  for (const scene of [...SCENES, CAFE]) {
    const dst = prepare(scene);
    const srv = spawn('node', [path.join(HERE, 'lpserver.js'), dst, '3000'], { stdio: ['ignore', 'pipe', 'inherit'] });
    await new Promise((r) => srv.stdout.once('data', r));
    for (const [name, url, opt = {}] of scene.shots) {
      const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 2, locale: 'ko-KR' });
      const pg = await ctx.newPage();
      const logs = [];
      pg.on('console', (m) => logs.push(`${m.type()}: ${m.text()}${m.location().url ? '  (' + m.location().url + ')' : ''}`));
      pg.on('response', (r) => { if (r.status() >= 400) logs.push(`status ${r.status()}: ${r.url()}`); });
      await pg.goto('http://127.0.0.1:3000/' + url);
      if (opt.click) { await pg.click(opt.click); await pg.waitForLoadState('load'); }
      await pg.waitForTimeout(400);
      await pg.screenshot({ path: path.join(OUT, name + '.png') });
      info[name] = { title: await pg.title(), url: pg.url(), scrollY: await pg.evaluate(() => scrollY), logs,
                     html: fs.existsSync(path.join(dst, url.split('#')[0])) ? url.split('#')[0] : null };
      console.log(name, '|', info[name].title, '|', info[name].url, '|', logs.join(' / '));
      await ctx.close();
    }
    srv.kill();
    await new Promise((r) => setTimeout(r, 300));
  }
  fs.writeFileSync(path.join(OUT, 'shots.json'), JSON.stringify(info, null, 1));
  await browser.close();
})();
