# 66 · JS 1: 자바스크립트 시작과 값

> HTML은 뼈대, CSS는 모양을 정했어요. 눌렀을 때 무언가 바뀌는 일은 자바스크립트(JS)가 해요. 이 챕터에서는 화면은 건드리지 않고, `main.js`에 쓴 값을 브라우저의 F12 Console에 찍어 봐요. `console.log`, 주석, `let`과 `const`, 숫자·글자·참거짓·`null`·`undefined`, `typeof`, 템플릿 문자열, 글자를 다루는 메서드를 파이썬과 나란히 놓고 비교해요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/66-js-values/js-values-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/66-js-values/js-values-slides.pdf) | [61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) | 준비 중 |

<!-- /curriculum:top -->

## 학습 목표

- `index.html` body 맨 끝에 `<script src="main.js"></script>`를 적어 JS 파일을 붙일 수 있어요.
- `console.log`로 값을 찍고, F12 Console에서 결과와 오류 줄(`main.js:4`)을 읽어요.
- Console에 직접 친 줄(`>`)과 돌려준 값(`←`)을 구별해요.
- `const`와 `let`으로 변수를 만들고, 바꿀 값만 `let`으로 써요. `var`는 읽기만 해요.
- number, string, boolean, `null`, `undefined`를 파이썬의 int·float, str, bool, None과 비교해요.
- `typeof`로 값의 종류를 확인하고, `typeof null`이 `'object'`인 함정을 알아요.
- 백틱과 `${변수}`로 글자 사이에 값을 끼워요(파이썬의 f-string).
- `length`, `s[0]`, `at(-1)`, `toUpperCase()`, `toLowerCase()`, `includes()`, `split()`을 써요.

## 시작하기 전에

- VS Code, Live Preview, 저장할 때 정리하는 Prettier를 54에서 설치한 그대로 써요.
- Node.js는 설치하지 않아요. JS는 페이지를 연 브라우저 안에서 돌아가요.
- 연습 폴더는 새로 만드는 `~/js-basics`예요. 67~70도 같은 폴더를 써요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~2 | 표지, 순서 |
| 1 · 왜 필요한가 | 3~5 | 눌러도 그대로인 버튼, 브라우저가 파일 세 개를 합치는 그림, 파이썬과 결과 보는 곳 비교 |
| 2 · 실행해 보기 | 6~12 | 연습 폴더, `script` 태그, 첫 `console.log`, Console에 바로 치기, 값 여러 개 찍기, 주석, `;`와 Prettier |
| 3 · 변수 | 13~16 | `let`, `const`와 오류, `var`와 같은 이름 두 번, 이름 짓기(camelCase) |
| 4 · 값의 종류 | 17~21 | number, string(따옴표 세 가지), boolean, `undefined`와 `null`, `typeof` |
| 5 · 문자열 다루기 | 22~28 | 템플릿 문자열, `length`, `s[0]`과 `at(-1)`, `toUpperCase()`, `includes()`, `split()`, 파이썬과 비교표 |
| 6 · 오류와 실제 상황 | 29~36 | 없는 이름, 괄호 실수, 큰따옴표 속 `${}`, `src` 404, 막힐 때 보는 표, 영수증, 주문 메모, 손님 정보 |
| 정리 | 37~38 | 언제 쓰나요, 한 장 요약 |

## 핵심 개념

```html
  <body>
    <h1>자바스크립트 연습</h1>
    <script src="main.js"></script>
  </body>
```

```javascript
const shop = "우리 카페"; // 바꾸지 않을 값
let size = "l"; // 바꿀 값
size = size.toUpperCase(); // 바꿀 때는 let 없이
console.log(`[${shop}] ${size}`); // [우리 카페] L
```

- `script`는 `link`와 달리 닫는 태그가 꼭 있어요. body 맨 끝에 둬요.
- 결과는 화면이 아니라 F12의 Console에 나와요. 오른쪽 끝의 `main.js:2`는 찍은 줄이에요.
- 새 코드는 `const`를 먼저 쓰고, 바꿔야 하는 값만 `let`으로 써요. 같은 이름은 한 번만 만들어요.
- 자바스크립트가 비워 두면 `undefined`, 내가 비우면 `null`이에요.
- 문장 끝에는 `;`를 붙이고, 글자는 큰따옴표로 써요. 저장하면 Prettier가 맞춰 줘요.

| 할 일 | 파이썬 | 자바스크립트 |
| --- | --- | --- |
| 찍기 | `print("메뉴:", menu)` | `console.log("메뉴:", menu);` |
| 주석 | `# 메모` | `// 메모` |
| 참, 거짓 | `True` `False` | `true` `false` |
| 빈 값 | `None` | `null` `undefined` |
| 종류 보기 | `type(menu)` | `typeof menu` |
| 값 끼우기 | `f"{menu} 한 잔"` | `` `${menu} 한 잔` `` |
| 글자 수 | `len(menu)` | `menu.length` |
| 끝 글자 | `menu[-1]` | `menu.at(-1)` |

## 실습

1. 터미널에서 연습 폴더를 만들어요.

   ```bash
   mkdir ~/js-basics
   ```

2. VS Code에서 File > Open Folder로 `~/js-basics`를 열어요.
3. `index.html`을 만들고 `!` + `Tab`으로 뼈대를 채워요. `lang`은 `ko`, title은 `자바스크립트 연습`으로 바꿔요.
4. body 안에 `<h1>`과 `<p>`를 적고, body 맨 끝에 `<script src="main.js"></script>`를 적어요.
5. `main.js`를 만들고 `console.log("안녕하세요, 자바스크립트예요");`를 적어 저장해요.
6. `index.html`을 Show Preview로 열고 F12(Mac `command+option+I`)를 눌러 Console 탭을 봐요.
7. 장마다 나온 코드를 `main.js`에 바꿔 적고 저장하면서 Console을 봐요.

