"""Writes every practice page of chapter 57 (lists and tables) into tools/pages/.

Each page is a whole HTML document with the same head as chapter 54 (김하늘의 프로필).
demo.sh runs Prettier over the pages (what students get with Format On Save) and then
shoot.js opens each page in Chromium and saves the screenshot the slides show.
Usage: python3 tools/pages.py tools/pages
"""
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>{title}</title>
</head>
<body>
{body}
</body>
</html>
"""

P = "김하늘의 프로필"
C = "카페 하루"
PAGES = {}


def page(name, body, title=P):
    PAGES[name] = HEAD.format(title=title, body=body.strip("\n"))


# ---------- 1. why ----------
page("why-br", """
<h2>할 줄 아는 것</h2>
<p>파이썬<br>SQL<br>Docker</p>
""")
page("why-ul", """
<h2>할 줄 아는 것</h2>
<ul>
<li>파이썬</li>
<li>SQL</li>
<li>Docker</li>
</ul>
""")
page("why-space", """
<h2>이번 주 시간표</h2>
<p>요일      1교시      2교시<br>월요일    파이썬     SQL<br>화요일    Docker     파이썬</p>
""")
page("why-table", """
<h2>이번 주 시간표</h2>
<table>
<tr><th>요일</th><th>1교시</th><th>2교시</th></tr>
<tr><td>월요일</td><td>파이썬</td><td>SQL</td></tr>
<tr><td>화요일</td><td>Docker</td><td>파이썬</td></tr>
</table>
""")

# ---------- 2. lists ----------
page("ul", """
<ul>
<li>파이썬</li>
<li>SQL</li>
<li>Docker</li>
</ul>
""")
page("ol", """
<h2>프로필 페이지 만드는 순서</h2>
<ol>
<li>VS Code에서 profile 폴더 열기</li>
<li>index.html 저장하기</li>
<li>Live Preview로 보기</li>
</ol>
""")
page("ol-insert", """
<h2>프로필 페이지 만드는 순서</h2>
<ol>
<li>VS Code에서 profile 폴더 열기</li>
<li>index.html 만들기</li>
<li>index.html 저장하기</li>
<li>Live Preview로 보기</li>
</ol>
""")
page("ol-start", """
<h2>4주차에 할 일</h2>
<ol start="4">
<li>목록 만들기</li>
<li>표 만들기</li>
</ol>
<h2>좋아하는 영화</h2>
<ol reversed>
<li>인사이드 아웃</li>
<li>코코</li>
<li>업</li>
</ol>
""")
page("ul-ol", """
<h2>준비물</h2>
<ul>
<li>노트북</li>
<li>충전기</li>
<li>물병</li>
</ul>
<h2>라면 끓이기</h2>
<ol>
<li>물 550ml 끓이기</li>
<li>면과 스프 넣기</li>
<li>4분 더 끓이기</li>
</ol>
""")
page("li-tags", """
<ul>
<li><strong>파이썬</strong> 12~28 챕터</li>
<li><strong>SQL</strong> 36~43 챕터</li>
<li><a href="about.html">더 자세한 소개</a></li>
</ul>
""")
page("nested", """
<h2>할 줄 아는 것</h2>
<ul>
<li>파이썬
<ul>
<li>pandas</li>
<li>scikit-learn</li>
</ul>
</li>
<li>SQL
<ul>
<li>PostgreSQL</li>
</ul>
</li>
<li>Docker</li>
</ul>
""")
page("nested3", """
<ul>
<li>프로그래밍
<ul>
<li>파이썬
<ul>
<li>pandas</li>
</ul>
</li>
</ul>
</li>
</ul>
""")
page("nested-ol", """
<h2>프로필 페이지 만드는 순서</h2>
<ol>
<li>폴더 열기</li>
<li>index.html 채우기
<ul>
<li>할 줄 아는 것 목록</li>
<li>시간표</li>
</ul>
</li>
<li>Live Preview로 보기</li>
</ol>
""")

# ---------- 3. tables ----------
page("table-min", """
<table>
<tr>
<td>월요일</td>
<td>파이썬</td>
</tr>
<tr>
<td>화요일</td>
<td>Docker</td>
</tr>
</table>
""")
page("table-3x3", """
<table>
<tr>
<td>요일</td>
<td>1교시</td>
<td>2교시</td>
</tr>
<tr>
<td>월요일</td>
<td>파이썬</td>
<td>SQL</td>
</tr>
<tr>
<td>화요일</td>
<td>Docker</td>
<td>파이썬</td>
</tr>
</table>
""")
page("table-th", """
<table>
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
<th>화요일</th>
<td>Docker</td>
<td>파이썬</td>
</tr>
</table>
""")
page("table-caption", """
<table>
<caption>이번 주 시간표</caption>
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
<th>화요일</th>
<td>Docker</td>
<td>파이썬</td>
</tr>
</table>
""")
page("table-thead", """
<table>
<caption>이번 주 시간표</caption>
<thead>
<tr>
<th>요일</th>
<th>1교시</th>
<th>2교시</th>
</tr>
</thead>
<tbody>
<tr>
<th>월요일</th>
<td>파이썬</td>
<td>SQL</td>
</tr>
<tr>
<th>화요일</th>
<td>Docker</td>
<td>파이썬</td>
</tr>
</tbody>
</table>
""")
page("colspan", """
<table>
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
""")
page("rowspan", """
<table>
<tr>
<th>교시</th>
<th>월요일</th>
<th>화요일</th>
</tr>
<tr>
<th>1교시</th>
<td rowspan="2">파이썬</td>
<td>SQL</td>
</tr>
<tr>
<th>2교시</th>
<td>Docker</td>
</tr>
</table>
""")

# ---------- 4. errors ----------
page("e-li", """
<h2>할 줄 아는 것</h2>
<li>파이썬</li>
<li>SQL</li>
<li>Docker</li>
""")
page("e-ultext", """
<ul>
파이썬
<li>SQL</li>
<li>Docker</li>
</ul>
""")
page("e-short", """
<table>
<tr>
<th>요일</th>
<th>1교시</th>
<th>2교시</th>
</tr>
<tr>
<th>월요일</th>
<td>파이썬</td>
</tr>
<tr>
<th>화요일</th>
<td>Docker</td>
<td>파이썬</td>
<td>SQL</td>
</tr>
</table>
""")
page("e-tabletext", """
<table>
<tr>
<th>요일</th>
<th>1교시</th>
</tr>
이번 주는 쉬어요
<tr>
<th>월요일</th>
<td>파이썬</td>
</tr>
</table>
""")
page("e-rowspan", """
<table>
<tr>
<th>교시</th>
<th>월요일</th>
<th>화요일</th>
</tr>
<tr>
<th>1교시</th>
<td rowspan="2">파이썬</td>
<td>SQL</td>
</tr>
<tr>
<th>2교시</th>
<td>파이썬</td>
<td>Docker</td>
</tr>
</table>
""")

# ---------- 5. real situations ----------
MENU_OLD = """<p>
<a href="index.html">홈</a> |
<a href="about.html">소개</a> |
<a href="index.html#contact">연락처</a>
</p>"""
MENU_NEW = """<ul>
<li><a href="index.html">홈</a></li>
<li><a href="about.html">소개</a></li>
<li><a href="index.html#contact">연락처</a></li>
</ul>"""
page("x-menu-old", MENU_OLD + "\n<h1>김하늘</h1>\n<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>")
page("x-menu-new", MENU_NEW + "\n<h1>김하늘</h1>\n<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>")
page("x-profile", MENU_NEW + """
<h1>김하늘</h1>
<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>
<h2>할 줄 아는 것</h2>
<ul>
<li>파이썬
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
<caption>11월 마지막 주</caption>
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
""")
page("x-cafe", """
<p>
<a href="index.html">홈</a> |
<a href="menu.html">메뉴</a> |
<a href="location.html">오시는 길</a>
</p>
<h1>카페 하루 메뉴</h1>
<table>
<caption>음료 가격표</caption>
<thead>
<tr>
<th>분류</th>
<th>메뉴</th>
<th>가격</th>
</tr>
</thead>
<tbody>
<tr>
<th rowspan="2">커피</th>
<td>아메리카노</td>
<td>4000원</td>
</tr>
<tr>
<td>카페라테</td>
<td>4500원</td>
</tr>
<tr>
<th rowspan="2">차</th>
<td>캐모마일</td>
<td>4000원</td>
</tr>
<tr>
<td>유자차</td>
<td>4500원</td>
</tr>
</tbody>
</table>
<h2>주문하는 방법</h2>
<ol>
<li>카운터에서 메뉴 고르기</li>
<li>진동벨 받기</li>
<li>벨이 울리면 픽업대에서 받기</li>
</ol>
""", title=C)

# Prettier demo: the same nested list written without indentation (kept as is, not formatted)
MESSY = """<ul>
<li>파이썬
<ul>
<li>pandas</li>
<li>scikit-learn</li>
</ul>
</li>
<li>SQL</li>
</ul>
"""

for name, text in PAGES.items():
    with open(os.path.join(OUT, name + ".html"), "w") as f:
        f.write(text)
with open(os.path.join(OUT, "messy.html"), "w") as f:
    f.write(MESSY)
print(len(PAGES), "pages")
