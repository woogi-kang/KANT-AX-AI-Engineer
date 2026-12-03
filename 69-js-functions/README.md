# 69 · JS 4: 함수

> 같은 계산을 여러 번 적지 않도록 함수로 묶어요. 66에서 만든 `~/js-basics`의 `main.js`를 이어서 쓰고, 결과는 VS Code 터미널에서 `node main.js`로 봐요. 함수 선언, 함수 표현식, 화살표 함수 세 모양과 매개변수, 기본값, `return`, 호이스팅, 변수가 보이는 범위, 함수를 값으로 넘기기까지 파이썬 19~21과 나란히 놓고 봐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/69-js-functions/js-functions-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/69-js-functions/js-functions-slides.pdf) | [68 · JS 3: 반복문 (for, while, break, continue)](../68-js-loops) | [70 · JS 5: 배열과 객체로 값 묶어 쓰기](../70-js-arrays-objects) |

<!-- /curriculum:top -->

## 학습 목표

- `function 이름() { }`으로 함수를 만들고 `이름()`으로 부를 수 있어요.
- 매개변수와 인자가 순서대로 짝을 짓는 것, 인자를 빼먹으면 `undefined`가 들어가는 것을 터미널 출력으로 확인할 수 있어요.
- 기본값(`qty = 1`)으로 빼먹은 인자를 막을 수 있어요.
- `return`으로 값을 돌려받아 변수에 담고, `console.log`와의 차이를 말할 수 있어요.
- 같은 함수를 함수 선언, 함수 표현식, 화살표 함수 세 모양으로 쓰고, 화살표 함수의 `{ }`와 `return`을 줄일 수 있어요.
- 함수 선언은 만들기 전에 불러도 되고 `let` `const`는 안 되는 이유(호이스팅, 임시 사각지대)를 설명하고, 오류 메시지를 읽을 수 있어요.
- 함수 안과 `{ }` 블록 안에서 만든 변수는 밖에서 안 보인다는 것(`ReferenceError`)을 설명할 수 있어요.
- 함수를 다른 함수에 넘겨(콜백) `setTimeout`과 할인 계산에 쓸 수 있어요.

## 시작하기 전에

- 66에서 설치한 Node.js 22와 `~/js-basics/main.js`, VS Code 터미널(Terminal > New Terminal)을 그대로 써요. `node -v`로 버전이 나오는지 먼저 봐요.
- 66의 `let` `const`, 템플릿 문자열(`` `${menu} ${qty}잔` ``), 67의 연산과 `if`, 68의 `for` 반복을 이어서 써요.
- 파이썬 19~20(함수, 기본값, 지역 변수), 21(`lambda`, 함수를 값처럼 넘기기)과 비교해요. 파이썬 코드는 읽기만 해요.
- 배열과 객체, `map` `filter`는 다음 70에서 배워요. 69 예제에는 넣지 않았어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더의 `main.js` |
| 1 · 왜 필요한가와 첫 함수 | 4~7 | 같은 계산을 세 번 적는 코드, 함수 그림(재료, 계산, 결과), 가장 짧은 함수, 함수 한 개의 부품 이름 |
| 2 · 매개변수와 return | 8~14 | 부르면 안으로 들어갔다 돌아오는 순서, 매개변수와 인자, 인자 개수가 다를 때, 기본값, `return`, `console.log`와 `return`의 차이, `return`을 만나면 바로 끝 |
| 3 · 함수를 만드는 모양과 호이스팅 | 15~22 | 함수 표현식, 화살표 함수, `{ }`와 `return` 줄이기, 파이썬 `def` `lambda`와 비교, 만들기 전에 부르기, 실행 전에 이름을 적어 두는 호이스팅, `var`와 `let` `const`(임시 사각지대), 함수 안에서 늦게 쓰는 const |
| 4 · 변수가 보이는 범위 | 23~25 | 함수 안 변수, 블록 안 `let`, 바깥 변수를 바꾸기와 `return`으로 돌려받기 |
| 5 · 함수를 값으로 넘기기 | 26~29 | 함수도 값이에요, 함수를 인자로 넘기기, 콜백, `setTimeout` |
| 6 · 오류와 함정 | 30~34 | 빠진 `()`, 화살표 함수의 `{ }`, `NaN`, `setTimeout`에 괄호 붙이기, 이름 대소문자와 겹친 이름 |
| 실제 상황과 정리 | 35~40 | 주문 금액 함수, 할인 함수 갈아 끼우기, 진동벨, 막힐 때, 정리, 한 장 요약 |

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
- 자바스크립트는 실행 전에 이름을 먼저 적어 둬요(호이스팅). `function` 선언은 함수 전체가 적혀 있어서 위에서 불러도 되고, `const`에 담은 함수는 담은 줄이 올 때까지 쓸 수 없어요(`Cannot access ... before initialization`).
- 옛 코드의 `var`는 값을 담기 전에 읽으면 오류 없이 `undefined`가 나와요. 수업 코드는 `let`과 `const`만 써요.
- 함수 안의 코드는 부를 때 실행되니, 함수 안에서 쓰는 `const`는 부르는 시점에 만들어져 있으면 돼요.
- 함수 안이나 `{ }` 블록 안에서 `let` `const`로 만든 이름은 그 안에서만 보여요.
- 함수 이름만 적으면(괄호 없이) 함수 자체가 값으로 넘어가요. 넘겨받은 쪽이 나중에 불러요(콜백).