완성한 모양은 [examples/js-basics](examples/js-basics)예요. 우리 카페 주문 한 건을 값으로 적고 영수증을 찍어요.

```javascript
const shop = "우리 카페";
const menu = "아메리카노";
let size = "l";
const price = 4500;
const memo = "얼음 적게, 시럽 추가";
const phone = null; // 손님이 번호를 알려 주지 않았어요
let point; // 아직 정하지 않았어요

size = size.toUpperCase(); // l을 L로 바꿔서 다시 담아요

console.log(`[${shop}] 주문 영수증`);
console.log(`${menu} ${size} 한 잔, ${price}원`);
console.log("메모:", memo);
console.log("얼음 이야기가 있나요?", memo.includes("얼음"));
console.log("메뉴 이름 글자 수:", menu.length);
console.log("전화번호:", phone, "포인트:", point);
console.log(typeof menu, typeof price, typeof phone, typeof point);
```

Console에 찍히는 모양이에요.

```
[우리 카페] 주문 영수증
아메리카노 L 한 잔, 4500원
메모: 얼음 적게, 시럽 추가
얼음 이야기가 있나요? true
메뉴 이름 글자 수: 5
전화번호: null 포인트: undefined
string number object undefined
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `<script src="main.js"></script>` | HTML에 JS 파일을 붙여요 |
| `console.log("메뉴:", menu);` | 값을 Console에 찍어요 |
| `// 주석` | 한 줄 주석이에요 |
| `/* 주석 */` | 여러 줄 주석이에요 |
| `const shop = "우리 카페";` | 바꿀 수 없는 칸을 만들어요 |
| `let size = "L";` | 바꿀 수 있는 칸을 만들어요 |
| `typeof menu` | 값의 종류를 글자로 알려 줘요 |
| `` `${menu} 한 잔` `` | 글자 사이에 값을 끼워요 |
| `menu.length` | 글자 수예요 |
| `menu[0]` | 첫 글자를 꺼내요 |
| `menu.at(-1)` | 끝 글자를 꺼내요 |
| `size.toUpperCase()` | 대문자로 바꾼 새 글자를 돌려줘요 |
| `memo.includes("얼음")` | 들어 있으면 `true`, 없으면 `false`예요 |
| `order.split(",")` | 쉼표를 기준으로 잘라 조각 묶음을 만들어요 |

## 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| Console에 아무것도 안 나와요 | 저장하지 않았거나(탭의 흰 점), `src` 파일 이름이 틀렸어요 | 저장하고, `Failed to load resource: ... 404 (Not Found)`가 보이면 `src`와 파일 이름을 맞춰요 |
| `Uncaught ReferenceError: prise is not defined` | 만든 적 없는 이름이에요. `True`처럼 대문자로 쓴 경우도 같아요 | 만든 이름과 철자, 대소문자를 맞춰요 |
| `Uncaught TypeError: Assignment to constant variable.` | `const` 칸에 다시 넣었어요 | 바꿀 값이면 `let`으로 만들어요 |
| `Uncaught SyntaxError: Identifier 'price' has already been declared` | 같은 이름을 두 번 만들었어요. 파일 전체가 실행되지 않아요 | 두 번째부터는 `let` 없이 넣어요 |
| `Uncaught TypeError: menu.length is not a function` | `length`에 괄호를 붙였어요 | `menu.length`로 써요 |
| `ƒ toUpperCase() { [native code] }`가 찍혀요 | 메서드 뒤 괄호를 뺐어요 | `toUpperCase()`처럼 괄호를 붙여요 |
| `${menu}`가 글자 그대로 찍혀요 | 큰따옴표로 감쌌어요 | 백틱(`` ` ``)으로 감싸요 |
| `menu[-1]`이 `undefined`예요 | JS는 `-1` 번호를 받지 않아요 | `menu.at(-1)`을 써요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
examples/
  js-basics/    index.html과 main.js 완성 모양
slides/
  deck.json     슬라이드 순서와 파트 구분
  *.html        한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py        이 챕터의 장 생성
  steps/        장마다 실행한 main.js (폴더 하나가 한 장)
  pages/        왜 필요한가 장의 카페 페이지 (JS 없음, 있음)
  samples/      Prettier 전후, 파이썬 비교 코드
  demo.js       각 폴더를 127.0.0.1:3000에 띄워 Chromium Console을 기록
  demo.sh       Prettier, 파이썬, demo.js를 실제로 실행
  demo.log      demo.sh 출력
  out/          demo.json과 브라우저 캡처
js-values-slides.html   배포용 HTML
js-values-slides.pdf    슬라이드 PDF
```

- Console 칸의 값, 색, 오류 문구, 줄 번호는 실제 Chromium에서 `main.js`를 실행하고 DevTools 프로토콜로 받은 값이에요. Console에 직접 친 줄은 DevTools처럼 REPL 모드로 실행했어요.
- Console 창 모양은 밝은 테마 DevTools를 그림으로 그렸어요. 브라우저 화면은 리눅스에서 찍어서 나눔고딕으로 보여요.
- 버튼 장은 70에서 만들 카운터를 미리 보여 주기만 해요. 코드는 설명하지 않아요.

```bash
bash tools/demo.sh > tools/demo.log 2>&1
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-values-slides.html
node ../tools/export.js slides js-values-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) · [커리큘럼](../README.md)

<!-- /curriculum:nav -->
