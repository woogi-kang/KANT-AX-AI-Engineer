# 54 · 웹 페이지의 뼈대 (HTML 1)

> 오늘부터 웹 페이지를 만들어요. 글자에 태그를 붙여 제목과 문단을 나누고, `<!doctype html>`, `html`, `head`, `body`로 페이지의 뼈대를 세워요. 수업에서 쓰는 VS Code 확장 Live Preview와 Prettier, 수업에서 받은 `.vscode/launch.json`을 왜 쓰는지와 설정하는 법도 같이 봐요. 과제는 HTML 태그만 쓴 프로필 페이지예요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/54-html-basics/html-basics-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/54-html-basics/html-basics-slides.pdf) | [53 · 합격할 확률 구하기 (로지스틱 회귀)](../53-logistic-regression) | [55 · HTML 2: 글자 태그](../55-html-text) |

<!-- /curriculum:top -->

## 학습 목표

- 같은 글자도 태그를 붙이면 브라우저가 제목과 문단으로 보여 준다는 것을 실제 화면으로 확인해요.
- VS Code에 Live Preview와 Prettier를 설치하고, 저장할 때 Prettier가 정리하도록 설정해요.
- 수업의 `launch.json`을 `.vscode` 폴더에 두고, F5로 지금 연 파일을 Chrome에서 `http://127.0.0.1:3000`으로 열어요.
- 여는 태그, 내용, 닫는 태그와 요소, 속성, 빈 요소를 구별해요.
- `!` + `Tab`으로 뼈대를 채우고, `head`(페이지 정보)와 `body`(화면 내용)의 차이를 말할 수 있어요.
- 개발자 도구(F12)와 페이지 소스 보기(Ctrl+U)로 브라우저가 내 코드를 어떻게 읽었는지 확인해요.

## 시작하기 전에

| 할 일 | 챕터 |
| --- | :---: |
| 터미널에서 `mkdir`, `ls`, `cat` | 01 |
| VS Code로 폴더 열기, 확장 설치 | 10 |
| 딕셔너리와 리스트 (JSON과 비교) | 13, 15 |
| 들여쓰기를 상자 안의 상자로 읽기 | 28 |
| 웹 서버가 폴더의 파일을 보내는 그림 | 31 |

Chrome이 있어야 F5로 열 수 있어요. 새로 설치할 건 VS Code 확장 두 개뿐이에요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 들어가기 | 1~2 | 표지, 오늘의 순서 |
| 1 · 왜 필요한가 | 3~5 | 메모와 태그 붙인 글 비교, 편집기와 Live Preview 서버와 브라우저 큰 그림, 한 줄짜리 HTML |
| 2 · 도구 준비 | 6~15 | `~/profile` 폴더 열기, 확장 두 개, Show Preview, Prettier 설정 두 개, 저장하면 정리되는 모습, `launch.json`이 필요한 이유, 만들기, 칸마다 뜻, `${relativeFile}`, F5 |
| 3 · HTML 뼈대 | 16~25 | 태그와 요소, 속성과 빈 요소, `!` + `Tab`, 상자 안의 상자, `head`와 `body`, `meta charset`, 주석, 들여쓰기, 개발자 도구, 소스 보기 |
| 4 · 앞에서 배운 것과 비교 | 26~28 | 28 파이썬 들여쓰기, 15 딕셔너리와 JSON, 31 nginx와 Live Preview |
| 5 · 오류와 함정 | 29~34 | charset 빠짐, 닫는 태그 빠짐, 저장 안 함, 서버 전에 F5, 폴더를 안 열고 F5, 기본 포매터 |
| 6 · 실제 상황 | 35~36 | 프로필 과제 첫 화면, 카페 하루 소개 페이지 |
| 정리 | 37~39 | 막힐 때 보는 표, 다섯 가지 정리, 뼈대와 단축키 한 장 |

## 핵심 개념

```
VS Code에서 저장 ──▶ ~/profile/index.html ──▶ Live Preview 서버 (127.0.0.1:3000) ──▶ 브라우저가 그려요
                                                  ▲
                         F5 (launch.json) ── Chrome 새 창이 http://127.0.0.1:3000/지금 연 파일 을 열어요
```

- 태그는 꺾쇠 안의 이름이에요. `<h1>김하늘</h1>`에서 `<h1>`이 여는 태그, `</h1>`이 닫는 태그, 김하늘이 내용이고, 세 개를 합쳐 요소라고 불러요.
- 속성은 여는 태그 안에 `이름="값"`으로 적어요. `<meta charset="UTF-8" />`처럼 내용이 없는 빈 요소는 닫는 태그가 없어요.
- 뼈대는 상자 안의 상자예요. `html` 안에 `head`(글자 방식, 탭 제목)와 `body`(화면에 나올 내용)가 들어 있어요.
- 브라우저는 들여쓰기를 무시해요. 상자는 여는 태그와 닫는 태그가 정해요. 들여 쓰는 건 사람이 읽기 위해서예요.
- Prettier는 저장할 때 `<!DOCTYPE html>`을 `<!doctype html>`로, `<meta ...>`를 `<meta ... />`로 바꾸고 두 칸씩 들여 써요. 뜻은 같아요.

