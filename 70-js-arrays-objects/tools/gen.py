"""Generates every slide of the JS arrays and objects deck (70) and slides/deck.json.

Story: 66 to 69 kept one value per variable. A cafe with thirty menus would need thirty variables. Part 1 puts values in an
array (index, length, the last item, const that still lets the items change, push and pop, includes, indexOf, join).
Part 2 walks the array: 68's counting for loop turns into for...of, forEach takes 69's arrow function, map and filter
make new arrays, and the same lines are read beside Python's list, map, filter and comprehension (13, 21, 23). Part 3
gives values names: an object, dot and bracket, a missing key that is undefined instead of KeyError, add, change and
delete, in, Object.keys, values and entries, and the dict of 15 side by side. Part 4 puts objects in an array, the cart
of 28, read with map and filter and drawn by console.table. Part 5: an index past the end and -1, a typo that turns into
a TypeError one line later, map with braces and no return, and an arrow that tries to return an object. Part 6: a
receipt, the sold-out filter, counting orders with an object, and a taste of the next class: a button that pushes an
order and shows the count, which students press on the slide.

Every code box is the file after Prettier 3.8.1 (tools/demo.js runs prettier --write, the way VS Code saves), and every
console line is what Chromium printed for that file: tools/demo.js reads Runtime.consoleAPICalled through the DevTools
protocol, and the collapsed lines like (3) ['a', 'b', 'c'] are drawn from the preview DevTools itself uses. The Console
window is drawn (66's look), the counter screenshots are real Chromium pictures.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the editor and its console as one pair, or one drawing; Python is a small quiet satellite
   (framing.md 1, 17)
2. terms are labelled on the code or drawing with leader tags, not in cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the code grows to fill its column (craft.md, Restraint; framing.md 4)
5. values move instead of swapping: a pushed item flies in, a popped one flies to its variable, a changed price changes
   in place (motion.md, Changing text and values)
6. a comparison changes one thing (teaching.md, Making a comparison): the same three menus in Python and in JS
7. one color per idea on every slide: index numbers blue, keys purple, values teal, Python boxes gray-blue
   (craft.md, Color and looks)
8. real chrome only where it helps: VS Code dark editor and the DevTools Console (craft.md, Chrome and devices)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = json.load(open(os.path.join(HERE, "out", "console.json")))
SN = RES["snippets"]
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"    # JS chapters' eyebrow color (66 to 70)
WEB = "#E8590C"    # web chapters' eyebrow color
PYC = "#3F5873"    # Python satellite
IDX, KEY, VAL = BL, PUR, TEAL   # index numbers, object keys, values
REAL = " 터미널 줄은 ~/js-basics에서 node main.js(Node.js v22.23.5)로 이 main.js를 실제로 실행한 출력 그대로이고, 터미널 창은 그 출력으로 그린 그림이에요."
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
SHOT = " 브라우저 화면은 실제 Chromium으로 연 캡처예요."


def e(s):
    return html.escape(s, quote=False)


def p(style, text, attrs=""):
    return f'<p{attrs} style="{style}">{text}</p>'


ORDER, SECTIONS = [], {}


def W(sid, parts, notes, section=None):
    if section:
        SECTIONS[section[0]] = {"description": section[1], "start": sid}
    ORDER.append(sid)
    with open(os.path.join(OUT, sid + ".html"), "w") as f:
        f.write("\n".join(parts) + f"\n<aside>{e(notes)}</aside>\n</section>\n")


def sec(sid, transition="fade", bg="#F6F5F1"):
    return f'<section id="{sid}" data-transition="{transition}" style="background:{bg};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">'


def head(eyebrow, title, color=JSC):
    return [p(f"position:absolute;left:96px;top:48px;width:1728px;font-size:26px;font-weight:700;color:{color}", e(eyebrow), ' id="eyebrow"'),
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:52px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=960, order=None, left=96, w=1728):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:{left}px;top:{top}px;width:{w}px;font-size:32px;font-weight:700;line-height:1.4;color:{INK};word-break:keep-all", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def fly(order, src):
    return f' data-build-in="fly order {order}" data-from="{src}"'


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, mono=False, attrs=""):
    """A leader label '← text' centred on y. No box."""
    at = (fade(order) if order else "") + attrs
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.72:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + text, at)


def note(x, y, w, text, color=SUB, size=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def tw(s, fs):
    """Rendered width of a code string: Hangul about one em, the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (1.0 if '가' <= ch <= '힣' else 0.6) for ch in s)


def tint(order, x, y, w, h, color, alpha=0.20, r=6):
    c = color.lstrip("#")
    rr, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = fade(order) if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{r}px;background:rgba({rr},{g},{b},{alpha})"></div>'


def code_lines(name):
    return SN[name]["code"].rstrip("\n").split("\n")


# ---------- JS syntax colors (VS Code Dark Modern) ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
JS = {"kw": "#569CD6", "ctl": "#C586C0", "str": "#CE9178", "num": "#B5CEA8", "var": "#9CDCFE", "fn": "#DCDCAA", "punc": "#D4D4D4",
      "com": "#6A9955", "cls": "#4EC9B0", "const": "#4FC1FF"}
KW = {"const", "let", "var", "true", "false", "null", "undefined", "new", "typeof", "delete", "in", "of", "function", "this"}
CTL = {"for", "if", "else", "return", "while", "break", "continue"}
TOKRE = re.compile(r'(//.*$|"(?:[^"\\]|\\.)*"|`(?:[^`\\]|\\.)*`|\d+(?:\.\d+)?|[A-Za-z_$가-힣][\w$가-힣]*|=>|===|!==|[^\s\w])|(\s+)')


def jsyn(line):
    out = []
    toks = [m for m in TOKRE.finditer(line)]
    for k, m in enumerate(toks):
        t = m.group(0)
        if m.group(2):
            out.append(t.replace(" ", "&#160;"))
            continue
        nxt = next((x.group(0) for x in toks[k + 1:] if not x.group(2)), "")
        prv = next((x.group(0) for x in reversed(toks[:k]) if not x.group(2)), "")
        if t.startswith("//"):
            c = JS["com"]
        elif t.startswith('"'):
            c = JS["str"]
        elif t.startswith("`"):
            # template literal: ${ } parts in blue, the expression inside in light blue
            parts = re.split(r"(\$\{[^}]*\})", t)
            for pp in parts:
                if pp.startswith("${"):
                    out.append(f'<span style="color:{JS["kw"]}">${{</span>{jsyn(pp[2:-1])}<span style="color:{JS["kw"]}">}}</span>')
                elif pp:
                    out.append(f'<span style="color:{JS["str"]}">{e(pp)}</span>')
            continue
        elif t[0].isdigit():
            c = JS["num"]
        elif t in CTL:
            c = JS["ctl"]
        elif t in KW:
            c = JS["kw"]
        elif t in ("console", "document", "Object") and nxt == ".":
            c = JS["var"] if t != "Object" else JS["cls"]
        elif re.match(r"[A-Za-z_$가-힣]", t):
            c = JS["fn"] if nxt == "(" else JS["var"]
        else:
            c = JS["punc"]
        out.append(f'<span style="color:{c}">{e(t)}</span>')
    return "".join(out)


ED_TABH, ED_PAD = 54, 18


