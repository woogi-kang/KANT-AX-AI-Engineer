# 56 · HTML 3: 링크와 이미지

> 54, 55에서 만든 프로필 페이지(`~/profile/index.html`)에 링크와 사진을 넣어요. `a`의 `href`로 다른 페이지, 다른 사이트, 메일, 전화, 같은 페이지의 자리로 가고, `img`로 그림을 넣어요. 끝에는 홈, 소개, 연락처 메뉴로 두 페이지를 이어서 오늘 과제인 프로필 페이지를 완성해요. 경로는 01의 `cd`, 31의 nginx 주소와 같은 규칙이에요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/56-html-links-images/html-links-images-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/56-html-links-images/html-links-images-slides.pdf) | [55 · HTML 2: 글자 태그](../55-html-text) | [57 · HTML 4: 목록과 표](../57-html-lists-tables) |

<!-- /curriculum:top -->

## 학습 목표

- `<a href="...">글자</a>`의 태그 이름, 속성 이름, 속성 값, 보이는 글자를 나눠 읽어요.
- 주소 전체(절대 경로)와 파일 이름만 적는 상대 경로의 차이를 말할 수 있어요.
- `images/me.png`처럼 폴더 안으로, `../index.html`처럼 한 칸 위로 가는 경로를 적어요.
- 다른 사이트 링크에 `target="_blank"`를 붙이고, `mailto:`, `tel:` 링크를 만들어요.
- `img`의 `src`, `alt`, `width`를 적고, `figure`와 `figcaption`으로 그림과 설명을 묶어요.
- `id="contact"`와 `href="#contact"`, `index.html#contact`로 페이지 안의 자리로 가요.
- 같은 메뉴 줄을 두 페이지 맨 위에 복사해서 서로 오가게 만들어요.
- 깨진 그림과 File not found를 보면 F12 Console과 주소창의 주소를 탐색기와 견줘요.

## 시작하기 전에

| 할 일 | 챕터 |
| --- | :---: |
| `cd 폴더`, `cd ..`, 지금 폴더 `./` | 01 |
| nginx가 주소의 `/` 뒤 파일을 폴더에서 찾아 주는 것, 404 | 31 |
| `~/profile` 폴더, VS Code Live Preview와 Prettier, HTML 뼈대 | 54 |
| `h1` `h2` `p` `hr` 같은 글자 태그 | 55 |

준비물은 54에서 만든 `~/profile` 폴더예요. Live Preview를 켜 두면 주소는 `http://127.0.0.1:3000/index.html`이에요. 얼굴 그림은 이 폴더의 [example/profile/images/me.png](example/profile/images/me.png)를 받아 써도 되고, 내 사진이나 그림을 이름만 `me.png`로 바꿔 넣어도 돼요. 이 그림은 실제 사람 사진이 아니라 덱을 위해 그린 얼굴이에요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 들어가기 | 1~3 | 표지, 순서, `~/profile`에 `about.html`, `images/me.png`, `blog/first.html` 더하기 |
| 1 · 왜 필요한가 | 4~6 | 글자만 있는 페이지와 오늘 끝 모습, 링크를 누르면 브라우저가 서버에 파일을 달라고 하는 그림, `a` 한 줄 |
| 2 · 링크 걸기 | 7~12 | `a`와 `href` 조각 읽기, 주소 전체와 파일 이름, `./`와 폴더 안, `../`, `target="_blank"`, `mailto:`와 `tel:` |
| 3 · 이미지 넣기 | 13~16 | `img`와 `src`(닫는 태그 없음), `alt`, `width`와 `height`, `figure`와 `figcaption` |
| 4 · 메뉴 만들기 | 17~20 | `id`와 `#이름`, 두 페이지에 같은 메뉴, `index.html#contact`, 01 터미널과 31 nginx와 비교 |
| 5 · 오류와 함정 | 21~26 | 폴더 이름이 틀린 깨진 그림(Console), File not found, 대소문자, 띄어 쓴 파일 이름 `%20`, `C:/Users/...` 경로, 빠진 `</a>` |
| 6 · 실제 상황 | 27~30 | 과제 프로필 페이지 전체, 세 페이지 지도, 카페 하루 세 페이지 메뉴, 오시는 길의 지도와 전화 링크 |
| 정리 | 31~33 | 막힐 때 보는 표, 언제 무엇을 쓰나, 한 장 요약 |

## 핵심 개념

```
<a href="about.html">소개 보기</a>
 │  │      │           │
 │  │      │           └ 화면에 보이는 글자
 │  │      └ 속성 값: 누르면 갈 곳
 │  └ 속성 이름
 └ 태그 이름 (anchor)
```

