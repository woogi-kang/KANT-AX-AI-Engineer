# 72 · JS 7: JSON으로 데이터 저장하고 주고받기

> 70에서 장바구니를 객체 배열에 담았지만, 프로그램이 끝나면 객체는 사라지고 글자에 붙이면 `[object Object]`가 돼요. 이번에는 객체를 JSON 글자로 바꾸는 `JSON.stringify`와 글자를 다시 객체로 되살리는 `JSON.parse`를 배워요. 그 글자를 Node의 `fs`로 파일에 저장하고 읽어서, 껐다 켜도 남는 장바구니를 만들어요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/72-js-json/js-json-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/72-js-json/js-json-slides.pdf) | [71 · JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기)](../71-js-arrays-2) | [76 · JS 11: 예외 처리 (try, catch, finally, throw)](../76-js-try-catch) |

<!-- /curriculum:top -->

## 학습 목표

- 객체를 글자에 그냥 붙이면 `[object Object]`가 되는 까닭과 JSON이 필요한 때(파일, 서버, 다른 프로그램)를 말할 수 있어요.
- `JSON.stringify`로 객체와 배열을 JSON 글자로 바꾸고, `null, 2`로 들여 써서 읽기 좋게 만들 수 있어요.
- JSON에 담기는 값 여섯 가지와 JS 객체보다 엄격한 규칙(큰따옴표, 끝 쉼표, 주석)을 알아요.
- `undefined`와 함수가 JSON에서 빠지거나 `null`이 되는 것을 알아요.
- `JSON.parse`로 받은 글자를 객체로 되살리고 70의 `filter`, `map`을 이어서 쓸 수 있어요.
- `fs.writeFileSync`, `fs.readFileSync`, `fs.existsSync`로 `.json` 파일을 저장하고 읽을 수 있어요.
- parse를 빼먹은 `undefined`, 따옴표와 끝 쉼표의 `SyntaxError`, `ENOENT`를 읽고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 4파트부터는 코드가 `menu.json`, `cart.json` 같은 파일을 `js-basics` 폴더 안에 만들어요. VS Code 왼쪽 파일 목록에서 눌러 열어 봐요.
- 66의 `typeof`와 글자 다루기, 67의 `NaN`, 68의 `for...of`, 70의 객체와 배열, `push`, `filter`, `map`을 이어서 써요.
- 파이썬 비교는 15(딕셔너리), 28(`import`)을 다시 봐요. 54에서 만든 `launch.json`도 JSON 파일이에요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 오늘 생길 `.json` 파일 |
| 1 · 객체를 글자로 | 4~7 | `[object Object]`가 되는 장면, 보내고 받는 큰 그림(직렬화, 역직렬화), 가장 짧은 `stringify`, 객체와 JSON 글자 나란히 보기 |
| 2 · stringify 더 보기 | 8~13 | 객체 배열, `null, 2`로 들여 쓰기, 값 여섯 가지, JS 객체와 JSON 규칙 비교, 빠지는 값, 파이썬 딕셔너리와 비교 |
| 3 · parse로 되살리기 | 14~15 | `JSON.parse`, 받은 배열에 `filter`와 `map` |
| 4 · 파일에 저장하고 읽기 | 16~17 | `require("fs")`, `writeFileSync`, `readFileSync`와 `"utf8"` |
| 5 · 오류와 함정 | 18~22 | parse를 빼먹은 `undefined`, 작은따옴표, 끝 쉼표, 객체를 parse, 파일 이름 오타(`ENOENT`) |
| 6 · 실제 상황 | 23~25 | 서버가 보낸 주문 목록 합계, 설정 파일 고쳐 저장하기, 껐다 켜도 남는 장바구니 |
| 정리 | 26~28 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
보내는 쪽   { name: "라떼", price: 5000 }   객체 (메모리 안, 프로그램이 끝나면 사라져요)
               │ JSON.stringify  (직렬화)
               ▼
            '{"name":"라떼","price":5000}'   JSON 글자 (파일에 쓰고, 서버로 보내요)
               │ JSON.parse      (역직렬화)
               ▼
