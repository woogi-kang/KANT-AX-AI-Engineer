"""Writes every example page the deck (74) shows into tools/pages/NAME/ (index.html, style.css, main.js, ...).
tools/demo.js then formats them with Prettier, opens them in Chromium and saves what the student sees.
Each folder is one ~/js-web state. Usage (chapter folder): python3 tools/pages.py
"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pages")
shutil.rmtree(OUT, ignore_errors=True)

CSS = """body {
  font-family: sans-serif;
  line-height: 1.6;
}

.soldout {
  color: gray;
  text-decoration: line-through;
}
"""

MENUS = """const menus = [
  { name: "아메리카노", price: 4500, soldOut: false },
  { name: "라떼", price: 5000, soldOut: true },
  { name: "모카", price: 5500, soldOut: false },
  { name: "녹차", price: 4800, soldOut: false },
];
"""


def page(body, title="우리 카페", head_extra="", script='<script src="main.js"></script>'):
    s = f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>{title}</title>
    <link rel="stylesheet" href="style.css" />
{head_extra}  </head>
  <body>
{body}{('    ' + script + chr(10)) if script else ''}  </body>
</html>
"""
    return s


STATIC = """    <h1>우리 카페</h1>
    <p class="notice">매일 아침 9시에 열어요</p>
    <p id="today">오늘의 메뉴: 라떼</p>
    <ul id="menu">
      <li>아메리카노 4500원</li>
      <li id="latte">라떼 5000원</li>
      <li>모카 5500원</li>
    </ul>
"""
EMPTY = """    <h1>우리 카페</h1>
    <h2>메뉴판</h2>
    <ul id="menu"></ul>
"""
BOARD = """    <h1>우리 카페</h1>
    <p id="today">오늘의 메뉴: 준비 중</p>
    <h2>메뉴판</h2>
    <ul id="menu"></ul>
    <p id="count"></p>
"""

LOOP = MENUS + """
const menuList = document.querySelector("#menu");

for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
  menuList.append(li);
}
"""
SOLD = MENUS + """
const menuList = document.querySelector("#menu");

for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
  if (m.soldOut) {
    li.classList.add("soldout");
  }
  menuList.append(li);
}
"""


def inline_script(price):
    return f"""const menus = [
  {{ name: "아메리카노", price: 4500 }},
  {{ name: "라떼", price: {price} }},
  {{ name: "모카", price: 5500 }},
];
const menuList = document.querySelector("#menu");
for (const m of menus) {{
  const li = document.createElement("li");
  li.textContent = `${{m.name}} ${{m.price}}원`;
  menuList.append(li);
}}"""


def inline_page(title, h1, price):
    code = "\n".join("      " + l if l else "" for l in inline_script(price).split("\n"))
    body = f"""    <h1>{h1}</h1>
    <ul id="menu"></ul>
    <script>
{code}
    </script>
"""
    return page(body, title, script=None)


SC = {}  # name -> {"files": {...}, "pages": [...], "evals": [...], "nojs": bool}


def add(name, files, pages=("index.html",), evals=(), nojs=False):
    SC[name] = {"files": files, "pages": list(pages), "evals": list(evals), "nojs": nojs}


# part 1: why a separate file, why the browser
add("inline", {"index.html": inline_page("우리 카페", "우리 카페", 5500), "menu.html": inline_page("우리 카페 메뉴", "메뉴 안내", 5000), "style.css": CSS},
    pages=["index.html", "menu.html"])
SPLIT_JS = MENUS.replace("soldOut: true", "soldOut: false").replace("price: 5000", "price: 5500")
SPLIT_JS = """const menus = [
  { name: "아메리카노", price: 4500 },
  { name: "라떼", price: 5500 },
  { name: "모카", price: 5500 },
];
const menuList = document.querySelector("#menu");
for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
  menuList.append(li);
}
"""
add("split", {"index.html": page("    <h1>우리 카페</h1>\n    <ul id=\"menu\"></ul>\n"),
              "menu.html": page("    <h1>메뉴 안내</h1>\n    <ul id=\"menu\"></ul>\n", "우리 카페 메뉴"),
              "style.css": CSS, "main.js": SPLIT_JS}, pages=["index.html", "menu.html"])
SMALL_JS = 'document.querySelector("h1").textContent = "우리 카페 메뉴판";\n'
add("small", {"index.html": page(STATIC), "style.css": CSS, "main.js": SMALL_JS})
add("small-before", {"index.html": page(STATIC), "style.css": CSS, "main.js": SMALL_JS}, nojs=True)

