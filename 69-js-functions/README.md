# 69 · JS 4: 함수

> 같은 계산을 여러 번 적지 않도록 함수로 묶어요. 66에서 만든 `~/js-basics`의 `main.js`를 이어서 쓰고, 결과는 F12 Console에서 봐요. 함수 선언, 함수 표현식, 화살표 함수 세 모양과 매개변수, 기본값, `return`, 변수가 보이는 범위, 함수를 값으로 넘기기까지 파이썬 19~21과 나란히 놓고 봐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/69-js-functions/js-functions-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/69-js-functions/js-functions-slides.pdf) | [61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) | 준비 중 |

<!-- /curriculum:top -->

## 학습 목표

- `function 이름() { }`으로 함수를 만들고 `이름()`으로 부를 수 있어요.
- 매개변수와 인자가 순서대로 짝을 짓는 것, 인자를 빼먹으면 `undefined`가 들어가는 것을 콘솔로 확인할 수 있어요.
- 기본값(`qty = 1`)으로 빼먹은 인자를 막을 수 있어요.
- `return`으로 값을 돌려받아 변수에 담고, `console.log`와의 차이를 말할 수 있어요.
- 같은 함수를 함수 선언, 함수 표현식, 화살표 함수 세 모양으로 쓰고, 화살표 함수의 `{ }`와 `return`을 줄일 수 있어요.
- 함수 안과 `{ }` 블록 안에서 만든 변수는 밖에서 안 보인다는 것(`ReferenceError`)을 설명할 수 있어요.
- 함수를 다른 함수에 넘겨(콜백) `setTimeout`과 할인 계산에 쓸 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더(`index.html`, `main.js`), VS Code Live Preview(`http://127.0.0.1:3000`), F12 Console을 그대로 써요. Node.js는 쓰지 않아요.
- 66의 `let` `const`, 템플릿 문자열(`` `${menu} ${qty}잔` ``), 67의 연산과 `if`, 68의 `for` 반복을 이어서 써요.
- 파이썬 19~20(함수, 기본값, 지역 변수), 21(`lambda`, 함수를 값처럼 넘기기)과 비교해요. 파이썬 코드는 읽기만 해요.
- 배열과 객체, `map` `filter`는 다음 70에서 배워요. 69 예제에는 넣지 않았어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더의 `main.js` |
| 1 · 왜 필요한가와 첫 함수 | 4~7 | 같은 계산을 세 번 적는 코드, 함수 그림(재료, 계산, 결과), 가장 짧은 함수, 함수 한 개의 부품 이름 |
| 2 · 매개변수와 return | 8~14 | 부르면 안으로 들어갔다 돌아오는 순서, 매개변수와 인자, 인자 개수가 다를 때, 기본값, `return`, `console.log`와 `return`의 차이, `return`을 만나면 바로 끝 |
| 3 · 함수를 만드는 세 가지 모양 | 15~20 | 함수 표현식, 화살표 함수, `{ }`와 `return` 줄이기, 매개변수 하나일 때, 만들기 전에 부르기, 파이썬 `def` `lambda`와 비교 |
| 4 · 변수가 보이는 범위 | 21~23 | 함수 안 변수, 블록 안 `let`, 바깥 변수를 바꾸기와 `return`으로 돌려받기 |
| 5 · 함수를 값으로 넘기기 | 24~27 | 함수도 값이에요, 함수를 인자로 넘기기, 콜백, `setTimeout` |
| 6 · 오류와 함정 | 28~32 | 빠진 `()`, 화살표 함수의 `{ }`, `NaN`, `setTimeout`에 괄호 붙이기, 이름 대소문자와 겹친 이름 |
| 실제 상황과 정리 | 33~38 | 주문 금액 함수, 할인 함수 갈아 끼우기, 진동벨, 막힐 때, 정리, 한 장 요약 |

## 핵심 개념

```
function total(price, qty = 1) {   ← 이름, 매개변수(재료 칸), 기본값
  return price * qty;              ← 결과를 돌려줘요
}

const a = total(4500, 2);          ← 인자를 넣어 부르고, 돌려받은 9000을 담아요
```

