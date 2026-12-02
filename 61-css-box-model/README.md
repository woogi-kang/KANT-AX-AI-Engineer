# 61 · CSS 2: 박스 모델로 여백과 테두리 주기

> 60에서 색과 글꼴을 바꾼 프로필 페이지(`~/profile`)에 여백과 테두리를 줘요. 모든 태그가 안쪽부터 내용, 안쪽 여백(padding), 테두리(border), 바깥 여백(margin) 네 겹 상자라는 것을 보고, 가운데 좁은 칼럼과 카드, 동그란 프로필 사진까지 만들어요. 고치는 파일은 `style.css` 하나예요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/61-css-box-model/css-box-model-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/61-css-box-model/css-box-model-slides.pdf) | [60 · CSS 1: 글자와 색](../60-css-basics) | [68 · JS 3: 반복문 (for, while, break, continue)](../68-js-loops) |

<!-- /curriculum:top -->

## 학습 목표

- 모든 태그가 상자이고, 안쪽부터 내용, padding, border, margin 네 겹이라는 것을 그림으로 설명할 수 있어요.
- F12 개발자 도구의 박스 그림에서 padding, border, margin 값을 읽을 수 있어요.
- padding과 margin에 값을 하나, 둘, 넷 쓰면 어느 방향이 정해지는지 읽을 수 있어요.
- `border`(굵기, 모양, 색)와 `border-radius`로 카드와 동그란 사진을 만들 수 있어요.
- `max-width`와 `margin: 0 auto`로 상자를 가운데 놓을 수 있어요.
- `box-sizing: border-box`가 왜 필요한지 숫자로 말할 수 있어요.
- 화면만 이상하고 오류 메시지가 없는 문제 세 가지(margin 겹침, `solid` 빠짐, width 없는 `margin: 0 auto`)를 알아봐요.

## 시작하기 전에

- 54의 `~/profile` 폴더, Live Preview(`http://127.0.0.1:3000/index.html`), Prettier(저장할 때 정리)를 그대로 써요.
- 60에서 `index.html`의 `head`에 연결한 `style.css`를 이어서 써요. 60의 글꼴과 색 규칙이 `style.css` 맨 위에 있으면 돼요.
- 59의 블록과 인라인, `header` `main` `article` `aside` `footer`를 이어서 써요. 규칙의 선택자로 이 태그 이름을 그대로 써요.
- 시작 파일은 [tools/stages/s0.css](tools/stages/s0.css)(60이 끝난 모양)이고, 오늘 완성한 모양은 [examples/profile/style.css](examples/profile/style.css)예요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `profile` 폴더의 `style.css` |
| 1 · 왜 필요한가와 큰 그림 | 4~9 | 60 끝 화면의 불편한 점, `p`에 테두리 한 줄, 모든 태그에 테두리를 걸어 보는 상자 지도, 네 겹 그림, F12 박스 그림, 브라우저의 기본 여백 |
| 2 · 안쪽 여백과 바깥 여백 | 10~14 | padding과 margin의 자리, 값 하나·둘·넷, 시계 방향 읽기, `margin-top` 같은 한 방향 속성, 전후 비교(눌러 보기) |
| 3 · 테두리와 카드 | 15~17 | `border`의 굵기·모양·색, `border-radius`, `article`을 카드로 |
| 4 · 크기 | 18~22 | `max-width`, `margin: 0 auto`, 블록과 인라인의 차이, width 300px이 360px이 되는 이유, `box-sizing: border-box` |
| 5 · 오류와 함정 | 23~25 | margin 겹침, `solid` 빠짐, width 없는 `margin: 0 auto` |
| 6 · 실제 상황 | 26~29 | 프로필 가운데 칼럼(눌러 보기), 블로그 글과 카페 메뉴 카드, 머리·바닥 띠, 카페 하루 |
| 정리 | 30~32 | 막힐 때, 속성 정리, 한 장 요약 |

## 핵심 개념

