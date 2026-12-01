# 58 · HTML 5 (입력 폼)

> 54~57에서 만든 프로필 페이지는 읽기만 할 수 있었어요. 이번에는 방문자가 이름과 메시지를 적어 보내는 메시지 보내기 페이지(`contact.html`)를 더해요. 칸을 만드는 태그와 속성을 하나씩 배우고, 보내기를 누르면 적은 값이 주소 뒤에 `?이름=값` 짝으로 실리는 것을 실제 Chrome 화면으로 확인해요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/58-html-forms/html-forms-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/58-html-forms/html-forms-slides.pdf) | [57 · HTML 4: 목록과 표](../57-html-lists-tables) | [59 · HTML 6: 의미 있는 태그로 페이지 완성하기](../59-html-semantic) |

<!-- /curriculum:top -->

## 학습 목표

- `form`의 `action`으로 보낼 페이지를 정하고, 보내기를 누르면 주소가 `thanks.html?nickname=haneul`처럼 바뀌는 것을 읽어요.
- `input`의 `type`(text, password, email, number, date, checkbox, radio)으로 칸 종류를 바꿔요.
- `name`이 주소에 실리는 이름이고, 값은 적은 글자나 `value`라는 것을 말할 수 있어요.
- `label`의 `for`와 칸의 `id`를 맞춰 글자를 눌러도 칸이 골라지게 해요.
- `select`와 `option`, `textarea`, `button`으로 고르는 칸, 여러 줄 칸, 보내기 버튼을 만들어요.
- `required`, `placeholder`, `min`, `max`, `checked`를 붙이고 Chrome이 띄우는 말풍선을 읽어요.
- `method`를 안 적으면 get이라 값이 주소에 실리고, post는 요청 안쪽에 담긴다는 차이를 말할 수 있어요.

## 시작하기 전에

| 할 일 | 챕터 |
| --- | :---: |
| 딕셔너리 `{"menu": "latte"}`(이름과 값의 짝) | 15 |
| 웹 서버와 앱 서버 | 31 |
| `DATE` 값 `'2026-12-05'` | 36 |
| `INSERT`의 `%s` 자리 | 44 |
| VS Code, Live Preview, Prettier, `~/profile` 폴더 | 54 |
| `a href`로 메뉴 줄 만들기, `about.html` | 56 |

새로 설치할 것은 없어요. VS Code로 `~/profile` 폴더를 열고 Live Preview로 봐요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 들어가기 | 3~4 | `contact.html`과 `thanks.html` 더하기, 메뉴 줄에 링크 하나, 오늘 끝에 만들 페이지 |
| 1 · 왜 필요한가 | 5~7 | 읽기만 하는 페이지, 큰 그림(브라우저, 주소, 서버 프로그램, 데이터베이스), 가장 작은 폼 |
| 2 · 글자 칸 만들기 | 8~16 | input 한 줄 뜯어 보기, `name`과 `&`, `placeholder`와 `value`, password, email, number(`min` `max`), date, `label`의 `for`와 `id`, Prettier가 나눈 줄 |
| 3 · 고르는 칸 | 17~20 | checkbox(같은 `name`, 다른 `value`), radio(`checked`), `select`와 `option`, `textarea` |
| 4 · 보내기 | 21~25 | 보내기를 누르면 생기는 네 단계, `required`, get과 `%`로 바뀐 한글, post 그림, 앞 챕터와 이어 보기 |
| 5 · 오류와 함정 | 26~30 | radio `name`이 다름, `for`와 `id`가 다름, `name` 빠짐, checkbox `value` 빠짐, form 밖의 button |
| 6 · 실제 상황 | 31~33 | 프로필 메시지 보내기 페이지, 카페 하루 주문서, 주문 주소를 이름과 값 두 칸으로 읽기 |
| 정리 | 34~36 | 막힐 때 보는 표, 폼을 만드는 다섯 단계, 한 장으로 보는 폼 태그 |

## 핵심 개념

```
contact.html                      보내기를 누르면                  thanks.html?name=...&email=...
┌──────────────────────┐         1. 검사 (required, email, min)
│ <form action="...">  │  ──▶    2. name이 있는 칸만 모으기   ──▶  주소 뒤 ?이름=값&이름=값
│   칸, 칸, 칸, button │         3. &로 잇고 한글은 %로
└──────────────────────┘         4. action 주소로 이동
```

