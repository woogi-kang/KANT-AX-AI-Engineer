# 77 · JS 12: 펼치기 2와 값이 없을 때 (?., ??)

> 71에서 배열을 `...`로 펼쳤어요. 이번에는 같은 점 세 개로 객체를 복사하고 합치는 객체 펼치기, 몇 개든 인자를 배열로 모으는 나머지 매개변수를 배워요. 그다음 주소가 없는 회원 한 명 때문에 프로그램이 멈추지 않게 하는 `?.`(옵셔널 체이닝)와, 값이 없을 때만 기본값을 넣는 `??`(null 병합 연산자)를 `||`와 비교해요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/77-js-spread-nullish/js-spread-nullish-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/77-js-spread-nullish/js-spread-nullish-slides.pdf) | [76 · JS 11: 예외 처리 (try, catch, finally, throw)](../76-js-try-catch) | [78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로](../78-js-async) |

<!-- /curriculum:top -->

## 학습 목표

- `{ ...base }`로 객체를 복사하고, `{ ...base, ...custom }`으로 기본값 위에 옵션을 덮어쓸 수 있어요.
- 같은 키를 또 적으면 뒤에 적은 값이 이긴다는 것과, 펼치기는 한 겹만 복사한다는 것을 알아요.
- `function total(...prices)`처럼 나머지 매개변수로 인자를 몇 개든 배열로 받을 수 있어요.
- 만들 때의 `...`(모으기)와 부를 때의 `...`(펼치기)를 구별해요.
- 없을 수도 있는 값에서 꺼낼 때 `?.`를 붙여 `TypeError` 없이 `undefined`를 받을 수 있어요.
- `??`가 `null`과 `undefined`일 때만 기본값을 넣고, `||`는 `0`, `""`, `false`까지 바꾼다는 것을 알아요.
- `Rest parameter must be last formal parameter`, `Cannot read properties of undefined`, `Unexpected token '??'`를 읽고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 67의 truthy와 falsy, `||`, 69의 기본값 매개변수와 화살표 함수, 70의 객체와 `for...of`, `map`, 71의 배열 펼치기와 `reduce`를 이어서 써요.
- 파이썬 비교는 15(딕셔너리의 `get()`)를 다시 봐요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 실행 방법 |
| 1 · 객체 펼치기 | 4~8 | `=`로 복사했더니 원래 주문이 바뀌는 장면, 71의 배열 펼치기 다시 보기, `{ ...base }`로 복사하기, 같은 키는 뒤에 적은 값이 이기기, 기본 주문 위에 고객 옵션 덮어쓰기 |
| 2 · 나머지 매개변수 | 9~12 | 매개변수 수가 안 맞아 `NaN`이 되는 장면, `...prices`로 모으기, 앞 매개변수와 같이 쓰기, 모으기와 펼치기 |
| 3 · `?.` 옵셔널 체이닝 | 13~16 | 주소가 없는 회원 때문에 멈추는 장면, `if`로 막으면 늘어나는 줄, `?.`, 메서드와 배열 칸에 쓰기 |
| 4 · `??` 기본값 | 17~23 | 화면에 나오는 `undefined`와 `null`, `||`로 채우기, 수량 0이 1이 되는 함정, `??`, 다섯 가지 값 비교, `?.`와 `??` 같이 쓰기, 69의 기본값 매개변수와 파이썬 15의 `get()` 비교 |
| 5 · 오류와 함정 | 24~27 | 맨 뒤가 아닌 `...menus`, 한 겹만 복사하는 펼치기, `?.`를 엉뚱한 자리에 붙이기, `||`와 `??`를 괄호 없이 섞기 |
| 6 · 실제 상황 | 28~30 | 기본 주문에 손님 요청 덮어쓰기, 전화번호가 없는 회원 명단, 쿠폰과 잔 수가 정해지지 않은 계산 함수 |
| 정리 | 31~33 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
객체 펼치기     { ...base, size: "L" }       base를 복사하고 size만 바꿔요
나머지 매개변수  function total(...prices)    들어온 값을 모두 배열 prices에
?.            m.address?.city             address가 없으면 꺼내지 않고 undefined
??            m.phone ?? "미등록"           null이나 undefined일 때만 "미등록"
```

- 객체 펼치기는 왼쪽부터 차례로 칸을 적어요. 같은 키가 또 나오면 나중 값이 덮어써요. 그래서 바꿀 값은 펼친 다음에 적어요.
- 펼치기는 한 겹만 복사해요. 안쪽 객체는 두 변수가 같이 가리켜요. 안쪽까지 따로 두려면 `extra: { ...base.extra }`처럼 안쪽도 펼쳐요.
- 나머지 매개변수는 매개변수 맨 뒤에 하나만 둬요. 하나도 안 들어오면 빈 배열 `[]`이에요.
- 함수를 만들 때 매개변수 자리의 `...`는 모으고, 부를 때 값 자리의 `...`는 펼쳐요.
- `?.`는 바로 앞의 값 하나만 봐요. 비어 있을 수 있는 값 바로 뒤에 붙여요.
- `??`와 `||`를 한 식에 같이 쓰려면 괄호로 묶어요.

| 왼쪽 값 | `값 \|\| "기본"` | `값 ?? "기본"` |
| --- | --- | --- |
| `undefined` | `"기본"` | `"기본"` |
| `null` | `"기본"` | `"기본"` |
| `0` | `"기본"` | `0` |
| `""` (빈 글자) | `"기본"` | `""` |
| `false` | `"기본"` | `false` |

## 실습

`main.js` 내용을 아래 코드로 바꾸고 저장한 뒤 터미널에서 실행해요. 출력은 Node.js v22.23.5로 실제로 실행한 결과예요.

```bash
cd ~/js-basics
node main.js
```

### 1. 기본 주문 위에 고객 옵션 덮어쓰기

```javascript
const base = { menu: "라떼", size: "M", shot: 1, milk: "우유" };
const custom = { size: "L", milk: "귀리" };
const order = { ...base, ...custom };
console.log(order);
console.log(base);
```

```
{ menu: '라떼', size: 'L', shot: 1, milk: '귀리' }
{ menu: '라떼', size: 'M', shot: 1, milk: '우유' }
```

`base`는 그대로예요. 펼치기는 새 객체를 만들어요.

### 2. 인자를 몇 개든 받기

```javascript
function total(...prices) {
  console.log(prices);
  return prices.reduce((sum, p) => sum + p, 0);
}
console.log(total(4500, 5000));
console.log(total(4500, 5000, 5500, 4800));
console.log(total());
```

```
[ 4500, 5000 ]
9500
[ 4500, 5000, 5500, 4800 ]
19800
[]
0
```

### 3. 앞 매개변수부터 채우고 남은 값 모으기

```javascript
function receipt(name, ...menus) {
  console.log(`${name}님 주문 ${menus.length}잔`);
  console.log(menus);
}
receipt("하늘", "라떼", "모카", "녹차");
receipt("바다", "아메리카노");
```

```
하늘님 주문 3잔
[ '라떼', '모카', '녹차' ]
바다님 주문 1잔
[ '아메리카노' ]
```

### 4. 주소가 없는 회원도 멈추지 않게

```javascript
const members = [
  { name: "하늘", address: { city: "서울" } },
  { name: "바다" },
  { name: "구름", address: { city: "부산" } },
];
for (const m of members) {
  console.log(m.name, m.address?.city);
}
```

```
하늘 서울
바다 undefined
구름 부산
```

`?.`를 빼고 `m.address.city`로 적으면 바다에서 `TypeError: Cannot read properties of undefined (reading 'city')`가 나고 구름은 찍히지 않아요.

### 5. 0은 그대로 두는 기본값

```javascript
const order = { menu: "라떼", qty: 0, discount: 0 };
const qty = order.qty ?? 1;
const discount = order.discount ?? 10;
console.log("수량", qty);
console.log("할인", discount, "%");
console.log(order.size ?? "M");
```

```
수량 0
할인 0 %
M
```

`??` 자리에 `||`를 쓰면 `수량 1`, `할인 10 %`가 나와요. `||`는 0도 없는 값으로 봐요.

### 6. 전화번호와 주소가 없는 회원 명단

```javascript
const members = [
  { name: "하늘", phone: "010-1234-5678", address: { city: "서울" } },
  { name: "바다", phone: null },
  { name: "구름", address: { city: "부산" } },
];
for (const m of members) {
  const phone = m.phone ?? "미등록";
  const city = m.address?.city ?? "-";
  console.log(`${m.name} | ${phone} | ${city}`);
}
```

```
하늘 | 010-1234-5678 | 서울
바다 | 미등록 | -
구름 | 미등록 | 부산
```

### 7. 쿠폰은 없을 수도 있고, 잔 수는 몇 개든

```javascript
function pay(coupon, ...prices) {
  const sum = prices.reduce((s, p) => s + p, 0);
  const rate = coupon?.rate ?? 0;
  return sum - (sum * rate) / 100;
}
console.log(pay({ rate: 10 }, 4500, 5000));
console.log(pay({ rate: 0 }, 4500, 5000));
console.log(pay(null, 4500, 5000, 5500));
```

```
8550
9500
15000
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `const mine = { ...base };` | 객체를 한 겹 복사 |
| `{ ...base, size: "L" }` | 복사하면서 키 하나 바꾸기 |
| `{ ...base, ...custom }` | 기본값 위에 다른 객체를 덮어쓰기 |
| `function total(...prices) { }` | 인자를 몇 개든 배열로 받기 |
| `function receipt(name, ...menus) { }` | 앞은 따로, 남은 값만 배열로 |
| `total(...cart)` | 배열을 펼쳐 값 하나씩 넘기기 |
| `m.address?.city` | 없으면 꺼내지 않고 `undefined` |
| `m.phone?.slice(-4)` | 없으면 메서드를 부르지 않기 |
| `m.phone ?? "미등록"` | `null`, `undefined`일 때만 기본값 |
| `(a \|\| b) ?? c` | `\|\|`와 섞을 때는 괄호로 묶기 |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 고친 적 없는 원래 객체가 바뀌었어요 | `const b = a`는 이름만 하나 더 붙여요 | `const b = { ...a };`로 복사해요 |
| 덮어쓴 값이 안 바뀌었어요 | 바꿀 키를 펼치기 앞에 적었어요 | `{ ...base, size: "L" }`처럼 뒤에 적어요 |
| 복사한 객체의 안쪽 값을 고쳤더니 원래 객체도 바뀌어요 | 펼치기는 한 겹만 복사해요 | `extra: { ...base.extra }`로 안쪽도 펼쳐요 |
| `SyntaxError: Rest parameter must be last formal parameter` | `...menus`를 맨 뒤가 아닌 곳에 적었어요 | `function receipt(name, ...menus)`처럼 맨 뒤로 |
| 결과가 `NaN`이거나 넷째 값이 사라져요 | 매개변수 수를 미리 정했어요 | `function total(...prices)`로 받아요 |
| `TypeError: Cannot read properties of undefined (reading 'city')` | 없는 값에서 또 꺼냈어요 | `m.address?.city` |
| `?.`를 썼는데도 `TypeError` | `?.`를 비어 있는 값 뒤가 아닌 곳에 붙였어요 | 비어 있을 수 있는 값 바로 뒤에 `?.` |
| 수량 0이 1이 됐어요 | `\|\|`는 0도 기본값으로 바꿔요 | `order.qty ?? 1` |
| `SyntaxError: Unexpected token '??'` | `\|\|`와 `??`를 괄호 없이 섞었어요 | `(a \|\| b) ?? c` |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        장마다 넣은 main.js 원본 (저장 전 모양)
  py/              파이썬 비교 코드 (15의 get()과 or)
  demo.js          snippets를 Prettier 3.8.1로 저장한 모양으로 바꿔요. 문법 오류 코드는 그대로 두고 Prettier 메시지를 적어요
  run_node.js      정리한 코드를 ~/js-basics/main.js로 옮겨 node main.js로 실행해요
  capture.cjs      run_node.js가 불러요. console 호출마다 출력이 어디서 끝나는지 나눠 적어요
  out/             Prettier가 정리한 코드와 node.json(터미널 출력)
  gen.py, lib.py, parts/   이 챕터의 장 생성