- 함수는 만들어 두는 것(정의)과 부르는 것(호출)이 따로예요. 만들기만 하면 아무 일도 안 일어나요.
- 인자는 매개변수에 순서대로 들어가요. 빼먹은 칸에는 `undefined`가 들어가고, 파이썬처럼 오류가 나지 않아요.
- `return`이 없는 함수는 `undefined`를 돌려줘요. `console.log`는 화면에 찍을 뿐 값을 돌려주지 않아요.
- 화살표 함수는 계산 한 줄이면 `{ }`와 `return`을 같이 뺄 수 있어요. `{ }`를 남기면 `return`도 꼭 적어요.
- `function` 선언은 위에서 미리 불러도 되지만, `const`에 담은 함수는 담은 줄 아래에서만 불러요.
- 함수 안이나 `{ }` 블록 안에서 `let` `const`로 만든 이름은 그 안에서만 보여요.
- 함수 이름만 적으면(괄호 없이) 함수 자체가 값으로 넘어가요. 넘겨받은 쪽이 나중에 불러요(콜백).

| 모양 | 코드 | 파이썬 |
| --- | --- | --- |
| 함수 선언 | `function total(price, qty) { return price * qty; }` | `def total(price, qty):` |
| 함수 표현식 | `const total = function (price, qty) { return price * qty; };` | 없어요 |
| 화살표 함수 | `const total = (price, qty) => price * qty;` | `total = lambda price, qty: price * qty` |

## 실습

`main.js`에 아래 코드를 하나씩 적고 저장한 뒤, Live Preview 창에서 F12를 눌러 Console을 봐요. 오른쪽의 `main.js:2`는 몇 번째 줄이 찍었는지 알려 줘요.

### 1. 가장 짧은 함수

```javascript
function sayHello() {
  console.log("어서 오세요");
  console.log("우리 카페예요");
}

sayHello();
sayHello();
```

```
어서 오세요    main.js:2
우리 카페예요    main.js:3
어서 오세요    main.js:2
우리 카페예요    main.js:3
```

### 2. 매개변수와 기본값

```javascript
function order(menu, qty = 1) {
  console.log(`${menu} ${qty}잔 주문`);
}

order("라떼");
order("라떼", 3);
```

```
라떼 1잔 주문    main.js:2
라떼 3잔 주문    main.js:2
```

`qty = 1`을 빼고 `order("라떼")`를 부르면 `라떼 undefined잔 주문`이 찍혀요.

### 3. return으로 돌려받기

```javascript
function total(price, qty) {
  return price * qty;
}

const a = total(4500, 2);
const b = total(5000, 3);
console.log(a + b);
```

```
24000    main.js:7
```

### 4. 화살표 함수

```javascript
const total = (price, qty) => {
  return price * qty;
};

const total2 = (price, qty) => price * qty;

console.log(total(4500, 2));
console.log(total2(4500, 2));
```

```
9000    main.js:7
9000    main.js:8
```

`n => n * 2`처럼 괄호 없이 적어도 저장하면 Prettier가 `(n) => n * 2`로 바꿔요. 뜻은 같아요.

### 5. 블록 안의 이름

```javascript
let total = 0;

for (let i = 1; i <= 3; i++) {
  total = total + i;
}

console.log(total);
console.log(i);
```

```
6    main.js:7
Uncaught ReferenceError: i is not defined    main.js:8
```

### 6. 함수를 넘기기

```javascript
const add = (a, b) => a + b;
const sub = (a, b) => a - b;

function calc(a, b, op) {
  return op(a, b);
}

console.log(calc(10, 4, add));
console.log(calc(10, 4, sub));
```

```
14    main.js:8
6    main.js:9
```

### 7. setTimeout으로 나중에 부르기

```javascript
console.log("주문 받았어요");

setTimeout(() => {
  console.log("라떼 나왔어요");
}, 2000);

console.log("다음 손님 받을게요");
```

```
주문 받았어요    main.js:1
다음 손님 받을게요    main.js:7
라떼 나왔어요    main.js:4
```

마지막 줄은 2초 뒤에 찍혀요. `setTimeout`은 기다리는 동안 아래 줄을 먼저 실행해요.