```
margin      바깥 여백: 색이 없고, 위아래는 겹쳐요
  border    테두리: 굵기, 모양, 색
    padding 안쪽 여백: 배경색이 칠해져요
      content  내용: 글자, 그림, 표
```

- 태그 하나가 상자 하나예요. `p`는 블록이라 글이 짧아도 상자가 한 줄 전체를 차지해요.
- 값 하나는 네 방향 모두, 값 둘은 `위아래 좌우`, 값 넷은 `위 오른쪽 아래 왼쪽`(시계 방향)이에요. 한 방향만 바꿀 땐 `margin-bottom`처럼 이름 뒤에 방향을 붙여요.
- `border`는 `굵기 모양 색` 세 값을 한 줄에 써요. 모양(`solid`)이 빠지면 선이 안 보여요.
- `border-radius: 50%`를 가로세로가 같은 사진에 주면 동그라미가 돼요.
- `width`는 기본이 내용 상자의 가로예요. padding과 border가 바깥에 더해져서 화면 폭이 커져요. `* { box-sizing: border-box; }`를 맨 위에 넣으면 width가 테두리까지 포함한 폭이에요.
- `margin: 0 auto`는 남는 자리를 양옆에 반반 나눠요. `width`나 `max-width`가 먼저 있어야 해요.
- 인라인 태그(`span`, `a`, `strong`)는 위아래 margin이 안 먹어요. 위아래 여백이 필요하면 블록 태그에 줘요.
- 위 상자의 `margin-bottom`과 아래 상자의 `margin-top`이 만나면 더해지지 않고 큰 값 하나만 남아요.

## 실습

과제: 60까지 만든 `~/profile`의 `style.css`에 규칙을 더해서 가운데 좁은 칼럼에 카드와 동그란 사진이 있는 페이지로 만들어요. 규칙을 하나 더할 때마다 저장하고 Live Preview 화면이 어떻게 바뀌는지 봐요. 규칙은 `style.css`의 60 규칙 아래에 이어서 적어요.

1. 모든 태그에 테두리를 걸어서 상자 지도를 봐요. 보고 나면 이 규칙은 지워요.

   ```css
   * {
     border: 1px solid red;
   }
   ```

2. 글자가 창 가장자리에 붙지 않게 안쪽 여백을 줘요.

   ```css
   body {
     margin: 0;
   }
   header,
   main,
   footer {
     padding: 24px;
   }
   section {
     margin-bottom: 32px;
   }
   ```

3. 공부 일기 `article`을 카드로 만들고 사진을 동그랗게 해요.

   ```css
   article {
     border: 2px solid #c9ced8;
     border-radius: 12px;
     background-color: #ffffff;
     padding: 16px 20px;
     margin-bottom: 16px;
   }
   img {
     border-radius: 50%;
   }
   ```

4. 머리, 본문, 바닥을 가운데 좁은 칼럼으로 놓고, width 계산을 padding과 border까지 포함해요.

   ```css
   * {
     box-sizing: border-box;
   }
   header,
   main,
   footer {
     max-width: 720px;
     margin: 0 auto;
   }
   ```

5. 머리와 바닥에 띠를 만들어요.

   ```css
   body {
     background-color: #f6f5f1;
   }
   header {
     background-color: #e5ecfa;
     border-radius: 0 0 16px 16px;
   }
   footer {
     background-color: #3f5873;
     color: #ffffff;
     border-radius: 16px 16px 0 0;
   }
   ```

6. Live Preview 화면에서 F12를 누르고 Elements에서 `article`을 골라 오른쪽 아래 박스 그림의 숫자를 읽어 봐요. 위 규칙대로면 테두리 2, 안쪽 여백 위아래 16 좌우 20, 아래 바깥 여백 16이에요.

