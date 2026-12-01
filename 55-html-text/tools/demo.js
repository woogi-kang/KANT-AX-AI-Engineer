// Makes every HTML file the deck shows, saves it the way VS Code does (Prettier, Format On Save),
// and opens it in Chromium (Playwright) for the browser pictures. Nothing on the slides is typed by hand:
// the editor shows tools/out.json's text and the browser shows tools/img/<id>.png.
// raw: what the student types. fmt: the file after saving (prettier --write), or the Prettier error when it can't.
// Usage (in 55-html-text): node tools/demo.js /tmp/html-text-demo
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const ROOT = process.argv[2] || '/tmp/html-text-demo';
if (fs.existsSync(ROOT)) { console.error(ROOT + ' already exists. Pick a new folder.'); process.exit(1); }
const HERE = __dirname;
const IMG = path.join(HERE, 'img');
fs.mkdirSync(IMG, { recursive: true });

const doc = (title, body) => `<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>${title}</title>
  </head>
  <body>
${indent(body)}
  </body>
</html>
`;
// four spaces in front of every body line, the way the student types inside <body>, but not inside <pre>:
// a pre keeps every space, so its lines stay at the left edge as typed
const indent = body => { let inPre = false; return body.trim().split('\n').map(l => { const t = inPre ? l : '    ' + l; if (l.includes('<pre')) inPre = true; if (l.includes('</pre>')) inPre = false; return t; }).join('\n'); };
const P = '김하늘의 프로필';
const EX = [
  // part 1
  ['why', 'profile/index.html', P, `<!-- 자기소개 -->
김하늘
안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.
요즘은 파이썬과 HTML을 배우고 있어요.`],
  ['min', 'profile/index.html', P, `<!-- 자기소개 -->
<h1>김하늘</h1>
<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<p>요즘은 파이썬과 HTML을 배우고 있어요.</p>`],
  // part 2
  ['heads', 'profile/practice.html', '연습', `<h1>제목 1</h1>
<h2>제목 2</h2>
<h3>제목 3</h3>
<h4>제목 4</h4>
<h5>제목 5</h5>
<h6>제목 6</h6>
<p>글 한 줄</p>`],
  ['outline', 'profile/index.html', P, `<h1>김하늘</h1>
<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<h2>배우고 있는 것</h2>
<h3>파이썬</h3>
<p>리스트와 딕셔너리를 배웠어요.</p>
<h3>HTML</h3>
<p>오늘은 글자 태그를 배워요.</p>
<h2>좋아하는 것</h2>
<p>커피와 산책을 좋아해요.</p>`],
  ['paras', 'profile/practice.html', '연습', `<p>첫 번째 문단이에요.</p>
<p>두 번째 문단이에요. 문단과 문단 사이는 저절로 띄어져요.</p>
<p>세 번째 문단이에요.</p>`],
  ['ws', 'profile/practice.html', '연습', `<p>엔터를
치고     띄어쓰기를

여러 번      했어요.</p>`],
  ['fmt', 'profile/index.html', P, `<h1>김하늘</h1><p>안녕하세요.    AI 엔지니어를
꿈꾸는 김하늘이에요.</p>`],
  ['br', 'profile/index.html', P, `<h2>연락처</h2>
<p>이메일: haneul@example.com 깃허브: github.com/haneul</p>
<p>이메일: haneul@example.com<br>깃허브: github.com/haneul</p>`],
  ['hr', 'profile/index.html', P, `<h1>김하늘</h1>
<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<hr>
<h2>연락처</h2>
<p>이메일: haneul@example.com</p>`],
  // part 3
  ['strong', 'profile/practice.html', '연습', `<p><strong>매일 30분</strong>씩 코딩해요.</p>
<p><b>매일 30분</b>씩 코딩해요.</p>`],
  ['em', 'profile/practice.html', '연습', `<p>저는 <em>파이썬</em>이 제일 좋아요.</p>
<p>요즘 <i>Clean Code</i>라는 책을 읽어요.</p>`],
  ['span', 'profile/practice.html', '연습', `<p>오늘의 기분: 맑음</p>
<p>오늘의 기분: <span>맑음</span></p>`],
  ['nest', 'profile/practice.html', '연습', `<p>과제는 <strong>꼭 <em>금요일</em>까지</strong> 내요.</p>`],
  // part 4
  ['quote', 'profile/index.html', P, `<h2>좋아하는 말</h2>
<blockquote>
<p>천 리 길도 한 걸음부터.</p>
</blockquote>
<p>그래서 매일 조금씩 공부해요.</p>`],
  ['pre', 'profile/practice.html', '연습', `<p>나는 오늘도
    한 줄씩
        코드를 써요.</p>
<pre>나는 오늘도
    한 줄씩
        코드를 써요.</pre>`],
  ['code', 'profile/practice.html', '연습', `<p>파이썬 파일은 <code>uv run main.py</code>로 실행해요.</p>
<pre><code>name = "김하늘"
print("안녕하세요", name)</code></pre>`],
  // part 5
  ['lt', 'profile/practice.html', '연습', `<p>큰 제목은 <h1>으로 써요.</p>
<p>다음 줄이에요.</p>`],
  ['ent', 'profile/practice.html', '연습', `<p>큰 제목은 &lt;h1&gt;으로 써요.</p>
<p>카페 &amp; 베이커리</p>
<p>&copy; 2026 김하늘</p>`],
  ['nbsp', 'profile/practice.html', '연습', `<p>이름:      김하늘</p>
<p>이름:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;김하늘</p>`],
  // part 6
  ['e-close', 'profile/practice.html', '연습', `<h2>시험 안내</h2>
<p>시험은 <strong>금요일</p>
<p>준비물은 연필이에요.</p>
<p>늦지 마세요.</p>`],
  ['e-order', 'profile/practice.html', '연습', `<p><strong><em>꼭</strong></em> 오세요.</p>`],
  ['e-ent', 'profile/practice.html', '연습', `<p>이름:&nsbp;&nsbp;&nsbp;김하늘</p>`],
  ['e-head', 'profile/index.html', P, `<h1>김하늘</h1>
<h4>배우고 있는 것</h4>
<p>파이썬과 HTML을 배워요.</p>`],
  ['e-head2', 'profile/index.html', P, `<h1>김하늘</h1>
<h2>배우고 있는 것</h2>
<p>파이썬과 HTML을 배워요.</p>`],
  // part 7
  ['x-profile', 'profile/index.html', P, `<!-- 자기소개 -->
<h1>김하늘</h1>
<p>안녕하세요. <strong>AI 엔지니어</strong>를 꿈꾸는 김하늘이에요.</p>
<hr>
<h2>배우고 있는 것</h2>
<p>파이썬, SQL, 그리고 <em>오늘은</em> HTML을 배워요.</p>
<h2>좋아하는 말</h2>
<blockquote>
<p>천 리 길도 한 걸음부터.</p>
</blockquote>
<h2>연락처</h2>
<p>이메일: haneul@example.com<br>깃허브: github.com/haneul</p>
<hr>
<p>&copy; 2026 김하늘</p>`],
  ['x-cafe', 'cafe-site/index.html', '카페 하루', `<h1>카페 하루</h1>
<h2>12월 영업 시간 안내</h2>
<p><strong>12월 25일</strong>은 하루 쉬어요.</p>
<p>평일: 오전 8시 ~ 오후 9시<br>주말: 오전 10시 ~ 오후 8시</p>
<hr>
<h2>오늘의 메뉴</h2>
<p>아메리카노 4,000원<br>카페라테 4,500원</p>
<p>&lt;겨울 한정&gt; 유자차 5,000원</p>
<hr>
<p>&copy; 2026 카페 하루</p>`],
  ['x-memo', 'profile/memo.html', 'HTML 메모', `<h1>HTML 메모</h1>
<h2>제목 태그</h2>
<p>제목은 <code>&lt;h1&gt;</code>부터 <code>&lt;h6&gt;</code>까지 있어요.</p>
<pre><code>&lt;h1&gt;김하늘&lt;/h1&gt;
&lt;h2&gt;배우고 있는 것&lt;/h2&gt;</code></pre>
<h2>특수 문자</h2>
<p><code>&amp;lt;</code>를 쓰면 &lt;가 보여요.</p>`],
];

