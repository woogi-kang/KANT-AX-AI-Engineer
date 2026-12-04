# 78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로

> 69에서 `setTimeout`에 함수를 넘기면 기다리는 동안 아래 줄이 먼저 실행된다는 것을 봤어요. 그런데 커피가 나오기도 전에 "받아 가세요"가 찍히거나, 순서를 맞추려고 콜백을 겹겹이 넣으면 코드가 오른쪽으로 깊어져요. 이번에는 기다리는 일을 진동벨처럼 돌려주는 `Promise`, 결과를 받는 `then` `catch` `finally`, 그리고 위에서 아래로 읽히게 쓰는 `async`와 `await`를 배워요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/78-js-async/js-async-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/78-js-async/js-async-slides.pdf) | [77 · JS 12: 펼치기 2와 값이 없을 때 (?., ??)](../77-js-spread-nullish) | [79 · JS 14: 클래스로 객체 찍어 내기](../79-js-classes) |

<!-- /curriculum:top -->

## 학습 목표

- 동기(한 줄이 끝나야 다음 줄)와 비동기(맡겨 두고 다음 줄로)의 차이를 카페 주문으로 말할 수 있어요.
- `setTimeout`을 섞은 코드에서 어떤 줄이 먼저 찍히는지 읽을 수 있어요. 맡겨 둔 일은 끝나는 순서로 와요.
- `setTimeout` 안에서 `return`한 값은 받을 수 없다는 것과, 그래서 `Promise`가 필요하다는 것을 알아요.
- `new Promise((resolve, reject) => ...)`로 진동벨을 만들고 `then` `catch` `finally`로 성공, 실패, 마무리를 받을 수 있어요.
- `async` 함수 안에서 `await`로 결과를 기다리고, 실패는 `try` `catch` `finally`로 받을 수 있어요.
- 서로 기다릴 필요 없는 일은 `Promise.all`로 같이 기다려 시간을 줄일 수 있어요.
- `[object Promise]`, `await is only valid in async functions`, 처리하지 않은 실패로 꺼지는 오류를 읽고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 이번 예제는 몇 초씩 기다려요. 출력이 바로 다 나오지 않고 한 줄씩 늦게 찍히니, `$`가 다시 나올 때까지 기다려요.
- 69의 화살표 함수, 콜백, `setTimeout`, 70의 객체 배열과 `for...of`, 71의 구조 분해 `const [a, b] = ...`, 72의 템플릿 문자열을 이어서 써요.
- `try` `catch` `finally`와 `throw new Error()`는 76(예외 처리)에서 자세히 다뤄요. 이 챕터는 그 모양을 `await`와 같이 써요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 실행하는 법 |
| 1 · 기다리는 일이 끼면 | 4~7 | 커피 한 잔에 손님이 다 멈추는 동기 코드, `setTimeout`으로 바꾸니 순서가 꼬이는 코드, 콜백 피라미드, 큰 그림 |
| 2 · 비동기 순서 읽기 | 8~10 | `setTimeout(..., 0)`도 나중인 까닭, 끝나는 순서로 오는 진동벨, `setTimeout` 안의 `return`이 사라지는 것 |
| 3 · Promise | 11~16 | 진동벨 세 상태, `new Promise`와 `resolve`, `then`, `reject`와 `catch`, `finally`, `then`을 이어서 순서 맞추기 |
| 4 · async와 await | 17~22 | 가장 짧은 `await`, `async` 함수는 Promise를 돌려줘요, 기다리는 동안 무엇이 멈추나, `then`과 나란히 보기, `try` `catch` `finally`, `Promise.all` |
| 5 · 오류와 함정 | 23~26 | `await`를 빼먹은 `[object Promise]`, `async` 없는 `await`, 받지 않은 실패로 꺼지는 프로그램, `await` 없는 `try` |
| 6 · 실제 상황 | 27~29 | 주문 접수에서 진동벨까지, 실패한 주문만 빼고 계속 받기, 단체 주문 한 번에 내보내기 |
| 정리 | 30~32 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
동기     주문 받기 ── 라떼 만들기(3초, 그동안 아무것도 못 해요) ── 다음 손님
비동기   주문 받기 ── 진동벨 건네기 ── 다음 손님 ── … ── 벨이 울리면 커피 받기

