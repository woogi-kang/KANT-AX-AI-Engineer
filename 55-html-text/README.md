# 55 · HTML 2: 글자 태그

> 54에서 만든 `~/profile/index.html`에 글을 채워요. 제목(`h1`~`h6`), 문단(`p`), 줄바꿈(`br`), 가로줄(`hr`), 강조(`strong`, `em`), 인용(`blockquote`), 코드(`pre`, `code`), 특수 문자(`&lt;`, `&amp;`, `&nbsp;`)를 하나씩 써 보고, 오늘 수업 과제인 프로필 페이지를 HTML 태그만으로 완성해요. 편집기는 VS Code, 화면은 54처럼 Live Preview로 보고, 저장할 때 Prettier가 줄을 정리해요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/55-html-text/html-text-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/55-html-text/html-text-slides.pdf) | [54 · 웹 페이지의 뼈대 (HTML 1)](../54-html-basics) | [56 · HTML 3: 링크와 이미지](../56-html-links-images) |

<!-- /curriculum:top -->

## 학습 목표

- 태그 없이 글만 쓰면 엔터를 쳐도 한 줄로 붙는다는 것을 Live Preview로 확인해요.
- `h1`~`h6`을 크기가 아니라 차례(책의 장과 절)로 골라 써요.
- 엔터와 여러 칸 띄어쓰기가 화면에서 한 칸이 된다는 것을 알고, 줄은 `p`와 `br`로 나눠요.
- `strong`과 `b`, `em`과 `i`가 같은 모양이어도 뜻이 다르다는 것을 말할 수 있어요.
- 태그 안에 태그를 넣을 때 안쪽부터 닫아요.
- `blockquote`, `pre`, `code`를 언제 쓰는지 말할 수 있어요.
- `<`를 글로 보이려면 `&lt;`로, 칸을 여러 개 띄우려면 `&nbsp;`로 적어요.
- 저장해도 줄이 정리되지 않으면 Prettier 메시지에서 고장 난 줄을 찾아요.

## 시작하기 전에

| 할 일 | 챕터 |
| --- | :---: |
| `~/profile` 폴더, `index.html` 기본 틀, Live Preview, Prettier 저장 설정 | 54 |
| 파이썬 문자열의 `\n`과 따옴표 (비교 장에서만) | 13 |
| 들여쓰기를 상자 안의 상자로 읽기 (비교 장에서만) | 28 |

새로 설치할 확장은 없어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 오늘의 순서, 54의 폴더 그대로 열기 |
| 1 · 왜 필요한가 | 4~6 | 태그 없는 글, 태그는 이름표, 가장 작은 예(`h1`, `p`) |
| 2 · 제목과 문단 | 7~13 | `h1`~`h6`, 제목 차례, `p`, 엔터와 여러 칸, 저장하면 Prettier가 줄 정리, `br`, `hr` |
| 3 · 글자에 뜻 더하기 | 14~17 | `strong`과 `b`, `em`과 `i`, `span`, 안쪽부터 닫기 |
| 4 · 인용, 코드, 특수 문자 | 18~24 | `blockquote`, `pre`, `code`, 글 속의 `<`, `&lt;` `&gt;` `&amp;` `&copy;`, `&nbsp;`, 파이썬 문자열과 비교 |
| 5 · 오류와 함정 | 25~28 | 빠진 닫는 태그, 엇갈린 닫는 순서, 엔티티 오타, 크기 때문에 고른 `h4` |
| 6 · 실제 상황 | 29~31 | 수업 과제 프로필 페이지, 카페 하루 공지, HTML 메모 페이지 |
| 정리 | 32~34 | 막힐 때 볼 표, 태그 고르는 표, 한 장 요약 |

## 핵심 개념

**태그는 크기가 아니라 뜻을 알려 줘요.** 브라우저는 태그를 보고 화면을 그리고, 화면 낭독기와 검색 엔진도 같은 태그를 읽어요. 크기와 색은 HTML 다음에 배울 CSS로 바꿔요.

