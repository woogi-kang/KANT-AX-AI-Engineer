# 60 · CSS 1: 글자와 색

> 59까지 만든 프로필 페이지(김하늘)에 `style.css` 파일 하나를 붙여서 글자 크기, 굵기, 글꼴, 정렬, 색을 바꿔요. 태그, `.class`, `#id` 세 가지 선택자와 색을 적는 세 방법(이름, `#hex`, `rgb()`), 규칙이 겹칠 때 누가 이기는지, F12 Styles 탭 읽는 법까지 봐요. 박스 모델과 배치는 61에서 다뤄요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/60-css-basics/css-basics-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/60-css-basics/css-basics-slides.pdf) | [59 · HTML 6: 의미 있는 태그로 페이지 완성하기](../59-html-semantic) | [61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) |

<!-- /curriculum:top -->

## 학습 목표

- `<link rel="stylesheet" href="style.css" />`로 CSS 파일을 붙일 수 있어요.
- `선택자 { 속성: 값; }` 모양을 읽고 쓸 수 있어요.
- 태그, `.class`, `#id` 선택자를 언제 쓰는지 구별해요.
- `color`, `font-size`, `font-weight`, `font-family`, `text-align`, `line-height`, `background-color`를 써요.
- 색을 이름, `#hex`, `rgb()`로 적고 서로 바꿔 읽어요.
- 규칙이 겹칠 때 `id`, `class`, 태그, 나중에 적은 규칙 순서로 이긴다는 것과 상속을 그림으로 알아요.
- F12 Styles 탭에서 어떤 규칙이 적용됐는지 읽어요.

## 시작하기 전에

- 54의 `~/profile` 폴더, Live Preview, Prettier(저장할 때 정리)를 그대로 써요.
- 시작 파일은 59의 `index.html`이에요. 59까지 따라 한 내 파일을 그대로 써요.
- 새로 설치할 것은 없어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~2 | 표지, 순서 |
| 1 · 왜 필요한가 | 3~6 | CSS 없는 페이지, 큰 그림, 가장 작은 CSS 한 줄, 규칙 읽는 법 |
| 2 · CSS 붙이기 | 7~9 | `link`, `style.css` 파일 만들기, 붙이는 세 방법 비교 |
| 3 · 선택자 | 10~15 | 태그, `class`, `id`, 묶어서 고르기, 선택자 표 |
| 4 · 글자 꾸미기 | 16~20 | 크기와 색, 굵기, 글꼴, 정렬과 줄 간격, 밑줄 |
| 5 · 색 | 21~24 | 색 이름, `#hex`, `background-color`, 색 고르는 법 |
| 6 · 겹칠 때 | 25~27 | 나중에 적은 규칙, 누가 이기나, 상속 |
| 7 · 오류와 함정 | 28~31 | `;` 빠짐, `.` 빠짐, 파일 이름 틀림, 오류 모음 |
| 8 · 실제 상황 | 32~35 | 프로필 꾸미기, 카페 하루 메뉴, F12 Styles 탭 |
| 정리 | 36~37 | 한 장 요약, 치트시트 |

## 핵심 개념

```css
선택자 {
  속성: 값;
}
```

- 선택자는 "누구를", 속성은 "무엇을", 값은 "어떻게"예요.
- HTML은 뜻을, CSS는 모양을 정해요. 파일을 나누면 한 번 고쳐서 모든 페이지에 적용돼요.
- 태그 선택자는 그 태그 전부, `.class`는 `class="..."`를 붙인 곳만, `#id`는 `id="..."`가 있는 하나만 골라요.
- 규칙이 겹치면 `#id`가 `.class`를, `.class`가 태그를 이겨요. 같은 힘이면 나중에 적은 규칙이 이겨요.
- `color`, `font-family`, `line-height` 같은 글자 속성은 안쪽 태그로 물려줘요(상속).

## 실습

과제: 59까지 만든 `~/profile`에 `style.css`를 더해서 프로필을 꾸며요.

1. `~/profile`에 `style.css` 파일을 만들어요.
2. `index.html`의 `<head>` 안에 `<link rel="stylesheet" href="style.css" />`를 적어요.
3. `h1 { color: #2459c9; font-size: 44px; }`를 적고 저장해요. 저장하면 Prettier가 줄을 나눠 줘요.
4. 인사말 `<p>`에 `class="hello"`를 붙이고 `.hello { font-size: 22px; font-weight: 700; }`를 적어요.
5. `body`에 `font-family`, `color`, `line-height`를 적어요.
6. `header`에 `background-color`, `footer`에 `text-align: center`를 적어요.
7. F12를 눌러 Elements 탭의 Styles에서 `h1`에 어떤 규칙이 붙었는지 읽어요.

