# 70 · JS 5: 배열과 객체로 값 묶어 쓰기

> 66부터 69까지는 변수 하나에 값 하나를 담았어요. 이번에는 우리 카페 메뉴를 번호로 꺼내는 배열에, 메뉴 하나의 이름과 가격을 이름으로 꺼내는 객체에 담아요. 파이썬의 리스트(13), 딕셔너리(15), map과 filter(21), 컴프리헨션(23)을 옆에 두고 같은 점과 다른 점을 짚어요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/70-js-arrays-objects/js-arrays-objects-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/70-js-arrays-objects/js-arrays-objects-slides.pdf) | [69 · JS 4: 함수](../69-js-functions) | [71 · JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기)](../71-js-arrays-2) |

<!-- /curriculum:top -->

## 학습 목표

- 배열을 만들고 번호(0부터)로 꺼내고, `length`로 칸 수와 마지막 칸을 구할 수 있어요.
- `push` `pop` `includes` `indexOf` `join`으로 칸을 넣고 꺼내고 찾을 수 있어요.
- `for...of`와 `forEach`로 배열을 돌고, `map`과 `filter`로 새 배열을 만들 수 있어요.
- 객체를 만들고 점과 대괄호로 꺼내고, 값을 바꾸고 더하고 지울 수 있어요.
- `in`, `Object.keys` `values` `entries`로 객체의 키와 값을 다룰 수 있어요.
- 객체가 담긴 배열(장바구니)을 `map`, `filter`, `console.table`로 다룰 수 있어요.
- 오류 없이 `undefined`가 나오는 함정 네 가지를 알아보고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요. `console.log`로 찍은 값이 터미널에 나와요.
- 저장하면 Prettier가 줄을 정리해요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요. 같은 명령은 위 화살표 키로 다시 불러요.
- 66의 `let` `const`, 템플릿 문자열, 67의 비교 연산과 `!`, `if` `else`, 68의 `for`, 69의 화살표 함수와 함수를 값으로 넘기기를 이어서 써요.
- 파이썬 비교는 13(리스트), 15(딕셔너리), 17(`if`로 세기), 21(map, filter), 23(컴프리헨션), 28(장바구니)을 다시 봐요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 `node main.js` |
| 1 · 배열 만들고 꺼내기 | 4~10 | 변수 30개가 필요한 장면, 배열과 객체 큰 그림, 가장 짧은 배열, 번호와 `length`, `const` 배열의 칸 바꾸기, `push` `pop`, `includes` `indexOf` `join` |
| 2 · 배열 돌기와 map, filter | 11~16 | 68의 `for`에서 `for...of`로, `forEach`, `map`, `filter`, 이어 쓰기, 파이썬 리스트와 비교 |
| 3 · 객체 | 17~23 | 배열 두 개로 짝 맞추기의 문제, 객체 만들고 꺼내기, 변수로 꺼내기와 없는 키, 바꾸기·더하기·지우기, `in`과 `Object.keys` `values` `entries`, 키와 값 같이 돌기, 파이썬 딕셔너리와 비교 |
| 4 · 객체가 담긴 배열 | 24~26 | 장바구니, `console.table`, 객체 배열에 `map`과 `filter` |
| 5 · 오류와 함정 | 27~30 | 없는 번호와 -1, 키 오타 뒤의 TypeError, `return` 없는 `map`, 객체를 돌려주는 화살표 함수 |
| 6 · 실제 상황 | 31~34 | 영수증과 합계, 품절 메뉴 빼기, 메뉴별 주문 수 세기, 다음 시간 맛보기(브라우저에서 버튼 카운터) |
| 정리 | 35~37 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
배열  menus = ["아메리카노", "라떼", "모카"]
        번호   0            1       2        번호로 꺼내요  menus[1]

객체  latte = { name: "라떼", price: 5000 }
        키      name          price          이름으로 꺼내요  latte.price
