# 76 · JS 11: 예외 처리 (try, catch, finally, throw)

> 72에서 만든 장바구니와 설정 파일은 파일이 깨지거나 없으면 오류 한 번에 프로그램이 통째로 멈춰요. 이번에는 실패할 수 있는 줄을 `try`로 감싸고, 실패하면 `catch`에서 다른 길로 가게 해요. `finally`로 꼭 할 마무리를 한 곳에 적고, 잘못된 값이 들어오면 `throw new Error()`로 직접 오류를 내요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/76-js-try-catch/js-try-catch-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/76-js-try-catch/js-try-catch-slides.pdf) | [75 · JS 10: 이벤트로 버튼에 반응하기](../75-js-events) | [77 · JS 12: 펼치기 2와 값이 없을 때 (?., ??)](../77-js-spread-nullish) |

<!-- /curriculum:top -->

## 학습 목표

- 오류가 나면 그 아래 줄이 하나도 실행되지 않고 프로그램이 멈춘다는 것을 실제 화면으로 말할 수 있어요.
- 미리 물을 수 있는 것은 `if`로, 해 봐야 아는 것(JSON이 맞는지 등)은 `try`로 다룬다는 것을 구별해요.
- `try { } catch (error) { }`로 실패해도 다음 줄로 이어 가게 만들 수 있어요.
- `error.name`과 `error.message`로 무슨 오류인지 꺼내 볼 수 있어요.
- `finally { }`가 성공해도 실패해도, `return`으로 함수가 끝나도 실행된다는 것을 알아요.
- `throw new Error("설명")`으로 잘못된 값을 막고, 부른 곳의 `catch`에서 받을 수 있어요.
- `try`를 반복 안에 둘지 밖에 둘지 고를 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 72의 `JSON.parse`, `require("fs")`, `fs.readFileSync`, `fs.writeFileSync`, `fs.existsSync`와 `config.json`, `cart.json`을 이어서 써요.
- 66의 오류 읽는 순서(맨 위 `파일:줄 번호`, `^` 위치, 오류 종류 줄), 67의 `if`, 69의 함수와 `return`, 블록 범위, 70의 객체와 `in`, 71의 구조 분해를 이어서 써요.
- 일부러 깨진 `config.json`이 필요해요. 1파트 첫 장에서 직접 만들어요(아래 실습 1).

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 깨진 `config.json` |
| 1 · 오류가 나면 멈춰요 | 4~7 | 깨진 설정 파일 하나에 프로그램이 멈추는 장면, `if`로는 못 묻는 것, 큰 그림, 가장 짧은 `try`와 `catch` |
| 2 · try와 catch 하나씩 | 8~13 | 실행되는 줄과 건너뛰는 줄, `error.name`과 `error.message`, 오류 세 가지, `finally`, `return` 뒤의 `finally`, 반복 안과 밖의 `try` |
| 3 · throw로 직접 오류 내기 | 14~19 | 수량 0도 계산되는 함수, `new Error("설명")`, `throw`, 부른 곳의 `catch`, `return -1`과 비교, `if`와 `try` 고르기 |
| 4 · 오류와 함정 | 20~23 | `try` 안의 `const`, 오류 내용을 안 찍는 `catch`, 글자만 던진 `throw`, `try`가 못 잡는 문법 오류 |
| 5 · 실제 상황 | 24~26 | 깨진 설정 파일과 기본 설정, 장바구니 파일이 없을 때(`ENOENT`), 잘못된 주문만 빼고 받기 |
| 정리 | 27~29 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
try {
  해 볼 줄          ← 오류가 나면 그 아래 줄은 건너뛰고 catch로 가요
} catch (error) {
  실패하면 할 줄    ← 오류가 없으면 통째로 건너뛰어요
} finally {
  꼭 할 마무리      ← 성공해도 실패해도 마지막에 실행돼요 (필요할 때만)
}
다음 줄             ← 프로그램은 멈추지 않고 이어서 돌아요
```

- 오류가 `try` 밖에서 나면 그 줄에서 프로그램이 끝나요. 아래 줄은 하나도 실행되지 않아요.
- `catch (error)`의 `error`는 객체예요. `error.name`에는 오류 종류(`SyntaxError`, `TypeError`, `ReferenceError` 등), `error.message`에는 설명이 들어 있어요.
- `catch`는 오류 종류를 가리지 않고 잡아요. 그래서 안내만 찍지 말고 `error.message`를 같이 찍어 진짜 까닭을 봐요.
- `throw new Error("설명")`은 직접 오류를 내요. `return`처럼 함수가 바로 끝나고, 잡는 `catch`가 없으면 프로그램이 멈춰요.
- 미리 물을 수 있으면 `if`(수량이 1보다 작나요?), 해 봐야 알면 `try`(이 글자가 JSON 규칙에 맞나요?)예요.
- 코드 자체의 문법 오류(`}`를 빠뜨린 것 등)는 `try`가 잡지 못해요. 파일이 아예 실행되지 않아요.

## 실습

### 1. 깨진 설정 파일에 멈추는 프로그램

`js-basics` 폴더에 `config.json`을 만들고 맨 끝 쉼표를 일부러 남겨 둬요.

```json
{
  "shop": "우리 카페",
  "openHour": 9,
  "closeHour": 21,
}
```

`main.js`를 이렇게 적고 저장해요.

```javascript
const fs = require("fs");
console.log("우리 카페 프로그램을 켜요");
const text = fs.readFileSync("config.json", "utf8");
const config = JSON.parse(text);
console.log("영업 시간:", config.openHour, "~", config.closeHour);
console.log("주문을 받아요");
```

```bash
node main.js
```

```
우리 카페 프로그램을 켜요
<anonymous_script>:5
}
^