class Ed:
    """A VS Code editor box; remembers its geometry so overlays can be placed on line i."""
    def __init__(self, left, top, w, lines, fname="main.js", fs=30, start=1, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", unsaved=False, raw_html=None):
        self.left, self.top, self.w, self.lines, self.fs, self.start, self.lh = left, top, w, lines, fs, start, lh
        self.gut = int(fs * 0.6 * len(str(start + len(lines) - 1)) + 44)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder, self.unsaved = tid, attrs, fname, folder, unsaved
        self.raw_html = raw_html or {}

    def ly(self, i):
        return self.top + ED_TABH + ED_PAD + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, prefix):
        return self.left + self.gut + tw(prefix, self.fs)

    def end(self, i):
        return self.cx(i, self.lines[i])

    def band(self, i, n=1):
        return (self.left + self.gut - 8, self.ly(i), self.w - self.gut, n * self.fs * self.lh)

    def lsp(self, order, i, n=1, bar=JSC):
        return lspot(order, self.left, self.top + ED_TABH, self.w, self.h - ED_TABH, self.ly(i), n * self.fs * self.lh, ED_BG, bar)

    def under(self, order, i, prefix, word, color=OR, width=5):
        x1 = self.cx(i, prefix)
        return underline(order, x1, x1 + tw(word, self.fs), self.ly(i) + self.fs * self.lh - 4, color, width)

    def ringw(self, order, i, prefix, word, color=RED, pad=3):
        """A pen-drawn box hugging one word (ring() is too loose for code, so a tight box is used)."""
        x1 = self.cx(i, prefix)
        return box(order, x1 - pad, self.ly(i) + 3, tw(word, self.fs) + 2 * pad, self.fs * self.lh - 6, color, 4, 8)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lh = self.fs * self.lh
        rows = []
        for k, l in enumerate(self.lines):
            body = self.raw_html.get(k) or (jsyn(l) if l else "&#160;")
            rows.append(f'<div style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;box-sizing:border-box;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.start + k))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{JS['punc']}", body) + '</div>')
        icon = "JS" if self.fname.endswith(".js") else "&lt;/&gt;"
        icol = "#CBCB41" if self.fname.endswith(".js") else "#E8590C"
        dot = '<div style="width:14px;height:14px;border-radius:50%;background:#FFFFFF;margin-left:6px"></div>' if self.unsaved else ""
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:{icol}", icon)
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + dot + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


# ---------- DevTools Console (66's look: light theme) ----------
C_STR, C_NUM, C_GRAY, C_KEY, C_INK = "#C41A16", "#1A1AA6", "#80868B", "#881391", "#1F1F1F"
CON_TAB = 52


def pv_val(pr):
    t = pr.get("type")
    if t == "string":
        return f'<span style="color:{C_STR}">\'{e(pr["value"])}\'</span>'
    if t in ("number", "boolean"):
        return f'<span style="color:{C_NUM}">{e(pr["value"])}</span>'
    if t == "undefined":
        return f'<span style="color:{C_GRAY}">undefined</span>'
    if t == "object":
        if pr.get("subtype") == "array":
            return f'<span style="color:{C_INK}">{e(pr["value"])}</span>'
        if pr.get("subtype") == "null":
            return f'<span style="color:{C_GRAY}">null</span>'
        return f'<span style="color:{C_INK}">{{…}}</span>'
    return e(str(pr.get("value")))


def preview(pv):
    if pv.get("subtype") == "array":
        n = int(re.search(r"\((\d+)\)", pv["description"]).group(1))
        pre = f'<span style="color:{C_INK}">({n})&#160;</span>' if n > 1 else ""
        return pre + "[" + ", ".join(pv_val(x) for x in pv["properties"]) + "]"
    return "{" + ", ".join(f'<span style="color:{C_KEY}">{e(x["name"])}</span>: {pv_val(x)}' for x in pv["properties"]) + "}"


def fmt_arg(a):
    t = a["type"]
    if t == "string":
        return "<br>".join(f'<span style="color:{C_INK}">{e(s)}</span>' for s in a["value"].split("\n"))
    if t in ("number", "boolean"):
        return f'<span style="color:{C_NUM}">{e(str(a["value"]).lower() if t == "boolean" else str(a["value"]))}</span>'
    if t == "undefined":
        return f'<span style="color:{C_GRAY}">undefined</span>'
    if t == "object":
        return f'<span style="color:{C_GRAY}">▸&#160;</span>' + preview(a["preview"])
    return e(str(a))


def con_rows(name, only=None):
    """Console rows for snippet name: [(kind, html, nlines, source)]."""
    rows = []
    for k, l in enumerate(SN[name]["logs"]):
        if only is not None and k not in only:
            continue
        if l["kind"] == "error":
            first, *rest = l["text"].split("\n")
            at = re.search(r"main\.js:(\d+):(\d+)", l["text"])
            rows.append(("error", e("Uncaught " + first), 1, f"main.js:{at.group(1)}", f"at main.js:{at.group(1)}:{at.group(2)}"))
        elif l["type"] == "table":
            rows.append(("table", l["args"][0]["preview"], 5, f"main.js:{l['line']}", None))
        else:
            hh = "&#160;".join(fmt_arg(a) for a in l["args"])
            n = 1 + sum(a["value"].count("\n") for a in l["args"] if a["type"] == "string")
            rows.append(("log", hh, n, f"main.js:{l['line']}", None))
    return rows


class Con:
    """A drawn DevTools Console. rows: from con_rows(). Remembers each row's center y.
    row_h forces one height for one-line rows (to line rows up with code lines)."""
    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", row_attrs=None, prompt=True, src=True, row_h=None, first=None):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.lh = fs * 1.45
        self.tid, self.attrs, self.row_attrs, self.prompt, self.src, self.force = tid, attrs, row_attrs or {}, prompt, src, row_h
        self.srcw = 150 if src else 0
        self.avail = w - 56 - self.srcw - 16
        self.ys = []
        y = top + CON_TAB + (first if first is not None else 8)
        self.nl = []
        for r in rows:
            n = self.lines_of(r)
            self.nl.append(n)
            hh = self.row_h(r, n)
            self.ys.append((y, hh))
            y += hh
        self.h = h or int(y - top + (self.lh + 20 if prompt else 12))

    def lines_of(self, r):
        if r[0] == "table":
            return 5
        plain = re.sub(r"<br>", "\n", r[1])
        plain = html.unescape(re.sub(r"<[^>]+>", "", plain)).replace("\u00a0", " ")
        n = 0
        for seg in plain.split("\n"):
            n += max(1, int(-(-tw(seg, self.fs) // self.avail)))
        if r[0] == "error":
            n += 1
        return n

    def row_h(self, r, n):
        if r[0] == "table":
            return int(self.lh * 5 + 40)
        if self.force and n == 1:
            return self.force
        return int(self.lh * n + 20)

    def cy(self, i):
        y, hh = self.ys[i]
        return y + hh / 2

    def ry(self, i):
        return self.ys[i][0]

    def x_text(self):
        return self.left + 22 + (34 if True else 0)

    def table(self, pv, w):
        cols = ["(index)"] + [x["name"] for x in pv["properties"][0]["valuePreview"]["properties"]]
        cw = [w * 0.2] + [w * 0.8 / (len(cols) - 1)] * (len(cols) - 1)
        fs = self.fs * 0.9
        def row(cells, head=False):
            cs = "".join(f'<div style="width:{cw[i]:.0f}px;flex:none;box-sizing:border-box;border-right:1px solid #DADCE0;padding:0 10px;font-family:{MONO};font-size:{fs:.0f}px;line-height:{self.lh:.0f}px;white-space:nowrap;overflow:hidden;font-weight:{700 if head else 400}">{c}</div>' for i, c in enumerate(cells))
            return f'<div style="display:flex;flex-direction:row;border-bottom:1px solid #DADCE0;background:{"#F1F3F4" if head else "#FFFFFF"}">{cs}</div>'
        out = [row([e(c) for c in cols], True)]
        for k, it in enumerate(pv["properties"]):
            out.append(row([f'<span style="color:{C_NUM}">{k}</span>'] + [pv_val(x) for x in it["valuePreview"]["properties"]]))
        return (f'<div style="width:{w:.0f}px;border:1px solid #DADCE0;border-bottom:none">' + "".join(out) + '</div>'
                + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;margin-top:6px;color:{C_INK}", f'<span style="color:{C_GRAY}">▸&#160;</span>Array(3)'))

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        tabs = "".join(p(f"font-family:{SANS};font-size:21px;line-height:{CON_TAB - 4}px;padding:0 4px;color:{'#1F1F1F' if t == 'Console' else '#5F6368'};font-weight:{700 if t == 'Console' else 400};border-bottom:{'3px solid #1A73E8' if t == 'Console' else '3px solid transparent'}", t)
                       for t in ("Elements", "Console", "Sources", "Network"))
        bar = f'<div style="height:{CON_TAB}px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;align-items:flex-end;gap:30px;padding:0 24px">{tabs}</div>'
        body = []
        for i, r in enumerate(self.rows):
            y, hh = self.ys[i]
            ra = self.row_attrs.get(i, "")
            kind = r[0]
            bg = "#FCEBEB" if kind == "error" else "#FFFFFF"
            bd = "#F6C6C6" if kind == "error" else "#E8EAED"
            srcw = self.srcw
            top_ = (hh - self.lh) / 2 if (self.force and self.nl[i] == 1) else 10
            src = p(f"position:absolute;right:18px;top:{top_:.0f}px;font-family:{MONO};font-size:{self.fs * 0.72:.0f}px;line-height:{self.lh:.0f}px;color:#5F6368;text-decoration:underline;white-space:nowrap", e(r[3])) if self.src else ""
            if kind == "error":
                icon = f'<div style="position:absolute;left:18px;top:{top_ + (self.lh - 26) / 2:.0f}px;width:26px;height:26px;border-radius:50%;background:#D93025;color:#FFFFFF;font-family:{SANS};font-size:20px;font-weight:900;line-height:26px;text-align:center">×</div>'
                txt = (p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;color:#C5221F;overflow-wrap:anywhere", r[1])
                       + p(f"font-family:{MONO};font-size:{self.fs * 0.85:.0f}px;line-height:{self.lh:.0f}px;color:#C5221F;padding-left:28px", e(r[4])))
            elif kind == "table":
                icon = ""
                txt = self.table(r[1], self.avail - 10)
            else:
                icon = ""
                txt = p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;color:{C_INK};overflow-wrap:anywhere", r[1])
            body.append(f'<div{ra} style="position:absolute;left:0;top:{y - self.top:.0f}px;width:{self.w}px;height:{hh}px;box-sizing:border-box;background:{bg};border-bottom:1px solid {bd}">'
                        + icon + f'<div style="position:absolute;left:56px;top:{top_:.0f}px;width:{self.avail}px">{txt}</div>' + src + '</div>')
        if self.prompt:
            yb = (self.ys[-1][0] + self.ys[-1][1] if self.ys else self.top + CON_TAB + 8) - self.top
            body.append(p(f"position:absolute;left:22px;top:{yb + 10:.0f}px;font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;font-weight:700;color:#1A73E8", "&gt;"))
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:#FFFFFF;border-radius:14px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                + bar + "".join(body) + '</div>')


# ---------- VS Code terminal (where the class runs `node main.js`) ----------
NODE = json.load(open(os.path.join(HERE, "out", "node.json")))
NS = NODE["snippets"]
NODE_V = NODE["nodeV"].strip()
T_BG, T_BAR, T_INK, T_DIM = "#181818", "#1F1F1F", "#CCCCCC", "#8B8B8B"
ANSI = {"32": "#0DBC79", "33": "#E5E510", "90": T_DIM, "31": "#F14C4C", "36": "#11A8CD"}
PROMPT = "js-basics %"
T_TAB = 46


def ttw(s, fs):
    """Terminal width: a Hangul letter takes two cells (1.2 em), the rest one cell (0.6 em)."""
    hw = 1.2 if any(c in s for c in "│┌└├─") else 1.0
    return sum(fs * (hw if '가' <= ch <= '힣' else 0.6) for ch in s)


def hang(txt, hw=1.0):
    """Escape and give every Hangul letter a fixed width. In console.table lines it takes two cells (1.2 em),
    the way a terminal draws it, so the box lines up; elsewhere 1 em so words don't look spaced out."""
    out = re.sub(r"([가-힣])", rf'<span style="display:inline-block;width:{hw}em;text-align:center">\1</span>', e(txt))
    if hw > 1:  # box lines come from a fallback font that is wider than one cell: pin each to one cell
        out = re.sub(r"([─┌┐└┘├┤┬┴┼│])", r'<span style="display:inline-block;width:0.6em;overflow:visible;white-space:nowrap">\1</span>', out)
    return out


def ansi_html(line):
    out, col, bold = [], None, False
    hw = 1.2 if any(c in line for c in "│┌└├─") else 1.0
    for m in re.finditer(r"\x1b\[([0-9;]*)m|([^\x1b]+)", line):
        if m.group(2) is not None:
            st = (f"color:{col};" if col else "") + ("font-weight:700;" if bold else "")
            out.append(f'<span style="{st}">{hang(m.group(2), hw)}</span>' if st else hang(m.group(2), hw))
            continue
        for c in (m.group(1) or "0").split(";"):
            if c in ("0", "39"):
                col = None
            elif c == "1":
                bold = True
            elif c == "22":
                bold = False
            elif c in ANSI:
                col = ANSI[c]
    return "".join(out)


def plain(line):
    return re.sub(r"\x1b\[[0-9;]*m", "", line)


def term_rows(name, only=None):
    """One row per console call (its lines), and one row for an uncaught error."""
    rows = []
    for k, c in enumerate(NS[name]["logs"]):
        if only is None or k in only:
            rows.append(("out", c.rstrip("\n").split("\n")))
    if NS[name]["stderr"] and (only is None or "err" in only):
        rows.append(("err", NS[name]["stderr"].rstrip("\n").split("\n")))
    return rows


class Term:
    """A drawn VS Code terminal panel: the prompt and `node main.js`, then each output row, then the prompt again.
    Same handles as the old Console drawing: ys, cy(i), ry(i), h, html(); lx(i, j, prefix) for a spot inside line j of row i."""
    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", row_attrs=None, prompt=True, row_h=None, first=None, cmd="node main.js", lh=1.5, cmd_h=None):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.lh = fs * lh
        self.tid, self.attrs, self.row_attrs, self.prompt, self.force, self.cmd = tid, attrs, row_attrs or {}, prompt, row_h, cmd
        self.pad = 6
        y = top + T_TAB + (first if first is not None else 12)
        self.cmd_y = y
        self.cmd_h = cmd_h or (self.lh + 4)
        if cmd:
            y += self.cmd_h
        self.ys = []
        for r in rows:
            n = len(r[1])
            hh = self.force if (self.force and n == 1) else int(self.lh * n + 2 * self.pad)
            self.ys.append((y, hh))
            y += hh
        self.end_y = y
        self.h = h or int(y - top + (self.lh + 16 if prompt else 12))

    def cy(self, i):
        y, hh = self.ys[i]
        return y + hh / 2

    def ry(self, i):
        return self.ys[i][0]

    def x0(self):
        return self.left + 24

    def ly(self, i, j=0):
        y, hh = self.ys[i]
        top_ = (hh - self.lh) / 2 if (self.force and len(self.rows[i][1]) == 1) else self.pad
        return y + top_ + j * self.lh

    def lx(self, i, j, prefix):
        return self.x0() + ttw(prefix, self.fs)

    def line_html(self, txt, extra=""):
        return p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.1f}px;white-space:pre;color:{T_INK}{extra}", txt)

    def prompt_html(self, cmd):
        c = f'&#160;<span style="color:#FFFFFF;font-weight:700">{e(cmd)}</span>' if cmd else '&#160;<span style="display:inline-block;width:0.6em;height:1.1em;vertical-align:-0.2em;background:#CCCCCC"></span>'
        return self.line_html(f'<span style="color:{T_INK}">{e(PROMPT)}</span>' + c)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        tabs = "".join(p(f"font-family:{SANS};font-size:16px;letter-spacing:0.5px;line-height:{T_TAB - 2}px;color:{'#E7E7E7' if t == 'TERMINAL' else '#9D9D9D'};border-bottom:{'2px solid #E7E7E7' if t == 'TERMINAL' else '2px solid transparent'};white-space:nowrap", t)
                       for t in (("PROBLEMS", "OUTPUT", "DEBUG CONSOLE", "TERMINAL", "PORTS") if self.w >= 700 else ("PROBLEMS", "OUTPUT", "TERMINAL")))
        bar = (f'<div style="height:{T_TAB}px;background:{T_BAR};border-bottom:1px solid #2B2B2B;display:flex;flex-direction:row;align-items:flex-end;gap:24px;padding:0 22px">{tabs}'
               + p(f"margin-left:auto;align-self:center;font-family:{SANS};font-size:16px;color:#9D9D9D", "zsh") + '</div>')
        body = []
        if self.cmd:
            body.append(f'<div style="position:absolute;left:24px;top:{self.cmd_y - self.top + (self.cmd_h - self.lh) / 2:.0f}px">' + self.prompt_html(self.cmd) + '</div>')
        for i, (kind, lines) in enumerate(self.rows):
            y, hh = self.ys[i]
            ra = self.row_attrs.get(i, "")
            top_ = self.ly(i) - y
            txt = "".join(self.line_html(ansi_html(l) if l else "&#160;") for l in lines)
            body.append(f'<div{ra} style="position:absolute;left:0;top:{y - self.top:.0f}px;width:{self.w}px;height:{hh}px">'
                        f'<div style="position:absolute;left:24px;top:{top_:.0f}px">{txt}</div></div>')
        if self.prompt:
            body.append(f'<div style="position:absolute;left:24px;top:{self.end_y - self.top + 4:.0f}px">' + self.prompt_html(None) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{T_BG};border-radius:14px;overflow:hidden;box-shadow:0 18px 40px rgba(29,35,48,0.12)">'
                + bar + "".join(body) + '</div>')


# ---------- Python satellite (light, quiet) ----------
PY = {"kw": "#0000FF", "ctl": "#AF00DB", "str": "#A31515", "num": "#098658", "fn": "#795E26", "var": "#001080", "punc": "#3B3B3B", "com": "#008000"}
PYKW = {"True", "False", "None", "in", "not", "and", "or", "lambda", "def"}
PYCTL = {"for", "if", "else", "return", "while"}
PYRE = re.compile(r'(#.*$|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|\d+(?:\.\d+)?|[A-Za-z_가-힣][\w가-힣]*|[^\s\w])|(\s+)')


def pysyn(line):
    out = []
    toks = list(PYRE.finditer(line))
    for k, m in enumerate(toks):
        t = m.group(0)
        if m.group(2):
            out.append(t.replace(" ", "&#160;"))
            continue
        nxt = next((x.group(0) for x in toks[k + 1:] if not x.group(2)), "")
        if t.startswith("#"):
            c = PY["com"]
        elif t[0] in "\"'":
            c = PY["str"]
        elif t[0].isdigit():
            c = PY["num"]
        elif t in PYCTL:
            c = PY["ctl"]
        elif t in PYKW:
            c = PY["kw"]
        elif re.match(r"[A-Za-z_가-힣]", t):
            c = PY["fn"] if nxt == "(" else PY["var"]
        else:
            c = PY["punc"]
        out.append(f'<span style="color:{c}">{e(t)}</span>')
    return "".join(out)


def pybox(left, top, w, lines, title="파이썬", fs=26, out=None, attrs="", tid=None, lh=1.5, h=None):
    """A small light card: Python code, then its output in gray. out lines start with '→'."""
    idt = f' id="{tid}"' if tid else ""
    rows = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:{fs * lh:.0f}px;white-space:pre;color:{PY['punc']}", pysyn(l) if l else "&#160;") for l in lines)
    if out:
        rows += f'<div style="height:1px;background:{LINE};margin:10px 0"></div>' + "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:{fs * lh:.0f}px;white-space:pre;color:{GRAY}", e(o)) for o in out)
    hs = f"height:{h}px;" if h else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;{hs}box-sizing:border-box;background:#FFFFFF;border:2px solid #D5DAE3;border-radius:14px;padding:16px 24px 18px">'
            + p(f"font-family:{SANS};font-size:22px;font-weight:700;color:{PYC};margin-bottom:6px", e(title)) + rows + '</div>')


def cells(x, y, items, w=200, h=96, fs=34, color=IDX, idx=True, attrs=None, ids=None, gap=0, bg="#FFFFFF", vcol=INK, idxfs=26, start=0):
    """A row of array boxes with index numbers above."""
    out = []
    for k, it in enumerate(items):
        a = attrs[k] if attrs else ""
        i_ = f' id="{ids[k]}"' if ids and ids[k] else ""
        xx = x + k * (w + gap)
        out.append(f'<div{i_}{a} style="position:absolute;left:{xx}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:3px solid {color};{"" if gap else ("border-left:none;" if k else "")}border-radius:{"12px" if gap else ("12px 0 0 12px" if k == 0 else ("0 12px 12px 0" if k == len(items) - 1 else "0"))};display:flex;align-items:center;justify-content:center">'
                   + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;color:{vcol};white-space:nowrap", it) + '</div>')
        if idx:
            out.append(p(f"position:absolute;left:{xx}px;top:{y - idxfs * 1.6:.0f}px;width:{w}px;text-align:center;font-family:{MONO};font-size:{idxfs}px;font-weight:700;color:{color}", str(start + k), a))
    return "".join(out)


def objcard(x, y, w, pairs, title=None, fs=32, attrs="", tid=None, rowh=None, vals_id=None, keyw=None):
    """An object drawn as a card: key on the left (purple), value on the right (teal)."""
    rowh = rowh or int(fs * 2)
    keyw = keyw or int(w * 0.42)
    idt = f' id="{tid}"' if tid else ""
    rows = []
    for k, (kk, vv) in enumerate(pairs):
        vid = f' id="{vals_id[k]}"' if vals_id and vals_id[k] else ""
        rows.append(f'<div style="height:{rowh}px;display:flex;flex-direction:row;align-items:center;border-top:{"2px solid " + LINE if k else "none"}">'
                    + p(f"width:{keyw}px;flex:none;box-sizing:border-box;padding-left:24px;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{KEY};white-space:nowrap", e(kk))
                    + p(f"flex:1;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{VAL};white-space:nowrap", vv, vid) + '</div>')
    th = (f'<div style="height:{int(fs * 1.7)}px;background:{KEY};display:flex;align-items:center;padding:0 24px">' + p(f"font-family:{MONO};font-size:{fs * 0.85:.0f}px;font-weight:700;color:#FFFFFF", e(title)) + '</div>') if title else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;background:#FFFFFF;border:3px solid {KEY};border-radius:14px;overflow:hidden">'
            + th + "".join(rows) + '</div>')


def eds(name, left, top, w, fs=30, **kw):
    return Ed(left, top, w, code_lines(name), fs=fs, **kw)


def pair(name, ed_w=1000, fs=30, con_fs=26, top=200, con_left=None, only=None, ed_kw=None, con_kw=None, gap=40):
    """The usual pair: main.js on the left, the terminal that ran it on the right."""
    ed = eds(name, 96, top, ed_w, fs, **(ed_kw or {}))
    cl = con_left or 96 + ed_w + gap
    con = Term(cl, top, 1824 - cl, term_rows(name, only), con_fs, **(con_kw or {}))
    return ed, con


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 70</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">배열과 객체로<br>값 묶어 쓰기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">번호로 꺼내는 배열, 이름으로 꺼내는 객체<br>파이썬의 리스트, 딕셔너리와 나란히 봐요</p>']
CX = 1150
cov.append(p(f"position:absolute;left:{CX}px;top:200px;font-family:{MONO};font-size:30px;font-weight:700;color:#8FB4F5", "menus", rise(2)))
for k, m in enumerate(["아메리카노", "라떼", "모카"]):
    x = CX + k * 216
    cov.append(f'<div{rise(2)}{DELAY(k * 90)} style="position:absolute;left:{x}px;top:300px;width:204px;height:110px;border-radius:14px;background:#2B3242;border:3px solid #5B82D6;display:flex;align-items:center;justify-content:center">'
               + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F6F5F1;white-space:nowrap", e(m)) + '</div>')
    cov.append(p(f"position:absolute;left:{x}px;top:254px;width:204px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:#8FB4F5", str(k), rise(2) + DELAY(k * 90)))
cov.append(p(f"position:absolute;left:{CX}px;top:500px;font-family:{MONO};font-size:30px;font-weight:700;color:#C9B8F2", "latte", rise(3)))
cov.append(f'<div{rise(3)} style="position:absolute;left:{CX}px;top:556px;width:640px;border-radius:16px;background:#2B3242;border:3px solid #8E76D8;overflow:hidden">'
           + "".join(f'<div style="height:96px;display:flex;align-items:center;border-top:{"2px solid #3D4558" if k else "none"}">'
                     + p(f"width:250px;padding-left:30px;box-sizing:border-box;font-family:{MONO};font-size:32px;font-weight:700;color:#C9B8F2", kk)
                     + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:#7FD6DC", vv) + '</div>'
                     for k, (kk, vv) in enumerate([("name", '"라떼"'), ("price", "5000"), ("hot", "true")])) + '</div>')
cov.append(shine(4, "cov-h1"))
W("cover", cov, "값 여러 개를 하나로 묶는 두 가지 방법을 배워요. 번호로 꺼내는 배열과 이름으로 꺼내는 객체예요. 66부터 69까지는 변수 하나에 값 하나를 담았어요. 오늘은 우리 카페 메뉴와 장바구니를 배열과 객체에 담아요. 파이썬에서 배운 리스트와 딕셔너리를 옆에 두고 같은 점과 다른 점을 짚어요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "오늘 고칠 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 80
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, JSC, 1, 26))
st = Term(96, 440, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치기", "결과는 그 터미널에 바로 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("예제마다 main.js를 바꿔 저장하고 node main.js로 실행해요. 결과는 터미널에 나와요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. 터미널은 열린 폴더에서 시작해요. node -v를 쳐서 버전이 나오면 Node.js가 깔려 있는 거예요. 오늘은 예제마다 main.js 내용을 바꿔 저장하고 node main.js를 쳐요. console.log로 찍은 값이 터미널에 나와요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요. 같은 명령은 위 화살표 키로 다시 불러요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: arrays
# =====================================================================================================================
P1 = "1. 배열 만들고 꺼내기"
o = [sec("why")] + head(P1, "메뉴가 늘 때마다 변수도 하나씩 늘어나요")
ed, con = pair("why", 1040, 34, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(box(1, ed.left + ed.gut - 4, ed.ly(0) - 4, 790, ed.fs * ed.lh * 3 + 8, RED, 5, 10))
GH = [f"menu{k}" for k in range(4, 31)]
for k, g in enumerate(GH):
    x, y = 96 + (k % 9) * 114, 600 + (k // 9) * 74
    o.append(p(f"position:absolute;left:{x}px;top:{y}px;width:102px;height:56px;box-sizing:border-box;border:2px dashed #C9A9A9;border-radius:8px;font-family:{MONO};font-size:22px;font-weight:700;line-height:52px;text-align:center;color:#B27B7B", g, rise(2) + DELAY(k * 25)))
o.append(tag(96, 860, "메뉴가 30개면 변수도 30개, 찍을 때 이름도 30번 적어요", RED, 2, 32, lead=False))
o.append(pybox(con.left, 520, 1824 - con.left, ['menus = ["아메리카노", "라떼", "모카"]', "print(menus)"], "13에서는 리스트 하나에 담았어요", 24,
               ["['아메리카노', '라떼', '모카']"], rise(3)))
o.append(caption("JS도 값 여러 개를 대괄호 하나에 담아요. 이걸 배열이라고 불러요.", 950, 4))
W("why", o, "66부터 69까지 변수 하나에 값 하나를 담았어요. 메뉴가 셋이면 변수도 셋이에요. 메뉴가 30개로 늘면 변수 30개를 만들고, 모두 찍으려면 이름을 30번 적어야 해요. 파이썬 13에서는 리스트 하나에 담아서 이 문제를 풀었어요. JS에도 같은 모양이 있어요. 대괄호에 값을 쉼표로 나눠 담는 배열이에요." + REAL + PRET, ("p1", "배열 만들고 꺼내기"))

# big picture
o = [sec("big")] + head(P1, "번호로 꺼내는 배열, 이름으로 꺼내는 객체")
o.append(p(f"position:absolute;left:96px;top:230px;font-size:34px;font-weight:700;color:{IDX}", "배열: 번호가 붙은 칸", rise(1)))
o.append(cells(96, 360, ['"아메리카노"', '"라떼"', '"모카"'], w=260, h=104, fs=30, attrs=[rise(1)] * 3))
o.append(p(f"position:absolute;left:96px;top:490px;font-family:{MONO};font-size:28px;color:{SUB}", "menus[1] → \"라떼\"", rise(1)))
o.append(p(f"position:absolute;left:1000px;top:230px;font-size:34px;font-weight:700;color:{KEY}", "객체: 이름이 붙은 칸", rise(2)))
o.append(objcard(1000, 300, 560, [("name", '"라떼"'), ("price", "5000"), ("hot", "true")], fs=30, attrs=rise(2)))
o.append(p(f"position:absolute;left:1000px;top:490px;font-family:{MONO};font-size:28px;color:{SUB}", "latte.price → 5000", rise(2)))
# the map to Python
MAPY = 640
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{MAPY}px;width:1728px;height:2px;background:{LINE}"></div>')
for k, (js, py, what) in enumerate([("배열 [ ]", "리스트 [ ]  (13)", "순서대로 번호로 꺼내요"), ("객체 { }", "딕셔너리 { }  (15)", "이름(키)으로 꺼내요"), ("객체가 담긴 배열", "딕셔너리 리스트  (15)", "장바구니, 주문 목록")]):
    y = MAPY + 40 + k * 96
    c = [IDX, KEY, TEAL][k]
    o.append(f'<div{rise(3)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;display:flex;flex-direction:row;align-items:center">'
             + p(f"width:460px;font-size:34px;font-weight:700;color:{c}", e(js)) + p(f"width:560px;font-size:30px;color:{PYC}", "파이썬의 " + e(py))
             + p(f"flex:1;font-size:30px;color:{SUB}", e(what)) + '</div>')
W("big", o, "오늘 배우는 두 가지를 먼저 그림으로 봐요. 배열은 칸마다 0부터 번호가 붙어 있어서 번호로 꺼내요. 객체는 칸마다 이름이 붙어 있어서 이름으로 꺼내요. 파이썬으로 치면 배열은 13의 리스트, 객체는 15의 딕셔너리예요. 둘을 섞어서 객체가 담긴 배열을 만들면 장바구니처럼 같은 모양의 데이터 여러 개를 담을 수 있어요.")

# smallest
o = [sec("smallest")] + head(P1, "대괄호에 값을 쉼표로 나눠 담으면 배열이에요")
ed = eds("small", 96, 200, 1728, 44, h=260)
o.append(ed.html())
o.append(ed.under(1, 0, 'const menus = ', '["아메리카노", "라떼", "모카"]', JSC, 6))
con = Term(96, 500, 1150, term_rows("small"), 34)
o.append(con.html())
yx = con.ly(0) + con.lh
o.append(underline(2, con.lx(0, 0, "[ "), con.lx(0, 0, "[ '아메리카노'"), yx - 2, "#0DBC79", 5))
o.append(tag(1290, 600, "'작은따옴표': 글자라는 표시예요", GR, 2, 32, lead=False))
o.append(tag(1290, 670, "글자는 초록으로 칠해 보여 줘요", GR, 3, 32, lead=False))
o.append(tag(1290, 740, "대괄호 안쪽 양 끝에 한 칸씩 띄어요", GRAY, 4, 32, lead=False))
o.append(pybox(96, 800, 1150, ['print(["아메리카노", "라떼", "모카"])   # 13'], "파이썬 print와 거의 같은 모양이에요", 28, ["['아메리카노', '라떼', '모카']"], rise(5)))
W("smallest", o, "가장 짧은 배열이에요. 대괄호 안에 값을 쉼표로 나눠 적고 const 변수에 담아요. node main.js로 실행하면 터미널에 한 줄이 나와요. 글자는 작은따옴표로 감싸고 초록으로 칠해 보여 줘요. 우리는 큰따옴표로 적었지만 Node는 작은따옴표로 보여 줄 뿐 같은 글자예요. 대괄호 안쪽 양 끝에 한 칸씩 띄는 것만 빼면 파이썬 13에서 리스트를 print한 모양과 같아요." + REAL + PRET)

# index and length
o = [sec("index")] + head(P1, "번호는 0부터 세고, 칸 수는 length예요")
ed = eds("index", 96, 200, 1000, 30, lh=2.0)
LH_ = ed.fs * ed.lh
con = Term(1136, int(ed.ly(0) - T_TAB), 688, term_rows("index"), 28, row_h=int(LH_), first=0, cmd_h=int(LH_))
o.append(ed.html())
o.append(con.html())
for k, (li, oi, col) in enumerate([(1, 0, IDX), (2, 1, IDX), (3, 2, OR), (4, 3, GR)]):
    o.append(link(k + 1, ed.end(li) + 14, ed.cy(li), con.left + 12, con.cy(oi), col, 4))
o.append(cells(150, 720, ['"아메리카노"', '"라떼"', '"모카"'], w=270, h=100, fs=30, ids=["ix0", "ix1", "ix2"]))
o.append(tag(150, 880, "번호 0, 1, 2 · 칸은 3개", IDX, None, 30, lead=False))
o.append(pybox(con.left, 660, 1824 - con.left, ["menus[-1]   # '모카'"], "파이썬은 -1이 마지막 칸이었어요", 26, None, rise(5)))
o.append(tag(con.left, 830, "JS는 length - 1로 마지막 칸을 꺼내요", GR, 5, 28, lead=False))
W("index", o, "배열 이름 뒤 대괄호에 번호를 넣으면 그 칸을 꺼내요. 번호는 파이썬처럼 0부터 세요. 그래서 첫 칸이 0번, 셋째 칸이 2번이에요. 칸 수는 length로 알아요. 파이썬의 len(menus)와 달리 배열 뒤에 점을 찍고 length를 적어요. 괄호는 붙이지 않아요. 마지막 칸 번호는 칸 수보다 하나 작으니 menus.length - 1이에요. 파이썬처럼 -1을 넣으면 어떻게 되는지는 오류 파트에서 봐요." + REAL + PRET)

# change, const
o = [sec("change")] + head(P1, "const 배열도 칸 안의 값은 바꿀 수 있어요")
ed = eds("change", 96, 196, 820, 26)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 20, 1728, term_rows("change"), 19, lh=1.32)
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.lsp(3, 3, bar=RED))
o.append(lspot_off(4))
# the lines worth reading: where (path:line, code, ^) and what (TypeError ...)
ER = len(con.rows) - 1
o.append(box(3, con.left + 10, con.ly(ER, 0) - 4, 1000, con.lh * 3 + 8, RED, 4, 8))
o.append(underline(3, con.lx(ER, 4, ""), con.lx(ER, 4, "TypeError: Assignment to constant variable."), con.ly(ER, 4) + con.lh, RED, 4))
o.append(tag(con.left + 1040, con.ly(ER, 1) + con.lh / 2, "어디서: 4번 줄, ^ 아래 글자", RED, 3, 26))
o.append(tag(con.left + 1040, con.ly(ER, 4) + con.lh / 2, "무엇이: const 변수에 다시 담았어요", RED, 3, 26))
o.append(tag(con.left + 1040, con.ly(ER, 8) + con.lh / 2, "회색 줄은 Node 안쪽 기록이라 건너뛰어요", GRAY, 3, 24))
CY = 210
o.append(p(f"position:absolute;left:980px;top:{CY}px;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", "menus", rise(2)))
o.append(cells(980, CY + 70, ['"아메리카노"', '"바닐라라떼"', '"모카"'], w=250, h=76, fs=24, idxfs=22))
o.append(tint(2, 980 + 250, CY + 70, 250, 76, GR, 0.18, 0))
o.append(tag(980, CY + 190, "칸 안의 값 바꾸기: 돼요", GR, 2, 28, lead=False))
o.append(tag(1400, CY + 190, "변수에 새 배열 담기: 안 돼요", RED, 3, 28, lead=False))
W("change", o, "번호 칸에 값을 넣으면 그 칸이 바뀌어요. 1번 칸이 바닐라라떼가 됐어요. 그런데 menus는 const로 만들었어요. 66에서 const는 다시 담을 수 없다고 배웠는데 왜 될까요? const가 막는 건 변수 menus에 다른 배열을 통째로 다시 담는 거예요. 4번 줄처럼 새 배열을 담으면 Assignment to constant variable 오류가 나고 프로그램이 거기서 멈춰요. 그래서 3번 줄 결과까지만 찍혀요. 오류는 맨 위 세 줄(파일과 줄 번호, 그 줄의 코드, ^ 표시)과 TypeError 줄만 읽으면 돼요. 아래 at으로 시작하는 줄은 Node 안쪽 기록이에요. 배열 안의 칸을 고치는 건 같은 배열을 그대로 쓰는 거라 괜찮아요. 그래서 배열은 보통 const로 만들어요." + REAL + PRET)

# push and pop
o = [sec("push")] + head(P1, "push는 맨 뒤에 넣고, pop은 맨 뒤에서 꺼내요")
ed, con = pair("push", 880, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
PY_ = 690
o.append(p(f"position:absolute;left:96px;top:{PY_ - 80}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus", fade(1)))
o.append(cells(96, PY_, ['"아메리카노"', '"라떼"'], w=280, h=96, fs=28, gap=12))
o.append(f'<p id="mocha-src" style="position:absolute;left:{ed.cx(1, "menus.push(")}px;top:{ed.ly(1)}px;width:1px;height:1px"></p>')
o.append(f'<div id="mocha-box"{fly(1, "mocha-src")} style="position:absolute;left:{96 + 2 * 292}px;top:{PY_}px;width:280px;height:96px;box-sizing:border-box;background:#FFFFFF;border:3px solid {GR};border-radius:12px;display:flex;align-items:center;justify-content:center">'
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{GR}", '"모카"') + '</div>')
o.append(p(f"position:absolute;left:{96 + 2 * 292}px;top:{PY_ - 42}px;width:280px;text-align:center;font-family:{MONO};font-size:24px;font-weight:700;color:{GR}", "push", fade(1)))
o.append(p(f"position:absolute;left:96px;top:{PY_ + 170}px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", "last", fade(2)))
o.append(f'<div{fly(2, "mocha-box")} style="position:absolute;left:220px;top:{PY_ + 150}px;width:280px;height:80px;box-sizing:border-box;background:#FFFFFF;border:3px solid {OR};border-radius:12px;display:flex;align-items:center;justify-content:center">'
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", '"모카"') + '</div>')
o.append(tint(2, 96 + 2 * 292, PY_, 280, 96, "#F6F5F1", 0.8, 12))
o.append(p(f"position:absolute;left:{96 + 2 * 292}px;top:{PY_ + 110}px;width:280px;text-align:center;font-size:24px;font-weight:700;color:{GRAY}", "pop으로 빠졌어요", fade(2)))
o.append(tag(530, PY_ + 190, "pop은 꺼낸 값을 돌려줘요", OR, 2, 28))
o.append(pybox(con.left, 690, 1824 - con.left, ['menus.append("모카")', "last = menus.pop()"], "파이썬", 26, None, rise(3)))
W("push", o, "push는 배열 맨 뒤에 값을 하나 넣어요. 파이썬의 append와 같은 일이에요. pop은 맨 뒤 값을 꺼내서 돌려줘요. 꺼낸 값을 변수 last에 받았더니 모카가 들어 있어요. 배열에는 아메리카노와 라떼만 남아요. pop은 이름이 파이썬과 같아서 외우기 쉬워요. 둘 다 const 배열에 써도 괜찮아요. 칸이 늘고 줄 뿐 배열은 같은 배열이에요." + REAL + PRET)

# includes, indexOf, join
o = [sec("find")] + head(P1, "있는지 묻고, 몇 번인지 찾고, 글자로 이어요")
ed, con = pair("find", 1000, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
for k, (li, oi) in enumerate([(1, 0), (3, 2), (4, 3), (5, 4)]):
    pass
o.append(ed.lsp(1, 1, 2))
o.append(ed.lsp(2, 3, 2))
o.append(ed.lsp(3, 5))
o.append(lspot_off(4))
CMP = [("menus.includes(\"라떼\")", "\"라떼\" in menus", "true / True"), ("menus.indexOf(\"녹차\")", "menus.index(\"녹차\")", "-1 / ValueError"), ("menus.join(\", \")", "\", \".join(menus)", "순서가 반대예요")]
TY = 640
o.append(p(f"position:absolute;left:96px;top:{TY}px;width:520px;font-size:24px;font-weight:700;color:{JSC}", "JS"))
o.append(p(f"position:absolute;left:660px;top:{TY}px;width:520px;font-size:24px;font-weight:700;color:{PYC}", "파이썬"))
for k, (js, py, n_) in enumerate(CMP):
    y = TY + 50 + k * 96
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:82px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:564px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", e(js)) + p(f"width:560px;font-family:{MONO};font-size:28px;color:{PYC}", e(py))
             + p(f"flex:1;font-size:28px;font-weight:700;color:{[GR, RED, OR][k]}", e(n_)) + '</div>')
W("find", o, "배열에 값이 있는지는 includes로 물어요. 있으면 true, 없으면 false예요. 파이썬의 in과 같은 일이에요. 몇 번 칸에 있는지는 indexOf로 찾아요. 없으면 -1을 돌려줘요. 파이썬 index는 없으면 ValueError가 났지만 JS는 오류 없이 -1이에요. join은 칸을 글자 하나로 이어요. 파이썬은 사이에 넣을 글자 뒤에 점을 찍고 join을 불렀는데, JS는 배열 뒤에 점을 찍고 사이 글자를 괄호에 넣어요. 순서가 반대라 헷갈리기 쉬워요." + REAL + PRET)

# =====================================================================================================================
# Part 2: walking an array
# =====================================================================================================================
P2 = "2. 배열 돌기와 map, filter"


def tokline(parts, pad=""):
    """A code line made of morph tokens: parts = [(key or None, text)]. Text is colored like jsyn."""
    out = []
    for key, t_ in parts:
        h_ = jsyn(t_) if t_.strip() else t_.replace(" ", "&#160;")
        out.append(tok(key, h_, "white-space:pre") if key else f'<span style="white-space:pre">{h_}</span>')
    return "".join(out)


L0 = 'const menus = ["아메리카노", "라떼", "모카"];'
o = [sec("forof")] + head(P2, "for...of는 칸을 하나씩 꺼내 변수에 담아 줘요")
A = Ed(96, 200, 1000, code_lines("fori"), fs=32, tid="ed-fori", attrs=fade(1) + MORPH_FROM(), lh=1.6,
       raw_html={0: tokline([("l0", L0)]), 1: tokline([("f", "for ("), (None, "let i = 0; i < menus.length; i++"), ("b", ") {")]),
                 2: tokline([("c", "  console.log("), (None, "menus[i]"), ("e", ");")]), 3: tokline([("z", "}")])})
B_ = Ed(96, 200, 1000, code_lines("forof"), fs=32, attrs=MORPH(1, "ed-fori"), lh=1.6,
        raw_html={0: tokline([("l0", L0)]), 1: tokline([("f", "for ("), (None, "const menu of menus"), ("b", ") {")]),
                  2: tokline([("c", "  console.log("), (None, "menu"), ("e", ");")]), 3: tokline([("z", "}")])})
o.append(A.html().replace(' data-build-in="fade order 1"', ''))
o.append(B_.html())
o.append(p(f"position:absolute;left:96px;top:{B_.top + B_.h + 20}px;font-size:26px;color:{GRAY}", "68의 숫자 세기 for가 for...of로 바뀌어요", fade(1)))
con = Term(1136, 200, 688, term_rows("forof"), 30, row_attrs={0: rise(2), 1: rise(3), 2: rise(4)})
o.append(con.html())
MY = 600
o.append(p(f"position:absolute;left:96px;top:{MY}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "menus", rise(2)))
o.append(cells(96, MY + 100, ['"아메리카노"', '"라떼"', '"모카"'], w=250, h=90, fs=28, ids=["fo0", "fo1", "fo2"]))
o.append(p(f"position:absolute;left:96px;top:{MY + 240}px;font-family:{MONO};font-size:30px;font-weight:700;color:{OR}", "menu", rise(2)))
o.append(f'<p id="fo-v"{rise(2)} data-start=\'"아메리카노"\' style="position:absolute;left:250px;top:{MY + 226}px;width:300px;height:72px;box-sizing:border-box;border:3px solid {OR};border-radius:12px;font-family:{MONO};font-size:28px;font-weight:700;line-height:66px;text-align:center;color:{OR}">"모카"</p>')
o.append(text(3, "fo-v", "&quot;라떼&quot;"))
o.append(text(4, "fo-v", "&quot;모카&quot;"))
o.append(spot(2, 96, MY + 100, 250, 90, pad=8, r=12, dim=0.25))
o.append(spot(3, 346, MY + 100, 250, 90, pad=8, r=12, dim=0.25))
o.append(spot(4, 596, MY + 100, 250, 90, pad=8, r=12, dim=0.25))
o.append(spot_off(5))
o.append(pybox(1136, 640, 688, ["for menu in menus:", "    print(menu)"], "파이썬 13과 같은 모양이에요", 28, None, rise(5)))
W("forof", o, "68에서 배운 for로 배열을 돌면 번호 i를 0부터 세고, 칸 수와 비교하고, 하나씩 늘려야 해요. 번호가 필요 없고 값만 필요하면 for...of를 써요. of 뒤에 배열을 적으면 칸을 첫째부터 하나씩 꺼내 변수 menu에 담고 중괄호 안을 실행해요. 칸이 3개라 세 번 돌아요. 파이썬의 for menu in menus와 같은 일이에요. 변수는 돌 때마다 새로 담기니 const로 써요." + REAL + PRET, ("p2", "배열 돌기와 map, filter"))

# forEach
o = [sec("foreach")] + head(P2, "forEach는 칸마다 함수를 한 번씩 불러 줘요")
ed, con = pair("foreach", 1000, 32, 30, top=200, ed_kw={"lh": 1.6})
o.append(ed.html())
o.append(con.html())
x1 = ed.cx(1, "menus.forEach(")
o.append(ed.under(1, 1, "menus.forEach(", "(menu, i) => {", OR))
o.append(tag(96, ed.top + ed.h + 50, "69에서 배운 화살표 함수를 괄호 안에 그대로 넘겨요", OR, 1, 30, lead=False))
CALLS = [('"아메리카노"', "0"), ('"라떼"', "1"), ('"모카"', "2")]
for k, (m, i_) in enumerate(CALLS):
    y = 640 + k * 96
    o.append(f'<div{rise(2)}{DELAY(k * 120)} style="position:absolute;left:96px;top:{y}px;display:flex;flex-direction:row;align-items:center;gap:18px">'
             + p(f"font-family:{SANS};font-size:26px;font-weight:700;color:{GRAY};width:120px", f"{k + 1}번째") 
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK};white-space:nowrap", f'(<span style="color:{OR}">menu</span> = {e(m)}, <span style="color:{IDX}">i</span> = {i_})') + '</div>')
o.append(tag(820, 736, "값이 먼저, 번호가 뒤예요", IDX, 3, 30))
o.append(pybox(1136, 560, 688, ["for i, menu in enumerate(menus):", "    print(i, menu)"], "파이썬 18의 enumerate와 같아요", 26, None, rise(4)))
W("foreach", o, "forEach는 배열의 메서드예요. 괄호 안에 함수를 넘기면 칸마다 그 함수를 한 번씩 불러 줘요. 69에서 함수를 괄호 없이 값으로 넘겼던 그 방법이에요. 부를 때 첫째 매개변수에 칸의 값을, 둘째 매개변수에 번호를 넣어 줘요. 그래서 menu, i 순서로 받아요. 번호가 필요 없으면 menu 하나만 적어도 돼요. 파이썬 18의 enumerate와 같은 일을 하지만 순서가 반대라는 점을 기억해요." + REAL + PRET)

# map
o = [sec("map")] + head(P2, "map은 칸마다 바꾼 값으로 새 배열을 만들어요")
A = Ed(96, 200, 900, code_lines("maploop"), fs=30, tid="ed-maploop", attrs=MORPH_FROM(), h=420,
       raw_html={0: tokline([("l0", "const prices = [4500, 5000, 6500, 3000];")]), 1: tokline([("u", "const up = "), (None, "[];")]),
                 2: tokline([(None, "for (const p of prices) {")]), 3: tokline([(None, "  up.push("), ("x", "p + 500"), (None, ");")]), 4: tokline([(None, "}")]),
                 5: tokline([("c", "console.log(up);")])})
B_ = Ed(96, 200, 900, code_lines("map"), fs=30, attrs=MORPH(1, "ed-maploop"), h=420,
        raw_html={0: tokline([("l0", "const prices = [4500, 5000, 6500, 3000];")]), 1: tokline([("u", "const up = "), (None, "prices.map((p) => "), ("x", "p + 500"), (None, ");")]),
                  2: tokline([("c", "console.log(up);")]), 3: tokline([(None, "console.log(prices);")])})
o.append(A.html())
o.append(B_.html())
o.append(p(f"position:absolute;left:96px;top:640px;font-size:26px;color:{GRAY}", "빈 배열, for, push 네 줄이 한 줄로 줄어요", fade(1)))
con = Term(1036, 200, 788, term_rows("map"), 26, row_attrs={0: rise(2), 1: rise(3)})
o.append(con.html())
PR = [4500, 5000, 6500, 3000]
for k, v in enumerate(PR):
    x = 96 + k * 230
    o.append(p(f"position:absolute;left:{x}px;top:720px;width:200px;height:80px;box-sizing:border-box;border:3px solid {IDX};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:30px;font-weight:700;line-height:74px;text-align:center;color:{INK}", str(v), rise(2)))
    o.append(p(f"position:absolute;left:{x}px;top:808px;width:200px;text-align:center;font-family:{MONO};font-size:24px;font-weight:700;color:{GR}", "↓ p + 500", rise(2) + DELAY(150 + k * 100)))
    o.append(p(f"position:absolute;left:{x}px;top:860px;width:200px;height:80px;box-sizing:border-box;border:3px solid {GR};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:30px;font-weight:700;line-height:74px;text-align:center;color:{GR}", str(v + 500), rise(2) + DELAY(250 + k * 100)))
o.append(tag(1036, con.top + con.h + 50, "원래 배열 prices는 그대로예요", IDX, 3, 28, lead=False))
o.append(pybox(1036, 640, 788, ["list(map(lambda p: p + 500, prices))", "[p + 500 for p in prices]"], "파이썬 21, 23", 24, None, rise(4)))
o.append(tag(1036, 870, "JS map은 바로 배열을 돌려줘요. list()가 필요 없어요", GR, 4, 26, lead=False, w=788))
W("map", o, "칸마다 값을 바꿔서 새 배열을 만들 때 map을 써요. 먼저 for...of와 push로 만들던 네 줄을 보고, 같은 일을 map 한 줄로 바꿔요. map 괄호 안에 바꾸는 법을 적은 함수를 넘기면, 칸마다 함수를 불러서 돌려받은 값을 새 배열에 모아요. 원래 배열 prices는 바뀌지 않아요. 파이썬 21의 map은 결과를 list로 감싸야 했지만 JS의 map은 바로 배열을 돌려줘요. 23의 컴프리헨션과도 같은 결과예요." + REAL + PRET)

# filter
o = [sec("filter")] + head(P2, "filter는 함수가 true를 돌려준 칸만 남겨요")
ed, con = pair("filter", 1000, 32, 30, top=200, ed_kw={"lh": 1.6})
o.append(ed.html())
o.append(con.html())
o.append(ed.under(1, 1, "const big = prices.filter(", "(p) => p >= 5000", OR, 5))
for k, v in enumerate(PR):
    x = 96 + k * 250
    ok = v >= 5000
    o.append(p(f"position:absolute;left:{x}px;top:600px;width:220px;height:84px;box-sizing:border-box;border:3px solid {IDX};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:30px;font-weight:700;line-height:78px;text-align:center;color:{INK}", str(v), rise(1)))
    o.append(p(f"position:absolute;left:{x}px;top:700px;width:220px;text-align:center;font-family:{MONO};font-size:28px;font-weight:700;color:{GR if ok else GRAY}", "true" if ok else "false", rise(2) + DELAY(k * 120)))
    if ok:
        o.append(p(f"position:absolute;left:{x}px;top:780px;width:220px;height:84px;box-sizing:border-box;border:3px solid {GR};border-radius:12px;background:#E6F4EC;font-family:{MONO};font-size:30px;font-weight:700;line-height:78px;text-align:center;color:{GR}", str(v), rise(3)))
    else:
        o.append(p(f"position:absolute;left:{x}px;top:780px;width:220px;height:84px;box-sizing:border-box;border:3px dashed #C9CED8;border-radius:12px;font-family:{MONO};font-size:26px;line-height:78px;text-align:center;color:#A8AEB8", "빠져요", rise(3)))
o.append(p(f"position:absolute;left:96px;top:556px;font-size:26px;font-weight:700;color:{OR}", "p >= 5000을 칸마다 물어요", rise(2)))
o.append(pybox(1136, 560, 688, ["list(filter(lambda p: p >= 5000, prices))", "[p for p in prices if p >= 5000]"], "파이썬 21, 23", 24, None, rise(4)))
o.append(tag(1136, 800, "칸 수가 줄 수 있어요. map은 그대로예요", INK, 4, 26, lead=False))
W("filter", o, "조건에 맞는 칸만 골라서 새 배열을 만들 때 filter를 써요. 괄호 안 함수가 칸마다 true나 false를 돌려줘요. true를 돌려준 칸만 새 배열에 남아요. 5000 이상인 가격은 5000과 6500 두 개라서 길이가 2예요. map은 칸 수가 그대로지만 filter는 줄 수 있어요. 파이썬 21의 filter, 23의 컴프리헨션 뒤 if와 같은 일이에요. 비교 연산자는 67에서 배웠어요." + REAL + PRET)

# chain
o = [sec("chain")] + head(P2, "filter로 고른 다음 map으로 바꿔요")
ed, con = pair("chain", 1140, 24, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(lspot_off(4))
FY = 520
STG = [("prices", [4500, 5000, 6500, 3000], IDX), ("filter((p) => p >= 5000)", [5000, 6500], OR), ("map((p) => p + 500)", [5500, 7000], GR)]
for k, (lab, vals, c) in enumerate(STG):
    y = FY + k * 140
    o.append(p(f"position:absolute;left:96px;top:{y + 18}px;width:520px;font-family:{MONO};font-size:28px;font-weight:700;color:{c};white-space:nowrap", e(lab), rise(k + 1)))
    for j, v in enumerate(vals):
        o.append(p(f"position:absolute;left:{560 + j * 180}px;top:{y}px;width:160px;height:80px;box-sizing:border-box;border:3px solid {c};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:30px;font-weight:700;line-height:74px;text-align:center;color:{c}", str(v), rise(k + 1) + DELAY(j * 80)))
    if k:
        o.append(p(f"position:absolute;left:{560 + 60}px;top:{y - 56}px;font-size:30px;color:{GRAY}", "↓", rise(k + 1)))
o.append(pybox(1276, 520, 548, ["[p + 500", " for p in prices", " if p >= 5000]"], "파이썬 23은 한 줄에", 26, None, rise(4)))
o.append(caption("점으로 이어 쓰면 왼쪽부터 차례로 실행돼요. 앞 결과가 다음 메서드의 배열이 돼요.", 950, 4))
W("chain", o, "filter와 map은 둘 다 새 배열을 돌려줘서 점으로 이어 쓸 수 있어요. 왼쪽부터 실행돼요. 먼저 filter가 5000 이상인 5000과 6500을 고르고, 그 결과 배열에 map이 500씩 더해요. 결과는 5500과 7000이에요. 파이썬 23에서는 컴프리헨션 하나에 for와 if를 같이 적었어요. 줄이 길어지면 Prettier가 점 앞에서 줄을 나눠 줘요." + REAL + PRET)

# Python list vs JS array
o = [sec("py-list")] + head(P2, "파이썬 리스트와 JS 배열을 나란히 놓아요")
ROWS = [("만들기", "const xs = [3, 5];", "xs = [3, 5]", False), ("칸 수", "xs.length", "len(xs)", True), ("마지막 칸", "xs[xs.length - 1]", "xs[-1]", True),
        ("맨 뒤에 넣기", "xs.push(7)", "xs.append(7)", True), ("맨 뒤에서 꺼내기", "xs.pop()", "xs.pop()", False), ("있는지", "xs.includes(5)", "5 in xs", True),
        ("몇 번 칸 (없으면)", "xs.indexOf(9)  // -1", "xs.index(9)  # 오류", True), ("글자로 잇기", 'xs.join(", ")', '", ".join(xs)', True),
        ("하나씩 돌기", "for (const x of xs)", "for x in xs:", False), ("모두 바꾸기", "xs.map((x) => x * 2)", "[x * 2 for x in xs]", True),
        ("고르기", "xs.filter((x) => x > 3)", "[x for x in xs if x > 3]", True)]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "하는 일"))
o.append(p(f"position:absolute;left:520px;top:196px;font-size:26px;font-weight:700;color:{JSC}", "JS 배열"))
o.append(p(f"position:absolute;left:1200px;top:196px;font-size:26px;font-weight:700;color:{PYC}", "파이썬 리스트"))
rows_ = []
for k, (what, js, py, diff) in enumerate(ROWS):
    rows_.append(f'<div style="height:68px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:424px;font-size:28px;font-weight:700;color:{INK}", e(what))
                 + p(f"width:680px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR if diff else INK};white-space:pre", e(js))
                 + p(f"flex:1;font-family:{MONO};font-size:28px;color:{PYC};white-space:pre", e(py)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(p(f"position:absolute;left:96px;top:1000px;font-size:26px;color:{OR};font-weight:700", "주황 줄은 파이썬과 모양이 달라요"))
W("py-list", o, "지금까지 본 배열 메서드를 파이썬 리스트와 나란히 정리했어요. 주황으로 칠한 줄이 모양이 다른 곳이에요. 칸 수는 함수 len 대신 점 length, 마지막 칸은 -1 대신 length 빼기 1이에요. 넣기는 append 대신 push예요. 있는지는 in 대신 includes, 없는 값의 번호는 오류 대신 -1이에요. join은 점 앞뒤가 바뀌어요. 바꾸기와 고르기는 컴프리헨션 대신 map과 filter에 화살표 함수를 넘겨요.")

# =====================================================================================================================
# Part 3: objects
# =====================================================================================================================
P3 = "3. 객체"
o = [sec("obj-why")] + head(P3, "이름 배열과 가격 배열을 따로 두면 짝이 어긋나요")
ed, con = pair("objwhy", 1040, 30, 30, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 2, bar=RED))
o.append(lspot_off(2))
o.append(box(1, con.left + 6, con.ry(0) + 4, con.w - 12, con.ys[0][1] - 8, RED, 5, 10))
AY = 590
o.append(p(f"position:absolute;left:96px;top:{AY + 22}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "names", rise(1)))
o.append(cells(300, AY, ['"아메리카노"', '"라떼"', '"모카"', '"녹차"'], w=250, h=80, fs=26, gap=10, idxfs=24))
o.append(p(f"position:absolute;left:96px;top:{AY + 162}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "prices", rise(1)))
o.append(cells(300, AY + 140, ["4500", "5000", "5500"], w=250, h=80, fs=26, gap=10, idx=False))
o.append(p(f"position:absolute;left:{300 + 3 * 260}px;top:{AY + 140}px;width:250px;height:80px;box-sizing:border-box;border:3px dashed {RED};border-radius:12px;font-family:{MONO};font-size:26px;font-weight:700;line-height:74px;text-align:center;color:{RED}", "undefined", rise(1)))
o.append(tag(300, AY + 290, "녹차를 넣을 때 가격 배열은 깜빡했어요. 3번 칸끼리 짝이 안 맞아요", RED, 1, 30, lead=False))
o.append(caption("한 메뉴의 이름과 가격은 한 덩어리로 묶어야 안전해요. 그 덩어리가 객체예요.", 950, 2))
W("obj-why", o, "메뉴 이름과 가격을 배열 두 개에 나눠 담았다고 해요. 같은 번호끼리 짝이라고 약속한 거예요. 그런데 녹차를 넣으면서 이름 배열에만 push했더니 3번 가격이 없어서 undefined가 나와요. 오류도 안 나요. 메뉴 하나의 이름과 가격은 원래 한 덩어리예요. 덩어리째 담으면 짝이 어긋날 일이 없어요. JS에서는 이 덩어리를 객체라고 불러요." + REAL + PRET, ("p3", "객체"))

# object
o = [sec("obj")] + head(P3, "중괄호에 키: 값을 쉼표로 나눠 담으면 객체예요")
ed, con = pair("obj", 1000, 28, 24, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.under(1, 0, "const latte = ", '{ name: "라떼", price: 5000, hot: true }', JSC, 5))
o.append(ed.ringw(2, 2, "console.log(latte", ".name", BL))
o.append(ed.ringw(3, 3, "console.log(latte", '["price"]', BL))
o.append(objcard(96, 560, 620, [("name", '"라떼"'), ("price", "5000"), ("hot", "true")], fs=30, title="latte", attrs=rise(1)))
o.append(tag(740, 650, "왼쪽이 키, 오른쪽이 값", KEY, 1, 28))
o.append(tag(96, 950, "꺼낼 땐 점 뒤에 키를 적거나, 대괄호에 키를 글자로 넣어요", BL, 2, 30, lead=False))
o.append(pybox(con.left, 560, 1824 - con.left, ['latte = {"name": "라떼", "price": 5000,', '         "hot": True}', 'latte["name"]'], "파이썬 15 딕셔너리", 24, None, rise(4)))
o.append(tag(con.left, 820, "JS는 키에 따옴표를 안 붙이고, 점으로도 꺼내요", OR, 4, 26, lead=False, w=1824 - con.left))
W("obj", o, "객체는 중괄호 안에 키와 값을 쌍점으로 이어 적고, 쌍마다 쉼표로 나눠요. 키는 칸의 이름, 값은 칸에 담긴 내용이에요. 꺼낼 때는 점 뒤에 키를 적거나 대괄호 안에 키를 글자로 넣어요. 둘은 같은 칸을 꺼내요. 파이썬 15의 딕셔너리와 거의 같지만 두 가지가 달라요. JS는 키에 따옴표를 안 붙여도 되고, 점으로 꺼낼 수 있어요. 불리언도 True가 아니라 소문자 true예요." + REAL + PRET)

# key in a variable, missing key
o = [sec("obj-key")] + head(P3, "키가 변수에 있으면 대괄호, 없는 키는 undefined예요")
ed = eds("objkey", 96, 200, 1040, 28, lh=2.0)
LH_ = ed.fs * ed.lh
con = Term(1176, int(ed.ly(1) - T_TAB), 648, term_rows("objkey"), 28, row_h=int(LH_), first=0, cmd_h=int(LH_))
o.append(ed.html())
o.append(con.html())
for k, (li, oi, col) in enumerate([(2, 0, GR), (3, 1, RED), (4, 2, GRAY)]):
    o.append(ed.lsp(k + 1, li, bar=col))
    o.append(spot(k + 1, con.left + 4, con.ry(oi) + 2, con.w - 8, con.ys[oi][1] - 4, pad=4, r=6, dim=0.18))
o.append(lspot_off(4))
o.append(spot_off(4))
o.append(tag(96, ed.top + ed.h + 46, "latte[key]는 변수 key에 든 \"price\"로 찾아요", GR, 1, 30, lead=False))
o.append(tag(96, ed.top + ed.h + 106, "latte.key는 이름이 key인 칸을 찾아요. 그런 칸은 없어요", RED, 2, 30, lead=False))
o.append(pybox(96, 800, 1040, ['latte["size"]       # KeyError: \'size\'', 'latte.get("size")   # None'], "파이썬 15는 없는 키에서 오류가 났어요", 26, None, rise(4)))
o.append(tag(1176, 860, "JS는 오류 없이 undefined예요", RED, 4, 30, lead=False))
W("obj-key", o, "키를 변수에 담아 두었다면 대괄호 안에 변수 이름을 적어요. 그러면 변수에 든 글자 price로 칸을 찾아요. 점 뒤에 변수 이름을 적으면 안 돼요. 점 뒤의 글자는 그대로 키 이름이라서 key라는 칸을 찾아요. 그런 칸이 없으니 undefined예요. 없는 키를 꺼내도 마찬가지예요. 파이썬 15에서는 KeyError가 났고 get을 쓰면 None이 나왔어요. JS는 오류 없이 undefined를 돌려줘요." + REAL + PRET)

# add, change, delete
o = [sec("obj-edit")] + head(P3, "같은 문법으로 고치고, 없던 키면 새로 생겨요")
ed, con = pair("objedit", 920, 30, 28, top=200, ed_kw={"lh": 1.6})
o.append(ed.html())
o.append(con.html().replace('<div style="position:absolute;left:0;top:', f'<div{rise(4)} style="position:absolute;left:0;top:', 1))
for k in range(3):
    o.append(ed.lsp(k + 1, k + 1, bar=[GR, BL, RED][k]))
o.append(lspot_off(4))
CDY = 610
o.append(f'<div id="ed-card" style="position:absolute;left:96px;top:{CDY}px;width:640px;box-sizing:border-box;background:#FFFFFF;border:3px solid {KEY};border-radius:14px;overflow:hidden">'
         + f'<div style="height:54px;background:{KEY};display:flex;align-items:center;padding:0 24px">' + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:#FFFFFF", "latte") + '</div>'
         + f'<div style="height:72px;display:flex;align-items:center">' + p(f"width:240px;padding-left:24px;box-sizing:border-box;font-family:{MONO};font-size:30px;font-weight:700;color:{KEY}", f'<span style="text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px"{MARK(3)}>name</span>')
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{VAL}", f'<span style="text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px"{MARK(3)}>"라떼"</span>') + '</div>'
         + f'<div style="height:72px;display:flex;align-items:center;border-top:2px solid {LINE}">' + p(f"width:240px;padding-left:24px;box-sizing:border-box;font-family:{MONO};font-size:30px;font-weight:700;color:{KEY}", "price")
         + f'<p id="price-v" data-start="5000" style="font-family:{MONO};font-size:30px;font-weight:700;color:{VAL}">5500</p></div>'
         + f'<div{rise(2)} style="height:72px;display:flex;align-items:center;border-top:2px solid {LINE};background:#E8EEFB">' + p(f"width:240px;padding-left:24px;box-sizing:border-box;font-family:{MONO};font-size:30px;font-weight:700;color:{KEY}", "size")
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{VAL}", '"L"') + '</div></div>')
o.append(text(1, "price-v", "5500"))
o.append(tag(760, CDY + 162, "있던 키: 값이 바뀌어요", GR, 1, 28))
o.append(tag(760, CDY + 234, "없던 키: 새 칸이 생겨요", BL, 2, 28))
o.append(tag(760, CDY + 90, "delete: 칸을 지워요", RED, 3, 28))
o.append(pybox(con.left, con.top + con.h + 40, 1824 - con.left, ['latte["price"] = 5500', 'latte["size"] = "L"', 'del latte["name"]'], "파이썬 15", 26, None, rise(4)))
W("obj-edit", o, "객체의 값을 바꿀 때는 꺼낼 때와 같은 문법 뒤에 등호를 붙여요. 있던 키면 값이 바뀌고, 없던 키면 새 칸이 생겨요. 파이썬 15의 딕셔너리와 같은 규칙이에요. 칸을 지울 때는 delete를 앞에 적어요. 파이썬의 del과 같은 일이에요. 마지막에 찍으면 name은 없어지고 price는 5500, size는 L이에요. const로 만든 객체도 칸은 바꿀 수 있어요. 배열과 같은 이유예요." + REAL + PRET)

# in, keys, values, entries
o = [sec("obj-in")] + head(P3, "키가 있는지 묻고, 키와 값을 배열로 꺼내요")
ed, con = pair("objin", 1000, 27, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 2))
o.append(ed.lsp(2, 3, 2))
o.append(ed.lsp(3, 5, 2))
o.append(lspot_off(4))
o.append(ed.under(2, 3, "console.log(", "Object", OR, 5))
o.append(tag(96, ed.top + ed.h + 46, "Object.keys(객체) 모양으로 불러요. latte.keys()가 아니에요", OR, 2, 28, lead=False))
o.append(tag(96, ed.top + ed.h + 106, "entries는 [키, 값] 짝의 배열이에요", TEAL, 3, 28, lead=False))
o.append(pybox(96, 760, 1000, ['"price" in latte', "list(latte.keys())", "list(latte.items())"], "파이썬 15", 26, None, rise(4)))
W("obj-in", o, "키가 있는지는 in으로 물어요. 키를 글자로 적고 in 뒤에 객체를 적어요. 파이썬과 모양이 같아요. 키만 모은 배열은 Object.keys, 값만 모은 배열은 Object.values, 키와 값의 짝을 모은 배열은 Object.entries예요. 파이썬은 latte.keys처럼 딕셔너리에 점을 찍었지만 JS는 Object 뒤에 점을 찍고 괄호에 객체를 넣어요. entries의 칸은 키와 값 두 칸짜리 배열이에요. 그래서 대괄호 안에 두 칸짜리 대괄호가 두 개 보여요. 0번 칸을 꺼내면 name과 라떼가 들어 있어요." + REAL + PRET)

# loop over an object
o = [sec("obj-loop")] + head(P3, "Object.entries와 for...of로 키와 값을 같이 돌아요")
ed, con = pair("objloop", 1100, 27, 30, top=200, ed_kw={"lh": 1.8})
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 1, "for (const ", "[name, price]", OR))
o.append(tag(96, ed.top + ed.h + 48, "[name, price]: 짝의 두 칸을 두 변수에 나눠 담아요", OR, 1, 30, lead=False))
EY = 610
for k, (kk, vv) in enumerate([("americano", 4500), ("latte", 5000), ("mocha", 5500)]):
    y = EY + k * 96
    o.append(f'<div{rise(2)}{DELAY(k * 120)} style="position:absolute;left:96px;top:{y}px;display:flex;flex-direction:row;align-items:center;gap:20px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK};white-space:nowrap", f'[<span style="color:{KEY}">"{kk}"</span>, <span style="color:{VAL}">{vv}</span>]')
             + p(f"font-size:28px;color:{GRAY}", "→") + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:nowrap", f'<span style="color:{OR}">name</span> = "{kk}", <span style="color:{OR}">price</span> = {vv}') + '</div>')
o.append(pybox(con.left, 560, 1824 - con.left, ["for name, price in menu.items():", "    print(name, price)"], "파이썬 15, 13의 a, b = 튜플", 24, None, rise(3)))
W("obj-loop", o, "객체의 키와 값을 모두 돌고 싶으면 Object.entries로 짝 배열을 만들고 for...of로 돌아요. 짝 하나는 키와 값 두 칸짜리 배열이에요. const 뒤에 대괄호를 쓰고 이름 두 개를 적으면 0번 칸은 name에, 1번 칸은 price에 나눠 담겨요. 파이썬 13에서 a, b = 튜플로 나눠 담던 것과 같아요. 그래서 파이썬 15의 for name, price in menu.items()와 같은 일을 해요." + REAL + PRET)

# Python dict vs JS object
o = [sec("py-dict")] + head(P3, "파이썬 딕셔너리와 JS 객체를 나란히 놓아요")
ROWS = [("만들기", '{ name: "라떼" }', '{"name": "라떼"}', True), ("꺼내기", 'd.name  d["name"]', 'd["name"]', True), ("없는 키", "undefined", "KeyError", True),
        ("넣기, 고치기", 'd.size = "L";', 'd["size"] = "L"', True), ("지우기", "delete d.size;", 'del d["size"]', True), ("키가 있는지", '"size" in d', '"size" in d', False),
        ("키 목록", "Object.keys(d)", "d.keys()", True), ("값 목록", "Object.values(d)", "d.values()", True), ("짝 목록", "Object.entries(d)", "d.items()", True),
        ("돌기", "for (const [k, v] of Object.entries(d))", "for k, v in d.items():", True)]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "하는 일"))
o.append(p(f"position:absolute;left:440px;top:196px;font-size:26px;font-weight:700;color:{JSC}", "JS 객체"))
o.append(p(f"position:absolute;left:1260px;top:196px;font-size:26px;font-weight:700;color:{PYC}", "파이썬 딕셔너리"))
rows_ = []
for k, (what, js, py, diff) in enumerate(ROWS):
    rows_.append(f'<div style="height:72px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:344px;font-size:28px;font-weight:700;color:{INK}", e(what))
                 + p(f"width:820px;font-family:{MONO};font-size:27px;font-weight:700;color:{OR if diff else INK};white-space:pre", e(js))
                 + p(f"flex:1;font-family:{MONO};font-size:27px;color:{PYC};white-space:pre", e(py)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(p(f"position:absolute;left:96px;top:990px;font-size:26px;color:{OR};font-weight:700", "같은 일인데 모양이 다른 곳을 주황으로 칠했어요"))
W("py-dict", o, "객체를 파이썬 딕셔너리와 나란히 정리했어요. 키가 있는지 묻는 in만 모양이 똑같고 나머지는 조금씩 달라요. 가장 많이 헷갈리는 건 두 가지예요. 없는 키를 꺼내면 파이썬은 KeyError, JS는 undefined예요. 키, 값, 짝 목록은 파이썬은 딕셔너리에 점을 찍고, JS는 Object에 점을 찍고 괄호에 객체를 넣어요.")

# =====================================================================================================================
# Part 4: objects in an array
# =====================================================================================================================
P4 = "4. 객체가 담긴 배열"
o = [sec("cart")] + head(P4, "같은 모양의 객체를 배열에 담으면 장바구니가 돼요")
ed = eds("cart", 96, 200, 1000, 26)
con = Term(1136, 200, 688, term_rows("cart"), 21)
o.append(ed.html())
o.append(con.html())
CX_ = [96, 446, 796]
for k, (nm, pr, q) in enumerate([("아메리카노", 4500, 2), ("라떼", 5000, 1), ("모카", 5500, 1)]):
    o.append(p(f"position:absolute;left:{CX_[k]}px;top:{ed.top + ed.h + 30}px;width:330px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:{IDX}", str(k), rise(1)))
    o.append(objcard(CX_[k], ed.top + ed.h + 74, 330, [("name", f'"{nm}"'), ("price", str(pr)), ("qty", str(q))], fs=24, rowh=54, keyw=120, attrs=rise(1), tid=f"cc{k}"))
o.append(spot(2, CX_[1], ed.top + ed.h + 74, 330, 168, pad=8, r=14, dim=0.35))
o.append(spot(3, CX_[1] + 3, ed.top + ed.h + 77, 324, 54, pad=4, r=8, dim=0.35))
o.append(spot_off(4))
o.append(tag(con.left, con.top + con.h + 50, "객체 배열은 한 줄에 객체 하나씩 펼쳐 보여 줘요", GRAY, 1, 26, lead=False, w=688))
o.append(tag(con.left, con.top + con.h + 140, "cart[1].name: 1번 칸 객체의 name", BL, 3, 28, lead=False))
o.append(pybox(con.left, con.top + con.h + 200, 688, ['cart[1]["name"]   # 15 딕셔너리 리스트'], "파이썬", 24, None, rise(4)))
W("cart", o, "28에서 만든 장바구니를 JS로 옮겨요. 메뉴 하나는 name, price, qty가 있는 객체이고, 객체 세 개를 배열 하나에 담았어요. 배열을 그대로 찍으면 Node는 대괄호 안에 객체를 한 줄에 하나씩 펼쳐서 보여 줘요. cart[1]은 1번 칸 객체 전체이고, cart[1].name은 그 객체의 name이에요. 번호로 칸을 고르고, 점으로 키를 골라요. 파이썬 15의 딕셔너리 리스트와 같은 모양이에요." + REAL + PRET, ("p4", "객체가 담긴 배열"))

# console.table
o = [sec("cart-table")] + head(P4, "console.table은 객체 배열을 표로 그려 줘요")
ed = eds("carttable", 96, 200, 1000, 26)
o.append(ed.html())
o.append(ed.lsp(1, 5))
o.append(lspot_off(2))
con = Term(96, 556, 1300, term_rows("carttable"), 28, lh=1.2)
o.append(con.html())
o.append(tag(1440, 676, "(index) 칸이 배열 번호예요", IDX, 2, 28, lead=False))
o.append(tag(1440, 736, "키가 칸 제목이 돼요", KEY, 3, 28, lead=False))
o.append(note(1440, 816, 384, "36의 psql 표, 45의 DataFrame처럼 줄은 객체 하나, 칸은 키 하나예요.", SUB, 26, rise(4)))
W("cart-table", o, "객체가 담긴 배열은 console.log 대신 console.table로 찍으면 터미널에 선으로 그린 표가 나와요. 맨 왼쪽 index 칸이 배열 번호이고, 객체의 키가 칸 제목이 돼요. 줄 하나가 객체 하나예요. 36에서 psql로 본 표, 45에서 본 pandas DataFrame과 같은 모양이에요. 데이터를 한눈에 확인할 때 써요." + REAL + PRET)

# map and filter on objects
o = [sec("cart-map")] + head(P4, "map으로 이름만 뽑고, filter로 싼 메뉴만 골라요")
ed = eds("cartmap", 96, 200, 960, 24)
con = Term(1096, 200, 728, term_rows("cartmap"), 21)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 5, 2))
o.append(ed.lsp(2, 7, 3))
o.append(lspot_off(3))
o.append(tag(con.left, con.top + con.h + 50, "map: 객체마다 item.name", GR, 1, 28, lead=False))
o.append(tag(con.left, con.top + con.h + 106, "filter: 객체째 남아요", OR, 2, 28, lead=False))
o.append(pybox(96, ed.top + ed.h + 40, 960, ['[m["name"] for m in cart]', '[m for m in cart if m["price"] < 5000]'], "파이썬 23의 컴프리헨션과 같은 일이에요", 26, None, rise(3)))
W("cart-map", o, "객체 배열에도 map과 filter를 그대로 써요. 함수에는 칸 하나, 즉 객체 하나가 들어와요. 그래서 이름을 item으로 짓고 item.name, item.price처럼 꺼내요. map은 돌려준 값으로 새 배열을 만드니 이름 세 개짜리 배열이 돼요. filter는 객체를 바꾸지 않고 골라내기만 해서, 결과는 객체 하나가 든 배열이에요. 그 객체의 name을 꺼내면 아메리카노예요." + REAL + PRET)

# =====================================================================================================================
# Part 5: errors and traps
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("e-index")] + head(P5, "없는 번호를 꺼내면 오류 대신 undefined가 나와요", RED)
ed = eds("eindex", 96, 200, 1040, 30, lh=1.9)
LH_ = ed.fs * ed.lh
con = Term(1176, int(ed.ly(0) - T_TAB), 648, term_rows("eindex"), 28, row_h=int(LH_), first=0, cmd_h=int(LH_))
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 1, "console.log(menus", "[3]", RED))
o.append(ed.ringw(2, 2, "console.log(menus", "[-1]", RED))
o.append(box(1, con.left + 6, con.ry(0) + 4, con.w - 12, con.ys[0][1] - 8, RED, 4, 8))
o.append(box(2, con.left + 6, con.ry(1) + 4, con.w - 12, con.ys[1][1] - 8, RED, 4, 8))
o.append(pybox(96, 620, 1040, ["menus[3]    # IndexError: list index out of range", "menus[-1]   # '모카'"], "파이썬 13은 이렇게 달랐어요", 26, None, rise(3)))
o.append(f'<div{rise(4)} style="position:absolute;left:1176px;top:620px;width:648px">'
         + p(f"font-size:30px;font-weight:700;line-height:1.45;color:{INK};word-break:keep-all", "고치는 법") 
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;line-height:1.6;color:{GR}", "menus[menus.length - 1]")
         + p(f"font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all;margin-top:10px", "번호는 0부터 length - 1까지예요. 그 밖은 모두 undefined예요.") + '</div>')
o.append(caption("오류가 안 나서 더 찾기 어려워요. undefined가 보이면 번호부터 확인해요.", 950, 4))
W("e-index", o, "배열에 없는 번호를 꺼내면 파이썬은 IndexError가 났어요. JS는 오류 없이 undefined를 돌려줘요. -1도 마찬가지예요. 파이썬에서는 -1이 마지막 칸이었지만 JS에서는 -1번 칸을 찾다가 없으니 undefined예요. 오류가 안 나니 프로그램은 계속 돌고, 엉뚱한 곳에서 문제가 터져요. 마지막 칸은 menus.length - 1로 꺼내요." + REAL + PRET, ("p5", "오류와 함정"))

# typo in a key, then TypeError
o = [sec("e-typo")] + head(P5, "키 이름을 틀리면 다음 줄에서 TypeError가 나요", RED)
ed = eds("etypo", 96, 196, 1728, 28, lh=1.5)
o.append(ed.html())
o.append(ed.ringw(1, 1, "console.log(latte.", "nmae", RED))
o.append(ed.ringw(2, 2, "console.log(latte.", "nmae", RED))
con = Term(96, ed.top + ed.h + 20, 1180, term_rows("etypo"), 19, lh=1.32)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(1, con.left + 10, con.ry(0) + 2, 220, con.ys[0][1] - 4, GRAY, 4, 8))
o.append(box(2, con.left + 10, con.ly(ER, 0) - 4, 1090, con.lh * 3 + 8, RED, 4, 8))
o.append(underline(2, con.lx(ER, 4, "TypeError: Cannot read properties of "), con.lx(ER, 4, "TypeError: Cannot read properties of undefined"), con.ly(ER, 4) + con.lh, RED, 4))
RX = 1320
o.append(tag(RX, con.cy(0), "2번 줄: 없는 키라 undefined", GRAY, 1, 26, lead=False))
o.append(note(RX, con.ly(ER, 0) - 6, 504, "3번 줄: undefined에서 length를 꺼내려다 TypeError가 나요. ^ 표시가 그 자리예요.", RED, 26, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:{RX}px;top:{con.ly(ER, 6):.0f}px;width:504px">'
         + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기") + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{INK};margin-top:8px", f'latte.<span style="color:{RED};text-decoration:line-through">nmae</span> → latte.<span style="color:{GR}">name</span>') + '</div>')
W("e-typo", o, "키 이름을 틀려도 2번 줄은 오류가 안 나요. 없는 키라서 undefined가 나올 뿐이에요. 문제는 그 다음이에요. undefined에서 length를 꺼내려고 하면 Cannot read properties of undefined, reading length라는 TypeError가 나요. 읽을 수 없는 대상이 undefined라는 뜻이에요. 맨 위 줄의 main.js:3은 3번 줄이라는 뜻이고, 코드 아래 ^ 표시가 문제가 난 글자를 가리켜요. 이 오류가 보이면 점 앞에 있는 것이 왜 undefined인지 거슬러 올라가요. 대부분 키 이름이나 번호를 잘못 적은 거예요." + REAL + PRET)

# map with braces and no return
o = [sec("e-noreturn")] + head(P5, "map에 중괄호를 쓰면 return을 꼭 적어요", RED)
ed, con = pair("enoreturn", 860, 30, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 3, bar=RED))
o.append(ed.lsp(2, 5, 3, bar=GR))
o.append(lspot_off(3))
o.append(box(1, con.left + 6, con.ry(0) + 4, con.w - 12, con.ys[0][1] - 8, RED, 4, 8))
o.append(box(2, con.left + 6, con.ry(1) + 4, con.w - 12, con.ys[1][1] - 8, GR, 4, 8))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 40}px;width:1728px;font-size:30px;font-weight:700;line-height:1.5;color:{INK};word-break:keep-all",
           f'69에서 배운 것처럼 <span style="font-family:{MONO};color:{JSC}">(p) =&gt; p + 500</span>은 return이 저절로 붙지만, 중괄호를 열면 <span style="font-family:{MONO};color:{GR}">return</span>을 직접 적어야 해요.', rise(3)))
o.append(tag(96, ed.top + ed.h + 160, "돌려준 값이 없으면 칸마다 undefined가 담겨요", RED, 3, 28, lead=False))
W("e-noreturn", o, "map은 함수가 돌려준 값을 모아요. 중괄호를 열고 return을 빼먹으면 함수가 아무것도 돌려주지 않아서 칸마다 undefined가 담겨요. 오류는 안 나요. 69에서 배운 것처럼 중괄호 없이 한 줄로 쓰면 return이 저절로 붙어요. 중괄호를 쓰면 return을 꼭 적어요. filter도 같아요. return을 빼면 모두 undefined라 아무 칸도 안 남아요." + REAL + PRET)

# arrow returning an object
o = [sec("e-objarrow")] + head(P5, "객체를 돌려주는 화살표 함수는 소괄호로 감싸요", RED)
RAW = SN["eobjarrow"]["raw"].rstrip("\n").split("\n")
A = Ed(96, 200, 860, RAW, fs=24, unsaved=True, tid="raw")
B_ = eds("eobjarrow", 1000, 200, 824, 24)
o.append(A.html())
o.append(p(f"position:absolute;left:96px;top:{A.top + A.h + 14}px;font-size:24px;color:{GRAY}", "저장하기 전 (탭에 흰 점)"))
o.append(B_.html().replace('style="position:absolute;left:1000px', f'{rise(1)} style="position:absolute;left:1000px', 1))
o.append(p(f"position:absolute;left:1000px;top:{B_.top + B_.h + 14}px;font-size:24px;color:{GRAY}", "저장한 뒤 (Prettier가 정리)", rise(1)))
o.append(A.ringw(1, 1, "const wrong = prices.map((p) => ", "{ price: p }", RED))
o.append(B_.ringw(2, 2, "  ", "price: p;", RED))
con = Term(96, 640, 1150, term_rows("eobjarrow"), 26)
o.append(con.html().replace('style="position:absolute;left:96px;top:640px', f'{rise(3)} style="position:absolute;left:96px;top:640px', 1))
o.append(tag(1290, 700, "중괄호를 함수 몸통으로 읽었어요", RED, 2, 28, lead=False))
o.append(tag(1290, 760, "그래서 돌려준 값이 없어요", RED, 3, 28, lead=False))
o.append(f'<div{rise(4)} style="position:absolute;left:1290px;top:830px;width:534px">' + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기")
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{GR};margin-top:6px", "(p) =&gt; ({ price: p })") + '</div>')
W("e-objarrow", o, "화살표 함수로 객체를 돌려주려고 중괄호를 바로 쓰면 JS는 그 중괄호를 객체가 아니라 함수 몸통으로 읽어요. 저장하면 Prettier가 몸통처럼 줄을 나누고 price: p 뒤에 세미콜론을 붙여요. 그게 객체로 안 읽혔다는 신호예요. 몸통 안에 return이 없으니 칸마다 undefined예요. 객체를 소괄호로 한 번 감싸면 이건 값이라는 뜻이 돼서 객체가 담겨요." + REAL + " 왼쪽은 저장하기 전 모양, 오른쪽은 Prettier 3.8.1로 저장한 모양 그대로예요.")

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("x-receipt")] + head(P6, "장바구니로 영수증 줄과 합계를 만들어요", GR)
ed = eds("xreceipt", 96, 200, 1180, 22, lh=1.55)
o.append(ed.html())
con = Term(1316, 200, 508, term_rows("xreceipt"), 24)
o.append(con.html())
o.append(ed.lsp(1, 5, 4, bar=GR))
o.append(ed.lsp(2, 9))
o.append(lspot_off(3))
o.append(p(f"position:absolute;left:1316px;top:{con.top + con.h + 40}px;font-size:28px;font-weight:700;color:{GRAY}", "합계"))
o.append(p(f"position:absolute;left:1316px;top:{con.top + con.h + 80}px;font-family:{MONO};font-size:96px;font-weight:700;color:{GR}", "19500", ' id="sum"' + COUNT(3)))
o.append(tag(1316, con.top + con.h + 240, "4500 × 2 + 5000 + 5500", GRAY, 3, 28, lead=False, mono=True))
W("x-receipt", o, "장바구니 배열로 영수증을 만들어요. 합계는 for...of로 돌면서 가격 곱하기 개수를 더해요. 28의 파이썬 장바구니에서 하던 계산과 같아요. 영수증 줄은 map으로 객체마다 글자 한 줄을 만들고, join에 줄바꿈 글자를 넣어서 이어요. 템플릿 문자열은 66에서 배웠어요. 화살표 함수의 매개변수 이름은 짧게 it으로 지었어요. 이름은 마음대로 지어도 돼요." + REAL + PRET, ("p6", "실제 상황"))

o = [sec("x-soldout")] + head(P6, "품절 메뉴를 빼고 주문 가능한 이름만 보여 줘요", GR)
ed = eds("xsoldout", 96, 200, 1160, 25, lh=1.5)
o.append(ed.html())
con = Term(1296, 200, 528, term_rows("xsoldout"), 22)
o.append(con.html())
o.append(ed.ringw(1, 2, '  { name: "라떼", price: 5000, ', "soldOut: true", RED))
o.append(ed.lsp(2, 6))
o.append(ed.lsp(3, 7))
o.append(lspot_off(4))
o.append(tag(1296, con.top + con.h + 50, "!m.soldOut: 품절이 아니면 true", OR, 2, 26, lead=False, w=528))
o.append(tag(1296, con.top + con.h + 140, "고르고 나서 이름만 뽑아요", GR, 3, 26, lead=False, w=528))
SY = ed.top + ed.h + 60
for k, (m, so) in enumerate([("아메리카노", False), ("라떼", True), ("모카", False), ("녹차", False)]):
    x = 96 + k * 290
    o.append(p(f"position:absolute;left:{x}px;top:{SY}px;width:270px;height:76px;box-sizing:border-box;border:3px {'dashed' if so else 'solid'} {RED if so else IDX};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:28px;font-weight:700;line-height:70px;text-align:center;color:{RED if so else INK}", e(m) + (" 품절" if so else ""), rise(1)))
for k, m in enumerate(["아메리카노", "모카", "녹차"]):
    x = 96 + k * 290
    o.append(p(f"position:absolute;left:{x}px;top:{SY + 130}px;width:270px;height:76px;box-sizing:border-box;border:3px solid {GR};border-radius:12px;background:#EAF5EE;font-family:{MONO};font-size:28px;font-weight:700;line-height:70px;text-align:center;color:{GR}", e(m), rise(3) + DELAY(k * 90)))
o.append(p(f"position:absolute;left:{96 + 3 * 290}px;top:{SY + 146}px;font-size:28px;font-weight:700;color:{GR}", "← names", rise(3)))
W("x-soldout", o, "메뉴마다 품절인지를 soldOut 키에 true나 false로 담았어요. 주문 가능한 메뉴는 품절이 아닌 메뉴예요. filter에 !m.soldOut을 돌려주는 함수를 넘기면 품절이 아닌 객체만 남아요. 느낌표는 67에서 배운 not이에요. 그다음 map으로 이름만 뽑으면 화면에 보여 줄 목록이 돼요. 라떼가 빠지고 세 개가 남았어요." + REAL + PRET)

o = [sec("x-count")] + head(P6, "객체를 숫자판처럼 써서 메뉴별 주문 수를 세요", GR)
ed = eds("xcount", 96, 200, 960, 24, lh=1.5)
o.append(ed.html())
con = Term(1096, 200, 728, term_rows("xcount"), 22)
o.append(con.html())
o.append(ed.lsp(1, 3, 1))
o.append(ed.lsp(2, 4, 2, bar=GR))
o.append(ed.lsp(3, 6, 2, bar=OR))
o.append(lspot_off(4))
o.append(pybox(1096, con.top + con.h + 40, 728, ["if name in counts:", "    counts[name] += 1", "else:", "    counts[name] = 1"], "파이썬 17에서 세던 방법과 같아요", 24, None, rise(4)))
o.append(objcard(96, ed.top + ed.h + 40, 620, [("라떼", "3"), ("아메리카노", "1"), ("모카", "1")], title="counts", fs=26, rowh=52, keyw=260, attrs=rise(4)))
o.append(tag(740, ed.top + ed.h + 140, "키는 메뉴 이름, 값은 잔 수예요", KEY, 4, 28))
W("x-count", o, "주문 기록 배열에서 메뉴마다 몇 잔인지 세요. 빈 객체 counts를 숫자판으로 써요. 주문을 하나씩 돌면서 그 메뉴 이름이 키로 있으면 1을 더하고, 없으면 1로 새 칸을 만들어요. 키가 변수 name에 들어 있으니 대괄호로 꺼내요. 결과를 찍으면 라떼 3, 아메리카노 1, 모카 1이에요. Node는 한글 키를 작은따옴표로 감싸서 보여 주지만 키는 그대로 라떼예요. 파이썬 17에서 딕셔너리와 if로 세던 방법과 같아요. JS의 if와 else는 67에서 배웠어요." + REAL + PRET)

# ---------- the button counter (a taste of the next class) ----------
EXD = os.path.join(HERE, "..", "examples", "js-basics")
HTML_L = open(os.path.join(EXD, "index.html")).read().rstrip("\n").split("\n")
MAIN_L = open(os.path.join(EXD, "main.js")).read().rstrip("\n").split("\n")


def shot_uri(name, crop=(0, 0, 900, 330)):
    im = Image.open(os.path.join(HERE, "out", name)).crop(crop)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def counter_rows(n):
    rows = []
    for l in RES["counter"]["logs"][:n]:
        rows.append(("log", "&#160;".join(fmt_arg(a) for a in l["args"]), 1, f"main.js:{l['line']}", None))
    return rows


def htmlsyn(line):
    """Light HTML colors in the dark editor: tags blue, attribute names light blue, values orange."""
    out = []
    for m in re.finditer(r'(</?)([a-z0-9]+)|( )([a-z]+)(=)("[^"]*")|(/?>)|([^<>]+?(?=<|$| [a-z]+=|/?>))|(.)', line):
        if m.group(2):
            out.append(f'<span style="color:#808080">{e(m.group(1))}</span><span style="color:#569CD6">{m.group(2)}</span>')
        elif m.group(4):
            out.append(f' <span style="color:#9CDCFE">{m.group(4)}</span>=<span style="color:#CE9178">{e(m.group(6))}</span>')
        elif m.group(7):
            out.append(f'<span style="color:#808080">{e(m.group(7))}</span>')
        else:
            out.append(f'<span style="color:#D4D4D4">{e(m.group(0))}</span>')
    return "".join(out)


o = [sec("x-button")] + head(P6, "다음 시간 맛보기: 브라우저에서 버튼을 누르면 배열에 주문이 쌓여요", GR)
BODY = HTML_L[7:11]
hed = Ed(96, 196, 820, [l[4:] for l in BODY], fname="index.html", fs=22, start=8, raw_html={k: htmlsyn(l[4:]) for k, l in enumerate(BODY)})
o.append(hed.html())
med = Ed(96, hed.top + hed.h + 24, 820, MAIN_L, fs=24)
o.append(med.html())
BX, BY, BW = 960, 196, 864
IMG_H = int(330 * BW / 900)
o.append(f'<div style="position:absolute;left:{BX}px;top:{BY}px;width:{BW}px;height:{IMG_H + 56}px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
         f'<div style="height:56px;background:#DEE1E6;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 20px">'
         + "".join(f'<div style="width:16px;height:16px;border-radius:50%;background:{c}"></div>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
         + p(f"margin-left:18px;flex:1;height:36px;border-radius:18px;background:#FFFFFF;font-family:{SANS};font-size:20px;line-height:36px;padding-left:20px;color:#3C4043", "127.0.0.1:3000/index.html")
         + '</div>'
         f'<img src="{shot_uri("counter-0.png")}" style="position:absolute;left:0;top:56px;width:{BW}px;height:{IMG_H}px">'
         f'<img{fade(2)} src="{shot_uri("counter-3.png")}" style="position:absolute;left:0;top:56px;width:{BW}px;height:{IMG_H}px"></div>')
SC = BW / 900
o.append(cursor(1, BX + 180 * SC, BY + 56 + 214 * SC))
cc = Con(BX, BY + IMG_H + 56 + 24, BW, counter_rows(3), 24)
o.append(cc.html().replace(f'style="position:absolute;left:{BX}px', f'{rise(2)} style="position:absolute;left:{BX}px', 1))
o.append(med.lsp(3, 5, 2, bar=GR))
o.append(lspot_off(4))
o.append(tag(96, med.top + med.h + 22, "이 장은 따라 치지 않아요. node가 아니라 브라우저에서 도는 코드예요", GRAY, 4, 24, lead=False, w=820))
W("x-button", o, "이 장은 따라 치지 않고 보기만 해요. 오늘은 node로 터미널에서 실행했지만, 다음 시간에는 브라우저에서 HTML과 같이 실행해요. 그때 오늘 배운 배열이 화면과 어떻게 만나는지 맛만 봐요. index.html에 버튼 하나와 몇 잔인지 보여 줄 p를 두었어요. main.js 맨 위 두 줄은 HTML에서 버튼과 p를 찾아 오는 줄이에요. addEventListener는 버튼을 누를 때마다 화살표 함수를 불러 달라는 뜻이에요. 69에서 함수를 값으로 넘긴 것과 같아요. 함수 안에서는 오늘 배운 push로 주문 배열에 라떼를 넣고, length로 몇 잔인지 글자를 바꿔요. 세 번 누르면 화면은 3잔, 브라우저 F12의 Console에는 칸이 하나씩 늘어난 배열이 찍혀요. querySelector와 addEventListener는 다음 DOM 수업에서 자세히 배워요." + " 브라우저 그림은 이 index.html과 main.js를 실제 Chromium으로 열고 버튼을 세 번 누른 캡처예요. 콘솔 줄도 그때 받은 값이에요." + PRET)


# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("Cannot find module", "js-basics가 아닌 폴더에서 실행했어요", "cd ~/js-basics 뒤 다시 실행"),
      ("고친 결과가 안 나와요", "저장하지 않고 실행했어요", "탭의 흰 점을 보고 저장해요"),
      ("undefined가 나와요 (번호)", "없는 번호, 또는 -1을 넣었어요", "마지막 칸은 xs[xs.length - 1]"),
      ("undefined가 나와요 (키)", "키 이름 오타, 점 뒤에 변수 이름", "키를 다시 보고, 변수는 obj[key]"),
      ("Cannot read properties of undefined", "점 앞에 있는 것이 undefined예요", "앞 줄로 거슬러 올라가 찍어 봐요"),
      ("map 결과가 모두 undefined", "중괄호를 열고 return을 뺐어요", "return을 적거나 한 줄로 써요"),
      ("객체 대신 undefined가 담겨요", "(p) => { price: p } 처럼 썼어요", "(p) => ({ price: p })"),
      ("Assignment to constant variable", "const 변수에 새 배열을 담았어요", "칸만 고치거나, 다시 담을 거면 let"),
      ("indexOf가 -1이에요", "배열에 그 값이 없어요", "includes로 있는지 먼저 물어요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:740px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1290px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii()
    rows_.append(f'<div style="height:80px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:644px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{26 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:550px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. Cannot find module이 나오면 터미널이 js-basics 폴더에 있는지 봐요. 고친 내용이 안 나오면 저장했는지 봐요. 오늘 본 함정 대부분은 오류 없이 undefined가 나오는 경우예요. undefined가 보이면 번호와 키 이름부터 확인해요. Cannot read properties of undefined는 점 앞에 있는 것이 undefined라는 뜻이니 앞 줄로 거슬러 올라가요. map 결과가 모두 undefined면 중괄호 안에 return이 있는지 봐요. 객체를 돌려줄 때는 소괄호로 감싸요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("순서가 있는 같은 종류 값 여러 개", "배열", 'const menus = ["라떼", "모카"];', IDX),
      ("이름이 붙은 값 여러 개 (메뉴 하나)", "객체", 'const latte = { name: "라떼", price: 5000 };', KEY),
      ("같은 모양 데이터 여러 개 (장바구니)", "객체 배열", "const cart = [{ … }, { … }];", OR),
      ("칸을 하나씩 돌며 일하기", "for...of, forEach", "for (const m of menus) { … }", TEAL),
      ("칸마다 바꾼 새 배열", "map", "prices.map((p) => p + 500)", TEAL),
      ("조건에 맞는 칸만 고른 새 배열", "filter", "prices.filter((p) => p >= 5000)", TEAL)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:640px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:340px;font-size:30px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:26px;color:{SUB};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "다음 수업")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "DOM: 태그를 찾아 오고(querySelector), 누를 때 함수를 부르고(addEventListener), 배열을 화면에 그려요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 순서 있는 값 여러 개는 배열, 이름 붙은 값 여러 개는 객체, 같은 모양 데이터 여러 개는 객체 배열이에요. 배열을 돌 때는 for...of나 forEach, 바꾼 새 배열은 map, 고른 새 배열은 filter를 써요. 다음 수업은 DOM이에요. 맛보기로 본 버튼처럼 HTML 태그를 찾아 오고, 누를 때 함수를 부르고, 배열 내용을 화면에 그려요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "배열과 객체에서 자주 쓰는 줄")
CA = [("만들기", 'const xs = ["라떼", "모카"];'), ("꺼내기", "xs[0]   xs[xs.length - 1]"), ("칸 수", "xs.length"), ("바꾸기", 'xs[1] = "녹차";'),
      ("넣기, 꺼내기", 'xs.push("차")   xs.pop()'), ("찾기", 'xs.includes("라떼")   xs.indexOf("라떼")'), ("잇기", 'xs.join(", ")'),
      ("돌기", "for (const x of xs) { … }"), ("번호도", "xs.forEach((x, i) => { … })"), ("바꾼 새 배열", "xs.map((x) => …)"), ("고른 새 배열", "xs.filter((x) => …)")]
CB = [("만들기", 'const m = { name: "라떼", price: 5000 };'), ("꺼내기", 'm.name   m["name"]   m[key]'), ("바꾸기, 더하기", 'm.price = 5500;   m.size = "L";'), ("지우기", "delete m.name;"),
      ("있는지", '"price" in m'), ("키, 값, 짝", "Object.keys(m)  values  entries"), ("돌기", "for (const [k, v] of Object.entries(m))"), ("객체 배열", "cart[1].name"), ("표로 찍기", "console.table(cart)"),
      ("객체 돌려주기", "(p) => ({ price: p })")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 66
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:66px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:220px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO};font-size:24px;color:{INK};white-space:pre", jsyn(b).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99")) + '</div>')
    return out