| 태그 | 뜻 | 언제 |
| --- | --- | --- |
| `h1`~`h6` | 제목, 숫자가 작을수록 큰 제목 | 페이지 이름은 `h1` 하나, 큰 덩어리 `h2`, 그 안 `h3` |
| `p` | 문단 | 생각 하나가 끝나면 닫고 새로 열어요 |
| `br` | 줄만 바꾸기 (닫는 태그 없음) | 주소, 연락처처럼 한 덩어리 안에서 줄을 나눌 때 |
| `hr` | 주제가 바뀌는 곳 (닫는 태그 없음) | 자기소개와 연락처 사이 |
| `strong` / `b` | 중요해요 / 눈에 띄게만 | 꼭 지켜야 할 날짜, 경고는 `strong` |
| `em` / `i` | 힘줘서 읽기 / 책 제목, 외국어 | 다른 말 말고 이 말이라고 힘줄 때 `em` |
| `span` | 뜻도 모양도 없는 상자 | 59에서 이름(class)을 붙이고 CSS로 칠할 때 |
| `blockquote` | 다른 사람의 말 | 좋아하는 말, 책의 한 구절 |
| `pre` | 친 그대로 (칸과 줄 유지) | 띄어쓰기가 뜻이 있는 글 |
| `code` | 코드 조각 | 명령, 파일 이름. 여러 줄이면 `pre` 안에 넣어요 |

HTML은 엔터, 빈 줄, 여러 칸 띄어쓰기를 모두 띄어쓰기 한 칸으로 봐요. 그래서 저장할 때 Prettier가 줄을 다시 짜도 화면은 그대로예요. `pre` 안에서만 친 그대로 나와요.

| 화면에 보일 글자 | 적는 글 |
| --- | --- |
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| 줄이 안 바뀌는 칸 | `&nbsp;` |
| `©` | `&copy;` |

## 실습

### 1. 연습 파일에 제목과 문단 넣기

`~/profile` 폴더를 VS Code에서 열고 `practice.html`을 새로 만들어요. 54의 `index.html`과 같은 기본 틀을 적고 `<title>`만 `연습`으로 바꿔요. `<body>` 안에 아래를 넣고 Live Preview로 봐요.

```html
<h1>제목 1</h1>
<h2>제목 2</h2>
<h3>제목 3</h3>
<h4>제목 4</h4>
<h5>제목 5</h5>
<h6>제목 6</h6>
<p>글 한 줄</p>
```

`h5`와 `h6`은 글 한 줄보다 작게 보여도 굵은 제목이에요.

### 2. 엔터와 여러 칸이 한 칸이 되는지 보기

저장하지 말고 그대로 Live Preview를 봐요.

```html
<p>엔터를
치고     띄어쓰기를

여러 번      했어요.</p>
```

화면에는 `엔터를 치고 띄어쓰기를 여러 번 했어요.` 한 줄만 나와요. 줄을 바꾸려면 `br`을 써요.

```html
<p>이메일: haneul@example.com<br>깃허브: github.com/haneul</p>
```

`Ctrl+S`(Mac은 `cmd+S`)로 저장하면 Prettier가 `<br>`을 `<br />`로 적어요. 둘은 같아요.

### 3. 강조와 겹친 태그

```html
<p><strong>매일 30분</strong>씩 코딩해요.</p>
<p>저는 <em>파이썬</em>이 제일 좋아요.</p>
<p>과제는 <strong>꼭 <em>금요일</em>까지</strong> 내요.</p>
```

겹친 태그는 열 때와 거꾸로 `</em>`, `</strong>` 순서로 닫아요.

### 4. 인용, 코드, 특수 문자

```html
<blockquote>
  <p>천 리 길도 한 걸음부터.</p>
</blockquote>
<p>파이썬 파일은 <code>uv run main.py</code>로 실행해요.</p>
<p>큰 제목은 &lt;h1&gt;으로 써요.</p>
<p>이름:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;김하늘</p>
<p>&copy; 2026 김하늘</p>
```

`<h1>`을 그냥 쓰면 브라우저가 진짜 제목 태그로 읽어서 뒤의 글이 커져요.

### 5. 수업 과제: 프로필 페이지 채우기

`index.html`의 `<body>`를 아래처럼 채우고 저장해요. 저장한 뒤 Prettier가 정리한 모양이에요.

```html
<body>
  <!-- 자기소개 -->
  <h1>김하늘</h1>
  <p>안녕하세요. <strong>AI 엔지니어</strong>를 꿈꾸는 김하늘이에요.</p>
  <hr />
  <h2>배우고 있는 것</h2>
  <p>파이썬, SQL, 그리고 <em>오늘은</em> HTML을 배워요.</p>
  <h2>좋아하는 말</h2>
  <blockquote>
    <p>천 리 길도 한 걸음부터.</p>
  </blockquote>
  <h2>연락처</h2>
  <p>이메일: haneul@example.com<br />깃허브: github.com/haneul</p>
  <hr />
  <p>&copy; 2026 김하늘</p>
</body>
```