SyntaxError: Expected double-quoted property name in JSON at position 57 (line 5 column 1)
    at JSON.parse (<anonymous>)
    at Object.<anonymous> (/Users/haneul/js-basics/main.js:4:21)
    … (Node 안쪽 at 줄)

Node.js v22.23.5
```

4번 줄 `JSON.parse`에서 멈춰서 영업 시간도, 주문을 받아요도 찍히지 않아요.

### 2. 가장 짧은 try와 catch

```javascript
const text = '{"shop": "우리 카페",}';
try {
  const config = JSON.parse(text);
  console.log("가게 이름:", config.shop);
} catch (error) {
  console.log("설정이 깨져서 건너뛰어요");
}
console.log("주문을 받아요");
```

```
설정이 깨져서 건너뛰어요
주문을 받아요
```

### 3. finally

```javascript
function loadMenu(text) {
  try {
    const menu = JSON.parse(text);
    console.log("메뉴:", menu.name);
  } catch (error) {
    console.log("못 읽었어요:", error.message);
  } finally {
    console.log("읽기 끝");
  }
}
loadMenu('{"name": "라떼"}');
loadMenu("");
```

```
메뉴: 라떼
읽기 끝
못 읽었어요: Unexpected end of JSON input
읽기 끝
```

### 4. throw로 던지고 부른 곳에서 잡기

```javascript
function orderPrice(price, qty) {
  if (qty < 1) {
    throw new Error("수량은 1 이상이어야 해요");
  }
  console.log("계산해요");
  return price * qty;
}
try {
  const total = orderPrice(5000, 0);
  console.log("합계:", total);
} catch (error) {
  console.log("주문 실패:", error.message);
}
console.log("다음 주문");
```

```
주문 실패: 수량은 1 이상이어야 해요
다음 주문
```

`try`와 `catch`를 빼고 `console.log(orderPrice(5000, 0));`만 치면 `Error: 수량은 1 이상이어야 해요`가 나오고 프로그램이 멈춰요.

### 5. 깨진 설정 파일은 기본 설정으로

실습 1의 깨진 `config.json`을 그대로 두고 실행해요.

```javascript
const fs = require("fs");
let config = { shop: "우리 카페", openHour: 9, closeHour: 21 };
try {
  const text = fs.readFileSync("config.json", "utf8");
  config = JSON.parse(text);
} catch (error) {
  console.log("설정을 못 읽어서 기본 설정으로 켜요");
  console.log("까닭:", error.message);
}
console.log(`${config.shop} ${config.openHour}시 ~ ${config.closeHour}시`);
console.log("주문을 받아요");
```

```
설정을 못 읽어서 기본 설정으로 켜요
까닭: Expected double-quoted property name in JSON at position 57 (line 5 column 1)
우리 카페 9시 ~ 21시
주문을 받아요
```

### 6. 장바구니 파일이 없을 때

`cart.json`이 없는 상태에서 두 번 실행해요. 남아 있으면 VS Code 파일 목록에서 지우고 시작해요.

```javascript
const fs = require("fs");
let cart = [];
try {
  cart = JSON.parse(fs.readFileSync("cart.json", "utf8"));
  console.log("장바구니를 이어서 써요");
} catch (error) {
  console.log("새 장바구니로 시작해요");
  console.log(error.message);
}
cart.push({ name: "라떼", qty: 1 });
fs.writeFileSync("cart.json", JSON.stringify(cart, null, 2));
console.log(`담은 메뉴 ${cart.length}개`);
```

```bash
node main.js
node main.js
```

```
새 장바구니로 시작해요
ENOENT: no such file or directory, open 'cart.json'
담은 메뉴 1개
```

```
장바구니를 이어서 써요
담은 메뉴 2개
```

### 7. 잘못된 주문만 빼고 받기

```javascript
const prices = { 아메리카노: 4500, 라떼: 5000 };
function orderPrice(name, qty) {
  if (!(name in prices)) {
    throw new Error(`${name}는 메뉴에 없어요`);
  }
  if (qty < 1) {
    throw new Error(`${name} 수량은 1 이상이어야 해요`);
  }
  return prices[name] * qty;
}
const orders = [
  ["라떼", 2],
  ["모카", 1],
  ["라떼", 0],
  ["아메리카노", 3],
];
let total = 0;
for (const [name, qty] of orders) {
  try {
    total += orderPrice(name, qty);
    console.log("받았어요:", name, qty);
  } catch (error) {
    console.log("못 받았어요:", error.message);
  }
}
console.log("합계:", total);
```

```
받았어요: 라떼 2
못 받았어요: 모카는 메뉴에 없어요
못 받았어요: 라떼 수량은 1 이상이어야 해요
받았어요: 아메리카노 3
합계: 23500
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `try { } catch (error) { }` | 실패할 수 있는 줄을 해 보고, 실패하면 catch로 가요 |
| `error.message` | 무엇이 틀렸는지 설명을 꺼내요 |
| `error.name` | 오류 종류(`SyntaxError` 등)를 꺼내요 |
| `finally { }` | 성공해도 실패해도 마지막에 꼭 실행해요 |
| `new Error("설명")` | 설명을 담은 오류 객체를 만들어요 |
| `throw new Error("설명")` | 오류를 던져요. 잡지 않으면 프로그램이 멈춰요 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 오류 한 번에 프로그램이 끝나요 | 실패할 수 있는 줄이 `try` 밖에 있어요 | `try { } catch (error) { }`로 감싸요 |
| `ReferenceError: cart is not defined` | `try` 안에서 만든 `const`를 밖에서 썼어요 | `try` 앞에 `let cart = [];`로 만들어 두고 `try` 안에서는 값만 넣어요 |
| catch가 엉뚱한 까닭만 찍어요 | 안내만 찍고 오류 내용을 안 찍었어요 | `error.message`를 같이 찍어요 |
| `주문 실패: undefined` | `throw "글자"`처럼 글자만 던졌어요 | `throw new Error("설명")`으로 던져요 |
| `SyntaxError: Unexpected token 'catch'` | `try`의 `}`를 안 닫았어요. 문법 오류라 `try`가 못 잡아요 | `} catch (error) {`로 고쳐요 |
| 반복이 중간에 통째로 끝나요 | `try`가 반복 전체를 감쌌어요 | `try`를 반복 안으로 옮겨요 |
| `ENOENT: no such file or directory` | 파일이 아직 없어요 | `catch`에서 빈 값으로 시작해요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json                슬라이드 순서와 파트 구분
  *.html                   한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py                   이 챕터의 장 생성 (gen_base.py, gen_slides1~5.py를 이어 붙인 파일)
  demo.js                  snippets/*.js를 Prettier로 정리하고 실제 node main.js로 실행
  capture.cjs              console.log 한 번마다 출력 위치를 기록
  snippets/                장에 나오는 코드 25개
  files/                   코드가 시작할 때 폴더에 둘 .json (깨진 config.json 포함)
  out/node.json            실행 결과 (터미널 색 포함)
js-try-catch-slides.html   배포용 HTML
js-try-catch-slides.pdf    슬라이드 PDF
```

- 터미널 출력은 `tools/demo.js`가 코드를 `/Users/haneul/js-basics/main.js`로 옮겨 Node.js v22.23.5에서 `node main.js`로 실제로 실행한 값이에요. `cart.json` 장은 두 번 실행해요.
- 오류 아래 Node 안쪽 `at` 줄(`node:internal`)은 슬라이드에서 "… Node 안쪽 기록 7줄"처럼 한 줄로 줄였어요.
- 일부러 깨진 `config.json`은 Prettier가 끝 쉼표를 지우지 않도록 정리하지 않고 그대로 써요.
- 파이썬 `try`/`except`는 아직 배우지 않아서 비교하지 않아요.
- "왜 이렇게 쓰나요?" 상자는 새 문법이 처음 나오는 여섯 장(가장 짧은 try, error 객체, finally, new Error, throw, return과 비교)에 장 맨 아래 왼쪽 같은 자리로 둬요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/build_player.js slides js-try-catch-slides.html
node ../tools/export.js slides js-try-catch-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 75 · JS 10: 이벤트로 버튼에 반응하기](../75-js-events) · [커리큘럼](../README.md) · [다음: 77 · JS 12: 펼치기 2와 값이 없을 때 (?., ??) →](../77-js-spread-nullish)

<!-- /curriculum:nav -->