| 모양 | 코드 | 파이썬 |
| --- | --- | --- |
| 함수 선언 | `function total(price, qty) { return price * qty; }` | `def total(price, qty):` |
| 함수 표현식 | `const total = function (price, qty) { return price * qty; };` | 없어요 |
| 화살표 함수 | `const total = (price, qty) => price * qty;` | `total = lambda price, qty: price * qty` |

## 실습

`main.js`에 아래 코드를 하나씩 적고 저장한 뒤, VS Code 터미널에서 `node main.js`를 쳐요. 위 화살표 키를 누르면 지난 명령이 다시 나와요.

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
어서 오세요
우리 카페예요
어서 오세요
우리 카페예요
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
라떼 1잔 주문
라떼 3잔 주문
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
24000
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
9000
9000
```

`n => n * 2`처럼 괄호 없이 적어도 저장하면 Prettier가 `(n) => n * 2`로 바꿔요. 뜻은 같아요.

### 5. 만들기 전에 쓰면 (호이스팅)

먼저 함수 선언은 아래에 있어도 위에서 불러져요.

```javascript
console.log(menu());

function menu() {
  return "아메리카노";
}
```

```
아메리카노
```

같은 일을 `let`으로 해 봐요. 값을 담는 줄보다 위에서 읽으면 오류가 나요.

```javascript
console.log(coffee);
let coffee = "라떼";
console.log(coffee);
```

```
/Users/haneul/js-basics/main.js:1
console.log(coffee);
            ^

ReferenceError: Cannot access 'coffee' before initialization
```

함수 안에서 아래의 `const`를 쓰는 경우는 부르는 줄이 어디냐에 따라 달라요. 부르는 줄을 맨 아래로 내리면 돼요.

```javascript
const showMenu = () => {
  console.log(getPrice());
};
const getPrice = () => 5000;
showMenu();
```

```
5000
```

`showMenu();`를 `const getPrice` 줄보다 위로 올리면 `ReferenceError: Cannot access 'getPrice' before initialization`이 나요.

### 6. 블록 안의 이름

```javascript
let total = 0;

for (let i = 1; i <= 3; i++) {
  total = total + i;
}

console.log(total);
console.log(i);
```

```
6
/Users/haneul/js-basics/main.js:8
console.log(i);
            ^

ReferenceError: i is not defined
```

### 7. 함수를 넘기기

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
14
6
```

### 8. setTimeout으로 나중에 부르기

```javascript
console.log("주문 받았어요");

setTimeout(() => {
  console.log("라떼 나왔어요");
}, 2000);

console.log("다음 손님 받을게요");
```

```
주문 받았어요
다음 손님 받을게요
라떼 나왔어요
```

마지막 줄은 2초 뒤에 찍혀요. `setTimeout`은 기다리는 동안 아래 줄을 먼저 실행해요.