| 칸 | 태그 | 주소에 실리는 값 |
| --- | --- | --- |
| 글자 한 줄 | `<input type="text" name="nickname" />` | 적은 글자 |
| 비밀번호 | `<input type="password" name="pw" />` | 적은 글자 그대로 (화면만 점) |
| 이메일 | `<input type="email" name="email" />` | 적은 글자, `@`는 `%40` |
| 숫자 | `<input type="number" name="qty" min="1" max="10" />` | 적은 숫자 |
| 날짜 | `<input type="date" name="day" />` | `2026-12-05` |
| 여러 개 고르기 | `<input type="checkbox" name="like" value="ai" />` | 고른 것의 `value`마다 한 짝 |
| 하나만 고르기 | `<input type="radio" name="size" value="large" />` | 고른 것의 `value` |
| 목록 | `<select name="menu"><option value="latte">` | 고른 `option`의 `value` |
| 여러 줄 | `<textarea name="msg"></textarea>` | 적은 글, 줄바꿈은 `%0D%0A` |

## 실습

`~/profile` 폴더를 VS Code로 열고 아래 파일을 만들어요. 저장(`Ctrl+S`, Mac `cmd+S`)하면 Prettier가 줄을 정리해요(54). Live Preview로 `contact.html`을 열어요.

### 1. 받을 페이지 만들기 (`thanks.html`)

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>잘 받았어요</title>
  </head>
  <body>
    <h1>잘 받았어요</h1>
    <p>보낸 값은 주소창에서 볼 수 있어요.</p>
  </body>
</html>
```

### 2. 가장 작은 폼 (`contact.html`)

`contact.html`의 `body` 안에 적어요.

```html
<form action="thanks.html">
  <input type="text" name="nickname" />
  <button>보내기</button>
</form>
```

칸에 `haneul`을 적고 보내기를 누르면 주소가 이렇게 바뀌어요.

```
http://127.0.0.1:3000/thanks.html?nickname=haneul
```

### 3. label로 이름표 붙이기

```html
<form action="thanks.html">
  <p>
    <label for="email">이메일</label>
    <input type="email" id="email" name="email" />
  </p>
  <button>보내기</button>
</form>
```

"이메일" 글자를 누르면 칸에 커서가 들어가요. `@` 없이 `haneul`만 적고 보내면 Chrome이 말풍선을 띄워요.

```
이메일 주소에 '@'를 포함해 주세요. 'haneul'에 '@'가 없습니다.
```

### 4. checkbox로 여러 개 고르기

```html
<form action="thanks.html">
  <p>관심 있는 것</p>
  <label><input type="checkbox" name="like" value="ai" /> AI</label>
  <label><input type="checkbox" name="like" value="web" /> 웹</label>
  <label><input type="checkbox" name="like" value="data" /> 데이터</label>
  <p><button>보내기</button></p>
</form>
```

AI와 웹을 골라 보내면 고른 것마다 한 짝씩 실려요.

```
http://127.0.0.1:3000/thanks.html?like=ai&like=web
```

### 5. required로 빈 칸 막기

```html
<form action="thanks.html">
  <p>별명 <input type="text" name="nickname" required /></p>
  <p>답장 받을 곳</p>
  <label>
    <input type="radio" name="reply" value="email" required />
    이메일
  </label>
  <label><input type="radio" name="reply" value="none" /> 안 받아요</label>
  <p><button>보내기</button></p>