받는 쪽     { name: "라떼", price: 5000 }   다시 객체 (latte.price로 꺼내요)
```

- JSON은 JavaScript Object Notation의 줄임말이에요. 지금은 파이썬, 서버, 앱이 모두 이 글자 모양으로 데이터를 주고받아요.
- `JSON.stringify`가 돌려주는 값은 글자(`string`)예요. 글자라서 `text.price`처럼 키를 꺼낼 수 없어요. 꺼내려면 `JSON.parse`부터 해요.
- JSON에 담기는 값은 문자열(큰따옴표만), 숫자, `true`와 `false`, `null`, 배열, 객체 여섯 가지예요. 키는 늘 큰따옴표예요.
- `undefined`와 함수는 객체에서는 칸째 빠지고, 배열에서는 `null`이 돼요. `NaN`도 `null`이 돼요.
- 파일에서 읽은 것은 늘 글자예요. 저장은 `stringify` 다음 `writeFileSync`, 읽기는 `readFileSync` 다음 `parse`예요.

| 적는 법 | JS 객체 (main.js 코드) | JSON 글자 |
| --- | --- | --- |
| 키 | 따옴표 없어도 돼요 | 꼭 큰따옴표 |
| 글자 값 | 큰따옴표, 작은따옴표, 백틱 | 큰따옴표만 |
| 맨 끝 쉼표 | 돼요 | 안 돼요 |
| 주석 `//` | 돼요 | 안 돼요 |
| `undefined`, 함수 | 담겨요 | 빠지거나 `null` |

| 같은 라떼 | 모양 |
| --- | --- |
| 파이썬 `print` (15) | `{'name': '라떼', 'price': 5000, 'hot': True, 'memo': None}` |
| Node가 찍은 객체 | `{ name: '라떼', price: 5000, hot: true, memo: null }` |
| JSON 글자 | `{"name":"라떼","price":5000,"hot":true,"memo":null}` |

## 실습

`main.js` 내용을 아래 코드로 바꾸고 저장한 뒤 터미널에서 실행해요. 출력은 Node.js v22.23.5로 실제로 실행한 결과예요.

```bash
cd ~/js-basics
node main.js
```

### 1. 객체를 JSON 글자로

```javascript
const latte = { name: "라떼", price: 5000, hot: true };
const text = JSON.stringify(latte);
console.log(latte);
console.log(text);
console.log(text[0]);
console.log(text.length);
```

```
{ name: '라떼', price: 5000, hot: true }
{"name":"라떼","price":5000,"hot":true}
{
37
```

### 2. 들여 써서 읽기 좋게

```javascript
const order = {
  menu: "라떼",
  qty: 2,
  hot: true,
  memo: null,
  options: ["샷 추가", "시럽"],
};
console.log(JSON.stringify(order));
console.log(JSON.stringify(order, null, 2));
```

```
{"menu":"라떼","qty":2,"hot":true,"memo":null,"options":["샷 추가","시럽"]}
{
  "menu": "라떼",
  "qty": 2,
  "hot": true,
  "memo": null,
  "options": [
    "샷 추가",
    "시럽"
  ]
}
```

둘째 칸 `null`은 담을 키를 고르는 자리인데 오늘은 쓰지 않아요. 셋째 칸 `2`가 들여 쓸 칸 수예요.

### 3. 빠지는 값

```javascript
const menu = {
  name: "라떼",
  price: 5000,
  size: undefined,
  order: () => "주문했어요",
};
console.log(menu.order());
console.log(JSON.stringify(menu));
console.log(JSON.stringify([1, undefined, NaN]));
```

```
주문했어요
{"name":"라떼","price":5000}
[1,null,null]
```

### 4. 글자를 객체로 되살리기

```javascript
const text = '{"name":"라떼","price":5000}';
const latte = JSON.parse(text);
console.log(latte);
console.log(typeof latte);
console.log(latte.price + 500);
```

```
{ name: '라떼', price: 5000 }
object
5500
```

JSON 안에 큰따옴표가 있어서 코드에 적을 때는 바깥을 작은따옴표로 감싸요. Prettier도 이때는 작은따옴표를 그대로 둬요.

### 5. 파일에 저장하고 읽기

```javascript
const fs = require("fs");
const menu = { name: "라떼", price: 5000, hot: true };
fs.writeFileSync("menu.json", JSON.stringify(menu, null, 2));
console.log("menu.json에 저장했어요");
```

```
menu.json에 저장했어요
```

`js-basics` 폴더에 `menu.json`이 생겨요.

```json
{
  "name": "라떼",
  "price": 5000,
  "hot": true
}
```

`main.js`를 아래로 바꾸고 다시 실행해요.

```javascript
const fs = require("fs");
const text = fs.readFileSync("menu.json", "utf8");
console.log(typeof text);
const menu = JSON.parse(text);
console.log(menu.name, menu.price);
```

```
string
라떼 5000
```

`require("fs")`는 Node에 들어 있는 파일 도구를 불러오는 줄이에요. 28에서 파이썬 모듈을 `import`로 불러온 것과 같은 일이에요.

### 6. 껐다 켜도 남는 장바구니

```javascript
const fs = require("fs");
let cart = [];
if (fs.existsSync("cart.json")) {
  cart = JSON.parse(fs.readFileSync("cart.json", "utf8"));
}
cart.push({ name: "라떼", qty: 1 });
fs.writeFileSync("cart.json", JSON.stringify(cart));
console.log(`장바구니 ${cart.length}개`);
```