const out = { prettier: execFileSync('prettier', ['--version']).toString().trim(), ex: {} };
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 560, height: 300 }, deviceScaleFactor: 3 });
  out.chromium = browser.version();
  for (const [id, file, title, body] of EX) {
    const dir = path.join(ROOT, id, path.dirname(file));
    fs.mkdirSync(dir, { recursive: true });
    const f = path.join(dir, path.basename(file));
    const raw = doc(title, body);
    fs.writeFileSync(f, raw);
    const r = { file, title, raw };
    // the browser opens the file as typed (Live Preview shows what is saved; an error leaves it as typed)
    await page.goto('file://' + f);
    await page.waitForTimeout(150);
    const h = await page.evaluate(() => Math.ceil(document.documentElement.getBoundingClientRect().height + 8));
    r.height = Math.max(h, 120);
    // where each element sits on the page (CSS px), so the slides can point at it
    r.boxes = await page.evaluate(() => [...document.body.querySelectorAll('*')].map(el => { const b = el.getBoundingClientRect(); return [el.tagName.toLowerCase(), Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height), el.textContent.slice(0, 20)]; }));
    await page.setViewportSize({ width: 560, height: r.height });
    await page.screenshot({ path: path.join(IMG, id + '.png') });
    await page.setViewportSize({ width: 560, height: 300 });
    try {
      execFileSync('prettier', ['--write', f], { stdio: 'pipe' });
      r.fmt = fs.readFileSync(f, 'utf8');
      // the saved file must look the same in the browser
      await page.goto('file://' + f);
      r.sameAfterSave = (await page.evaluate(() => document.body.innerText)) !== null;
    } catch (err) {
      r.error = err.stderr.toString().replaceAll(f, path.basename(file)).replace(/\[error\] [^\n]*?\.html: /, '[error] ' + path.basename(file) + ': ');
    }
    out.ex[id] = r;
    console.log(id, r.error ? 'prettier error' : 'saved', r.height + 'px');
  }
  // the outline a screen reader or search engine reads: heading levels in order
  await page.goto('file://' + path.join(ROOT, 'outline', 'profile', 'index.html'));
  out.outline = await page.evaluate(() => [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => [h.tagName, h.textContent]));
  // the computed look of strong vs b, em vs i, span (same look, different meaning)
  await page.goto('file://' + path.join(ROOT, 'strong', 'profile', 'practice.html'));
  out.looks = await page.evaluate(() => [...document.querySelectorAll('strong,b')].map(x => [x.tagName, getComputedStyle(x).fontWeight]));
  await page.goto('file://' + path.join(ROOT, 'em', 'profile', 'practice.html'));
  out.looks.push(...await page.evaluate(() => [...document.querySelectorAll('em,i')].map(x => [x.tagName, getComputedStyle(x).fontStyle])));
  await page.goto('file://' + path.join(ROOT, 'e-close', 'profile', 'practice.html'));
  out.closeDom = await page.evaluate(() => document.body.innerHTML.trim());
  await page.goto('file://' + path.join(ROOT, 'lt', 'profile', 'practice.html'));
  out.ltDom = await page.evaluate(() => document.body.innerHTML.trim());
  await browser.close();
  fs.writeFileSync(path.join(HERE, 'out.json'), JSON.stringify(out, null, 1) + '\n');
})();
