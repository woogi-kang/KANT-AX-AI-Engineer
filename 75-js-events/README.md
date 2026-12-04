# 75 · JS 10: 이벤트로 버튼에 반응하기

> 74에서 `main.js`로 화면의 글자를 바꿨지만, 그 코드는 페이지를 열 때 한 번만 실행됐어요. 이번에는 버튼을 누를 때, 칸에 글자를 칠 때, 주문서를 보낼 때마다 함수가 실행되도록 `addEventListener`로 맡기는 법을 배워요. 이벤트 객체와 `event.target`, 페이지 이동을 막는 `preventDefault`도 다뤄요. 실습은 74의 `~/js-web` 폴더(`index.html`, `style.css`, `main.js`)를 Live Preview로 열고 F12 Console로 확인해요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/75-js-events/js-events-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/75-js-events/js-events-slides.pdf) | [74 · JS 9: DOM으로 화면 바꾸기](../74-js-dom) | [76 · JS 11: 예외 처리 (try, catch, finally, throw)](../76-js-try-catch) |

<!-- /curriculum:top -->

## 학습 목표

- 맨 위에 적은 코드는 페이지를 열 때 한 번만 실행된다는 것과, 누를 때마다 실행하려면 함수를 맡겨야 한다는 것을 말할 수 있어요.
- `대상.addEventListener("이벤트 이름", 함수)`를 대상, 이벤트 이름, 함수 세 칸으로 읽을 수 있어요.
- 맡기는 줄은 바로 지나가고 함수 안은 이벤트가 날 때 실행된다는 순서를 Console로 확인할 수 있어요.
- `click`으로 잔 수 카운터를 만들고, 버튼마다 따로 붙이거나 이름 붙인 함수를 괄호 없이 넘길 수 있어요.
- 이벤트 객체의 `event.type`과 `event.target`을 읽고, `querySelectorAll`과 `for...of`로 버튼 여러 개를 함수 하나로 처리할 수 있어요.
- `input` 이벤트와 칸의 `value`, `submit` 이벤트와 `event.preventDefault()`로 페이지 이동 없이 주문서를 받을 수 있어요.
- 괄호를 붙인 함수, `null`, 틀린 이벤트 이름, `preventdefault` 오타, 글자인 `value`를 알아보고 고칠 수 있어요.

## 시작하기 전에

- 74의 `~/js-web` 폴더를 그대로 써요. `index.html`은 화면, `style.css`는 모양(74의 `.soldout`), `main.js`는 동작이에요. `script` 태그는 74처럼 `body` 맨 끝에 있어요.
- VS Code로 폴더를 열고 `index.html`에서 Show Preview를 누르면 Live Preview 서버가 `http://127.0.0.1:3000`에서 켜져요. Console을 보려면 Chrome에서 `http://127.0.0.1:3000/index.html`을 열고 F12(Mac `Cmd+Option+I`)를 눌러 Console 탭을 골라요. 54의 `launch.json`으로 F5를 눌러 열어도 돼요.
- 예제마다 `index.html`의 `h1` 아래 내용과 `main.js`를 바꿔 저장해요. 화면이 안 바뀌면 새로 고침(`Ctrl+R`, Mac `Cmd+R`)해요.
- 58의 form, 67의 `if`와 `Number()`, 69의 함수와 `setTimeout`, 70의 객체와 `for...of`, 71의 `find`와 `reduce`, 74의 `querySelector` `textContent` `createElement` `append` `classList`를 이어서 써요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~2 | 표지, 순서 |
| 1 · 누르면 실행하기 | 3~9 | 눌러도 안 늘어나는 카운터, `js-web` 폴더와 Live Preview, F12, 큰 그림, 가장 짧은 `addEventListener`, 세 칸으로 읽기, 실행 순서, 눌러 보기 |
| 2 · 클릭으로 화면 바꾸기 | 10~12 | 70의 카운터 완성, 빼기 버튼, 이름 붙인 함수 넘기기 |
| 3 · 이벤트 객체와 target | 13~14 | `event`, `event.type`, `event.target`, `querySelectorAll`로 버튼 세 개 |
| 4 · 입력과 보내기 | 15~19 | `input`과 `value`, 보내면 새로 열리는 주문서, `preventDefault`, form에 거는 이유(`required`, Enter), 세 이벤트 정리 |
| 5 · 앞에서 배운 것과 비교 | 20~21 | HTML의 `onclick`, 69 `setTimeout`, 58 form, `node main.js` |
| 6 · 오류와 함정 | 22~26 | 괄호 붙인 함수, `null`, 틀린 이벤트 이름, `preventdefault` 오타와 Preserve log, 글자인 `value` |
| 7 · 실제 상황 | 27~29 | 담기와 빼기 장바구니, 페이지 이동 없는 주문서, 메뉴 검색 |
| 정리 | 30~32 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
사람이 누르기 · 치기 · 보내기
        │
        ▼