## 실습

### 1. 폴더 만들고 열기

```bash
mkdir ~/profile
```

VS Code에서 File > Open Folder로 `profile` 폴더를 열고, EXPLORER의 새 파일 아이콘으로 `index.html`을 만들어요.

### 2. 확장 두 개와 설정 두 개

1. 확장 화면(Windows `Ctrl+Shift+X`, Mac `Cmd+Shift+X`)에서 Microsoft의 Live Preview, Prettier의 Prettier - Code formatter를 설치해요.
2. 설정(Windows `Ctrl+,`, Mac `Cmd+,`)에서 Editor: Format On Save를 체크하고, Editor: Default Formatter를 Prettier - Code formatter로 골라요.

설정은 `settings.json`에 이렇게 남아요. 직접 고칠 필요는 없어요.

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode"
}
```

### 3. 수업 launch.json 넣기

`profile` 폴더 안에 `.vscode` 폴더를 만들고, 그 안에 `launch.json`을 만들어 아래 내용을 붙여 넣고 저장해요.

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "chrome",
      "request": "launch",
      "name": "현재 열린 HTML 파일 브라우저로 열기",
      "url": "http://127.0.0.1:3000/${relativeFile}",
      "webRoot": "${workspaceFolder}"
    }
  ]
}
```

| 칸 | 뜻 |
| --- | --- |
| `type: "chrome"` | Chrome으로 열어요 |
| `request: "launch"` | 새 Chrome 창을 띄워요 |
| `name` | 실행 목록에 보이는 이름이에요 |
| `url` | Live Preview 서버 주소 뒤에 지금 연 파일(`${relativeFile}`)을 붙여요 |
| `webRoot` | 주소의 `/`가 VS Code로 연 폴더(`${workspaceFolder}`)라고 알려 줘요 |

### 4. 뼈대 채우기

`index.html`에 `!`를 치고 `Tab`을 누르면 Emmet이 뼈대를 채워요. 저장하면 Prettier가 정리해요. 그다음 세 군데를 고쳐요.

1. `lang="en"`을 `lang="ko"`로 바꿔요.
2. `name="viewport"`가 적힌 `meta` 줄을 지워요. 휴대폰 화면용 설정이라 이 과정에서는 다루지 않아요.
3. `<title>Document</title>`을 내 페이지 제목으로 바꿔요.

`body`에 주석, 이름, 소개를 적고 저장하면 이렇게 돼요.

```html
<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>김하늘의 프로필</title>
  </head>
  <body>
    <!-- 자기소개 -->
    <h1>김하늘</h1>
    <p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
  </body>
</html>
```

이름과 소개는 내 것으로 바꿔요. 같은 파일이 [examples/profile/index.html](examples/profile/index.html)에 있어요.

### 5. 브라우저로 열기

1. 편집기 오른쪽 위 Show Preview 버튼을 눌러 Live Preview 서버를 켜요. VS Code 안에 `127.0.0.1:3000/index.html`이 열려요.
2. `index.html` 탭을 앞에 두고 F5를 눌러요. Mac에서 F5가 다른 기능이면 `fn`+F5예요.
3. Chrome 새 창의 주소가 `127.0.0.1:3000/index.html`이고 탭 이름이 페이지 제목인지 봐요.
4. F12(Mac `Cmd+Option+I`)로 개발자 도구, Ctrl+U(Mac `Cmd+Option+U`)로 소스 보기를 열어 봐요.

### 6. 카페 하루 페이지

`~/cafe-site` 폴더를 새로 만들어 열고, `profile`의 `.vscode` 폴더를 통째로 복사해 넣어요. `index.html`을 같은 방법으로 만들면 [examples/cafe-site/index.html](examples/cafe-site/index.html)처럼 돼요. 31의 `~/cafe`와는 다른 폴더예요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `<!doctype html>` | 이 파일이 HTML이라고 알려요 (맨 첫 줄) |
| `<html lang="ko">` | 페이지 전체를 감싸요. 언어는 한국어 |
| `<head>` | 페이지 정보 (화면에 안 나와요) |
| `<meta charset="UTF-8" />` | 파일을 UTF-8로 읽으라고 알려요 |
| `<title>김하늘의 프로필</title>` | 탭에 보이는 제목 |
| `<body>` | 화면에 나오는 내용 |
| `<h1>김하늘</h1>` | 가장 큰 제목 |
| `<p>안녕하세요.</p>` | 문단 |
| `<!-- 자기소개 -->` | 주석 (화면에 안 나와요) |