new Promise  ─▶ 기다리는 중(pending)
                 ├─ resolve(값)  ─▶ 성공 ─▶ .then(값 => ...)     / await가 값을 돌려줘요
                 └─ reject(오류) ─▶ 실패 ─▶ .catch(오류 => ...)  / try 안의 await가 catch로 보내요
                 어느 쪽이든   ─▶ .finally(() => ...)             / finally
```

- 동기는 한 줄이 끝나야 다음 줄로 가요. 비동기는 오래 걸리는 일을 맡겨 두고 다음 줄로 가요. 맡겨 둔 일은 지금 줄이 다 끝난 뒤, 끝나는 순서대로 돌아와요.
- `Promise`는 진동벨이에요. 지금은 값이 없지만 나중에 성공(값)이나 실패(오류)를 알려 줘요. Node는 기다리는 중인 Promise를 `Promise { <pending> }`로 보여 줘요.
- `then`은 성공한 값을, `catch`는 실패를, `finally`는 어느 쪽이든 마지막에 할 일을 받아요. `then`을 이어 쓰면 앞 일이 끝난 뒤 다음 일이 시작해요.
- `await`는 Promise가 끝날 때까지 그 `async` 함수 안에서만 기다리고 값을 꺼내 줘요. 함수 밖의 아래 줄은 먼저 실행돼요.
- `async` 함수는 늘 Promise를 돌려줘요. `return "라떼"`도 `Promise { '라떼' }`가 돼요.
- 서로 기다릴 필요 없는 일은 `await Promise.all([...])`로 같이 시작하면 가장 오래 걸리는 일만큼만 기다려요.

## 실습

`main.js` 내용을 아래 코드로 바꾸고 저장한 뒤 터미널에서 실행해요. 출력은 Node.js v22.23.5로 실제로 실행한 결과예요. 줄 앞의 `[2.0]`처럼 적은 숫자는 실행하고 몇 초 뒤에 찍혔는지 보여 주려고 붙였어요. 터미널에는 나오지 않아요.

```bash
cd ~/js-basics
node main.js
```

### 1. 맡겨 둔 일은 나중에

```javascript
console.log("A 주문 받기");

setTimeout(() => {
  console.log("B 진동벨 울리기");
}, 0);

console.log("C 다음 손님 받기");
```

```
A 주문 받기
C 다음 손님 받기
B 진동벨 울리기
```

0밀리초를 기다려도 `setTimeout`에 맡긴 함수는 지금 줄이 다 끝난 뒤에 실행돼요.

### 2. setTimeout 안의 return은 받을 수 없어요

```javascript
function brew(menu) {
  setTimeout(() => {
    return `${menu} 완성`;
  }, 2000);
}

const coffee = brew("라떼");
console.log("받은 커피:", coffee);
```

```
[0.0] 받은 커피: undefined
```

`return`은 `setTimeout`에 넘긴 화살표 함수에서 돌려준 값이라 `brew`는 아무것도 돌려주지 않아요. 나중에 나올 값을 돌려주려면 Promise를 돌려줘요.

### 3. Promise로 진동벨 만들기

```javascript
function makeCoffee(menu) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(`${menu} 완성`);
    }, 2000);
  });
}

const bell = makeCoffee("라떼");
console.log(bell);

setTimeout(() => {
  console.log(bell);
}, 3000);
```

```
[0.0] Promise { <pending> }
[3.0] Promise { '라떼 완성' }
```

### 4. then으로 받기

`makeCoffee` 함수는 3번과 같아요. 아래 줄만 바꿔요.

```javascript
makeCoffee("라떼").then((coffee) => {
  console.log(coffee, "받아 가세요");
});
console.log("다음 손님 받을게요");
```

```
[0.0] 다음 손님 받을게요
[2.0] 라떼 완성 받아 가세요
```

### 5. reject와 catch, finally

```javascript
function makeCoffee(menu) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (menu === "딸기라떼") {
        reject(new Error(`${menu} 재료가 떨어졌어요`));
      } else {
        resolve(`${menu} 완성`);
      }
    }, 2000);
  });
}

makeCoffee("라떼")
  .then((coffee) => console.log(coffee, "받아 가세요"))
  .catch((error) => console.log("실패:", error.message))
  .finally(() => console.log("12번 진동벨 반납"));

makeCoffee("딸기라떼")
  .then((coffee) => console.log(coffee, "받아 가세요"))
  .catch((error) => console.log("실패:", error.message))
  .finally(() => console.log("13번 진동벨 반납"));