브라우저: "click"이 났어요            ← 이벤트
        │  맡겨 둔 목록을 봐요
        ▼
button.addEventListener("click", 함수)   ← 우리가 미리 적어 둔 한 줄
        │
        ▼
함수 실행 → 화면이 바뀌어요
```

- `main.js`는 페이지를 열 때 위에서 아래로 한 번 실행되고 끝나요. 누를 때마다 실행할 코드는 함수에 담아 `addEventListener`로 브라우저에 맡겨요.
- 함수를 부르는 건 브라우저예요. 69의 `setTimeout`이 시간이 지나면 불렀다면, `addEventListener`는 그 일이 일어나면 불러요.
- 이벤트 이름은 브라우저가 정해 둔 소문자 글자예요. 오늘은 `"click"`, `"input"`, `"submit"` 세 가지를 써요. `on`은 붙이지 않아요.
- 브라우저는 함수를 부를 때 이벤트 객체를 넣어 줘요. `event.type`은 무슨 일, `event.target`은 그 일이 일어난 태그예요.
- 칸에 친 글자는 `value`에 들어 있고, 숫자 칸이어도 늘 글자예요.
- form은 보내면 다른 주소로 옮겨 가요. 그 자리에서 JS가 받으려면 `submit` 함수 첫 줄에 `event.preventDefault()`를 적어요.

| 이벤트 | 언제 불려요 | 어디에 붙여요 | 함수 안에서 자주 쓰는 것 |
| --- | --- | --- | --- |
| `"click"` | 버튼을 누를 때 | `button` | `event.target.textContent` |
| `"input"` | 칸에 한 글자 칠 때마다 | `input` | `칸.value` |
| `"submit"` | form을 보낼 때 (검사를 통과한 뒤) | `form` | `event.preventDefault()` |

## 실습

`index.html`의 `<h1>우리 카페</h1>` 아래와 `main.js`를 바꾸고 저장한 뒤 브라우저에서 봐요. Console 출력은 실제 Chromium에서 누르고 쳐서 받은 값이에요.

### 1. 눌러도 안 늘어나는 카운터

```html
<button id="add">라떼 한 잔 추가</button>
<p id="count">0잔</p>
```

```javascript
const button = document.querySelector("#add");
const countText = document.querySelector("#count");
let count = 0;

count++;
countText.textContent = `${count}잔`;
console.log("count:", count);
```

페이지를 열면 벌써 `1잔`이고, 버튼을 눌러도 그대로예요. Console에도 한 줄뿐이에요.

```
count: 1
```

### 2. 누를 때 할 일을 맡기기

`main.js`만 바꿔요.

```javascript
const button = document.querySelector("#add");

button.addEventListener("click", () => {
  console.log("눌렀어요");
});
```

버튼을 세 번 누르면 Console에 같은 줄이 세 번 찍히고, Console은 이것을 한 줄로 접어 앞에 `3`을 붙여 보여 줘요.

```
눌렀어요
눌렀어요
눌렀어요
```

### 3. 실행 순서

```javascript
console.log("1. 시작");
const button = document.querySelector("#add");

button.addEventListener("click", () => {
  console.log("2. 눌렀어요");
});

console.log("3. 끝");
```

버튼을 두 번 누른 결과예요. `3. 끝`이 `2. 눌렀어요`보다 먼저 찍혀요.

```
1. 시작
3. 끝
2. 눌렀어요
2. 눌렀어요
```

### 4. 잔 수 카운터

```javascript
const addButton = document.querySelector("#add");
const countText = document.querySelector("#count");
let count = 0;

addButton.addEventListener("click", () => {
  count++;
  countText.textContent = `${count}잔`;
});
```

`let count = 0`은 함수 밖에 둬요. 함수 안에 두면 누를 때마다 0부터 다시 세서 늘 `1잔`이에요. 빼기 버튼(`<button id="sub">한 잔 빼기</button>`)을 더하면 그 버튼에도 `addEventListener`를 하나 더 붙여요.

```javascript
subButton.addEventListener("click", () => {
  if (count > 0) {
    count--;
  }
  countText.textContent = `${count}잔`;
});
```

### 5. 이벤트 객체와 target

```javascript
const button = document.querySelector("#add");

