# 57 · HTML 4: 목록과 표

> 54에서 만든 프로필 페이지에 목록과 표를 넣어요. 할 줄 아는 것은 `ul`과 `li`로, 이번 주 시간표는 `table`, `tr`, `th`, `td`로 담아요. 브라우저 화면은 모두 실제 HTML 파일을 Chromium으로 열어 찍었고, 코드는 54에서 켠 Prettier로 저장한 모양이에요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/57-html-lists-tables/html-lists-tables-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/57-html-lists-tables/html-lists-tables-slides.pdf) | [56 · HTML 3: 링크와 이미지](../56-html-links-images) | [58 · HTML 5: 입력 폼](../58-html-forms) |

<!-- /curriculum:top -->

## 학습 목표

- `br`로 줄만 바꾼 글과 `ul` 목록, 띄어쓰기로 맞춘 글과 `table`의 차이를 말할 수 있어요.
- `ul`, `ol`, `li`로 목록을 만들고, 순서에 뜻이 있을 때만 `ol`을 골라요.
- `ol`의 `start`, `reversed`로 시작 번호와 세는 방향을 바꿔요.
- `li` 안에 `ul`을 하나 더 넣어 목록 안의 목록을 만들어요.
- `table`, `tr`, `td`, `th`로 표를 만들고 `caption`, `thead`, `tbody`로 이름과 구역을 붙여요.
- `colspan`, `rowspan`으로 칸을 합치고, 줄마다 차지한 칸 수를 세어 표가 맞는지 확인해요.
- 오류 메시지 없이 이상하게 그려진 화면을 보고 원인(상자 밖의 `li`, 칸 수 어긋남, `td` 밖 글자)을 찾아요.

## 시작하기 전에

| 할 일 | 챕터 |
| --- | :---: |
| 파이썬 리스트 `[ ]`, 번호로 꺼내기 | 13 |
| 2차원 리스트 `week[1][2]` | 14 |
| psql에서 `SELECT`로 본 표 | 36 |
| DataFrame | 45 |
| `profile` 폴더, `index.html` 뼈대, Live Preview, Prettier, 개발자 도구(F12) | 54 |
| 글자 태그(`strong` 등) | 55 |
| 링크 `a href`와 `\|`로 나눈 메뉴 | 56 |

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 들어가기 | 3 | `profile` 폴더에 연습 파일 `practice.html` 만들기 |
| 1 · 왜 필요한가 | 4~6 | `br`로 바꾼 줄, 띄어쓰기가 한 칸으로 줄어드는 시간표, 상자 안의 상자 그림 |
| 2 · 목록 `ul`, `ol`, `li` | 7~15 | `ul`과 `li`, `ol`, 중간에 넣으면 밀리는 번호, `ul`과 `ol` 고르기, `start`와 `reversed`, `li` 안의 태그, 목록 안의 목록, Prettier 들여쓰기, 13의 리스트와 비교 |
| 3 · 표 `table`, `tr`, `td` | 16~26 | 가장 작은 표, F12로 칸 보기, 14의 2차원 리스트와 비교, `th`, `caption`, `thead`와 `tbody`, `colspan`, `rowspan`, 칸 수 세기, 36의 psql 표와 비교, 45의 DataFrame과 비교 |
| 4 · 오류와 함정 | 27~31 | `ul` 없는 `li`, `ul` 바로 안의 글자, 줄마다 다른 칸 수, `td` 밖 글자, `rowspan` 아래 줄에 또 적은 칸 |
| 5 · 실제 상황 | 32~35 | 56의 `\|` 메뉴를 `ul`로, 프로필에 목록과 시간표 넣기, 시간표 코드 읽기, 카페 하루 메뉴판 |
| 정리 | 36~38 | 막힐 때 보는 표, 태그 고르기, 한 장으로 보는 오늘의 태그 |

## 핵심 개념

목록도 표도 상자 안에 상자를 넣는 모양이에요. 바깥 상자부터 열고, 안쪽 상자부터 닫아요.

```
ul  목록 상자                     table  표 상자
├─ li  항목 하나                  ├─ tr  줄 하나
├─ li                             │  ├─ th  제목 칸
└─ li                             │  └─ td  칸 하나
                                  └─ tr
                                     ├─ th
                                     └─ td
```