```

```
[2.0] 라떼 완성 받아 가세요
[2.0] 12번 진동벨 반납
[2.0] 실패: 딸기라떼 재료가 떨어졌어요
[2.0] 13번 진동벨 반납
```

실패하면 `then`은 건너뛰고 `catch`로 가요. `finally`는 둘 다에서 실행돼요.

### 6. then을 이어서 순서 맞추기

```javascript
function step(seconds, text) {
  return new Promise((resolve) => {
    setTimeout(() => {
      console.log(text);
      resolve();
    }, seconds * 1000);
  });
}

step(1, "라떼 주문 접수")
  .then(() => step(2, "라떼 제조 완료"))
  .then(() => step(1, "12번 진동벨이 울려요"))
  .then(() => console.log("픽업 완료"));
```

```
[1.0] 라떼 주문 접수
[3.0] 라떼 제조 완료
[4.0] 12번 진동벨이 울려요
[4.0] 픽업 완료
```

### 7. async와 await

`makeCoffee` 함수는 3번과 같아요.

```javascript
async function order() {
  console.log("라떼 주문했어요");
  const coffee = await makeCoffee("라떼");
  console.log(coffee, "받아 가세요");
}

order();
console.log("다음 손님 받을게요");
```

```
[0.0] 라떼 주문했어요
[0.0] 다음 손님 받을게요
[2.0] 라떼 완성 받아 가세요
```

`await`에서 멈추는 곳은 `order` 함수 안뿐이에요. 그동안 아래 줄 "다음 손님 받을게요"가 먼저 찍혀요.

### 8. await와 try, catch, finally

`makeCoffee` 함수는 5번과 같아요.

```javascript
async function order(menu) {
  try {
    const coffee = await makeCoffee(menu);
    console.log(coffee, "받아 가세요");
  } catch (error) {
    console.log("실패:", error.message);
  } finally {
    console.log("진동벨 반납");
  }
}

order("딸기라떼");
```

```
[2.0] 실패: 딸기라떼 재료가 떨어졌어요
[2.0] 진동벨 반납
```

### 9. 한 잔씩과 동시에 (Promise.all)

`makeCoffee` 함수는 3번과 같아요.

```javascript
async function main() {
  const a = await makeCoffee("라떼");
  const b = await makeCoffee("아메리카노");
  console.log("한 잔씩:", a, b);

  const [c, d] = await Promise.all([
    makeCoffee("라떼"),
    makeCoffee("아메리카노"),
  ]);
  console.log("동시에:", c, d);
}

main();
```

```
[4.0] 한 잔씩: 라떼 완성 아메리카노 완성
[6.0] 동시에: 라떼 완성 아메리카노 완성
```

한 잔씩은 2초 + 2초로 4초, 동시에는 그 뒤 2초만 더 걸려서 6초에 찍혀요.

### 10. 실패한 주문만 빼고 계속 받기

`makeCoffee` 함수는 5번과 같아요.

```javascript
const orders = [
  { bell: 12, menu: "라떼" },
  { bell: 13, menu: "딸기라떼" },
  { bell: 14, menu: "아메리카노" },
];

async function run() {
  for (const order of orders) {
    try {
      const coffee = await makeCoffee(order.menu);
      console.log(`${order.bell}번: ${coffee}`);
    } catch (error) {
      console.log(`${order.bell}번: ${error.message}. 다른 메뉴를 골라 주세요`);
    } finally {
      console.log(`${order.bell}번 진동벨 반납`);
    }
  }
  console.log("오늘 주문 끝");
}