</form>
```

아무것도 안 적고 누르면 `이 입력란을 작성하세요.`, 별명만 적고 누르면 `다음 옵션 중 하나를 선택하세요.`가 떠요. 둘 다 채우면 보내져요.

```
http://127.0.0.1:3000/thanks.html?nickname=haneul&reply=email
```

### 6. 메시지 보내기 페이지 완성하기

`contact.html` 전체예요. 56에서 만든 `index.html`, `about.html`의 메뉴 줄에도 `| <a href="contact.html">메시지 보내기</a>`를 더해요.

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>메시지 보내기</title>
  </head>
  <body>
    <p>
      <a href="index.html">홈</a> | <a href="about.html">소개</a> |
      <a href="index.html#contact">연락처</a> |
      <a href="contact.html">메시지 보내기</a>
    </p>
    <h1>메시지 보내기</h1>
    <form action="thanks.html">
      <p>
        <label for="name">이름</label>
        <input type="text" id="name" name="name" required />
      </p>
      <p>
        <label for="email">이메일</label>
        <input
          type="email"
          id="email"
          name="email"
          placeholder="haneul@example.com"
          required
        />
      </p>
      <p>
        <label for="topic">무엇에 대한 이야기인가요</label>
        <select id="topic" name="topic">
          <option value="hello">인사</option>
          <option value="study">같이 공부하기</option>
          <option value="job">일 제안</option>
        </select>
      </p>
      <p>
        답장
        <label>
          <input type="radio" name="reply" value="yes" checked />
          받을래요
        </label>
        <label><input type="radio" name="reply" value="no" /> 괜찮아요</label>
      </p>
      <p><label for="msg">하고 싶은 말</label></p>
      <textarea id="msg" name="msg" rows="4" cols="40"></textarea>
      <p><button>보내기</button></p>
    </form>
  </body>
</html>
```

이름 박지수, 이메일 jisu@example.com, 같이 공부하기, 받을래요, "같이 HTML 공부해요"를 넣고 보낸 주소예요. 주소창은 한글로 보여 주지만 실제로 가는 주소는 이렇게 `%`로 바뀌어 있어요.

```
http://127.0.0.1:3000/thanks.html?name=%EB%B0%95%EC%A7%80%EC%88%98&email=jisu%40example.com&topic=study&reply=yes&msg=%EA%B0%99%EC%9D%B4+HTML+%EA%B3%B5%EB%B6%80%ED%95%B4%EC%9A%94
```

### 7. 카페 하루 주문서 (`~/cafe-site/order.html`)

```html
<h1>카페 하루 주문서</h1>
<form action="thanks.html">
  <p>
    <label for="menu">메뉴</label>
    <select id="menu" name="menu">
      <option value="americano">아메리카노 4000원</option>
      <option value="latte">카페라테 4500원</option>
    </select>
  </p>
  <p>
    크기
    <label>
      <input type="radio" name="size" value="regular" checked />
      보통
    </label>
    <label><input type="radio" name="size" value="large" /> 크게</label>
  </p>
  <p>
    추가
    <label><input type="checkbox" name="add" value="shot" /> 샷</label>
    <label><input type="checkbox" name="add" value="syrup" /> 시럽</label>
  </p>
  <p>
    <label for="qty">수량</label>
    <input type="number" id="qty" name="qty" min="1" max="10" value="1" />
  </p>
  <p>
    <label for="day">찾으러 갈 날</label>
    <input type="date" id="day" name="day" required />
  </p>
  <p><button>주문하기</button></p>
</form>
```

카페라테, 크게, 샷, 2잔, 12월 5일을 골라 주문한 주소예요.

```
http://127.0.0.1:3000/thanks.html?menu=latte&size=large&add=shot&qty=2&day=2026-12-05
```

## 명령어 요약

| 태그와 속성 | 하는 일 |
| --- | --- |
| `<form action="thanks.html">` | 안의 칸을 모아 보낼 페이지 정하기 |
| `<form action="thanks.html" method="get">` | 값을 주소에 싣기 (안 적어도 get) |
| `<input type="text" name="nickname" />` | 글자 한 줄 칸, 주소에 `nickname=`으로 실려요 |
| `<input type="password" name="pw" />` | 적은 글자를 점으로 가리는 칸 |
| `<input type="email" name="email" />` | `@`가 없으면 보내기 전에 막는 칸 |
| `<input type="number" name="qty" min="1" max="10" value="1" />` | 숫자 칸, 범위와 처음 값 |
| `<input type="date" name="day" />` | 달력에서 날을 고르는 칸 |
| `<input type="checkbox" name="like" value="ai" />` | 여러 개 고르기 |
| `<input type="radio" name="size" value="large" checked />` | 같은 `name` 중 하나만 고르기 |
| `<label for="email">이메일</label>` | `id="email"`인 칸의 이름표 |
| `<select name="menu">` | 접힌 목록 |
| `<option value="latte">카페라테</option>` | 목록의 보기 하나 |
| `<textarea name="msg" rows="4" cols="40"></textarea>` | 여러 줄 칸 |
| `<button>보내기</button>` | form 안에서 누르면 보내기 |
| `required` | 비어 있으면 보내지 않기 |
| `placeholder="haneul@example.com"` | 칸에 흐린 안내 글 |

