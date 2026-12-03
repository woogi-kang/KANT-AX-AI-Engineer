# 71 · JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기)

> 70에서는 배열에 값을 넣고, 돌고, `map`과 `filter`로 새 배열을 만들었어요. 이번에는 배열의 일부를 잘라 내고, 줄을 세우고, 조건에 맞는 칸을 찾고, 값 하나로 합치고, 점 세 개와 구조 분해로 배열을 풀어서 써요. 파이썬의 슬라이싱(13), `sorted`(22), `sum`(13), `copy`(20)와 나란히 놓고 봐요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/71-js-arrays-2/js-arrays-2-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/71-js-arrays-2/js-arrays-2-slides.pdf) | [70 · JS 5: 배열과 객체로 값 묶어 쓰기](../70-js-arrays-objects) | [72 · JS 7: JSON으로 데이터 저장하고 주고받기](../72-js-json) |

<!-- /curriculum:top -->

## 학습 목표

- `slice`로 배열의 일부를 복사하고, `splice`로 원래 배열에서 칸을 빼고 끼울 수 있어요.
- `sort`로 줄을 세우고, 숫자 배열에는 비교 함수 `(a, b) => a - b`를 꼭 넣어야 하는 까닭을 설명할 수 있어요.
- `find`로 조건에 맞는 첫 칸을, `some`과 `every`로 하나라도, 모두 맞는지 알아낼 수 있어요.
- `reduce`로 합계와 개수를 구하고, 빈 배열에 처음 값이 필요한 까닭을 알아요.
- 점 세 개(`...`)로 배열을 복사하고 이어 붙이고, 함수에 값으로 하나씩 넘길 수 있어요.
- 구조 분해로 배열의 칸과 객체의 키를 변수에 한꺼번에 담을 수 있어요.
- 오류 없이 결과만 틀리는 함정(숫자 정렬, 원본이 바뀌는 메서드, 중괄호 안의 `return` 빼먹기)을 알아보고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 70의 배열(`push`, `for...of`, `map`, `filter`)과 객체, 객체가 담긴 배열(장바구니)을 알고 있어야 해요. 69의 화살표 함수와 함수를 값으로 넘기기도 이어서 써요.
- 파이썬 비교는 13(슬라이싱, `sum`), 20(`copy`), 22(`sorted`, `key`)를 다시 봐요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 `node main.js` |
| 1 · 자르고 끼우기 | 4~9 | 앞 세 개만 뽑는 불편함, `slice`, 음수와 생략, `splice`, 파이썬 슬라이싱과 비교 |
| 2 · 줄 세우고 찾기 | 10~16 | `sort`, 숫자 정렬 함정, 비교 함수, 오름차순과 내림차순, 원본이 바뀌는 것, `find`, `some`과 `every` |
| 3 · 하나로 합치기 | 17~19 | 칸을 더해 값 하나로 합치기, `reduce`, 장바구니 합계 |
| 4 · 펼치기와 구조 분해 | 20~26 | `...`로 이어 붙이기, 복사와 `b = a`의 차이, 함수에 값으로 넘기기, 배열과 객체 구조 분해, `for...of`에서 풀기, 파이썬 비교 |
| 5 · 오류와 함정 | 27~30 | `slice`와 `splice`의 두 번째 숫자, 빈 배열의 `reduce`, 못 찾은 `find`, 중괄호를 쓴 `sort` |
| 6 · 실제 상황 | 31~33 | 많이 팔린 메뉴 3개, 장바구니 합계와 가장 비싼 메뉴, 메뉴판 쪽 나누기 |
| 정리 | 34~36 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
menus = ["아메리카노", "라떼", "모카", "녹차"]