```

- 배열 번호는 0부터예요. 마지막 칸은 `menus[menus.length - 1]`이에요. 파이썬처럼 `menus[-1]`을 쓰면 오류 없이 `undefined`가 나와요.
- `const` 배열과 객체도 칸 안의 값은 바꿀 수 있어요. `const`가 막는 건 변수에 다른 배열이나 객체를 통째로 다시 담는 일이에요.
- `map`은 칸마다 바꾼 새 배열, `filter`는 조건이 `true`인 칸만 남긴 새 배열을 돌려줘요. 원래 배열은 그대로예요.
- 객체는 `latte.name`과 `latte["name"]`이 같은 칸이에요. 키가 변수에 들어 있으면 `latte[key]`처럼 대괄호를 써요.
- 없는 번호, 없는 키를 꺼내도 오류가 나지 않고 `undefined`예요. 그 `undefined`에서 다시 점을 찍을 때 `TypeError`가 나요.

| 하는 일 | JS | 파이썬 |
| --- | --- | --- |
| 칸 수 | `xs.length` | `len(xs)` |
| 맨 뒤에 넣기 | `xs.push(7)` | `xs.append(7)` |
| 있는지 | `xs.includes(5)` | `5 in xs` |
| 글자로 잇기 | `xs.join(", ")` | `", ".join(xs)` |
| 모두 바꾸기 | `xs.map((x) => x * 2)` | `[x * 2 for x in xs]` |
| 고르기 | `xs.filter((x) => x > 3)` | `[x for x in xs if x > 3]` |
| 없는 키 꺼내기 | `undefined` | `KeyError` |
| 키 목록 | `Object.keys(m)` | `m.keys()` |

## 실습

`main.js` 내용을 아래 코드로 바꾸고 저장한 뒤, 터미널에서 실행해요. 출력은 Node.js v22.23.5로 실제로 실행한 결과예요.

```bash
cd ~/js-basics
node main.js
```

### 1. 배열 만들고 꺼내기

```js
const menus = ["아메리카노", "라떼", "모카"];
console.log(menus[0]);
console.log(menus[2]);
console.log(menus.length);
console.log(menus[menus.length - 1]);
```

```
아메리카노
모카
3
모카
```

### 2. 넣고 꺼내고 찾기

```js
const menus = ["아메리카노", "라떼"];
menus.push("모카");
console.log(menus);
const last = menus.pop();
console.log(last);
console.log(menus);
console.log(menus.includes("라떼"));
console.log(menus.indexOf("녹차"));
console.log(menus.join(", "));
```

```
[ '아메리카노', '라떼', '모카' ]
모카
[ '아메리카노', '라떼' ]
true
-1
아메리카노, 라떼
```

### 3. 돌기, map, filter

```js
const prices = [4500, 5000, 6500, 3000];
for (const price of prices) {
  console.log(price);
}
const up = prices.map((p) => p + 500);
console.log(up);
const big = prices.filter((p) => p >= 5000);
console.log(big);
```

```
4500
5000
6500
3000
[ 5000, 5500, 7000, 3500 ]
[ 5000, 6500 ]
```

### 4. 객체

```js
const latte = { name: "라떼", price: 5000 };
console.log(latte.name);
console.log(latte["price"]);
latte.price = 5500;
latte.size = "L";
delete latte.name;
console.log(latte);
console.log("price" in latte);
console.log(Object.keys(latte));
```

```
라떼
5000
{ price: 5500, size: 'L' }
true
[ 'price', 'size' ]
```

### 5. 장바구니로 영수증 만들기

```js
const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
  { name: "모카", price: 5500, qty: 1 },
];
let total = 0;
for (const item of cart) {
  total = total + item.price * item.qty;
}
const lines = cart.map((it) => `${it.name} ${it.qty}잔 ${it.price * it.qty}원`);
console.log(lines.join("\n"));
console.log("합계", total);
```

```
아메리카노 2잔 9000원
라떼 1잔 5000원
모카 1잔 5500원
합계 19500
```

`console.log(cart)` 대신 `console.table(cart)`를 치면 장바구니가 표로 찍혀요.

### 6. 메뉴별 주문 수 세기

```js
const orders = ["라떼", "아메리카노", "라떼", "모카", "라떼"];
const counts = {};
for (const name of orders) {
  if (name in counts) {
    counts[name] = counts[name] + 1;
  } else {
    counts[name] = 1;
  }
}
console.log(counts);
```

```
{ '라떼': 3, '아메리카노': 1, '모카': 1 }
```

Node는 한글 키를 작은따옴표로 감싸서 보여 줘요. 키는 그대로 `라떼`예요.

### 7. 다음 시간 맛보기: 브라우저에서 버튼 카운터

이 코드는 따라 치지 않고 읽기만 해요. `document`는 브라우저에만 있어서 `node main.js`로는 돌아가지 않아요. 다음 시간에 HTML 페이지와 같이 브라우저에서 실행해요. 버튼을 누를 때마다 주문 배열에 라떼가 들어가고 글자가 1잔, 2잔으로 바뀌어요. `querySelector`와 `addEventListener`는 다음 DOM 수업에서 자세히 배워요. 완성 파일은 [examples/js-basics](examples/js-basics)에 있어요.

```html
<h1>우리 카페 주문</h1>
<button id="add">라떼 한 잔 추가</button>
<p id="count">0잔</p>
<script src="main.js"></script>
```

```js
const button = document.querySelector("#add");
const countText = document.querySelector("#count");
const orders = [];