이름과 글은 내 것으로 바꿔요. 링크와 사진은 56에서 넣어요.

## 명령어 요약

| 태그와 글자 | 하는 일 |
| --- | --- |
| `<h1>제목</h1>` | 가장 큰 제목, 페이지에 하나 |
| `<h2>제목</h2>` | 큰 덩어리의 제목 |
| `<p>문단</p>` | 문단 |
| `<br />` | 같은 문단 안에서 줄 바꾸기 |
| `<hr />` | 주제가 바뀌는 곳에 가로줄 |
| `<strong>중요</strong>` | 중요한 낱말 (굵게) |
| `<em>강조</em>` | 힘줘서 읽는 낱말 (기울임) |
| `<span>글</span>` | 모양 없는 상자 |
| `<blockquote>인용</blockquote>` | 다른 사람의 말 |
| `<pre>글</pre>` | 칸과 줄을 친 그대로 |
| `<code>코드</code>` | 코드 조각 |
| `&lt;` | `<` 글자 |
| `&amp;` | `&` 글자 |
| `&nbsp;` | 줄이 안 바뀌는 칸 하나 |
| `&copy;` | `©` 글자 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 엔터를 쳤는데 줄이 안 바뀌어요 | HTML은 엔터를 한 칸으로 봐요 | `<p>`로 문단을 나누거나 `<br />`을 넣어요 |
| 뒤의 글까지 전부 굵어졌어요 | `</strong>`이 빠졌어요 | 굵게 할 글 바로 뒤에 `</strong>`을 넣어요 |
| 저장해도 줄이 정리되지 않아요 | Prettier가 코드에서 오류를 찾았어요 | VS Code 오른쪽 아래 상태 표시줄의 Prettier를 눌러 메시지를 봐요 |
| `SyntaxError: Unexpected closing tag "p".` | 안에 연 태그(`strong` 등)를 닫지 않고 `</p>`를 썼어요 | 가리킨 줄에서 빠진 닫는 태그를 넣어요 |
| `SyntaxError: Unexpected closing tag "strong".` | 닫는 순서가 엇갈렸어요 | 안쪽 태그부터 닫아요 (`</em></strong>`) |
| `SyntaxError: Unknown entity "nsbp"` | 엔티티 이름 오타예요 | `&nbsp;`(n, b, s, p)로 고쳐요 |
| `<h1>`이라고 쓴 글이 사라지고 뒤가 커졌어요 | 꺾쇠를 태그로 읽었어요 | `&lt;h1&gt;`으로 적어요 |
| 제목 크기가 마음에 안 들어요 | 크기로 숫자를 고르면 차례가 끊겨요 | 숫자는 차례대로 고르고 크기는 CSS를 배운 뒤 바꿔요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json             슬라이드 순서와 파트 구분
  *.html                한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  demo.js               예제 파일을 만들고 Prettier로 저장, Chromium으로 찍기
  out.json              demo.js가 남긴 원래 파일, 저장한 파일, Prettier 오류, 요소 위치
  img/                  Chromium이 그린 화면 (예제마다 한 장)
  gen.py                이 챕터의 장 생성 (out.json과 img/를 그대로 씀)
html-text-slides.html   배포용 HTML
html-text-slides.pdf    슬라이드 PDF
```

편집기 칸의 글은 `out.json`의 실제 파일 내용이고, 브라우저 칸은 Chromium(Playwright)이 그린 그림이에요. 오류 장의 메시지는 터미널에서 실행한 Prettier 3.8.1의 실제 출력이에요. VS Code에서는 같은 문장이 Prettier 출력 창에 나와요. 리눅스에서 찍어서 브라우저 글꼴이 수강생 화면과 다를 수 있어요.

공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js /tmp/html-text-demo
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides html-text-slides.html
node ../tools/export.js slides html-text-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 54 · 웹 페이지의 뼈대 (HTML 1)](../54-html-basics) · [커리큘럼](../README.md) · [다음: 56 · HTML 3: 링크와 이미지 →](../56-html-links-images)

<!-- /curriculum:nav -->