slice(1, 3)    라떼, 모카         원본 그대로 (끝 번호 앞까지)
splice(1, 2)   라떼, 모카를 뺌    원본이 바뀜 (1번부터 2개)
```

- `slice(시작, 끝)`은 끝 번호 앞까지 복사한 새 배열이에요. 원본은 그대로예요. `splice(시작, 개수)`는 원본에서 칸을 빼고, 뺀 칸을 배열로 돌려줘요.
- `sort()`는 숫자도 글자로 보고 첫 글자부터 비교해서 `[ 10000, 4500, 5000, 900 ]`처럼 나와요. 숫자 오름차순은 `sort((a, b) => a - b)`예요.
- `sort`와 `splice`는 원본을 바꿔요. 원본을 지키려면 `[...xs].sort(...)`처럼 복사해서 써요.
- `find`는 조건에 맞는 첫 칸 하나를 돌려주고, 없으면 `undefined`예요. `filter`는 맞는 칸을 모두 담은 배열이에요.
- `reduce((합계, 칸) => 새 합계, 처음 값)`은 칸을 하나씩 더해 값 하나로 합쳐요. 빈 배열에서는 처음 값이 꼭 있어야 해요.
- `const b = a`는 복사가 아니라 이름 하나를 더 붙이는 거예요. 복사는 `const b = [...a]`예요.
- 구조 분해는 `const [a, b] = xs;`(순서로)와 `const { name, price } = m;`(키 이름으로)예요.

| 하는 일 | JS | 파이썬 |
| --- | --- | --- |
| 일부 뽑기 | `menus.slice(1, 3)` | `menus[1:3]` |
| 원본에서 빼기 | `menus.splice(1, 2)` | `del menus[1:3]` |
| 숫자 정렬 | `prices.sort((a, b) => a - b)` | `prices.sort()` |
| 합계 | `prices.reduce((s, p) => s + p, 0)` | `sum(prices)` |
| 이어 붙이기 | `[...a, ...b]` | `a + b` |
| 복사 | `[...a]` | `a.copy()` |
| 꺼내 담기 | `const [x, y] = xs;` | `x, y = xs` |

## 실습

`~/js-basics/main.js`를 아래 내용으로 바꾸고 저장해요. 저장하면 Prettier가 줄을 정리해요.

```js
const menus = ["아메리카노", "라떼", "모카", "녹차"];
const part = menus.slice(1, 3);
console.log(part);
console.log(menus);
```

```bash
node main.js
```

```
[ '라떼', '모카' ]
[ '아메리카노', '라떼', '모카', '녹차' ]
```

`slice(1, 3)`을 `splice(1, 2)`로 바꾸고 다시 저장해서 실행해요. 원본까지 바뀌는지 봐요.

```
[ '라떼', '모카' ]
[ '아메리카노', '녹차' ]
```

숫자 정렬의 함정을 직접 확인해요.

```js
const prices = [5000, 4500, 10000, 900];
prices.sort();
console.log(prices);
prices.sort((a, b) => a - b);
console.log(prices);
```

```
[ 10000, 4500, 5000, 900 ]
[ 900, 4500, 5000, 10000 ]
```

장바구니 합계는 `reduce`로 구해요.

```js
const cart = [
  { name: "아메리카노", price: 4500, qty: 2 },
  { name: "라떼", price: 5000, qty: 1 },
  { name: "모카", price: 5500, qty: 1 },
];
const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
console.log(total);
```

```
19500
```

배열을 복사하고 풀어 담아 봐요.

```js
const hot = ["아메리카노", "라떼"];
const cold = ["에이드", "스무디"];
const all = [...hot, ...cold];
const [first, second] = all;
console.log(all);
console.log(first, second);
```

```
[ '아메리카노', '라떼', '에이드', '스무디' ]
아메리카노 라떼
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `menus.slice(1, 3)` | 1번부터 3번 앞까지 복사한 새 배열 |
| `menus.slice(-2)` | 뒤에서 두 칸 |
| `menus.splice(1, 2)` | 1번부터 2개를 원본에서 빼고 돌려줘요 |
| `prices.sort((a, b) => a - b)` | 숫자 오름차순 (원본이 바뀌어요) |
| `cart.find((m) => m.price >= 5000)` | 조건에 맞는 첫 칸, 없으면 `undefined` |
| `prices.some((p) => p >= 5500)` | 하나라도 맞으면 `true` |
| `prices.every((p) => p >= 5000)` | 모두 맞아야 `true` |
| `prices.reduce((s, p) => s + p, 0)` | 칸을 더해 값 하나로 |
| `[...a, ...b]` | 두 배열을 이은 새 배열 |
| `Math.max(...prices)` | 배열의 칸을 값으로 하나씩 넘겨요 |
| `const [a, b] = xs;` | 앞 두 칸을 변수에 담아요 |
| `const { name } = m;` | 키 이름으로 꺼내 담아요 |

## 문제 해결

| 메시지나 증상 | 원인 | 해결 |
| --- | --- | --- |
| `[ 10000, 4500, 5000, 900 ]` | `sort()`가 숫자를 글자로 비교했어요 | `sort((a, b) => a - b)` |
| `sort` 결과가 그대로예요 | 중괄호를 열고 `return`을 빼먹었어요 | 한 줄로 쓰거나 `return a - b;` |
| 원본 배열이 바뀌었어요 | `sort`, `splice`는 원본을 바꿔요 | `[...xs].sort(...)`로 복사해서 써요 |
| `TypeError: Reduce of empty array with no initial value` | 빈 배열에 처음 값 없이 `reduce`를 썼어요 | `reduce(..., 0)` |
| `TypeError: Cannot read properties of undefined (reading 'price')` | `find`가 못 찾아서 `undefined`예요 | `if (hit) { ... }`로 먼저 물어요 |
| `Math.max(prices)`가 `NaN` | 배열을 통째로 넘겼어요 | `Math.max(...prices)` |
| `a`도 같이 바뀌었어요 | `const b = a`는 같은 배열에 이름을 하나 더 붙인 거예요 | `const b = [...a]` |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        슬라이드에 넣은 main.js 조각
  demo.js          Prettier로 정리한 코드를 out/에 만들어요
  run_node.js      조각마다 node main.js를 실제로 실행해 out/node.json에 담아요
  gen.py, lib.py, parts/   이 챕터의 장 생성
js-arrays-2-slides.html   배포용 HTML
js-arrays-2-slides.pdf    슬라이드 PDF
```

터미널 줄은 `run_node.js`가 `~/js-basics`에서 Node.js v22.23.5로 실제로 실행한 출력이에요. 오류의 Node 안쪽 `at` 줄은 한 줄로 접어 보여 줘요. 검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/demo.js
node tools/run_node.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-arrays-2-slides.html
node ../tools/export.js slides js-arrays-2-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 70 · JS 5: 배열과 객체로 값 묶어 쓰기](../70-js-arrays-objects) · [커리큘럼](../README.md) · [다음: 72 · JS 7: JSON으로 데이터 저장하고 주고받기 →](../72-js-json)

<!-- /curriculum:nav -->