| 단축키 | Windows | Mac |
| --- | --- | --- |
| 확장 화면 | `Ctrl+Shift+X` | `Cmd+Shift+X` |
| 설정 | `Ctrl+,` | `Cmd+,` |
| 저장 | `Ctrl+S` | `Cmd+S` |
| Chrome으로 열기 (launch.json) | `F5` | `F5` (`fn+F5`) |
| 주석 넣고 빼기 | `Ctrl+/` | `Cmd+/` |
| 개발자 도구 | `F12` | `Cmd+Option+I` |
| 페이지 소스 보기 | `Ctrl+U` | `Cmd+Option+U` |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| 한글이 `ê¹€í•˜ëŠ˜`처럼 깨져요 | `head`에 `meta charset`이 없어요 | `<meta charset="UTF-8" />`를 `head` 맨 위에 적기 |
| 아래 문단까지 제목처럼 크고 굵어요 | `</h1>`을 빠뜨려서 `p`가 `h1` 안에 들어갔어요 (F12로 확인) | 닫는 태그 넣기 |
| 고쳤는데 파일에 없어요, 탭에 ● | 저장하지 않았어요 | `Ctrl+S` (Mac `Cmd+S`) |
| `ERR_CONNECTION_REFUSED`, 127.0.0.1에서 연결을 거부했습니다 | Live Preview 서버가 꺼져 있어요 | Show Preview로 서버를 켜고 다시 F5 |
| F5를 누르면 Select debugger 목록이 떠요 | 폴더를 안 열었거나 `launch.json`이 `.vscode` 밖에 있어요 | `Esc`, File > Open Folder로 폴더 열기, `.vscode/launch.json` 확인 |
| `There are multiple formatters for 'HTML' files. One of them should be configured as default formatter.` | 기본 포매터를 고르지 않았어요 | Configure...에서 Prettier - Code formatter 고르기 |
| 저장해도 들여쓰기가 그대로예요 | Format On Save가 꺼져 있어요 | 설정에서 Editor: Format On Save 체크 |

## 강사용

<details>
<summary>수업과 다르게 보여 준 곳</summary>

- 수업 예제의 `<!DOCTYPE html>`은 Prettier 3가 저장할 때 `<!doctype html>`로 바꿔서, 덱과 예제 파일은 소문자로 적었어요. 뜻은 같다고 덱에서 밝혀요(10쪽).
- 구성안의 "위쪽 폴더를 열어 404" 오류는 Live Preview가 연 폴더 전체를 맡아서 그대로는 나지 않아요. 대신 "폴더를 안 열고 F5"(디버거 고르기 목록)를 오류 장에 넣었어요(33쪽).
- Emmet이 채우는 `viewport` 줄은 반응형이라 이 과정에서 다루지 않고 지우게 했어요(18쪽).
- 오늘 과제의 프로필 예시 이름은 김하늘, 두 번째 예제는 카페 하루예요. 55~59도 같은 이름을 이어서 써요.

</details>

<details>
<summary>어떻게 만들었는지</summary>

- 브라우저 화면(메모, 태그, 프로필, 들여쓰기 비교, charset 깨짐, 닫는 태그 빠짐, 소스 보기, 카페)은 `tools/shots.js`가 연습용 서버(127.0.0.1:3000)와 Chromium으로 실제로 찍었어요. 창 틀과 주소 막대는 그림이에요.
- charset 깨짐은 글자 방식을 알려 주지 않는 연습용 서버 주소(`/bare/`)로 찍었어요. 파일을 더블클릭해서 열면 Chrome이 UTF-8로 짐작해서 멀쩡하게 보였어요.
- Prettier 전후 출력은 `tools/demo.sh`가 Prettier 3.10.1로 실제로 실행했어요(`tools/demo.log`).
- VS Code 화면, Live Preview 창, 개발자 도구, Chrome 연결 오류 화면은 실제 화면을 보고 그렸어요. 연결 오류 화면은 자동 캡처에서 빈 화면으로 찍혀서 그렸어요.

</details>

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json                     슬라이드 순서와 파트 구분
  *.html                        한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
examples/
  profile/                      과제 첫 화면 (index.html, .vscode/launch.json)
  cafe-site/                    카페 하루 소개 페이지
tools/
  gen.py                        이 챕터의 장 생성
  demo.sh                       Prettier 전후 출력을 실제로 실행
  demo.log                      슬라이드에 옮긴 실제 출력
  shots.js                      연습용 서버와 Chromium으로 브라우저 화면 찍기
  pages/                        찍을 때 쓴 작은 HTML 파일
  img/                          찍은 화면과 info.json
html-basics-slides.html         배포용 HTML
html-basics-slides.pdf          슬라이드 PDF
```

출력은 `bash tools/demo.sh /tmp/새폴더 > tools/demo.log 2>&1`, 화면은 `node tools/shots.js`로 다시 만들어요. 공용 도구는 맨 위 [tools/](../tools)에 있어요. 명령은 이 폴더에서 쳐요.

```bash
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/build_player.js slides html-basics-slides.html
node ../tools/export.js slides html-basics-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 53 · 합격할 확률 구하기 (로지스틱 회귀)](../53-logistic-regression) · [커리큘럼](../README.md) · [다음: 55 · HTML 2: 글자 태그 →](../55-html-text)

<!-- /curriculum:nav -->