| 하고 싶은 것 | 태그 | 예 |
| --- | --- | --- |
| 순서가 없는 항목 | `<ul>` `<li>` | 할 줄 아는 것, 메뉴 링크, 준비물 |
| 순서에 뜻이 있는 항목 | `<ol>` `<li>` | 만드는 순서, 주문 방법, 순위 |
| 항목 아래 세부 항목 | `<li>글자 <ul>…</ul></li>` | 파이썬 밑의 pandas |
| 줄과 칸이 맞아야 하는 내용 | `<table>` `<tr>` `<td>` | 시간표, 가격표 |
| 제목 칸, 표 이름, 구역 | `<th>` `<caption>` `<thead>` `<tbody>` | 요일 줄, 11월 마지막 주 |
| 칸 합치기 | `colspan` 옆으로, `rowspan` 아래로 | 점심, 두 시간 연속 수업 |

- 브라우저 기본 화면의 표에는 선이 없어요. 선은 CSS가 그어요.
- `colspan`, `rowspan`이 섞인 표는 줄마다 차지한 칸 수가 같아야 해요. 위에서 내려온 칸도 세요.
- HTML의 들여쓰기는 문법이 아니에요. 읽기 좋게 하려는 것이라 Prettier에 맡겨요.

## 실습

1. VS Code로 54의 `profile` 폴더를 열고, 탐색기에서 새 파일 `practice.html`을 만들어요. 54에서 만든 `index.html`의 뼈대(`<!doctype html>`부터 `<body>`까지)를 복사해 와요.
2. `body` 안에 목록을 적고 저장해요. Live Preview(`127.0.0.1:3000/practice.html`)에 점 세 개가 찍히면 돼요.

```html
<h2>할 줄 아는 것</h2>
<ul>
  <li>파이썬</li>
  <li>SQL</li>
  <li>Docker</li>
</ul>
```

3. `ul`을 `ol`로 바꾸고 저장해서 점이 1, 2, 3으로 바뀌는지 봐요. 다시 `ul`로 돌려요.
4. 표를 적고 저장해요. 줄 세 개, 칸 세 개짜리 표가 선 없이 그려져요. F12를 열고 왼쪽 위 화살표 아이콘을 누른 뒤 칸 위에 마우스를 올리면 칸이 파랗게 보여요.

```html
<table>
  <caption>
    이번 주 시간표
  </caption>
  <tr>
    <th>요일</th>
    <th>1교시</th>
    <th>2교시</th>
  </tr>
  <tr>
    <th>월요일</th>
    <td>파이썬</td>
    <td>SQL</td>
  </tr>
  <tr>
    <th>수요일</th>
    <td colspan="2">팀 프로젝트</td>
  </tr>
</table>
```

5. 과제인 프로필 페이지 `index.html`에 옮겨요. 56의 `|` 메뉴를 `ul`로 바꾸고, 할 줄 아는 것과 이번 주 시간표를 넣어요. 저장하면 Prettier가 아래 모양으로 맞춰요.

```html
<ul>
  <li><a href="index.html">홈</a></li>
  <li><a href="about.html">소개</a></li>
  <li><a href="index.html#contact">연락처</a></li>
</ul>
<h1>김하늘</h1>
<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<h2>할 줄 아는 것</h2>
<ul>
  <li>
    파이썬
    <ul>
      <li>pandas</li>
      <li>scikit-learn</li>
    </ul>
  </li>
  <li>SQL</li>
  <li>Docker</li>
</ul>
<h2>이번 주 시간표</h2>
<table>
  <caption>
    11월 마지막 주
  </caption>
  <thead>
    <tr>
      <th>교시</th>
      <th>월요일</th>
      <th>화요일</th>
      <th>수요일</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1교시</th>
      <td rowspan="2">HTML</td>
      <td>SQL</td>
      <td rowspan="2">팀 프로젝트</td>
    </tr>
    <tr>
      <th>2교시</th>
      <td>파이썬</td>
    </tr>
    <tr>
      <th>점심</th>
      <td colspan="3">12:00 ~ 13:00</td>
    </tr>
  </tbody>
</table>
```