js-spread-nullish-slides.html   배포용 HTML
js-spread-nullish-slides.pdf    슬라이드 PDF
```

- 터미널 줄은 Node.js v22.23.5에서 `FORCE_COLOR=1`로 `node main.js`를 실제로 실행한 출력(색 포함)이고, 터미널 창은 그 결과로 그린 그림이에요. 덱의 경로 `/Users/haneul/js-basics`는 오류 줄의 경로를 수강생 화면과 비슷하게 보이려고 만든 폴더예요.
- 오류 아래 Node 안쪽 `at` 줄은 첫 줄만 남기고 줄였어요.
- 새 문법이 처음 나오는 장(6, 10, 15, 18, 20쪽)에는 장 맨 아래 왼쪽에 "왜 이렇게 쓰나요?" 칸을 뒀어요.
- 배열 펼치기, 복사, `Math.max(...prices)`는 71에서 배워서 5쪽 한 장으로만 다시 봐요.
- 66~70의 약속을 따라요. 큰따옴표와 세미콜론(Prettier), `let`과 `const`만, `alert` `prompt`는 쓰지 않아요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `boxcheck.js`, `playshots.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
node tools/run_node.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/build_player.js slides js-spread-nullish-slides.html
node ../tools/export.js slides js-spread-nullish-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 76 · JS 11: 예외 처리 (try, catch, finally, throw)](../76-js-try-catch) · [커리큘럼](../README.md) · [다음: 78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로 →](../78-js-async)

<!-- /curriculum:nav -->
