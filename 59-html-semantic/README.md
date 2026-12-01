# 59 · HTML 6: 의미 있는 태그로 페이지 완성하기

> 54부터 58까지 만든 프로필 페이지를 머리, 메뉴, 본문, 덤, 바닥 칸으로 나눠서 수업 과제를 마무리해요. 칸마다 header, nav, main, section, article, aside, footer처럼 뜻이 있는 태그로 감싸요. CSS는 쓰지 않고 HTML 태그만 써요. 블록과 인라인, 속성 id, class, lang, title, W3C 검사기도 같이 봐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/KANT-AX-AI-Engineer/59-html-semantic/html-semantic-slides.html) · [PDF 받기](https://woogi-kang.github.io/KANT-AX-AI-Engineer/59-html-semantic/html-semantic-slides.pdf) | [58 · HTML 5: 입력 폼](../58-html-forms) | [61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) |

<!-- /curriculum:top -->

## 학습 목표

- div와 span이 뜻 없는 상자라는 것과 블록, 인라인의 차이를 말할 수 있어요.
- header, nav, main, section, article, aside, footer를 언제 쓰는지 골라서 페이지를 칸으로 나눌 수 있어요.
- 칸 이름이 화면은 그대로 두고 화면 낭독기, 검색 엔진, 다음 챕터의 CSS가 읽는 정보라는 것을 알아요.
- 속성 id, class, lang, title의 쓰임을 구별할 수 있어요.
- validator.w3.org/nu로 페이지를 검사하고 Error, Warning을 읽고 고칠 수 있어요.

## 시작하기 전에

- 54의 `~/profile` 폴더, Live Preview, Prettier(저장할 때 정리)를 그대로 써요.
- 56의 링크와 `#contact` 이동, 57의 ul과 li 메뉴, 할 줄 아는 것 목록, 시간표를 이어서 써요.
- 시작 파일은 [examples/profile-start/index.html](examples/profile-start/index.html)이에요. 58까지 따라 한 내 파일이 있으면 그 파일을 써도 돼요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~4 | 표지, 순서, profile 폴더 열기, 58까지 만든 index.html |
| 1 · 왜 필요한가 | 5~7 | div만 쓰면 끝이 모두 `</div>`, 화면 낭독기가 읽는 구조 비교, 페이지 평면도 |
| 2 · 블록과 인라인 | 8~10 | 한 줄을 차지하는 블록, 글 줄에 끼는 인라인, 뜻 없는 상자 div와 span |
| 3 · 뜻이 있는 상자 | 11~20 | 가장 작은 페이지, header, nav, main, section, article, aside, footer, 같은 화면 비교(눌러 보기), 태그 고르는 순서 |
| 4 · 속성 | 21~24 | id와 `#contact`, class, lang, title 속성과 head의 title 태그 |
| 5 · 검사기와 오류 | 25~30 | W3C 검사기 쓰는 법, main 두 개, 겹친 id, 제목 없는 section, p 안의 div, 띄어 쓴 id |
| 6 · 실제 상황 | 31~34 | div를 이름 있는 태그로 바꾸기, 완성한 평면도, Prettier와 검사기로 확인, 카페 하루 첫 페이지 |
| 정리 | 35~37 | 막힐 때, 언제 어떤 태그를 쓰는지, 한 장 요약 |

## 핵심 개념

```
<body>
  <header>   페이지 맨 위: 이름, 인사말
    <nav>    메뉴 링크 묶음
  <main>     주인공 내용 (한 페이지에 하나)
    <section>  제목이 붙는 한 묶음
      <article>  떼어 내도 말이 되는 글 한 편
    <aside>    빼도 되는 덤
  <footer>   맨 아래: 저작권, 연락처
```

- 칸 태그는 화면 모양을 바꾸지 않아요. 바뀌는 건 파일 속 이름뿐이고, 그 이름을 화면 낭독기(banner, navigation, main, complementary, contentinfo), 검색 엔진, 다음 챕터의 CSS가 읽어요.
- 블록(div, p, h1~h6, ul, table, 오늘 배운 칸 태그)은 한 줄을 통째로 차지해요. 인라인(span, a, strong, img)은 글 줄 안에 끼어 들어가요. p 안에는 인라인만 넣어요.
- 맞는 이름이 있으면 그 태그를, 없으면 div를 써요.
- id는 페이지에 하나뿐인 이름, class는 여러 태그가 같이 쓰는 이름, lang은 페이지의 말, title 속성은 마우스를 올리면 뜨는 말풍선이에요.

## 실습

과제: 58까지 만든 `~/profile/index.html`을 칸 태그로 마무리해요.

1. VS Code에서 폴더 열기로 `profile` 폴더를 열고, `index.html`을 Live Preview(`http://127.0.0.1:3000/index.html`)로 띄워요.
2. 메뉴 `ul`을 `nav`로 감싸고, nav와 이름 h1, 인사말 p를 `header`로 감싸요.
3. 소개부터 요즘 듣는 노래까지 본문 전체를 `main` 하나로 감싸요.
4. h2 제목이 붙은 칸(소개, 할 줄 아는 것, 이번 주 시간표, 공부 일기, 연락처)을 하나씩 `section`으로 감싸요.
5. 공부 일기의 글 한 편(h3와 p)을 `article`로, 요즘 듣는 노래를 `aside`로 감싸요.
6. 맨 아래 저작권 줄을 `footer`로 감싸고 저장해요. Prettier가 들여쓰기를 맞춰 줘요.
7. validator.w3.org/nu에서 Check by를 text input으로 고르고 파일 내용을 붙여 넣은 뒤 Check를 눌러요.

완성한 모양은 [examples/profile/index.html](examples/profile/index.html)이에요. 뼈대만 보면 이래요.

```html
<header>
  <nav>
    <ul>
      <li><a href="index.html">홈</a></li>
      <li><a href="about.html">소개</a></li>
      <li><a href="index.html#contact">연락처</a></li>
    </ul>
  </nav>
  <h1>김하늘</h1>
  <p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
</header>
<main>
  <section>
    <h2>소개</h2>
    ...
  </section>
  <section>
    <h2>공부 일기</h2>
    <article>
      <h3>처음 만든 웹 페이지</h3>
      <p>오늘 HTML로 내 프로필 페이지를 만들었어요.</p>
    </article>
  </section>
  <aside>
    <h2>요즘 듣는 노래</h2>
    <p>공부할 때는 피아노 연주곡을 들어요.</p>
  </aside>
</main>
<footer>
  <p>© 2026 김하늘</p>
</footer>
```

검사기 결과(실제 출력)는 이래요. Info 두 줄은 Prettier가 붙인 `/>` 이야기라서 그대로 둬도 돼요.

```
Info: Trailing slash on void elements has no effect and interacts badly with unquoted attribute values.
Info: Trailing slash on void elements has no effect and interacts badly with unquoted attribute values.
Document checking completed. No errors found.
```

두 번째 예제 [examples/cafe-site/index.html](examples/cafe-site/index.html)은 카페 하루 첫 페이지를 같은 칸으로 나눈 모양이에요. 메뉴 하나하나가 article, 주소와 전화번호가 footer예요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `<header>` | 페이지 맨 위의 이름, 인사말, 메뉴를 감싸요 |
| `<nav>` | 메뉴 링크 묶음을 감싸요 |
| `<main>` | 주인공 내용 전체를 감싸요. 한 페이지에 하나예요 |
| `<section>` | h2 같은 제목이 붙는 한 묶음을 감싸요 |
| `<article>` | 따로 떼어 내도 말이 되는 글 한 편을 감싸요 |
| `<aside>` | 빼도 되는 덤을 감싸요 |
| `<footer>` | 맨 아래 저작권, 주소, 연락처를 감싸요 |
| `<div>` | 맞는 이름이 없을 때 묶기만 하는 블록 상자예요 |
| `<span>` | 글 줄 안의 몇 글자를 묶는 인라인 상자예요 |
| `id="contact"` | 페이지에 하나뿐인 이름. `#contact`로 그 자리로 가요 |
| `class="card"` | 여러 태그가 같이 쓰는 이름. 다음 챕터 CSS가 읽어요 |
| `lang="ko"` | 페이지가 한국어라고 알려요 |
| `title="설명"` | 마우스를 올리면 뜨는 말풍선이에요 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 화면이 하나도 안 바뀌어요 | 정상이에요. 칸 태그는 화면을 바꾸지 않아요 | 검사기로 확인해요 |
| `Error: A document must not include more than one visible “main” element.` | main을 두 번 썼어요 | main 하나 안에서 section으로 나눠요 |
| `Error: Duplicate ID “contact”.` | 같은 id를 두 번 썼어요 | 두 번째 칸에 다른 이름을 붙여요 |
| `Warning: Section lacks heading. ...` | section에 제목이 없어요 | h2를 넣거나 div로 바꿔요 |
| `Error: No “p” element in scope but a “p” end tag seen.` | p 안에 div 같은 블록을 넣었어요 | span 같은 인라인으로 바꿔요 |
| `Error: Bad value “my skills” for attribute “id” ...` | id에 띄어쓰기가 있어요 | `my-skills`처럼 `-`로 이어요 |
| `Warning: Consider adding a “lang” attribute ...` | html에 lang이 없어요 | `<html lang="ko">`로 적어요 |
| 저장해도 Prettier가 줄을 안 맞춰요 | 태그 짝이 어긋났거나 p 안에 div가 있어요 | 여는 태그를 눌러 짝이 되는 닫는 태그를 찾아요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
examples/
  profile-start/   58까지 만든 프로필 페이지 (시작 파일)
  profile-div/     div로만 묶은 모양 (1파트)
  profile/         완성한 프로필 페이지 (과제 정답)
  cafe-site/       카페 하루 첫 페이지 (두 번째 예제)
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py           이 챕터의 장 생성
  samples/         오류 장에 쓰는 짧은 페이지
  shots.js         Chromium 캡처, 상자 위치, 화면 낭독기 구조(접근성 트리)
  demo.sh          Prettier, vnu(validator.w3.org/nu와 같은 검사 엔진), shots.js를 실제로 실행
  demo.log         demo.sh 출력
html-semantic-slides.html   배포용 HTML
html-semantic-slides.pdf    슬라이드 PDF
```

- 브라우저 화면은 `127.0.0.1:3000`에서 연 실제 Chromium 캡처이고, 리눅스에서 찍어서 나눔고딕으로 보여요. title 속성의 말풍선과 검사기 입력 화면만 그림으로 그렸어요.
- 18장(같은 화면 비교)은 가운데 막대를 끄는 눌러 보기 장이에요. PDF에는 막대가 가운데 있는 화면이 들어가요.
- `bash tools/demo.sh /tmp/html-tools > tools/demo.log 2>&1`은 Java와 Node가 필요하고, `vnu-jar@26.11.28`, `prettier@3.10.1`을 그 폴더에 받아요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
bash tools/demo.sh /tmp/html-tools > tools/demo.log 2>&1
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides html-semantic-slides.html
node ../tools/export.js slides html-semantic-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 58 · HTML 5: 입력 폼](../58-html-forms) · [커리큘럼](../README.md) · [다음: 61 · CSS 2: 박스 모델로 여백과 테두리 주기 →](../61-css-box-model)

<!-- /curriculum:nav -->