완성한 모양은 [examples/profile/style.css](examples/profile/style.css)예요.

```css
body {
  font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif;
  color: #1d2330;
  line-height: 1.7;
}

h1 {
  color: #2459c9;
  font-size: 44px;
}

.hello {
  font-size: 22px;
  font-weight: 700;
}

#contact {
  color: #b26a00;
}
```

두 번째 예제 [examples/cafe-site](examples/cafe-site)는 카페 하루 첫 페이지예요. 메뉴 이름은 `.menu-name`, 가격은 `.price`로 색을 나눠요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `<link rel="stylesheet" href="style.css" />` | HTML에 CSS 파일을 붙여요 |
| `h1 { }` | 태그 전부를 골라요 |
| `.hello { }` | `class="hello"`를 붙인 곳을 골라요 |
| `#contact { }` | `id="contact"` 하나를 골라요 |
| `color: #2459c9;` | 글자 색을 바꿔요 |
| `font-size: 44px;` | 글자 크기를 바꿔요 |
| `font-weight: 700;` | 글자 굵기를 바꿔요 |
| `font-family: sans-serif;` | 글꼴을 정해요 |
| `text-align: center;` | 글을 가운데로 놓아요 |
| `line-height: 1.7;` | 줄 간격을 정해요 |
| `background-color: #e5ecfa;` | 바탕색을 바꿔요 |
| `rgb(36, 89, 201)` | 빨강, 초록, 파랑 0~255로 색을 적어요 |

## 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 아무것도 안 바뀌어요 | `href` 파일 이름이 틀렸어요. F12 Console에 404가 떠요 | `href="style.css"`와 파일 이름을 맞춰요 |
| 규칙 하나만 안 먹어요 | 앞 줄 끝에 `;`가 빠졌어요 | 줄마다 `;`를 적어요. 저장할 때 Prettier가 `Missed semicolon`을 알려 줘요 |
| `.hello` 규칙이 안 먹어요 | `.`를 빼고 `hello`라고 적었어요 | 클래스는 `.hello`, 태그에는 `class="hello"` |
| 색 철자를 틀렸는데 오류가 없어요 | CSS는 모르는 속성을 조용히 건너뛰어요 | Styles 탭에서 취소선이 그어진 줄을 찾아요 |
| 글자 색이 내 규칙과 달라요 | 더 센 선택자나 나중 규칙이 이겼어요 | Styles 탭에서 줄이 그어진 규칙을 확인해요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
examples/
  profile/      59의 프로필에 style.css를 더한 완성 모양
  cafe-site/    카페 하루 첫 페이지와 style.css
slides/
  deck.json     슬라이드 순서와 파트 구분
  *.html        한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py        이 챕터의 장 생성
  build_steps.py  단계별 예제 폴더 만들기
  samples/      겹침과 상속 장에 쓰는 짧은 페이지, 오류 장에 쓰는 css
  shots.js      Chromium 캡처, 계산된 스타일, 404 메시지
  demo.sh       Prettier와 shots.js를 실제로 실행
  demo.log      demo.sh 출력
css-basics-slides.html   배포용 HTML
css-basics-slides.pdf    슬라이드 PDF
```

- 브라우저 화면은 `127.0.0.1:3000`에서 연 실제 Chromium 캡처이고, 리눅스에서 찍어서 나눔고딕으로 보여요. F12 개발자 도구 화면은 그림으로 그렸어요.
- 슬라이드의 Prettier 메시지와 계산된 색은 `tools/demo.log`의 실제 값이에요.

```bash
bash tools/demo.sh /tmp/css-tools > tools/demo.log 2>&1
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides css-basics-slides.html
node ../tools/export.js slides css-basics-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 59 · HTML 6: 의미 있는 태그로 페이지 완성하기](../59-html-semantic) · [커리큘럼](../README.md) · [다음: 61 · CSS 2: 박스 모델로 여백과 테두리 주기 →](../61-css-box-model)

<!-- /curriculum:nav -->