`node main.js`를 두 번 쳐요.

```
장바구니 1개
```

```
장바구니 2개
```

두 번째 실행이 첫 번째 실행이 남긴 `cart.json`을 읽었어요. 다시 처음부터 하려면 VS Code 파일 목록에서 `cart.json`을 지워요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `JSON.stringify(latte)` | 객체나 배열을 JSON 글자로 |
| `JSON.stringify(latte, null, 2)` | 두 칸씩 들여 쓴 JSON 글자로 |
| `JSON.parse(text)` | JSON 글자를 객체나 배열로 |
| `typeof text` | 글자인지(`string`) 객체인지(`object`) 묻기 |
| `const fs = require("fs");` | Node의 파일 도구 불러오기 |
| `fs.writeFileSync("menu.json", text);` | 글자를 파일에 저장 (있으면 덮어써요) |
| `fs.readFileSync("menu.json", "utf8")` | 파일 내용을 글자로 읽기 |
| `fs.existsSync("cart.json")` | 파일이 있으면 `true` |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| `[object Object]` | 객체를 글자에 그대로 붙였어요 | `JSON.stringify(객체)`로 바꿔요 |
| `undefined`, `NaN` (받은 값) | 글자에서 바로 키를 꺼냈어요 | `JSON.parse`부터 해요 |
| `SyntaxError: Expected property name or '}' in JSON at position 1` | JSON 안에 작은따옴표나 따옴표 없는 키가 있어요 | 키와 글자 값을 큰따옴표로 감싸요 |
| `SyntaxError: Expected double-quoted property name in JSON at position 26` | JSON 맨 끝에 쉼표가 남았어요 | 끝 쉼표를 지워요 |
| `SyntaxError: "[object Object]" is not valid JSON` | 이미 객체인 값을 parse했어요 | parse 없이 그대로 써요 |
| `SyntaxError: Unexpected end of JSON input` | 빈 글자를 parse했어요 | 파일에 내용이 있는지 열어 봐요 |
| `Error: ENOENT: no such file or directory, open 'menus.json'` | 파일 이름이 틀렸거나 터미널이 다른 폴더에 있어요 | 철자를 보고 `cd ~/js-basics` 뒤 다시 실행 |
| 저장한 파일에 칸이 없어요 | 값이 `undefined`나 함수였어요 | JSON에 담기는 여섯 가지 값만 써요 |
| `Error: Cannot find module '/Users/haneul/main.js'` | 터미널이 `js-basics`가 아닌 폴더에 있어요 | `cd ~/js-basics` 뒤 다시 `node main.js` |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        장마다 넣은 main.js 원본 (저장 전 모양)
  files/           예제가 시작할 때 폴더에 있는 .json 파일 (orders.json, config.json 등)
  py/              파이썬 비교 코드 (15의 딕셔너리 print, 참고용 json.dumps)
  demo.js          snippets를 Prettier로 저장하고 ~/js-basics에서 node main.js로 실행해요. 실행 뒤 남은 .json 파일도 받아요
  capture.cjs      demo.js가 불러요. console 호출마다 출력이 어디서 끝나는지 나눠 적어요
  out/             Prettier가 정리한 코드와 node.json(터미널 출력, 실행 전후 파일)
  gen.py           이 챕터의 장 생성
js-json-slides.html   배포용 HTML
js-json-slides.pdf    슬라이드 PDF
```

- 터미널 줄은 Node.js v22.23.5에서 `FORCE_COLOR=1`로 `node main.js`를 실제로 실행한 출력(색 포함)이고, 터미널 창과 VS Code 파일 목록은 그 결과로 그린 그림이에요. 덱의 경로 `/Users/haneul/js-basics`는 오류 줄의 경로를 수강생 화면과 비슷하게 보이려고 만든 폴더예요.
- 오류 아래 Node 안쪽 `at` 줄은 "… Node 안쪽 기록 N줄" 한 줄로 줄였어요.
- 장바구니(25쪽)는 같은 폴더에서 `node main.js`를 두 번 실행한 결과예요.
- 서버에서 직접 받기(`fetch`)는 브라우저 수업에서 다뤄요. 23쪽은 서버가 보낸 답을 `orders.json` 파일로 받았다고 치고 읽어요.
- 66~70의 약속을 따라요. 큰따옴표와 세미콜론(Prettier), `let`과 `const`만, `alert` `prompt`는 쓰지 않아요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-json-slides.html
node ../tools/export.js slides js-json-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 71 · JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기)](../71-js-arrays-2) · [커리큘럼](../README.md) · [다음: 76 · JS 11: 예외 처리 (try, catch, finally, throw) →](../76-js-try-catch)

<!-- /curriculum:nav -->