button.addEventListener("click", (event) => {
  console.log(event);
  console.log(event.type);
  console.log(event.target);
});
```

```
PointerEvent {isTrusted: true, pointerId: 1, width: 1, height: 1, pressure: 0, …}
click
<button id="add">라떼 한 잔 추가</button>
```

버튼 세 개를 함수 하나로 처리해요.

```html
<button class="menu">아메리카노</button>
<button class="menu">라떼</button>
<button class="menu">모카</button>
<p id="picked">고른 메뉴: 없음</p>
```

```javascript
const buttons = document.querySelectorAll(".menu");
const picked = document.querySelector("#picked");

for (const button of buttons) {
  button.addEventListener("click", (event) => {
    picked.textContent = `고른 메뉴: ${event.target.textContent}`;
    console.log(event.target.textContent);
  });
}
```

라떼, 모카를 차례로 누른 결과예요.

```
라떼
모카
```

`querySelector`는 맞는 태그 중 첫 하나만 찾아요. 여러 개를 모두 찾을 때는 `querySelectorAll`을 쓰고 `for...of`로 하나씩 꺼내요.

### 6. 칸에 칠 때마다

```html
<label for="nick">닉네임</label>
<input id="nick" />
<p id="hello">안녕하세요</p>
```

```javascript
const nickInput = document.querySelector("#nick");
const hello = document.querySelector("#hello");

nickInput.addEventListener("input", () => {
  hello.textContent = `안녕하세요, ${nickInput.value}님`;
  console.log(nickInput.value);
});
```

칸에 `haneul`을 친 결과예요.

```
h
ha
han
hane
haneu
haneul
```

### 7. 페이지 이동 없이 주문서 받기

```html
<form id="order">
  <label for="menu">메뉴</label>
  <select id="menu" name="menu">
    <option value="아메리카노">아메리카노</option>
    <option value="모카">모카</option>
    <option value="녹차">녹차</option>
  </select>
  <label for="qty">잔 수</label>
  <input id="qty" name="qty" type="number" min="1" max="10" required />
  <button>주문하기</button>
</form>
<p id="result"></p>
```

```javascript
const form = document.querySelector("#order");
const menuSelect = document.querySelector("#menu");
const qtyInput = document.querySelector("#qty");
const result = document.querySelector("#result");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  result.textContent = `${menuSelect.value} ${qtyInput.value}잔 주문 받았어요`;
  console.log(menuSelect.value, qtyInput.value);
});
```

모카, 2를 넣고 주문하기를 누르면 주소는 `http://127.0.0.1:3000/index.html` 그대로이고, 아래에 `모카 2잔 주문 받았어요`가 나와요.

```
모카 2
```

`event.preventDefault()` 줄을 지우면 주소가 `index.html?menu=모카&qty=2`로 바뀌며 페이지가 새로 열리고, 고른 값과 Console 줄이 사라져요. 잔 수를 비우고 주문하기를 누르면 Chrome이 `이 입력란을 작성하세요.`를 띄우고 `submit` 함수는 불리지 않아요.

### 8. 장바구니 합계

담기 버튼 셋(`class="add"`)과 마지막 빼기 버튼으로 만든 장바구니는 슬라이드 27쪽에 전체 코드가 있어요. 누른 버튼의 글자로 71의 `find`를 써서 메뉴를 찾아 `push`하고, 합계는 71의 `reduce`로 구해요. 아메리카노, 모카, 녹차를 담으면 `합계: 14800원`, 마지막 빼기를 누르면 `합계: 10000원`이에요.

### 9. 메뉴 검색

```html
<label for="search">메뉴 찾기</label>
<input id="search" placeholder="예: 라" />
<p id="found">4개</p>
<ul id="menu"></ul>
```

```javascript
const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
const searchInput = document.querySelector("#search");
const found = document.querySelector("#found");
const list = document.querySelector("#menu");

function show(items) {
  list.textContent = "";
  for (const m of items) {
    const li = document.createElement("li");
    li.textContent = `${m.name} ${m.price}원`;
    if (m.soldOut) {
      li.classList.add("soldout");
    }
    list.append(li);
  }
  found.textContent = `${items.length}개`;
}

searchInput.addEventListener("input", () => {
  const word = searchInput.value;
  show(menus.filter((m) => m.name.includes(word)));
});

show(menus);
```