6. 시간표의 줄마다 차지한 칸 수를 세어 봐요. 모두 4칸이면 맞아요.

```
교시 줄   th 4개                  1 + 1 + 1 + 1 = 4
1교시 줄  th 1개 + td 3개          1 + 1 + 1 + 1 = 4
2교시 줄  th 1개 + td 1개          1 + 1 + (위에서 내려온 2칸) = 4
점심 줄   th 1개 + td 1개          1 + 3 = 4
```

## 명령어 요약

| 태그와 속성 | 하는 일 |
| --- | --- |
| `<ul>` | 순서 없는 목록 상자 (unordered list) |
| `<ol>` | 순서 있는 목록 상자, 번호를 브라우저가 붙여요 (ordered list) |
| `<li>` | 목록 항목 하나 (list item), `ul`이나 `ol` 바로 안에만 |
| `<ol start="4">` | 4번부터 세기 |
| `<ol reversed>` | 거꾸로 세기 |
| `<table>` | 표 상자 |
| `<tr>` | 줄 하나 (table row) |
| `<td>` | 칸 하나 (table data) |
| `<th>` | 제목 칸, 굵게 가운데로 (table header) |
| `<caption>` | 표 이름, `table`을 연 바로 다음 줄에 |
| `<thead>` | 제목 줄 구역 |
| `<tbody>` | 본문 줄 구역 |
| `<td colspan="2">` | 칸 두 개를 옆으로 합치기 |
| `<td rowspan="2">` | 칸 두 개를 아래로 합치기, 아래 줄에서 그 칸을 빼요 |

## 문제 해결

목록과 표는 틀려도 오류 메시지가 없어요. 브라우저가 최대한 그려 주니 화면 모양을 보고 원인을 찾아요.

| 화면 | 원인 | 해결 |
| --- | --- | --- |
| 점과 들여쓰기가 없어요 | `li`를 `ul`, `ol` 밖에 썼어요 | `<ul>` 안에 `<li>`를 넣어요 |
| 한 줄만 점이 없어요 | `ul` 바로 안에 글자를 썼어요 | 그 글자도 `<li>`로 감싸요 |
| 칸이 비거나 오른쪽에 튀어나와요 | 줄마다 칸 수가 달라요 | 줄마다 차지한 칸 수를 세요 |
| 글자가 표 위에 혼자 있어요 | `td` 밖, `tr` 사이에 글자를 썼어요 | `<caption>`이나 `<td>`에 넣어요 |
| 칸이 한 칸씩 밀렸어요 | `rowspan` 아래 줄에 칸을 또 썼어요 | 아래 줄에서 그 칸을 빼요 |
| 표에 선이 없어요 | 원래 없어요. 선은 CSS가 그어요 | F12로 칸을 확인해요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  pages.py         연습 페이지(HTML 파일)를 모두 써요
  shoot.js         Chromium으로 연습 페이지를 열어 화면과 칸 위치(rects.json)를 저장해요
  frame.py         45 비교 장의 DataFrame과 to_html 출력
  psql.sh          36 비교 장의 psql 출력 (PostgreSQL 16, 수업의 postgres:18과 표 모양이 같아요)
  demo.sh          pages.py, Prettier, shoot.js, frame.py를 차례로 실행해요
  gen.py           이 챕터의 장 생성
html-lists-tables-slides.html   배포용 HTML
html-lists-tables-slides.pdf    슬라이드 PDF
```

검사, HTML, PDF를 만드는 공용 도구(`check.js`, `build_player.js`, `export.js`)는 맨 위 [tools/](../tools)에 한 벌만 있어요. 명령은 이 폴더에서 쳐요.

```bash
bash tools/demo.sh > tools/demo.log 2>&1
bash tools/psql.sh > tools/psql.log 2>&1
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/build_player.js slides html-lists-tables-slides.html
node ../tools/export.js slides html-lists-tables-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 56 · HTML 3: 링크와 이미지](../56-html-links-images) · [커리큘럼](../README.md) · [다음: 58 · HTML 5: 입력 폼 →](../58-html-forms)

<!-- /curriculum:nav -->