o += sheet(96, "배열", IDX, CA)
o += sheet(984, "객체", KEY, CB)
W("cheatsheet", o, "배열과 객체에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 배열, 오른쪽은 객체예요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")

# ---------- order and toc ----------
PARTS = [("Archive", IDX, "배열 만들고 꺼내기", "why", "find"), ("Activity", TEAL, "배열 돌기와 map, filter", "forof", "py-list"),
         ("Key", KEY, "객체", "obj-why", "py-dict"), ("Database", OR, "객체가 담긴 배열", "cart", "cart-map"),
         ("Warning", RED, "오류와 함정", "e-index", "e-objarrow"), ("Star", GR, "실제 상황", "x-receipt", "x-button")]
want = ["cover", "toc", "setup", "why", "big", "smallest", "index", "change", "push", "find",
        "forof", "foreach", "map", "filter", "chain", "py-list",
        "obj-why", "obj", "obj-key", "obj-edit", "obj-in", "obj-loop", "py-dict",
        "cart", "cart-table", "cart-map",
        "e-index", "e-typo", "e-noreturn", "e-objarrow",
        "x-receipt", "x-soldout", "x-count", "x-button",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
if "trouble" in page:
    SECTIONS["end"] = {"description": "정리", "start": "trouble"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a, 0)}–{page.get(b, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("setup", 0)}쪽은 준비, {page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 배열을 만들고 번호로 꺼내요. 2파트는 배열을 도는 for...of와 forEach, 새 배열을 만드는 map과 filter예요. 3파트는 이름으로 꺼내는 객체, 4파트는 객체를 배열에 담은 장바구니예요. 5파트는 오류 없이 undefined가 나오는 함정들, 6파트는 영수증, 품절 메뉴, 주문 세기예요. 마지막 장은 다음 수업에서 브라우저로 넘어가면 어떻게 되는지 맛만 봐요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-02T09:00:00Z"}, "lists": "js", "title": "JS 5: 배열과 객체로 값 묶어 쓰기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