완성한 모양은 [examples/profile/style.css](examples/profile/style.css)이고, 같은 규칙에 색만 바꾼 카페 하루는 [examples/cafe-site/style.css](examples/cafe-site/style.css)예요. 단계마다 화면이 어떻게 바뀌는지는 [tools/stages](tools/stages)의 `s0.css`부터 `s6.css`를 같은 순서로 열어 보면 돼요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `padding: 16px 20px;` | 안쪽 여백. 값 둘은 위아래 16px, 좌우 20px |
| `margin: 0 auto;` | 바깥 여백. 위아래 0, 좌우는 남는 자리를 반반 |
| `margin-bottom: 16px;` | 아래쪽 바깥 여백만 |
| `border: 2px solid #c9ced8;` | 테두리 굵기, 모양, 색 |
| `border-radius: 12px;` | 모서리를 둥글게. 50%는 동그라미 |
| `max-width: 720px;` | 이 폭보다 넓어지지 않게 막아요 |
| `box-sizing: border-box;` | width에 padding과 border를 포함해요 |
| `background-color: #ffffff;` | 상자 바탕색 |

## 문제 해결

모두 오류 메시지가 없고 화면만 이상한 경우예요. F12 Elements의 박스 그림으로 값을 확인해요.

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 글자가 창 가장자리에 붙어요 | 안쪽 여백이 0이에요 | `padding: 24px;` |
| width를 줬는데 더 넓어요 | padding과 border가 더해져요 | `* { box-sizing: border-box; }` |
| `span`에 `margin-top`이 안 먹어요 | 인라인은 위아래 margin을 무시해요 | 블록 태그에 줘요 |
| 위아래 상자 사이가 좁아요 | margin 두 개가 겹쳐 큰 쪽만 남아요 | 한 방향에만 줘요 |
| 테두리가 안 보여요 | `solid`가 빠졌어요 | `border: 2px solid 색;` |
| `margin: 0 auto`가 안 먹어요 | `width`나 `max-width`가 없어요 | `max-width: 720px;`를 먼저 줘요 |
| 규칙을 저장해도 안 바뀌어요 | 저장을 안 했거나 `;`를 빠뜨렸어요 | 탭의 ●를 확인하고 윗줄 `;`를 봐요 (60) |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
examples/
  profile/       오늘 완성한 프로필 페이지 (index.html은 59에 link 한 줄만 더했어요)
  cafe-site/     카페 하루, 같은 규칙에 색만 바꿈
slides/
  deck.json      슬라이드 순서와 파트 구분
  *.html         한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py         이 챕터의 장 생성
  stages/        단계별 CSS (s0 = 60 끝, s6 = 완성). shots.js가 단계마다 따로 찍어요
  samples/       padding과 margin, 값 개수, margin 겹침 같은 짧은 페이지
  shots.js       Chromium 캡처, 상자 위치, F12 박스 그림에 쓴 계산된 값
  out/           캡처와 boxes.json, shots.log
css-box-model-slides.html   배포용 HTML
css-box-model-slides.pdf    슬라이드 PDF
```

- 브라우저 화면은 `127.0.0.1:3000`에서 연 실제 Chromium 캡처이고, 리눅스에서 찍어서 나눔고딕으로 보여요. 네 겹 그림, F12 박스 그림, border와 border-radius 견본은 슬라이드에 같은 CSS로 직접 그렸고, F12 그림의 숫자는 브라우저가 계산한 값(`getComputedStyle`)이에요.
- 14장(전후 비교)과 26장(프로필 가운데 칼럼)은 가운데 막대를 끄는 눌러 보기 장이에요. PDF에는 막대가 놓인 처음 화면이 들어가요.
- `s0.css`는 60 챕터 브랜치의 실제 끝 CSS예요(글꼴 맑은 고딕, 제목 44px, `.hello` 클래스까지). 60의 `style.css`가 `s0.css`와 다르면 `tools/stages/s0.css`를 60의 끝 모양으로 바꾸고 `node tools/shots.js tools/out`을 다시 쳐요.

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
node tools/shots.js tools/out
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides css-box-model-slides.html
node ../tools/export.js slides css-box-model-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 60 · CSS 1: 글자와 색](../60-css-basics) · [커리큘럼](../README.md) · [다음: 68 · JS 3: 반복문 (for, while, break, continue) →](../68-js-loops)

<!-- /curriculum:nav -->