### 9. 실제 상황: 할인 함수 갈아 끼우기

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
10000원을 10000원으로
10000원을 9000원으로
10000원을 8000원으로
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `function total(price, qty) { }` | 함수 선언. 파일 어디서든 불러요(호이스팅) |
| `total(4500, 2)` | 함수를 불러요. 인자는 순서대로 들어가요 |
| `function order(menu, qty = 1) { }` | 빼먹은 인자에 쓸 기본값 |
| `return price * qty;` | 값을 돌려주고 함수를 바로 끝내요 |
| `const total = function (price, qty) { };` | 함수 표현식. 담은 줄 아래에서 불러요 |
| `const total = (price, qty) => price * qty;` | 화살표 함수. 한 줄이면 `{ }`와 `return`을 빼요 |
| `setTimeout(sayDone, 2000);` | 2000밀리초(2초) 뒤에 함수를 불러요 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 터미널에 `[Function: todayMenu]`가 찍혀요 | 부를 때 `()`를 빼서 함수 자체가 찍혔어요 | `todayMenu()`처럼 괄호를 붙여요 |
| `undefined` | `return`이 없거나, 화살표 함수에 `{ }`를 남기고 `return`을 안 적었어요 | `return`을 적거나 `{ }`를 같이 빼요 |
| `NaN` | 인자를 빼먹어 `undefined`로 계산했어요 | 인자 개수를 맞추거나 기본값을 줘요 |
| `ReferenceError: message is not defined` | 함수나 블록 안에서 만든 이름을 밖에서 썼어요 | 값이 밖에서 필요하면 `return`으로 돌려받아요 |
| `ReferenceError: Total is not defined` | 대소문자가 달라요 | 만든 이름 그대로 `total`로 불러요 |
| `ReferenceError: Cannot access 'add2' before initialization` | `let` `const`나 `const`에 담은 함수를 만들기 전에 썼어요(임시 사각지대) | 만드는 줄을 쓰는 줄보다 위로 옮기거나 부르는 줄을 아래로 내려요 |
| 값 대신 `undefined`가 찍혀요 (옛 코드의 `var`) | `var` 변수를 값을 담기 전에 읽었어요 | 값을 담는 줄 아래에서 읽고, 새 코드는 `let` `const`를 써요 |
| `SyntaxError: Identifier 'price' has already been declared` | 함수 이름과 같은 이름의 변수를 또 만들었어요 | 결과 변수에 `menuPrice`처럼 다른 이름을 붙여요 |
| `TypeError [ERR_INVALID_ARG_TYPE]: The "callback" argument must be of type function. Received undefined` | `setTimeout(sayDone(), 2000)`처럼 괄호를 붙여 넘겨서 함수가 바로 불리고 `undefined`가 넘어갔어요 | `setTimeout(sayDone, 2000)`으로 이름만 넘겨요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py           이 챕터의 장 생성
  demo.js          samples/*.js를 main.js로 옮겨 node main.js로 실행하고 터미널 출력을 out/console.json에 저장
  samples/         슬라이드 코드 원본 (Prettier 3로 정리한 모양), py/는 파이썬 비교 코드
  out/             demo.log, console.json, python.log (실제 실행 결과)
js-functions-slides.html   배포용 HTML
js-functions-slides.pdf    슬라이드 PDF
```

- 터미널 출력은 실제 Node.js 22(v22.23.5)에서 `node main.js`로 실행한 값이에요(`FORCE_COLOR=1`로 터미널 색까지 옮겨요). 터미널 창 모양은 VS Code를 본떠 그렸어요. 오류 아래의 `at` 줄과 마지막 `Node.js` 버전 줄은 장에서 줄였어요. 경로는 Mac 예시(`/Users/haneul/js-basics`)라서 `demo.js`를 돌리려면 그 폴더가 있어야 해요.
- 파이썬 오류(`TypeError ... missing 1 required positional argument`, `NameError`, `UnboundLocalError`)는 `samples/py/`를 실제로 실행한 결과예요.
- 호이스팅 4장은 `samples/hoist-*.js`를 실행한 출력이에요. `var`는 옛 코드를 읽는 법으로만 보여 줘요.
- 블록 범위와 `ReferenceError`는 69에서 처음 다뤄요. 68은 `let i`를 "반복 안에서만 쓰는 이름"이라고만 적었어요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js > tools/out/demo.log
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-functions-slides.html
node ../tools/export.js slides js-functions-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 68 · JS 3: 반복문 (for, while, break, continue)](../68-js-loops) · [커리큘럼](../README.md) · [다음: 70 · JS 5: 배열과 객체로 값 묶어 쓰기 →](../70-js-arrays-objects)

<!-- /curriculum:nav -->