`href`와 `src`에 적는 경로는 지금 페이지가 있는 폴더에서 출발해요.

```
profile/
  index.html      ← 여기서 출발하면
  about.html          "about.html"  또는  "./about.html"
  images/
    me.png            "images/me.png"
  blog/
    first.html        "blog/first.html"
```

`blog/first.html`에서 출발하면 한 칸 위로 올라가야 해서 `../index.html`, `../images/me.png`로 적어요. 01의 `cd ..`과 같아요.

| 쓰고 싶은 곳 | 적는 값 |
| --- | --- |
| 같은 폴더의 파일 | `about.html` |
| 폴더 안의 파일 | `images/me.png` |
| 한 칸 위 폴더의 파일 | `../index.html` |
| 다른 사이트 | `https://github.com/` |
| 같은 페이지의 자리 | `#contact` |
| 다른 페이지의 자리 | `index.html#contact` |
| 메일 쓰기, 전화 걸기 | `mailto:haneul@example.com`, `tel:02-123-4567` |

`img`는 감쌀 글자가 없어서 닫는 태그를 쓰지 않아요. 끝의 `/>`는 Prettier가 붙인 모양이고 없어도 같아요. `width`만 적으면 비율을 지켜 줄이고, `height`까지 적으면 찌그러질 수 있어요.

## 실습

54의 `~/profile` 폴더를 VS Code로 열고 Live Preview를 켠 채로 따라 해요. 파일은 VS Code 탐색기의 새 파일, 새 폴더 버튼으로 만들어요. 저장(`Ctrl+S`, Mac은 `cmd+S`)하면 Prettier가 모양을 맞추고 Live Preview가 다시 그려요.

### 1. 소개 페이지와 첫 링크

`about.html`을 새로 만들어요.

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>김하늘 소개</title>
  </head>
  <body>
    <h1>소개</h1>
    <p>풀스택 AI/AX 엔지니어 과정에서 웹과 AI를 배우고 있어요.</p>
    <p><a href="index.html">홈으로 돌아가기</a></p>
  </body>
</html>
```

`index.html`의 body 안에 소개 페이지로 가는 줄을 더해요.

```html
<p><a href="about.html">더 자세한 소개 보기</a></p>
```

파란 밑줄 글자를 누르면 주소가 `127.0.0.1:3000/about.html`로 바뀌어요.

### 2. 그림 넣기

`images` 폴더를 만들고 `me.png`를 넣은 뒤, `index.html`의 `h1` 아래에 적어요.

```html
<figure>
  <img src="images/me.png" alt="김하늘 얼굴 그림" width="200" />
  <figcaption>직접 그린 제 얼굴이에요</figcaption>
</figure>
```

### 3. 연락처 자리와 메일, GitHub 링크

```html
<h2 id="contact">연락처</h2>
<p>메일: <a href="mailto:haneul@example.com">haneul@example.com</a></p>
<p><a href="https://github.com/" target="_blank">GitHub</a></p>
```

### 4. 두 페이지에 같은 메뉴

`index.html`과 `about.html`의 body 맨 위에 같은 줄을 넣어요. 저장하면 Prettier가 80칸에 맞춰 아래처럼 줄을 나눠요.

```html
<p>
  <a href="index.html">홈</a> | <a href="about.html">소개</a> |
  <a href="index.html#contact">연락처</a>
</p>
<hr />
```

소개 페이지에서 연락처를 누르면 주소가 `127.0.0.1:3000/index.html#contact`로 바뀌고 연락처가 보이는 곳까지 내려가요.

### 5. 한 칸 위로: blog/first.html

`blog` 폴더를 만들고 `first.html`의 body에 적어요.

```html
<p><a href="../index.html">홈으로</a></p>
<h1>HTML로 첫 페이지를 만들었어요</h1>
<img src="../images/me.png" alt="김하늘 얼굴 그림" width="80" />
<p>오늘은 링크와 이미지를 배웠어요.</p>
```

`index.html`에서 이 글로 가는 링크는 `blog/first.html`이에요.

```html
<h2>오늘 쓴 글</h2>
<p><a href="blog/first.html">HTML로 첫 페이지를 만들었어요</a></p>
```

완성한 파일은 이 폴더의 [example/profile](example/profile)에 있어요. 두 번째 예제인 카페 하루 세 페이지(`index.html`, `menu.html`, `location.html`)는 [example/cafe-site](example/cafe-site)에 있어요.

### 과제

CSS 없이 태그만으로 내 프로필 페이지를 만들어요.