## 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| radio 두 개가 동시에 골라져요 | 같은 질문의 radio `name`이 서로 달라요 | `name`을 똑같이 맞추기 |
| "이메일" 글자를 눌러도 칸이 안 골라져요 | `label`의 `for`와 칸의 `id` 글자가 달라요 | `for`에 칸의 `id`를 그대로 적기 |
| 적은 값이 주소에 안 보여요 | 그 칸에 `name`이 없어요 | `name="nickname"`처럼 이름 붙이기 |
| checkbox를 골랐는데 `like=on`이 실려요 | `value`가 없어요 | `value="ai"`처럼 고른 것마다 값 붙이기 |
| 보내기를 눌러도 주소가 그대로예요 | `button`이 `</form>` 뒤에 있어요 | `button`을 `</form>` 앞으로 옮기기 |
| `이 입력란을 작성하세요.` | `required` 칸이 비어 있어요 | 칸을 채우고 다시 보내기 |
| `값은 10 이하여야 합니다.` | `max="10"`보다 큰 수를 적었어요 | 범위 안의 수 적기 |
| 말풍선이 영어로 나와요 | 브라우저 언어가 영어예요 | 뜻은 같아요. 말풍선 글은 브라우저가 정해요 |
| 주소의 한글이 `%ED%95%98...`로 보여요 | 주소에는 한글을 `%` 글자로 바꿔 실어요 | 정상이에요. 주소창은 읽기 좋게 한글로 보여 줘요 |

## 강사용

<details>
<summary>만든 방법과 다르게 보여 준 곳</summary>

- 브라우저 화면은 모두 실제 Chromium 창을 찍은 그림이에요. 리눅스에서 `python3 -m http.server 3000 --bind 127.0.0.1`로 Live Preview 주소(`127.0.0.1:3000`)를 흉내 내고, 한국어로 설정한 창을 xvfb 위에 띄워 주소창과 검사 말풍선까지 찍었어요. 그래서 창 모양이 수강생의 Chrome과 조금 다를 수 있어요.
- 실습 페이지는 `tools/pages.py`가 만들고 Prettier 3.8로 정리했어요. 덱의 코드는 정리한 뒤의 파일을 그대로 옮겼어요.
- post는 서버 프로그램이 있어야 받을 수 있어서 그림으로만 보여 줘요(24쪽). Live Preview에서 post를 보내는 장면은 넣지 않았어요.
- 6파트의 방문자 이름(박지수)과 메시지는 예시로 넣은 값이에요.
- 큰 그림의 서버 프로그램과 데이터베이스는 "백엔드 수업에서 만들어요"로만 적고, 44의 `INSERT`와 이어 보기 표(25쪽)에서만 이름을 꺼내요.

</details>

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json              슬라이드 순서와 파트 구분
  *.html                 한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py                 이 챕터의 장 생성
  pages.py               실습 페이지 22개를 pages/에 만들기
  shots.js               실제 Chromium으로 브라우저 화면 찍기
  demo.sh                pages.py, Prettier, 서버, shots.js를 차례로 실행
  demo.log               찍을 때 주소창의 실제 주소와 말풍선 글
  boxes.json             그림 속 칸의 자리 (덱의 지시선과 강조에 써요)
  img/                   찍은 브라우저 화면
html-forms-slides.html   배포용 HTML
html-forms-slides.pdf    슬라이드 PDF
```

그림과 출력은 `bash tools/demo.sh`로 다시 만들어요. Chromium(Playwright), `xvfb-run`, ImageMagick, `fonts-nanum`, Prettier가 필요해요. 공용 도구는 맨 위 [tools/](../tools)에 있어요. 명령은 이 폴더에서 쳐요.

```bash
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/build_player.js slides html-forms-slides.html
node ../tools/export.js slides html-forms-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 57 · HTML 4: 목록과 표](../57-html-lists-tables) · [커리큘럼](../README.md) · [다음: 59 · HTML 6: 의미 있는 태그로 페이지 완성하기 →](../59-html-semantic)

<!-- /curriculum:nav -->