`라`를 치면 라떼 하나(품절이라 줄이 그어져요), `카`를 치면 아메리카노와 모카가 남아요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `button.addEventListener("click", () => { });` | 버튼을 누를 때 함수를 불러 달라고 맡기기 |
| `button.addEventListener("click", addOne);` | 이름 붙인 함수를 괄호 없이 맡기기 |
| `(event) => { }` | 브라우저가 넣어 주는 이벤트 객체 받기 |
| `event.type` | 무슨 일이 났는지 (`"click"`) |
| `event.target` | 그 일이 일어난 태그 |
| `document.querySelectorAll(".menu")` | 맞는 태그를 모두 찾기 |
| `nickInput.value` | 칸에 지금 들어 있는 글자 |
| `nickInput.addEventListener("input", () => { });` | 칸에 칠 때마다 함수 부르기 |
| `form.addEventListener("submit", (event) => { });` | form을 보낼 때 함수 부르기 |
| `event.preventDefault();` | 브라우저가 원래 하던 일(페이지 이동) 막기 |
| `Number(moreInput.value)` | 칸의 글자를 숫자로 바꾸기 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 눌러도 아무 일이 없어요 | 이벤트 이름 오타(`"onclick"`, `"Click"`) | `"click"` `"input"` `"submit"`을 소문자로 |
| 열자마자 한 번 실행되고 끝나요 | `addEventListener("click", addOne())`처럼 괄호를 붙였어요 | `addEventListener("click", addOne)` |
| `Uncaught TypeError: Cannot read properties of null (reading 'addEventListener')` | `querySelector`가 태그를 못 찾았어요 | id 철자, `script`가 `body` 맨 끝인지 확인 |
| 보내면 페이지가 새로 열리고 값이 사라져요 | `submit` 함수에 `preventDefault`가 없어요 | 함수 첫 줄에 `event.preventDefault();` |
| `Uncaught TypeError: event.preventdefault is not a function`이 보였다 사라져요 | 오타로 막지 못해 페이지가 넘어가며 Console이 지워졌어요 | `preventDefault`(D 대문자), Console 톱니바퀴의 Preserve log |
| `1 + 2`가 `12`가 돼요 | 칸의 `value`는 늘 글자예요 | `Number(칸.value)` |
| 늘 `1잔`이에요 | `count`를 함수 안에서 만들었어요 | `let count = 0`을 함수 밖으로 |
| 빈칸인데 주문이 받아져요 | 버튼의 `click`에 걸었어요 | form의 `submit`에 걸고 칸에 `required` |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
75-js-events/
  README.md
  js-events-slides.html   배포용 HTML
  js-events-slides.pdf    슬라이드 PDF
  tools/
    samples/         예제마다 index.html과 main.js (저장 전 모양)
    style.css        74의 style.css (.soldout)
    demo.js          Prettier로 저장한 뒤 실제 Chromium에서 누르고 치고 보내며 화면과 Console을 받아요
    bubble.js        required 말풍선을 한국어 Chromium 창째로 찍어요
    out/             만든 화면(png), Prettier 결과, console.json
    gen.py           이 챕터의 장 생성
```

- 브라우저 화면은 `python3 -m http.server`로 Live Preview와 같은 주소(`127.0.0.1:3000`)에 띄운 페이지를 xvfb 위의 실제 Chromium(한국어)에서 누르고 쳐서 찍었어요. 리눅스 글꼴이라 수강생 화면과 글꼴이 다를 수 있어요.
- Console 칸은 그때 DevTools 프로토콜(`Runtime.consoleAPICalled`, `exceptionThrown`)로 받은 값으로 그린 그림이에요. 같은 줄이 이어지면 Chrome처럼 한 줄로 접고 숫자를 붙였어요.
- 9쪽은 눌러 보기 장이에요. 슬라이드 안의 진짜 버튼에 `addEventListener`가 붙어 있고, PDF에는 처음 화면만 들어가요.
- 74의 약속을 따라요. `~/js-web`, `script`는 `body` 맨 끝, 데이터는 74의 `menus` 배열이에요. 품절인 라떼는 장바구니와 주문서 메뉴에서 뺐어요.
- 다루지 않는 것: `removeEventListener`, `change` `keydown` `mouseover` 같은 다른 이벤트, 이벤트 버블링과 위임, `currentTarget`, `dataset`, `innerHTML`, `form.reset()`, `onclick` 속성으로 만들기(읽기만).

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
xvfb-run -a -s "-screen 0 1800x1300x24" node tools/demo.js
xvfb-run -a -s "-screen 0 1800x1300x24" node tools/bubble.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-events-slides.html
node ../tools/export.js slides js-events-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 74 · JS 9: DOM으로 화면 바꾸기](../74-js-dom) · [커리큘럼](../README.md) · [다음: 76 · JS 11: 예외 처리 (try, catch, finally, throw) →](../76-js-try-catch)

<!-- /curriculum:nav -->