1. `index.html`: 이름(`h1`), 사진(`figure`, `img`, `figcaption`), 소개 한두 줄, 연락처(`h2 id="contact"`, 메일 링크, 새 탭으로 여는 사이트 링크 하나)
2. `about.html`: 좀 더 자세한 소개
3. 두 페이지 맨 위에 홈, 소개, 연락처 메뉴

## 명령어 요약

| 태그와 속성 | 하는 일 |
| --- | --- |
| `<a href="about.html">` | 같은 폴더의 다른 페이지로 가요 |
| `<a href="https://github.com/">` | 다른 사이트로 가요 |
| `target="_blank"` | 새 탭에서 열어요. 다른 사이트 링크에 붙여요 |
| `href="mailto:haneul@example.com"` | 메일 앱의 새 편지를 열어요 |
| `href="tel:02-123-4567"` | 휴대폰에서 전화 걸기를 열어요 |
| `href="../index.html"` | 한 칸 위 폴더의 파일로 가요 |
| `<img src="images/me.png" alt="..." width="200" />` | 그림을 그 자리에 그려요 |
| `<figure>`, `<figcaption>` | 그림과 설명을 한 묶음으로 둬요 |
| `id="contact"` | 갈 자리에 이름을 붙여요 |
| `href="#contact"`, `href="index.html#contact"` | 이름 붙인 자리로 가요 |

## 문제 해결

| 보이는 것 | 원인 | 해결 |
| --- | --- | --- |
| 그림 자리에 깨진 표시와 alt 글 | `src`의 폴더나 파일 이름이 틀렸어요 | F12(Mac `cmd+option+I`) Console의 `Failed to load resource: the server responded with a status of 404 (Not Found)` 아래 주소를 탐색기와 견줘요 |
| `File not found` 페이지 | `href`의 파일 이름 오타(`abuot.html`) | 따옴표 안 경로를 끝까지 읽고 이름을 탐색기에서 복사해 붙여요 |
| 내 컴퓨터에선 보이는데 올리면 깨져요 | `Me.png`와 `me.png`처럼 대소문자가 달라요 | 파일과 폴더 이름을 모두 영어 소문자로 짓고 `src`도 똑같이 적어요 |
| 주소에 `%20`이 보여요 | 파일 이름에 띄어쓰기가 있어요 | 띄어쓰기 대신 `-`를 써요(`my-photo.png`) |
| Console에 `net::ERR_UNKNOWN_URL_SCHEME` | `src`에 `C:/Users/...` 같은 내 컴퓨터 경로를 적었어요 | 그림을 `profile/images`로 복사하고 `images/me.png`로 적어요 |
| `blog` 안 페이지에서만 깨져요 | `../`를 빠뜨렸어요 | `../index.html`, `../images/me.png`로 적어요 |
| 아래 글이 모두 파란 밑줄 | `</a>`가 없어요 | `소개 보기</a></p>`처럼 a를 먼저 닫고 p를 닫아요 |
| `#contact`를 눌러도 안 움직여요 | 그 페이지에 `id="contact"`가 없어요 | 다른 페이지에 있으면 `index.html#contact`로 적어요 |
| 그림이 찌그러져요 | `width`와 `height`를 둘 다 적었어요 | `width`만 적어요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
example/
  profile/           과제 모습: index.html, about.html, images/me.png, blog/first.html
  cafe-site/         카페 하루: index.html, menu.html, location.html, images/latte.png
slides/
  deck.json          슬라이드 순서와 파트 구분
  *.html             한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  gen.py             이 챕터의 장 생성
  demo.sh            예제 그림 그리기, Prettier 확인, 브라우저 화면 다시 찍기
  make_images.py     얼굴 그림과 카페라테 그림
  lpserver.js        Live Preview처럼 폴더를 127.0.0.1:3000에 띄우는 서버(404는 Live Preview 0.4.20 문구)
  shoot.js           예제 페이지를 Playwright Chromium으로 찍어 shots/에 저장
html-links-images-slides.html   배포용 HTML
html-links-images-slides.pdf    슬라이드 PDF
```

덱의 브라우저 화면은 모두 실제 Chromium으로 예제 파일을 연 화면이에요. 리눅스에서 찍어서 글꼴이 수강생 화면과 다를 수 있어요. 예제 폴더는 `/Users/haneul/profile`에 복사해서 띄웠어요(404 페이지에만 이 경로가 보여요).

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
bash tools/demo.sh
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides html-links-images-slides.html
node ../tools/export.js slides html-links-images-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 55 · HTML 2: 글자 태그](../55-html-text) · [커리큘럼](../README.md) · [다음: 57 · HTML 4: 목록과 표 →](../57-html-lists-tables)

<!-- /curriculum:nav -->