button.addEventListener("click", () => {
  orders.push("라떼");
  countText.textContent = `${orders.length}잔`;
  console.log(orders);
});
```

브라우저에서 버튼을 세 번 누른 뒤 F12 Console이에요.

```
['라떼']
(2) ['라떼', '라떼']
(3) ['라떼', '라떼', '라떼']
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `const xs = ["라떼", "모카"];` | 배열 만들기 |
| `xs[0]` | 0번 칸 꺼내기 |
| `xs.length` | 칸 수 |
| `xs[xs.length - 1]` | 마지막 칸 |
| `xs.push("녹차")` | 맨 뒤에 넣기 |
| `xs.pop()` | 맨 뒤에서 꺼내기 |
| `xs.includes("라떼")` | 있으면 `true` |
| `xs.indexOf("라떼")` | 몇 번 칸인지, 없으면 `-1` |
| `xs.join(", ")` | 칸을 글자 하나로 잇기 |
| `for (const x of xs) { }` | 칸을 하나씩 돌기 |
| `xs.forEach((x, i) => { })` | 칸마다 함수 부르기, 둘째는 번호 |
| `xs.map((x) => x * 2)` | 칸마다 바꾼 새 배열 |
| `xs.filter((x) => x > 3)` | 조건에 맞는 칸만 남긴 새 배열 |
| `const m = { name: "라떼", price: 5000 };` | 객체 만들기 |
| `m.name` | 키로 꺼내기 (`m["name"]`과 같아요) |
| `m[key]` | 변수에 든 키로 꺼내기 |
| `m.size = "L";` | 칸 바꾸기, 없으면 더하기 |
| `delete m.name;` | 칸 지우기 |
| `"price" in m` | 키가 있으면 `true` |
| `Object.keys(m)` | 키 배열 (`values`, `entries`도 있어요) |
| `for (const [k, v] of Object.entries(m)) { }` | 키와 값을 같이 돌기 |
| `console.table(cart)` | 객체 배열을 표로 찍기 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| `Error: Cannot find module '/Users/haneul/main.js'` | 터미널이 `js-basics`가 아닌 폴더에 있어요 | `cd ~/js-basics` 뒤 다시 `node main.js` |
| 고친 결과가 안 나와요 | 저장하지 않고 실행했어요 | 탭의 흰 점을 보고 저장한 뒤 실행해요 |
| `undefined` (번호) | 없는 번호나 `-1`을 넣었어요 | 마지막 칸은 `xs[xs.length - 1]` |
| `undefined` (키) | 키 이름 오타, 점 뒤에 변수 이름 | 키 이름을 다시 보고, 변수는 `m[key]` |
| `TypeError: Cannot read properties of undefined (reading 'length')` | 점 앞에 있는 것이 `undefined`예요 | 앞 줄로 거슬러 올라가 찍어 봐요 |
| `map` 결과가 `[ undefined, undefined, undefined ]` | 중괄호를 열고 `return`을 뺐어요 | `return`을 적거나 중괄호 없이 한 줄로 써요 |
| 객체 대신 `undefined`가 담겨요 | `(p) => { price: p }`처럼 썼어요 | `(p) => ({ price: p })` |
| `TypeError: Assignment to constant variable.` | `const` 변수에 새 배열을 담았어요 | 칸만 고치거나, 다시 담을 거면 `let` |
| `indexOf`가 `-1`이에요 | 배열에 그 값이 없어요 | `includes`로 있는지 먼저 물어요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
examples/
  js-basics/       버튼 카운터 (index.html, main.js)
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        장마다 넣은 main.js 원본 (저장 전 모양)
  demo.js          snippets를 Prettier로 저장해요. 버튼 카운터는 Chromium으로 열어 실제로 눌러 찍어요
  run_node.js      Prettier가 정리한 main.js를 ~/js-basics에서 node main.js로 실행해 터미널 출력을 받아요
  capture.cjs      run_node.js가 불러요. console 호출마다 출력이 어디서 끝나는지 나눠 적어요
  out/             Prettier가 정리한 코드, node.json(터미널 출력), console.json과 카운터 캡처
  gen.py           이 챕터의 장 생성
js-arrays-objects-slides.html   배포용 HTML
js-arrays-objects-slides.pdf    슬라이드 PDF
```

- 수업은 Node.js를 깔고 VS Code 터미널에서 `node main.js`로 실행해요. 터미널 줄은 Node.js v22.23.5에서 `FORCE_COLOR=1`로 실제로 실행한 출력(색 포함)이고, 터미널 창은 그 출력으로 그린 그림이에요. 덱의 경로 `/Users/haneul/js-basics`는 오류 줄의 경로를 수강생 화면과 비슷하게 보이려고 만든 폴더예요.
- 34장(다음 시간 맛보기)만 브라우저예요. 브라우저 화면은 실제 Chromium 캡처이고 리눅스 글꼴로 보여요. Console 줄은 그때 받은 값이에요. 따라 치지 않는 장이라고 장에 적었어요.
- 66~69의 약속을 따라요. 큰따옴표와 세미콜론(Prettier), `let`과 `const`만, `alert` `prompt`는 쓰지 않아요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
node tools/run_node.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-arrays-objects-slides.html
node ../tools/export.js slides js-arrays-objects-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 69 · JS 4: 함수](../69-js-functions) · [커리큘럼](../README.md) · [다음: 71 · JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기) →](../71-js-arrays-2)

<!-- /curriculum:nav -->