### 8. 실제 상황: 할인 함수 갈아 끼우기

```javascript
const noDiscount = (price) => price;
const memberDiscount = (price) => price * 0.9;
const couponDiscount = (price) => price - 2000;

function checkout(price, discount = noDiscount) {
  const pay = discount(price);
  console.log(`${price}원을 ${pay}원으로`);
}

checkout(10000);
checkout(10000, memberDiscount);
checkout(10000, couponDiscount);
```

```
10000원을 10000원으로    main.js:7
10000원을 9000원으로    main.js:7
10000원을 8000원으로    main.js:7
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `function total(price, qty) { }` | 함수 선언. 파일 어디서든 불러요 |
| `total(4500, 2)` | 함수를 불러요. 인자는 순서대로 들어가요 |
| `function order(menu, qty = 1) { }` | 빼먹은 인자에 쓸 기본값 |
| `return price * qty;` | 값을 돌려주고 함수를 바로 끝내요 |
| `const total = function (price, qty) { };` | 함수 표현식. 담은 줄 아래에서 불러요 |
| `const total = (price, qty) => price * qty;` | 화살표 함수. 한 줄이면 `{ }`와 `return`을 빼요 |
| `setTimeout(sayDone, 2000);` | 2000밀리초(2초) 뒤에 함수를 불러요 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 콘솔에 `ƒ todayMenu() { ... }`가 찍혀요 | 부를 때 `()`를 빼서 함수 자체가 찍혔어요 | `todayMenu()`처럼 괄호를 붙여요 |
| `undefined` | `return`이 없거나, 화살표 함수에 `{ }`를 남기고 `return`을 안 적었어요 | `return`을 적거나 `{ }`를 같이 빼요 |
| `NaN` | 인자를 빼먹어 `undefined`로 계산했어요 | 인자 개수를 맞추거나 기본값을 줘요 |
| `Uncaught ReferenceError: message is not defined` | 함수나 블록 안에서 만든 이름을 밖에서 썼어요 | 값이 밖에서 필요하면 `return`으로 돌려받아요 |
| `Uncaught ReferenceError: Total is not defined` | 대소문자가 달라요 | 만든 이름 그대로 `total`로 불러요 |
| `Uncaught ReferenceError: Cannot access 'add2' before initialization` | `const`에 담은 함수를 담기 전에 불렀어요 | 부르는 줄을 담은 줄 아래로 옮겨요 |
| `Uncaught SyntaxError: Identifier 'price' has already been declared` | 함수 이름과 같은 이름의 변수를 또 만들었어요 | 결과 변수에 `menuPrice`처럼 다른 이름을 붙여요 |
| `setTimeout`이 기다리지 않고 바로 찍혀요 | `setTimeout(sayDone(), 2000)`처럼 괄호를 붙여 넘겼어요 | `setTimeout(sayDone, 2000)`으로 이름만 넘겨요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py           이 챕터의 장 생성
  demo.js          samples/*.js를 main.js로 Chromium에서 실행하고 콘솔 출력을 out/console.json에 저장
  samples/         슬라이드 코드 원본 (Prettier 3로 정리한 모양), py/는 파이썬 비교 코드
  out/             demo.log, console.json, python.log (실제 실행 결과)
js-functions-slides.html   배포용 HTML
js-functions-slides.pdf    슬라이드 PDF
```

- 콘솔 출력은 Playwright Chromium(158)에서 실제로 실행한 값이에요. Console 창 모양은 Chrome 개발자 도구를 본떠 그렸어요.
- 파이썬 오류(`TypeError ... missing 1 required positional argument`, `NameError`, `UnboundLocalError`)는 `samples/py/`를 실제로 실행한 결과예요.
- 블록 범위와 `ReferenceError`는 69에서 처음 다뤄요. 68은 `let i`를 "반복 안에서만 쓰는 이름"이라고만 적었어요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
NODE_PATH=$(npm root -g) node tools/demo.js > tools/out/demo.log
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-functions-slides.html
node ../tools/export.js slides js-functions-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 61 · CSS 2: 박스 모델로 여백과 테두리 주기](../61-css-box-model) · [커리큘럼](../README.md)

<!-- /curriculum:nav -->
