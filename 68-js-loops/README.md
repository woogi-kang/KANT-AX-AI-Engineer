# 68 · JS 3: 반복문 (for, while, break, continue)

> 18에서 파이썬으로 배운 반복을 자바스크립트로 옮겨요. 66에서 만든 `~/js-basics` 폴더의 `main.js`를 고쳐 가며 for, while, break, continue, 반복 안의 반복을 VS Code 터미널에서 `node main.js`로 실행해 확인해요. 67의 `i++`, `+=`, if, switch를 반복 안에서 같이 써요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/68-js-loops/js-loops-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/68-js-loops/js-loops-slides.pdf) | [66 · JS 1: 자바스크립트 시작과 값](../66-js-values) | [69 · JS 4: 함수](../69-js-functions) |

<!-- /curriculum:top -->

## 학습 목표

- 반복을 시작, 조건, 실행, 바꾸기 네 단계로 나눠 읽을 수 있어요.
- `for (let i = 1; i <= 5; i++) { }`의 세 칸이 언제 실행되는지 순서대로 말할 수 있어요.
- 18의 `range()`를 for 머리로 바꿔 적을 수 있어요.
- 반복 앞에서 만든 변수에 합계와 개수를 쌓을 수 있어요.
- 몇 번 돌지 모를 때 while을 쓰고, 조건을 바꾸는 줄을 빼먹으면 반복이 끝나지 않고, `Ctrl+C`로 멈춘다는 것을 알아요.
- break와 continue의 차이를 같은 예제로 설명할 수 있어요.
- 안쪽 반복의 break와 switch 안의 break가 어디까지 끝내는지 알아요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 `main.js`를 그대로 써요. VS Code에서 폴더를 열고 Terminal > New Terminal(Windows `Ctrl+`\`, Mac `control+`\`)로 터미널을 열어요.
- `node -v`를 쳐서 버전이 나오면 준비가 끝났어요. 설치는 66에서 했어요.
- 67의 `i++`, `+=`, `%`, `===`, `&&`, if, switch를 반복 안에서 써요.
- 18의 파이썬 for, `range()`, while, break, continue와 나란히 보여 줘요. 18을 다시 열어 두면 비교하기 좋아요.
- 예제마다 `main.js` 내용을 통째로 바꿔 쓰고 저장한 뒤 `node main.js`를 쳐요. 저장만 해서는 다시 실행되지 않아요. `↑` 키를 누르면 방금 친 명령이 다시 나와요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 VS Code 터미널 |
| 1 · 왜 필요한가와 큰 그림 | 4~7 | 같은 줄 다섯 번, 네 단계 고리, 가장 짧은 for, 머리가 실행되는 순서 |
| 2 · for 자세히 | 8~12 | 세미콜론으로 나눈 세 칸, `range()`와 for 머리, 중괄호가 정하는 범위, 합계, if로 세기 |
| 3 · while과 무한 반복 | 13~18 | 18의 while과 비교, 몇 번 돌지 모를 때, do...while(이름만), 무한 반복과 `Ctrl+C`로 멈추기, for와 while 고르기 |
| 4 · 멈추기, 건너뛰기, 겹치기 | 19~25 | break, continue, 둘을 나란히, `while (true)`와 break, 반복 안의 반복, 안쪽 break, 파이썬과 JS 비교표 |
| 5 · 오류와 함정 | 26~29 | 머리의 쉼표, 머리의 const, `<`와 `<=`, 거꾸로 세면서 `i++` |
| 6 · 실제 상황 | 30~32 | 카페 예약 시간표, 잔 수별 가격표, 일주일 영업 안내(switch) |
| 정리 | 33~34 | 막힐 때, 한 장 요약 |

## 핵심 개념

```
for (let i = 1; i <= 5; i++) {     시작: 처음 한 번
  console.log(i);                  조건: 한 바퀴 돌기 전마다 물어요
}                                  실행: { } 안
                                   바꾸기: 한 바퀴가 끝날 때마다
```

- 반복은 시작, 조건, 실행, 바꾸기 네 단계예요. 조건이 false가 되면 반복이 끝나고 다음 줄로 가요.
- for는 시작, 조건, 바꾸기를 머리 한 줄에 세미콜론 두 개로 나눠 적어요. 쉼표가 아니에요.
- 반복할 범위는 들여쓰기가 아니라 `{ }`가 정해요. 한 줄이라도 `{ }`로 감싸요.
- 반복에서 바뀌는 이름은 `let`으로 만들어요. 합계와 개수는 반복 앞에서 만들고 안에서 쌓아요.
- 횟수를 알면 for, "~인 동안"만 알면 while이에요. while은 조건을 바꾸는 줄을 직접 적어야 해요.
- break는 반복을 끝내고, continue는 이번 바퀴만 건너뛰어요. 둘 다 자기를 감싼 가장 가까운 반복 하나에만 먹어요. switch 안의 break는 switch만 끝내요.
- 무한 반복이면 터미널을 누르고 `Ctrl+C`(Mac도 `control+C`)로 멈춰요. `^C`가 찍히고 `$`가 다시 나오면 멈춘 거예요. 고쳐서 저장한 뒤 다시 실행해요.

| 파이썬(18) | 자바스크립트(68) |
| --- | --- |
| `for i in range(1, 6):` | `for (let i = 1; i <= 5; i++) {` |
| `while money >= 4500:` | `while (money >= 4500) {` |
| 콜론과 들여쓰기 4칸 | `{ }` (들여쓰기는 Prettier가 2칸) |
| `i += 1` | `i++;` 또는 `i += 1;` |
| `break` / `continue` | `break;` / `continue;` |
| 없어요 | `do { } while (조건);` |
| ■ 버튼, `Ctrl+C` | 터미널에서 `Ctrl+C` |

## 실습

예제마다 `main.js`를 아래 코드로 바꾸고 저장한 뒤 터미널에서 실행해요. 출력은 Node.js 22로 실제로 실행한 결과예요.

```bash
node main.js
```

### 1. 가장 짧은 for

```javascript
for (let i = 1; i <= 5; i++) {
  console.log(`${i}번 손님`);
}
```

```
1번 손님
2번 손님
3번 손님
4번 손님
5번 손님
```

### 2. 합계 쌓기

```javascript
let total = 0;
for (let i = 1; i <= 10; i++) {
  total += i;
}
console.log(`1부터 10까지 더하면 ${total}`);
```

```
1부터 10까지 더하면 55
```

### 3. 몇 번 돌지 모를 때 while

```javascript
let money = 10000;
let cups = 0;
while (money >= 4500) {
  money -= 4500;
  cups++;
}
console.log(`${cups}잔, 남은 돈 ${money}원`);
```

```
2잔, 남은 돈 1000원
```

`money -= 4500;` 줄을 지우고 실행하면 조건이 늘 true라서 같은 줄이 끝없이 찍혀요. 터미널을 누르고 `Ctrl+C`로 멈춰요.

### 4. break와 continue

```javascript
for (let cups = 1; cups <= 10; cups++) {
  if (cups * 4500 > 20000) {
    console.log(`${cups}잔이면 2만 원을 넘어요`);
    break;
  }
  console.log(`${cups}잔: ${cups * 4500}원`);
}
```

```
1잔: 4500원
2잔: 9000원
3잔: 13500원
4잔: 18000원
5잔이면 2만 원을 넘어요
```

```javascript
for (let table = 1; table <= 6; table++) {
  if (table === 4) {
    continue;
  }
  console.log(`${table}번 테이블 안내`);
}
```

```
1번 테이블 안내
2번 테이블 안내
3번 테이블 안내
5번 테이블 안내
6번 테이블 안내
```

### 5. 반복 안의 반복

```javascript
for (let dan = 2; dan <= 3; dan++) {
  for (let i = 1; i <= 3; i++) {
    console.log(`${dan} x ${i} = ${dan * i}`);
  }
}
```

```
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
```

### 6. 카페 예약 시간표

```javascript
for (let hour = 9; hour < 18; hour++) {
  if (hour === 12) {
    console.log(`${hour}시 점심시간`);
    continue;
  }
  if (hour >= 14 && hour < 16) {
    console.log(`${hour}시 예약 마감`);
  } else {
    console.log(`${hour}시 예약 가능`);
  }
}
```

```
9시 예약 가능
10시 예약 가능
11시 예약 가능
12시 점심시간
13시 예약 가능
14시 예약 마감
15시 예약 마감
16시 예약 가능
17시 예약 가능
```

나머지 예제(가격표, 일주일 영업 안내, 오류 장의 코드)는 [tools/samples/](tools/samples)에 있어요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `for (let i = 0; i < 5; i++) { }` | 시작, 조건, 바꾸기를 머리에 적고 정한 횟수만큼 돌아요 |
| `for (let i = 0; i < 10; i += 2) { }` | 2씩 뛰어요 |
| `for (let i = 5; i > 0; i--) { }` | 거꾸로 세요 |
| `while (money >= 4500) { }` | 조건이 true인 동안 돌아요 |
| `do { } while (money >= 4500);` | 먼저 한 번 실행하고 조건을 물어요(이름만) |
| `break;` | 반복을 그 자리에서 끝내요 |
| `continue;` | 이번 바퀴의 남은 줄을 건너뛰고 다음 바퀴로 가요 |
| `while (true) { }` | break로만 나가는 반복이에요 |
| `node main.js` | 터미널에서 main.js를 실행해요 |
| `Ctrl+C` | 끝나지 않는 반복을 멈춰요(Mac도 `control+C`) |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 같은 줄이 터미널에 끝없이 찍혀요 | 조건이 늘 true예요(바꾸기 줄이 빠졌거나 방향이 반대예요) | `Ctrl+C`로 멈추고, 바꾸기 줄을 고쳐 저장한 뒤 다시 실행 |
| `SyntaxError: Identifier 'i' has already been declared` | for 머리를 쉼표로 나눴어요(`let i = 0, i < 3, i++`) | 칸 사이를 세미콜론 두 개로 |
| `TypeError: Assignment to constant variable.` | for 머리에 `const`를 썼어요. 첫 바퀴는 돌고 `i++`에서 멈춰요 | `let i`로 |
| 오류 없이 한 번 덜 돌거나 더 돌아요 | `<`와 `<=`를 헷갈렸어요 | 첫 값과 마지막 값을 조건에 넣어 보기 |
| 오류 없이 한 줄만 반복돼요 | `{ }`를 뺐어요. Prettier가 둘째 줄을 맨 앞으로 빼요 | 한 줄이라도 `{ }`로 감싸기 |
| break 뒤에도 반복이 계속돼요 | 그 break가 switch나 안쪽 반복을 끝냈어요 | break가 어느 반복 안에 있는지 보기 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py           이 챕터의 장 생성
  samples/*.js     장에 나오는 main.js 29개 (Prettier 3.8.1 모양, e-comma와 nobrace만 손으로 친 모양)
  run.js           samples를 main.js로 바꿔 node main.js로 실행하고 터미널 내용을 out/console.json에 저장
  py/compare.py    파이썬 비교 출력(out/python.txt)
js-loops-slides.html   배포용 HTML
js-loops-slides.pdf    슬라이드 PDF
```

- 터미널 글자는 `run.js`가 `main.js`를 `node main.js`로 실행해 받은 값이에요(Node.js 22). `script`로 진짜 터미널을 붙여서 숫자 색까지 VS Code 터미널과 같아요. 무한 반복 두 개(`infinite`, `e-wrong`)는 3초 동안 실행한 뒤 그 터미널에 `Ctrl+C`를 눌러 멈추고, 찍힌 줄 수를 셌어요.
- 오류의 경로는 Mac 사용자 폴더처럼 보이게 `/Users/haneul/js-basics`에서 실행했어요. node 안쪽 `at` 줄은 첫 줄만 남기고 줄였다고 장에 적었어요.
- VS Code 편집기와 터미널 창은 그림이에요.
- 반복의 네 단계 색은 모든 장에서 시작 파랑, 조건 주황, 실행 초록, 바꾸기 보라예요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/run.js tools/out/console.json
python3 tools/py/compare.py > tools/out/python.txt
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides js-loops-slides.html
node ../tools/export.js slides js-loops-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 66 · JS 1: 자바스크립트 시작과 값](../66-js-values) · [커리큘럼](../README.md) · [다음: 69 · JS 4: 함수 →](../69-js-functions)

<!-- /curriculum:nav -->