run();
```

```
[2.0] 12번: 라떼 완성
[2.0] 12번 진동벨 반납
[4.0] 13번: 딸기라떼 재료가 떨어졌어요. 다른 메뉴를 골라 주세요
[4.0] 13번 진동벨 반납
[6.0] 14번: 아메리카노 완성
[6.0] 14번 진동벨 반납
[6.0] 오늘 주문 끝
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `setTimeout(() => { ... }, 2000);` | 2초 뒤에 할 일을 맡기고 바로 다음 줄로 |
| `new Promise((resolve, reject) => { ... })` | 나중에 결과를 알려 줄 진동벨 만들기 |
| `resolve(값)` | 성공을 알리고 값을 넘기기 |
| `reject(new Error("..."))` | 실패를 알리고 오류를 넘기기 |
| `bell.then((값) => ...)` | 성공한 값 받기 |
| `bell.catch((error) => ...)` | 실패 받기 (`error.message`) |
| `bell.finally(() => ...)` | 성공이든 실패든 마지막에 할 일 |
| `async function order() { }` | 안에서 `await`를 쓸 수 있는 함수 (늘 Promise를 돌려줘요) |
| `const coffee = await makeCoffee("라떼");` | Promise가 끝날 때까지 기다려 값 꺼내기 |
| `await Promise.all([a, b])` | 여러 일을 같이 기다려 결과를 배열로 받기 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| `[object Promise] 받아 가세요` | `await`를 빼서 값 대신 진동벨을 글자에 붙였어요 | Promise 앞에 `await`를 붙여요 |
| `Promise { <pending> }` | 끝나기 전의 Promise를 찍었어요 | `then`이나 `await`로 값을 받아요 |
| `SyntaxError: await is only valid in async functions and the top level bodies of modules` | `async`가 없는 함수 안에서 `await`를 썼어요 | 함수 앞에 `async`를 붙여요 |
| `Error: 딸기라떼 재료가 떨어졌어요` 뒤 `Node.js v22.23.5`로 꺼져요 | `reject`된 실패를 받는 곳이 없어요 | `.catch(...)`를 잇거나 `try` 안에서 `await`해요 |
| `try`가 있는데도 꺼져요 | `try` 안에서 `await` 없이 불렀어요 | `await makeCoffee(...)`로 고쳐요 |
| 받은 값이 `undefined`예요 | `setTimeout` 안에서 `return`했어요 | `new Promise`로 감싸고 `resolve(값)`해요 |
| 찍히는 순서가 코드 순서와 달라요 | 맡겨 둔 일은 끝나는 순서로 와요 | 순서가 필요하면 `await`나 `then`으로 이어요 |
| 너무 오래 걸려요 | 서로 기다릴 필요 없는 일을 한 잔씩 `await`했어요 | `await Promise.all([...])`로 같이 기다려요 |
| `Error: Cannot find module '/Users/haneul/main.js'` | 터미널이 `js-basics`가 아닌 폴더에 있어요 | `cd ~/js-basics` 뒤 다시 `node main.js` |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 방법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        장마다 넣은 main.js 원본 (저장 전 모양)
  demo.js          snippets를 Prettier로 저장하고 ~/js-basics에서 node main.js로 실행해요
  capture.cjs      demo.js가 불러요. console 호출마다 찍힌 시각과 출력을 나눠 적어요
  out/             Prettier가 정리한 코드와 node.json(터미널 출력, 찍힌 시각)
  gen.py           이 챕터의 장 생성
js-async-slides.html   배포용 HTML
js-async-slides.pdf    슬라이드 PDF
```

- 터미널 줄은 Node.js v22.23.5에서 `FORCE_COLOR=1`로 `node main.js`를 실제로 실행한 출력(색 포함)이고, 줄마다 붙은 초 표시는 `capture.cjs`가 잰 실제 시각이에요. 터미널 창과 VS Code 편집기는 그 결과로 그린 그림이에요. 덱의 경로 `/Users/haneul/js-basics`는 오류 줄의 경로를 수강생 화면과 비슷하게 보이려고 만든 폴더예요.
- 오류 아래 Node 안쪽 `at` 줄은 한 줄로 줄였어요. 24쪽 Prettier 메시지의 파일 경로는 `main.js`로 바꿔 적었어요.
- 앞 장에서 본 `makeCoffee` 함수는 VS Code처럼 접어 둔 모양(`function makeCoffee(menu) {⋯}`)으로 보여 주고, 긴 터미널 줄은 창 폭에서 접어 보여 줘요.
- 서버에서 데이터 받기(`fetch`)는 백엔드 수업에서 다뤄요. 이 챕터는 `setTimeout`으로 기다리는 일을 흉내 내요.
- `try` `catch` `finally`의 자세한 설명은 76(예외 처리)에 있어요. 이 챕터는 `await`와 같이 쓰는 모양만 보여 줘요.
- 66~72의 약속을 따라요. 큰따옴표와 세미콜론(Prettier), `let`과 `const`만, `alert` `prompt`는 쓰지 않아요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-async-slides.html
node ../tools/export.js slides js-async-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 77 · JS 12: 펼치기 2와 값이 없을 때 (?., ??)](../77-js-spread-nullish) · [커리큘럼](../README.md) · [다음: 79 · JS 14: 클래스로 객체 찍어 내기 →](../79-js-classes)

<!-- /curriculum:nav -->