# part 2: find
add("tree", {"index.html": page(STATIC), "style.css": CSS, "main.js": ""})
add("qs", {"index.html": page(STATIC), "style.css": CSS, "main.js": """console.log(document.querySelector("h1"));
console.log(document.querySelector(".notice"));
console.log(document.querySelector("#today"));
"""})
add("qsfirst", {"index.html": page(STATIC), "style.css": CSS, "main.js": """console.log(document.querySelector("li"));
console.log(document.querySelector("#coupon"));
"""})
add("contry", {"index.html": page(STATIC), "style.css": CSS, "main.js": ""},
    evals=['document.querySelector("#today")', 'document.querySelector("#today").textContent', 'document.querySelector("h1").textContent = "어서 오세요"'])

# part 3: change
add("textread", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const today = document.querySelector("#today");
console.log(today.textContent);
"""})
add("textwrite", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const today = document.querySelector("#today");
const pick = "모카";
today.textContent = `오늘의 메뉴: ${pick}`;
console.log(today.textContent);
"""})
add("classadd", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const latte = document.querySelector("#latte");
latte.classList.add("soldout");
"""})
add("classrm", {"index.html": page(STATIC.replace('<li id="latte">', '<li id="latte" class="soldout">')), "style.css": CSS, "main.js": """const latte = document.querySelector("#latte");
latte.classList.remove("soldout");
"""})
add("classrm-before", {"index.html": page(STATIC.replace('<li id="latte">', '<li id="latte" class="soldout">')), "style.css": CSS, "main.js": ""}, nojs=True)

# part 4: make
add("create", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const li = document.createElement("li");
li.textContent = "녹차 4800원";
console.log(li);
"""})
add("append", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const li = document.createElement("li");
li.textContent = "녹차 4800원";

const menuList = document.querySelector("#menu");
menuList.append(li);
"""})
add("loop", {"index.html": page(EMPTY), "style.css": CSS, "main.js": LOOP})
add("soldout", {"index.html": page(EMPTY), "style.css": CSS, "main.js": SOLD})
add("hand", {"index.html": page("""    <h1>우리 카페</h1>
    <h2>메뉴판</h2>
    <ul id="menu">
      <li>아메리카노 4500원</li>
      <li>라떼 5000원</li>
      <li>모카 5500원</li>
      <li>녹차 4800원</li>
    </ul>
"""), "style.css": CSS, "main.js": ""})

# part 5: errors
add("ehead", {"index.html": page(STATIC, head_extra='    <script src="main.js"></script>\n', script=None), "style.css": CSS, "main.js": SMALL_JS})
add("ehash", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const today = document.querySelector("today");
today.textContent = "오늘의 메뉴: 모카";
"""})
add("enoappend", {"index.html": page(EMPTY), "style.css": CSS, "main.js": MENUS + """
const menuList = document.querySelector("#menu");

for (const m of menus) {
  const li = document.createElement("li");
  li.textContent = `${m.name} ${m.price}원`;
}
"""})
add("edot", {"index.html": page(STATIC), "style.css": CSS, "main.js": """const latte = document.querySelector("#latte");
latte.classList.add(".soldout");
"""})
add("esrc", {"index.html": page(STATIC, script='<script src="mian.js"></script>'), "style.css": CSS, "main.js": SMALL_JS})

# part 6: real cases
add("xboard", {"index.html": page(BOARD), "style.css": CSS, "main.js": SOLD})
COUNT_JS = SOLD + """
const ready = menus.filter((m) => !m.soldOut);
const sold = menus.filter((m) => m.soldOut);
const count = document.querySelector("#count");
count.textContent = `주문 가능 ${ready.length}개 · 품절 ${sold.length}개`;
"""
add("xcount", {"index.html": page(BOARD), "style.css": CSS, "main.js": COUNT_JS})


def today_js(i):
    return MENUS + f"""
const pick = menus[{i}];
const today = document.querySelector("#today");
today.textContent = `오늘의 메뉴: ${{pick.name}} ${{pick.price}}원`;
"""


add("xtoday2", {"index.html": page(BOARD), "style.css": CSS, "main.js": today_js(2)})
add("xtoday3", {"index.html": page(BOARD), "style.css": CSS, "main.js": today_js(3)})
FINAL = COUNT_JS + """
const pick = menus[2];
const today = document.querySelector("#today");
today.textContent = `오늘의 메뉴: ${pick.name} ${pick.price}원`;
"""
add("final", {"index.html": page(BOARD), "style.css": CSS, "main.js": FINAL})

for name, sc in SC.items():
    d = os.path.join(OUT, name)
    os.makedirs(d)
    for f, t in sc["files"].items():
        open(os.path.join(d, f), "w").write(t)
json.dump({k: {kk: vv for kk, vv in v.items() if kk != "files"} for k, v in SC.items()}, open(os.path.join(OUT, "scenarios.json"), "w"), ensure_ascii=False, indent=1)
print(len(SC), "scenarios")
