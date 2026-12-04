"""Generates every slide of the JS events deck (75) and slides/deck.json.

Story: 74 changed the page from main.js, but that code ran once when the page opened. Part 1 starts there: a counter
that is already 1잔 and stays 1잔 however often it is pressed. addEventListener hands a function to the browser, which
calls it when the click happens; the order slide shows that the handing-over line runs at once and the body runs
later, and a lab slide lets students press a real button. Part 2 finishes 70's counter (plus, minus, a named
function). Part 3 reads the event object, event.type and event.target, and one function for three buttons with
querySelectorAll. Part 4: input and value, a form that reloads the page (58), preventDefault, why submit goes on the
form (required check, Enter). Part 5 compares onclick in HTML, 69's setTimeout, 58's form and node. Part 6: addOne()
with brackets, a null from a wrong id, a wrong event name, preventdefault typo with the Console wiped, value + 1.
Part 7: a cart with find and reduce, the order form without leaving the page, a search box that filters the menu.

Every browser picture is a real Chromium screenshot (tools/demo.js presses, types and sends like a student; the
required bubble comes from a real Korean Chromium window, tools/bubble.js). Every Console line is the value read through
the DevTools protocol in that run. Code boxes are the files after Prettier 3.8.1.

Layout rules (Stageshow skill, github.com/benjitaylor/skills: SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the code, with the page it changes as one satellite (framing.md, craft.md Restraint)
2. labels sit on what they explain with leader tags, never in a card grid (annotations.md)
3. say it once: the notes carry the explanation, the slide keeps one caption or one "왜 이렇게 쓰나요?" line
4. pictures change by state, not by swap: the screenshot after the click fades over the one before, at the press
   (motion.md, a press before its result)
5. one color per idea on every slide: the event teal, the function orange, the target purple (craft.md, Color)
6. a comparison changes one thing: the wrong line and the fixed line differ only in the mistake (teaching.md)
7. real chrome only where it helps: VS Code editor, the browser tab bar with the Live Preview address, the Console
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
SM = RES["samples"]
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"    # JS chapters' eyebrow color
WEB = "#E8590C"    # web chapters' eyebrow color
PYC = "#3F5873"
EVC = "#0F7C86"    # the event (what the user did): teal on every slide
FNC = "#B26A00"    # the function handed over: orange on every slide
TGC = "#5A3BB8"    # the target element: purple on every slide
SHOT = " 브라우저 화면은 ~/js-web의 index.html과 main.js를 Live Preview 주소(127.0.0.1:3000)로 실제 Chromium에서 열고 누르거나 쳐서 찍은 캡처예요. Console 칸은 그때 DevTools 프로토콜로 받은 실제 값으로 그린 그림이에요."
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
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
        assert 0 <= i and i + n <= len(self.lines), ("lsp out of range", i, n, self.lines[:1])
        return lspot(order, self.left, self.top + ED_TABH, self.w, self.h - ED_TABH, self.ly(i), n * self.fs * self.lh, ED_BG, bar)

    def under(self, order, i, prefix, word, color=OR, width=5):
        assert self.lines[i].startswith(prefix + word), ("under mismatch", i, prefix, word, self.lines[i])
        x1 = self.cx(i, prefix)
        return underline(order, x1, x1 + tw(word, self.fs), self.ly(i) + self.fs * self.lh - 4, color, width)

    def ringw(self, order, i, prefix, word, color=RED, pad=3):
        """A pen-drawn box hugging one word (ring() is too loose for code, so a tight box is used)."""
        assert self.lines[i].startswith(prefix + word), ("ring mismatch", i, prefix, word, self.lines[i])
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


# =====================================================================================================================
# 75 helpers: the "why" box, the drawn browser with real screenshots, Console rows from the real run
# =====================================================================================================================
def why(text, order=None):
    """'왜 이렇게 쓰나요?' box. Same place on every slide: bottom left (the bottom-right corner is the copyright line)."""
    at = rise(order) if order else ' data-build-in="rise"'
    return (f'<div id="why"{at} style="position:absolute;left:96px;top:950px;height:74px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;gap:22px;padding:0 30px 0 14px;background:#FFFFFF;border:2px solid #E9CFA6;border-radius:37px;box-shadow:0 6px 18px rgba(29,35,48,0.06)">'
            + p(f"flex:none;height:48px;padding:0 20px;border-radius:24px;background:{FNC};color:#FFFFFF;font-size:24px;font-weight:700;line-height:48px;white-space:nowrap", "왜 이렇게 쓰나요?")
            + p(f"font-size:28px;font-weight:700;color:{INK};white-space:nowrap", text) + '</div>')


def htmlsyn2(line):
    """htmlsyn plus boolean attributes (required) in the attribute color."""
    out = []
    for m in re.finditer(r'(</?)([a-z0-9]+)|( )([a-z]+)(=)("[^"]*")|( )([a-z]+)(?=[ />])|(/?>)|([^<>]+?(?=<|$| [a-z]+=| [a-z]+[ />]|/?>))|(.)', line):
        if m.group(2):
            out.append(f'<span style="color:#808080">{e(m.group(1))}</span><span style="color:#569CD6">{m.group(2)}</span>')
        elif m.group(4):
            out.append(f' <span style="color:#9CDCFE">{m.group(4)}</span>=<span style="color:#CE9178">{e(m.group(6))}</span>')
        elif m.group(8):
            out.append(f' <span style="color:#9CDCFE">{m.group(8)}</span>')
        elif m.group(9):
            out.append(f'<span style="color:#808080">{e(m.group(9))}</span>')
        else:
            out.append(f'<span style="color:#D4D4D4">{e(m.group(0))}</span>')
    return "".join(out)


def js_lines(name):
    return SM[name]["js"].rstrip("\n").split("\n")


def html_lines(name):
    return SM[name]["html"].rstrip("\n").split("\n")


def jed(name, left, top, fs=26, a=1, b=None, w=None, lh=1.5, maxw=None, extra=0, **kw):
    """main.js of a sample, lines a..b (1-based)."""
    L = js_lines(name)
    b = b or len(L)
    ls = L[a - 1:b]
    fs = fitfs(ls, b, fs, maxw)
    if w is None:
        gut = int(fs * 0.6 * len(str(b)) + 44)
        w = int(gut + max(tw(l, fs) for l in ls) + 48)
    w = max(w, extra)
    return Ed(left, top, w, ls, fs=fs, start=a, lh=lh, folder="js-web", **kw)


def fitfs(ls, b, fs, maxw):
    """Largest font size (<= fs) whose editor width fits in maxw."""
    if not maxw:
        return fs
    while fs > 14 and int(fs * 0.6 * len(str(b)) + 44) + max(tw(l, fs) for l in ls) + 48 > maxw:
        fs -= 1
    return fs


def hed(name, left, top, fs=22, a=None, b=None, w=None, lh=1.5, cut=4, maxw=None, **kw):
    """index.html of a sample, lines a..b (1-based); default: from <h1> to the script line. cut: spaces taken off."""
    L = html_lines(name)
    if a is None:
        a = next(k for k, l in enumerate(L) if "<h1>" in l) + 2
    if b is None:
        b = next(k for k, l in enumerate(L) if "<script" in l) + 1
    ls = [l[cut:] for l in L[a - 1:b]]
    fs = fitfs(ls, b, fs, maxw)
    if w is None:
        gut = int(fs * 0.6 * len(str(b)) + 44)
        w = int(gut + max(tw(l, fs) for l in ls) + 48)
    return Ed(left, top, w, ls, fname="index.html", fs=fs, start=a, lh=lh, folder="js-web", raw_html={k: htmlsyn2(l) for k, l in enumerate(ls)}, **kw)


BR_BAR = 54


def crop_uri(path, cw, ch, outw, yoff=0):
    im = Image.open(path).convert("RGB").crop((0, yoff, cw * 2, yoff + ch * 2))
    k = min(2.0, outw * 1.5 / (cw * 2) * 2)
    im = im.resize((int(cw * k), int(ch * k)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Br:
    """A drawn browser window (tab bar with the Live Preview address) around real Chromium screenshots.
    shots: [(sample/shot, build attrs)]; the first one is shown from the start. cw x ch: the css px area shown."""
    def __init__(self, x, y, w, shots, cw=520, ch=200, attrs="", tid=None, urls=None):
        self.x, self.y, self.w, self.shots, self.cw, self.ch, self.attrs, self.tid = x, y, w, shots, cw, ch, attrs, tid
        self.sc = w / cw
        self.h = BR_BAR + int(ch * self.sc)
        self.urls = urls

    def pt(self, cx, cy):
        return self.x + cx * self.sc, self.y + BR_BAR + cy * self.sc

    def at(self, name, text=None, k=0):
        bx = [b for b in SM[name]["boxes"] if text is None or b["text"].strip() == text][k]
        return self.pt(bx["x"] + bx["w"] / 2, bx["y"] + bx["h"] / 2)

    def url_of(self, shot):
        n, s = shot.split("/")
        if s == "bubble":
            return "127.0.0.1:3000/index.html"
        return SM[n]["shots"][s]["url"].replace("http://", "")

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        imgs, urls = [], []
        for k, (shot, at) in enumerate(self.shots):
            n, s = shot.split("/")
            yoff = 174 if s == "bubble" else 0
            src = crop_uri(os.path.join(HERE, "out", n, s + ".png"), self.cw, self.ch, self.w, yoff)
            imgs.append(f'<img{at} src="{src}" style="position:absolute;left:0;top:{BR_BAR}px;width:{self.w}px;height:{self.h - BR_BAR}px">')
            u = self.url_of(shot)
            if k == 0 or u != self.url_of(self.shots[k - 1][0]):
                urls.append(p(f"position:absolute;left:0;top:0;width:100%;height:100%;background:#FFFFFF;border-radius:17px;font-family:{SANS};font-size:19px;line-height:34px;padding-left:18px;box-sizing:border-box;color:#3C4043;white-space:nowrap;overflow:hidden", e(u), at if k else ""))
        bar = (f'<div style="position:absolute;left:0;top:0;width:{self.w}px;height:{BR_BAR}px;background:#DEE1E6;display:flex;flex-direction:row;align-items:center;gap:9px;padding:0 18px;box-sizing:border-box">'
               + "".join(f'<div style="width:14px;height:14px;flex:none;border-radius:50%;background:{c}"></div>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
               + f'<div style="position:relative;margin-left:14px;flex:1;height:34px">' + "".join(urls) + '</div></div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.x}px;top:{self.y}px;width:{self.w}px;height:{self.h}px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                + bar + "".join(imgs) + '</div>')


C_TAG, C_ATTR, C_AVAL = "#881280", "#994500", "#1A1AA6"


def node_html(h):
    out = []
    for m in re.finditer(r'(</?)([a-z0-9]+)|( )([a-z-]+)(=)("[^"]*")|(/?>)|([^<>]+)', h):
        if m.group(2):
            out.append(f'<span style="color:{C_TAG}">{e(m.group(1))}{m.group(2)}</span>')
        elif m.group(4):
            out.append(f' <span style="color:{C_ATTR}">{m.group(4)}</span><span style="color:{C_TAG}">=</span><span style="color:{C_AVAL}">{e(m.group(6))}</span>')
        elif m.group(7):
            out.append(f'<span style="color:{C_TAG}">{e(m.group(7))}</span>')
        else:
            out.append(f'<span style="color:{C_INK}">{e(m.group(0))}</span>')
    return "".join(out)


def arg_html(a):
    t = a["type"]
    if t == "string":
        return f'<span style="color:{C_INK}">{e(a["value"])}</span>'
    if t in ("number", "boolean"):
        return f'<span style="color:{C_NUM}">{e(str(a["value"]).lower())}</span>'
    if t == "node":
        return node_html(a["html"])
    if t == "object":
        pv = a["preview"]
        props = ", ".join(f'<span style="color:{C_KEY}">{e(x["name"])}</span>: <span style="color:{C_NUM}">{e(x["value"])}</span>' for x in pv["properties"])
        return f'<span style="color:{C_GRAY}">▸&#160;</span><span style="color:{C_INK}">{e(a["className"])} {{</span>{props}{", …" if pv.get("overflow") else ""}<span style="color:{C_INK}">}}</span>'
    return e(str(a))


def badge(n):
    return f'<span style="display:inline-block;min-width:1.25em;padding:0 0.32em;margin-right:0.45em;border-radius:0.7em;background:#5F6368;color:#FFFFFF;font-size:0.78em;font-weight:700;text-align:center;line-height:1.3em;vertical-align:0.08em">{n}</span>'


def crows(name, upto=None):
    """Console rows of a sample's real run. Repeated lines are folded into one with a count, like Chrome does."""
    logs = [l for l in SM[name]["logs"] if l["kind"] != "nav"][:upto]
    rows, keys = [], []
    for l in logs:
        if l["kind"] == "error":
            first = l["text"].split("\n")[0]
            rows.append(["error", e("Uncaught " + first), 1, f"main.js:{l['line']}", f"at main.js:{l['line']}:{l['col']}", 1])
            keys.append(None)
            continue
        h = " ".join(arg_html(a) for a in l["args"])
        k = (h, l["line"])
        if keys and keys[-1] == k:
            rows[-1][5] += 1
            continue
        rows.append(["log", h, 1, f"main.js:{l['line']}", None, 1])
        keys.append(k)
    out = []
    for r in rows:
        if r[5] > 1:
            r[1] = badge(r[5]) + r[1]
        out.append(tuple(r[:5]))
    return out


def con(x, y, w, rows, fs=24, **kw):
    return Con(x, y, w, rows, fs, **kw)


def addattr(htmls, attrs):
    """Put build attrs on the outermost tag of a drawn box."""
    return htmls.replace(' style="position:absolute', attrs + ' style="position:absolute', 1)


def pill(x, y, text, color, order=None, size=26, mono=True, attrs=""):
    at = (fade(order) if order else "") + attrs
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;height:{size * 1.7:.0f}px;padding:0 {size * 0.6:.0f}px;border-radius:{size * 0.85:.0f}px;background:{color};color:#FFFFFF;font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:{size * 1.7:.0f}px;white-space:nowrap", text, at)


P1, P2, P3, P4, P5, P6, P7 = "1. 누르면 실행하기", "2. 클릭으로 화면 바꾸기", "3. 이벤트 객체와 target", "4. 입력과 보내기", "5. 앞에서 배운 것과 비교", "6. 오류와 함정", "7. 실제 상황"

# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 75</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">이벤트로<br>버튼에 반응하기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">누르면, 치면, 보내면<br>맡겨 둔 함수를 브라우저가 불러요</p>']
CX, CY = 1130, 260
cov.append(f'<div{rise(2)} style="position:absolute;left:{CX}px;top:{CY}px;width:330px;height:96px;border-radius:18px;background:#F6F5F1;display:flex;align-items:center;justify-content:center">'
           + p(f"font-size:34px;font-weight:700;color:{INK}", "라떼 한 잔 추가") + '</div>')
cov.append(p(f"position:absolute;left:{CX}px;top:{CY + 130}px;font-family:{MONO};font-size:30px;font-weight:700;color:#7FD6DC", '"click"', rise(3)))
cov.append(f'<svg{WIPE(3)} style="position:absolute;left:{CX + 140}px;top:{CY + 112}px" width="210" height="80" viewBox="0 0 210 80"><path d="M10 40 H196" stroke="#7FD6DC" stroke-width="5" fill="none"/><path d="M178 24 L200 40 L178 56" stroke="#7FD6DC" stroke-width="5" fill="none"/></svg>')
cov.append(f'<div{rise(4)} style="position:absolute;left:{CX + 360}px;top:{CY + 90}px;width:330px;box-sizing:border-box;padding:22px 26px;border-radius:18px;background:#2B3242;border:3px solid #E0A458">'
           + p(f"font-family:{MONO};font-size:28px;line-height:1.5;color:#F2C48D;white-space:pre", "() => {\n  count++;\n}") + '</div>')
cov.append(p(f"position:absolute;left:{CX}px;top:{CY + 330}px;font-family:{MONO};font-size:72px;font-weight:900;color:#F6F5F1", "3잔", ' id="cov-n" data-start="0잔"' + rise(2)))
cov.append(text(5, "cov-n", "3잔"))
cov.append(shine(6, "cov-h1"))
W("cover", cov, "버튼을 누르거나, 칸에 글자를 치거나, 주문서를 보낼 때 우리 코드가 움직이게 만들어요. 74에서는 main.js로 화면의 글자를 바꿨어요. 그런데 그 코드는 페이지를 열 때 한 번만 실행됐어요. 오늘은 '누를 때마다' 실행되게 하는 addEventListener를 배워요. 함께 이벤트 객체, event.target, preventDefault도 봐요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "74의 js-web 폴더를 Live Preview와 F12로 봐요", WEB)
TREE = [("js-web/", INK, 0, True, None), ("index.html", WEB, 1, False, "화면: 버튼, 칸, 주문서"), ("style.css", PUR, 1, False, "74의 .soldout"), ("main.js", JSC, 1, False, "오늘 주로 고칠 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 220 + i * 76
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + 56 + 300, y + 32, t_, GRAY if i < 3 else JSC, 1, 26))
sh = hed("counter", 96, 560, 26, w=820)
o.append(addattr(sh.html(), rise(2)))
o.append(sh.under(3, len(sh.lines) - 1, "", '<script src="main.js"></script>', JSC, 5))
o.append(tag(96, sh.top + sh.h + 36, "74처럼 body 맨 끝에서 main.js를 불러요", JSC, 3, 26, lead=False))
STEPS = [("VS Code에서 js-web 폴더 열기", "File > Open Folder"), ("index.html에서 Show Preview", "Live Preview 서버 127.0.0.1:3000"),
         ("Chrome에서 그 주소를 열고 F12 → Console", "54의 F5로 열어도 돼요 · Mac Cmd+Option+I"), ("main.js를 고치고 저장", "화면이 안 바뀌면 새로 고침 Ctrl+R · Mac Cmd+R")]
for i, (t_, s2) in enumerate(STEPS):
    y = 220 + i * 170
    o.append(f'<div{rise(4 + i)} style="position:absolute;left:1000px;top:{y}px;width:824px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, WEB, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY};word-break:keep-all", e(s2)) + '</div></div>')
W("setup", o, "74에서 만든 js-web 폴더를 그대로 써요. index.html은 화면, style.css는 모양, main.js는 동작이에요. VS Code로 폴더를 열고 index.html에서 Show Preview를 누르면 Live Preview 서버가 127.0.0.1:3000에서 켜져요. Console을 보려면 Chrome에서 그 주소를 열고 F12를 눌러 Console 탭을 골라요. 54에서 만든 launch.json으로 F5를 눌러 열어도 돼요. main.js를 고치고 저장한 뒤 페이지를 새로 고쳐서 다시 확인해요. 오늘 예제마다 index.html의 body 내용과 main.js를 바꿔 가며 써요." + PRET)

# =====================================================================================================================
# Part 1
# =====================================================================================================================
o = [sec("why")] + head(P1, "74에서 배운 대로 적었더니, 눌러도 숫자가 안 올라가요")
ed = jed("why", 96, 200, 30, maxw=960)
o.append(ed.html())
br = Br(1100, 200, 724, [("why/load", ""), ("why/after3", fade(3))], cw=420, ch=150)
o.append(br.html())
bx, by = br.at("why")
o.append(cursor(2, bx, by))
o.append(cursor_off(3))
cn = con(1100, br.y + br.h + 30, 724, crows("why"), 26)
o.append(cn.html())
o.append(ed.lsp(1, 4, 3, bar=RED))
o.append(lspot_off(2))
cy_ = br.pt(0, 150)[1]
o.append(tag(1100, cn.top + cn.h + 40, "세 번 눌러도 그대로 1잔, Console도 한 줄뿐이에요", RED, 3, 28, lead=False))
o.append(tag(ed.left + 20, ed.top + ed.h + 50, "5~7번 줄은 페이지를 열 때 딱 한 번 실행됐어요", RED, 1, 28, lead=False))
o.append(caption("코드는 위에서 아래로 한 번 실행되고 끝나요. '누를 때마다'는 어떻게 적을까요?", 950, 4))
W("why", o, "74에서 배운 querySelector와 textContent로 잔 수 카운터를 만들어 봤어요. 버튼을 찾고, count를 1 올리고, 글자를 바꿨어요. 페이지를 열면 벌써 1잔이에요. 버튼을 세 번 눌러도 1잔 그대로이고 Console에도 한 줄만 찍혀요. main.js는 페이지를 열 때 위에서 아래로 한 번 실행되고 끝나기 때문이에요. 버튼은 찾아 두었지만 '누를 때 이걸 해 줘'라고 알려 준 적이 없어요. 오늘은 그걸 알려 주는 방법을 배워요." + SHOT + PRET, ("p1", "누르면 실행하기"))

# big picture
o = [sec("big")] + head(P1, "브라우저는 누를 때까지 기다렸다가, 맡겨 둔 함수를 불러요")
NODES = [(96, "사람", "누르기 · 치기 · 보내기", INK), (560, "브라우저", '"click"이 났어요', EVC), (1024, "맡겨 둔 목록", "#add에서 click → 함수", TGC), (1488, "함수 실행", "count++ · 글자 바꾸기", FNC)]
for k, (x, t1, t2, c) in enumerate(NODES):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{x}px;top:300px;width:336px;height:200px;box-sizing:border-box;border-radius:20px;background:#FFFFFF;border:3px solid {c};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">'
             + p(f"font-size:36px;font-weight:900;color:{c}", e(t1)) + p(f"font-size:25px;color:{SUB};white-space:nowrap", e(t2)) + '</div>')
    if k < 3:
        o.append(f'<svg{WIPE(2 + k)} style="position:absolute;left:{x + 340}px;top:370px" width="124" height="60" viewBox="0 0 124 60"><path d="M6 30 H110" stroke="{GRAY}" stroke-width="5" fill="none"/><path d="M96 16 L114 30 L96 44" stroke="{GRAY}" stroke-width="5" fill="none"/></svg>')
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:660px;width:1728px;height:2px;background:{LINE}"></div>')
o.append(p(f"position:absolute;left:96px;top:700px;font-size:32px;font-weight:700;color:{INK}", "이벤트: 브라우저에서 일어난 일", rise(5)))
for k, (nm, wh) in enumerate([("click", "버튼을 눌렀어요"), ("input", "칸에 한 글자 쳤어요"), ("submit", "주문서(form)를 보냈어요")]):
    o.append(f'<div{rise(5)}{DELAY(80 * k)} style="position:absolute;left:{96 + k * 580}px;top:780px;display:flex;flex-direction:row;align-items:center;gap:20px">'
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{EVC}", f'"{nm}"') + p(f"font-size:28px;color:{SUB}", e(wh)) + '</div>')
o.append(caption("우리는 '어디서, 무슨 일이 나면, 무엇을 할지'만 미리 적어 둬요. 부르는 건 브라우저예요.", 900, 6))
W("big", o, "큰 그림부터 봐요. 사람이 버튼을 누르면 브라우저가 알아채요. 브라우저에서 일어난 이런 일을 이벤트라고 불러요. 누르기는 click, 칸에 글자 치기는 input, 주문서 보내기는 submit이에요. 브라우저는 미리 맡겨 둔 목록을 봐요. 이 버튼에서 click이 나면 이 함수를 불러 달라고 적혀 있으면, 그 함수를 불러요. 우리가 할 일은 그 목록에 한 줄 적어 두는 것뿐이에요. 함수를 부르는 건 브라우저예요. 69에서 setTimeout에 함수를 맡겨 두면 2초 뒤에 불러 줬던 것과 같은 방식이에요.")

# smallest
o = [sec("smallest")] + head(P1, "addEventListener로 '누를 때 할 일'을 맡겨요")
ed = jed("smallest", 96, 210, 36, maxw=1000)
o.append(ed.html())
br = Br(1140, 210, 684, [("smallest/load", "")], cw=420, ch=130)
o.append(br.html())
bx, by = br.at("smallest")
o.append(cursor(1, bx, by))
o.append(cursor_off(2))
cn = con(1140, br.y + br.h + 30, 684, crows("smallest"), 28)
o.append(addattr(cn.html(), rise(1)))
o.append(ed.lsp(2, 2, 3, bar=FNC))
o.append(lspot_off(3))
o.append(tag(1140, cn.top + cn.h + 34, "같은 줄이 이어지면 앞에 숫자 3을 붙여 한 줄로 보여 줘요", GRAY, 2, 24, lead=False, w=684))
o.append(why("누를 때마다 다시 실행할 코드는 함수에 담아 맡겨 둬야 해서요", 3))
W("smallest", o, "가장 짧은 예제예요. 버튼을 찾아 button에 담고, button.addEventListener에 click과 함수를 넘겨요. 페이지를 열어도 Console은 비어 있어요. 버튼을 누를 때마다 함수가 불려서 눌렀어요가 한 줄씩 찍혀요. 세 번 눌렀더니 Console은 같은 줄 세 개를 한 줄로 접고 앞에 3을 붙여 보여 줘요. 왜 함수에 담아 넘길까요? 맨 위에 그냥 적으면 열 때 한 번 실행되고 끝나요. 나중에 몇 번이든 다시 실행하려면 그 코드를 함수에 담아 브라우저에 맡겨야 해요." + SHOT + PRET)

# read the three parts
o = [sec("read")] + head(P1, "세 칸으로 읽어요: 어디서, 무슨 일이 나면, 무엇을")
FS = 50
segs = [("button", TGC), (".addEventListener(", INK), ('"click"', EVC), (", ", INK), ("() => { … }", FNC), (");", INK)]
x = 140
xs = []
for s_, c in segs:
    xs.append(x)
    x += tw(s_, FS)
code = "".join(f'<span style="color:{c}">{e(s_)}</span>' for s_, c in segs)
o.append(f'<div style="position:absolute;left:96px;top:250px;width:1728px;height:150px;box-sizing:border-box;border-radius:20px;background:{ED_BG}"></div>')
o.append(p(f"position:absolute;left:140px;top:290px;font-family:{MONO};font-size:{FS}px;font-weight:700;line-height:72px;white-space:pre", code.replace(f"color:{INK}", "color:#D4D4D4")))
LAB = [(0, "대상: 어디서", "74의 querySelector로 찾은 태그", TGC), (2, "이벤트 이름: 무슨 일이 나면", "브라우저가 정해 둔 이름을 글자로", EVC), (4, "함수: 무엇을", "69의 화살표 함수, 부르지 않고 넘겨요", FNC)]
for k, (si, t1, t2, c) in enumerate(LAB):
    cx_ = xs[si] + tw(segs[si][0], FS) / 2
    o.append(f'<svg{WIPE(1 + k)} style="position:absolute;left:{cx_ - 3:.0f}px;top:410px" width="6" height="{80 + k * 0:.0f}"><rect width="6" height="80" fill="{c}"/></svg>')
    lx = (96, 640, 1240)[k]
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{lx:.0f}px;top:510px;width:500px;display:flex;flex-direction:column;gap:8px">'
             + p(f"font-size:32px;font-weight:900;color:{c};white-space:nowrap", e(t1)) + p(f"font-size:26px;line-height:1.45;color:{SUB};word-break:keep-all", e(t2)) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:720px;width:1728px;height:150px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 40px">'
         + p(f"font-size:30px;font-weight:700;color:{INK};white-space:nowrap", "소리 내어 읽으면")
         + p(f"font-size:32px;line-height:1.45;color:{INK}", f'<b style="color:{TGC}">이 버튼</b>에서 <b style="color:{EVC}">click</b>이 나면 <b style="color:{FNC}">이 함수</b>를 불러 줘') + '</div>')
o.append(why("click, input은 브라우저가 정해 둔 이름이라 글자로 넘겨요", 5))
W("read", o, "addEventListener 줄은 세 칸으로 읽어요. 점 앞은 대상이에요. 74에서 querySelector로 찾아 담은 태그예요. 괄호 안 첫째 칸은 이벤트 이름이에요. click처럼 브라우저가 정해 둔 이름을 따옴표로 감싸 글자로 넘겨요. 둘째 칸은 함수예요. 69에서 배운 화살표 함수를 그 자리에 바로 적었어요. 이 함수는 지금 실행되지 않고 맡겨지기만 해요. 소리 내어 읽으면 이 버튼에서 click이 나면 이 함수를 불러 줘, 이렇게 돼요. addEventListener라는 이름도 이벤트를 듣는 함수를 더한다는 뜻이에요.")

# order
o = [sec("order")] + head(P1, "맡기는 줄은 바로 지나가고, 함수 안은 누를 때 실행돼요")
ed = jed("order", 96, 200, 32, lh=1.55, maxw=920)
o.append(ed.html())
rows = crows("order")
cn = con(1060, 200, 764, rows, 30, row_attrs={0: rise(1), 1: rise(3), 2: rise(5)})
o.append(cn.html())
o.append(ed.lsp(1, 0, 1, bar=GR))
o.append(ed.lsp(2, 3, 3, bar=GRAY))
o.append(ed.lsp(3, 7, 1, bar=GR))
o.append(ed.lsp(5, 4, 1, bar=FNC))
o.append(lspot_off(6))
br = Br(1060, cn.top + cn.h + 30, 764, [("order/c2", "")], cw=420, ch=130, attrs=rise(4))
o.append(br.html())
bx, by = br.at("order")
o.append(cursor(4, bx, by))
o.append(cursor_off(6))
o.append(tag(ed.left, ed.top + ed.h + 46, "회색 줄(맡기기)은 함수 안을 실행하지 않고 지나가요", GRAY, 2, 28, lead=False))
o.append(tag(ed.left, ed.top + ed.h + 96, "그래서 '3. 끝'이 '2. 눌렀어요'보다 먼저 찍혀요", FNC, 5, 28, lead=False))
o.append(caption("69의 setTimeout도 함수를 맡겨 두면 나중에 불러 줬어요. 이번엔 '나중'이 누를 때예요.", 950, 6))
W("order", o, "실행 순서를 Console로 확인해요. 페이지를 열면 1번 줄의 1. 시작이 찍혀요. 4번부터 6번 줄은 함수를 맡기기만 하고 지나가요. 함수 안의 5번 줄은 아직 실행되지 않아요. 그다음 8번 줄의 3. 끝이 찍혀요. 버튼을 누르면 그제야 5번 줄이 실행돼서 2. 눌렀어요가 나와요. 두 번 눌러서 앞에 2가 붙었어요. 번호는 2가 3보다 작지만 실제로는 3이 먼저예요. 69의 setTimeout에서 2초 뒤 코드가 아래 줄보다 늦게 찍혔던 것과 같아요." + SHOT + PRET)

# lab: press the button on the slide
LAB_JS = r"""
const $ = id => sec.querySelector('#' + id);
let count = 0, rows = [];
function draw() {
  $('lab-n').textContent = count + '잔';
  $('lab-rows').innerHTML = rows.map(r => `<div style="height:46px;display:flex;align-items:center;border-bottom:1px solid #E8EAED;padding-left:56px;font-family:'JetBrains Mono','Noto Sans KR',monospace;font-size:26px;color:#1F1F1F">${r.n > 1 ? `<span style="display:inline-block;min-width:1.25em;padding:0 .32em;margin-right:.45em;border-radius:.7em;background:#5F6368;color:#fff;font-size:.78em;font-weight:700;text-align:center;line-height:1.3em">${r.n}</span>` : ''}눌렀어요 <span style="color:#1A1AA6;margin-left:.5em">${r.c}</span><span style="margin-left:auto;margin-right:18px;font-size:19px;color:#5F6368;text-decoration:underline">main.js:5</span></div>`).join('');
}
function flash() {
  const h = $('lab-hl');
  h.style.transition = 'none'; h.style.opacity = 1;
  requestAnimationFrame(() => { h.style.transition = 'opacity .9s ease'; h.style.opacity = 0; });
}
$('lab-btn').addEventListener('click', ev => {
  ev.stopPropagation();
  count++;
  rows.push({ c: count, n: 1 });
  if (rows.length > 6) rows.shift();
  draw(); flash();
});
$('lab-reset').addEventListener('click', ev => { ev.stopPropagation(); count = 0; rows = []; draw(); });
return { enter() { count = 0; rows = []; draw(); } };
"""
o = [sec("lab")] + head(P1, "직접 눌러 봐요: 누를 때마다 함수가 한 번씩 불려요")
LAB_CODE = ['let count = 0;', '', 'button.addEventListener("click", () => {', '  count++;', '  console.log("눌렀어요", count);', '});']
ed = Ed(96, 200, 860, LAB_CODE, fs=30, folder="js-web")
o.append(ed.html())
o.append(f'<div id="lab-hl" style="position:absolute;left:{ed.left + ed.gut - 8}px;top:{ed.ly(3):.0f}px;width:{ed.w - ed.gut}px;height:{ed.fs * ed.lh * 2:.0f}px;background:rgba(226,160,60,0.30);border-left:6px solid {FNC};opacity:0;pointer-events:none"></div>')
o.append(f'<div style="position:absolute;left:1000px;top:200px;width:824px;height:300px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
         f'<div style="height:{BR_BAR}px;background:#DEE1E6;display:flex;flex-direction:row;align-items:center;gap:9px;padding:0 18px">'
         + "".join(f'<div style="width:14px;height:14px;border-radius:50%;background:{c}"></div>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
         + p(f"margin-left:14px;flex:1;height:34px;border-radius:17px;background:#FFFFFF;font-size:19px;line-height:34px;padding-left:18px;color:#3C4043", "127.0.0.1:3000/index.html") + '</div>'
         + '<div style="padding:30px 36px;display:flex;flex-direction:row;align-items:center;gap:40px">'
         + f'<button id="lab-btn" style="font-family:{SANS};font-size:34px;font-weight:700;padding:22px 40px;border-radius:14px;border:3px solid {TGC};background:#F3F0FB;color:{TGC};cursor:pointer">라떼 한 잔 추가</button>'
         + p(f"font-size:56px;font-weight:900;color:{INK}", "0잔", ' id="lab-n"')
         + f'<button id="lab-reset" style="margin-left:auto;font-family:{SANS};font-size:22px;padding:10px 18px;border-radius:10px;border:2px solid {LINE};background:#FFFFFF;color:{GRAY};cursor:pointer">처음으로</button>'
         + '</div></div>')
o.append(f'<div style="position:absolute;left:1000px;top:530px;width:824px;height:380px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
         + f'<div style="height:{CON_TAB}px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;align-items:flex-end;gap:30px;padding:0 24px">'
         + "".join(p(f"font-size:21px;line-height:{CON_TAB - 4}px;color:{'#1F1F1F' if t == 'Console' else '#5F6368'};font-weight:{700 if t == 'Console' else 400};border-bottom:{'3px solid #1A73E8' if t == 'Console' else '3px solid transparent'}", t) for t in ("Elements", "Console", "Sources"))
         + '</div><div id="lab-rows"></div></div>')
o.append(tag(96, ed.top + ed.h + 60, "보라 버튼을 마우스로 눌러 보세요", TGC, None, 32, lead=False))
o.append(tag(96, ed.top + ed.h + 120, "누를 때마다 4~5번 줄이 한 번 실행되고, 숫자가 1씩 늘어요", SUB, None, 26, lead=False, w=840))
o.append(tag(96, ed.top + ed.h + 220, "PDF에서는 누를 수 없어요. 플레이어에서 눌러 보세요", GRAY, None, 24, lead=False, w=840))
o.append(f'<script type="text/slide-js">{LAB_JS}</script>')
W("lab", o, "눌러 보기 장이에요. 이 장의 보라 버튼은 진짜 버튼이에요. 슬라이드 안에서도 왼쪽 코드와 같은 일을 하는 addEventListener가 붙어 있어요. 누를 때마다 함수가 한 번 불려서 count가 1 늘고, 아래 Console 칸에 한 줄이 찍혀요. 이때 왼쪽 코드의 4번과 5번 줄에 잠깐 불이 들어와요. 맡겨 둔 함수 안쪽이 누를 때마다 실행된다는 걸 손으로 확인해 봐요. 처음으로 버튼을 누르면 다시 0잔이 돼요. 이 장의 Console 칸은 실제 Chrome Console을 흉내 낸 그림이고, 숫자는 슬라이드 안의 코드가 실제로 센 값이에요. 실제 Console은 숫자가 달라서 줄을 접지 않아요.")

# =====================================================================================================================
# Part 2: click changes the page
# =====================================================================================================================
o = [sec("counter")] + head(P2, "70 맛보기의 잔 수 카운터를 끝까지 만들어요")
hd = hed("counter", 96, 196, 24)
o.append(hd.html())
ed = jed("counter", 96, hd.top + hd.h + 24, 30, maxw=950)
o.append(ed.html())
br = Br(1080, 196, 744, [("counter/c0", ""), ("counter/c1", fade(2)), ("counter/c2", fade(3)), ("counter/c3", fade(4))], cw=380, ch=150)
o.append(br.html())
bx, by = br.at("counter")
o.append(cursor(2, bx, by))
o.append(cursor(3, bx, by))
o.append(cursor(4, bx, by))
o.append(cursor_off(5))
o.append(ed.lsp(1, 2, 1, bar=TEAL))
o.append(ed.lsp(2, 5, 2, bar=FNC))
o.append(lspot_off(5))
o.append(tag(ed.end(2) + 30, ed.cy(2), "함수 밖: 처음 한 번만 0", TEAL, 1, 26))
o.append(tag(1080, br.y + br.h + 50, "누를 때마다 6~7번 줄이 실행돼서 1잔, 2잔, 3잔", FNC, 2, 28, lead=False, w=744))
o.append(tag(1080, br.y + br.h + 150, "count를 함수 안에 두면 누를 때마다 0부터 다시 세서 늘 1잔이에요 (69의 지역 변수)", GRAY, 5, 26, lead=False, w=744))
o.append(caption("74의 textContent 바꾸기를 addEventListener 함수 안에 넣었더니 누를 때마다 바뀌어요.", 950, 6))
W("counter", o, "첫 장에서 막혔던 카운터를 고쳐요. 바뀐 건 count++와 글자 바꾸기 두 줄을 addEventListener의 함수 안으로 옮긴 것뿐이에요. 이제 버튼을 누를 때마다 두 줄이 실행돼서 1잔, 2잔, 3잔으로 늘어요. count는 함수 밖에 둬요. let count = 0은 페이지를 열 때 한 번만 실행되고, 함수는 그 count를 이어서 키워요. count를 함수 안에 두면 누를 때마다 새 count가 0으로 만들어져서 늘 1잔이에요. 69에서 배운 지역 변수 이야기예요. 70 맛보기에서는 배열에 push하고 length를 셌는데, 잔 수만 필요하니 숫자 하나로 줄였어요." + SHOT + PRET, ("p2", "클릭으로 화면 바꾸기"))

o = [sec("minus")] + head(P2, "버튼이 둘이면 addEventListener도 둘이에요")
ed = jed("minus", 96, 196, 25, lh=1.45, maxw=930)
o.append(ed.html())
hd = hed("minus", 1060, 196, 22, w=764)
o.append(hd.html())
br = Br(1060, hd.top + hd.h + 30, 764, [("minus/a2", ""), ("minus/s1", fade(3)), ("minus/s3", fade(4))], cw=380, ch=150)
o.append(br.html())
ax, ay = br.at("minus", "라떼 한 잔 추가")
sx, sy = br.at("minus", "한 잔 빼기")
o.append(cursor(3, sx, sy))
o.append(cursor(4, sx, sy))
o.append(cursor_off(5))
o.append(ed.lsp(1, 5, 4, bar=GR))
o.append(ed.lsp(2, 10, 6, bar=RED))
o.append(lspot_off(5))
o.append(tag(1060, br.y + br.h + 44, "2잔에서 빼기를 세 번: 1잔, 0잔, 그리고 0잔 그대로", RED, 4, 26, lead=False, w=764))
o.append(tag(ed.end(11) + 24, ed.cy(11), "67의 if: 0 밑으로 안 내려가게", RED, 2, 24))
o.append(caption("버튼마다 대상이 다르니 따로 붙여요. 함수끼리는 같은 count를 같이 써요.", 950, 6))
W("minus", o, "빼기 버튼을 더해요. index.html에 버튼을 하나 더 두고 id를 sub로 붙였어요. main.js에서 querySelector로 찾아 subButton에 담고, 그 버튼에도 addEventListener를 붙여요. 대상이 다르면 줄도 따로예요. 빼기 함수에는 67의 if를 넣어서 count가 0보다 클 때만 1을 빼요. 그래서 0잔에서 더 눌러도 마이너스가 되지 않아요. 두 함수는 함수 밖의 count 하나를 같이 써요. 더하기로 2잔을 만든 뒤 빼기를 세 번 눌렀어요." + SHOT + PRET)

o = [sec("named")] + head(P2, "함수에 이름을 붙여 넘겨도 돼요. 괄호 없이 이름만 적어요")
ed = jed("named", 96, 210, 32, maxw=1040, extra=1050)
o.append(ed.html())
o.append(ed.ringw(1, 9, 'addButton.addEventListener("click", ', "addOne", FNC))
o.append(tag(ed.end(9) + 30, ed.cy(9), "괄호 없음", FNC, 1, 28))
br = Br(1180, 210, 644, [("named/c2", "")], cw=340, ch=150)
o.append(br.html())
o.append(pybox(1180, br.y + br.h + 40, 644, ['button.addEventListener("click", () => {', "  count++;", "});"], "앞 장처럼 화살표 함수를 바로 적은 것과 같아요", 22, attrs=rise(2)).replace("파이썬", "").replace(f"color:{PYC}", f"color:{GRAY}"))
o.append(tag(96, ed.top + ed.h + 50, "69에서 함수를 값으로 넘길 때도 괄호 없이 이름만 적었어요", SUB, 2, 28, lead=False))
o.append(why("이름이 있으면 무슨 일을 하는지 읽히고, 여러 버튼에 같이 붙일 수 있어요", 3))
W("named", o, "함수를 그 자리에 적지 않고 위에서 function으로 만들어 이름을 붙여도 돼요. addEventListener의 둘째 칸에는 그 이름만 적어요. 괄호를 붙이지 않는 게 중요해요. 괄호를 붙이면 지금 바로 부르라는 뜻이 돼요. 이 함정은 오류 파트에서 실제로 봐요. 이름을 붙이면 addOne처럼 무슨 일을 하는지 이름으로 읽히고, 같은 함수를 여러 버튼에 붙일 수도 있어요. 69에서 함수를 값처럼 다른 함수에 넘길 때 괄호 없이 이름만 적은 것과 같아요." + SHOT + PRET)

# =====================================================================================================================
# Part 3: the event object and target
# =====================================================================================================================
o = [sec("eventobj")] + head(P3, "브라우저는 함수를 부를 때 '무슨 일이 어디서 났는지'를 넣어 줘요")
ed = jed("eventobj", 96, 200, 30, maxw=1100, extra=1190)
o.append(ed.html())
o.append(ed.ringw(1, 2, 'button.addEventListener("click", (', "event", FNC))
cn = con(96, ed.top + ed.h + 40, 1728, crows("eventobj"), 22, row_attrs={0: rise(2), 1: rise(3), 2: rise(4)})
o.append(cn.html())
br = Br(1320, 200, 504, [("eventobj/c1", "")], cw=300, ch=130)
o.append(br.html())
bx, by = br.at("eventobj")
o.append(cursor(2, bx, by))
o.append(cursor_off(5))
o.append(tag(1320, cn.cy(0), "event: 이번 일을 적은 객체 (70)", EVC, 2, 26, lead=False))
o.append(tag(1320, cn.cy(1), "event.type: 무슨 일", EVC, 3, 26, lead=False))
o.append(tag(1320, cn.cy(2), "event.target: 누른 그 태그", TGC, 4, 26, lead=False))
o.append(tag(ed.end(2) + 30, ed.cy(2), "이름은 보통 event", FNC, 1, 26))
o.append(why("같은 함수를 여러 곳에 붙이면, 어디서 무슨 일이 났는지 알아야 해서요", 5))
W("eventobj", o, "브라우저는 맡겨 둔 함수를 부를 때 인자를 하나 넣어 줘요. 이번에 일어난 일을 적은 객체예요. 이벤트 객체라고 불러요. 화살표 함수의 괄호 안에 매개변수 이름을 하나 적어 받아요. 이름은 마음대로 지어도 되지만 보통 event라고 적어요. 찍어 보면 PointerEvent라는 객체가 나와요. 70에서 본 객체처럼 키와 값이 잔뜩 들어 있어요. 그중 오늘 쓸 건 두 개예요. event.type은 무슨 일이 났는지, 여기서는 click이에요. event.target은 그 일이 일어난 태그, 여기서는 누른 버튼이에요. Console은 태그를 HTML 모양으로 보여 줘요." + SHOT + PRET, ("p3", "이벤트 객체와 target"))

o = [sec("target")] + head(P3, "event.target으로 버튼 세 개를 함수 하나로 처리해요")
hd = hed("target", 96, 196, 22)
o.append(hd.html())
ed = jed("target", 96, hd.top + hd.h + 24, 25, maxw=1050)
o.append(ed.html())
o.append(ed.under(1, 0, "const buttons = document.", 'querySelectorAll(".menu")', TGC, 5))
br = Br(1180, 196, 644, [("target/load", ""), ("target/latte", fade(3)), ("target/mocha", fade(4))], cw=340, ch=150)
o.append(br.html())
lx_, ly_ = br.at("target", "라떼")
mx_, my_ = br.at("target", "모카")
o.append(cursor(3, lx_, ly_))
o.append(cursor(4, mx_, my_))
o.append(cursor_off(5))
cn = con(1180, br.y + br.h + 30, 644, crows("target"), 26, row_attrs={0: rise(3), 1: rise(4)})
o.append(cn.html())
o.append(ed.lsp(2, 3, 1, bar=GR))
o.append(ed.lsp(3, 5, 1, bar=TGC))
o.append(lspot_off(5))
o.append(tag(ed.end(3) + 24, ed.cy(3), "70의 for...of로 하나씩 붙여요", GR, 2, 24))
o.append(why("querySelector는 첫 하나만 찾아서, 여러 개는 querySelectorAll로 모아요", 1))
W("target", o, "메뉴 버튼 세 개에 같은 일을 시켜요. 세 버튼에 class를 menu로 똑같이 붙였어요. 74의 querySelector는 맞는 태그 중 첫 하나만 찾아요. 여러 개를 모두 찾을 때는 querySelectorAll을 써요. 찾은 태그들이 배열처럼 모여서 70의 for...of로 하나씩 꺼낼 수 있어요. 버튼마다 같은 함수를 붙이고, 함수 안에서는 event.target으로 누른 버튼을 알아내요. 그 버튼의 textContent가 메뉴 이름이에요. 라떼를 누르면 라떼, 모카를 누르면 모카가 찍혀요. 버튼이 30개여도 이 코드는 그대로예요." + SHOT + PRET)

# =====================================================================================================================
# Part 4: input and submit
# =====================================================================================================================
o = [sec("input")] + head(P4, "input 이벤트: 칸에 한 글자 칠 때마다 불려요")
hd = hed("input", 96, 196, 24)
o.append(hd.html())
ed = jed("input", 96, hd.top + hd.h + 24, 26, maxw=1050)
o.append(ed.html())
o.append(ed.under(2, 4, "  hello.textContent = `안녕하세요, ${nickInput.", "value", OR, 5))
o.append(ed.under(1, 3, 'nickInput.addEventListener(', '"input"', EVC, 5))
br = Br(1180, 196, 644, [("input/han", ""), ("input/haneul", fade(3))], cw=360, ch=160)
o.append(br.html())
cn = con(1180, br.y + br.h + 30, 644, crows("input"), 24, row_attrs={k: rise(1 if k < 3 else 3) for k in range(6)})
o.append(cn.html())
o.append(tag(96, ed.top + ed.h + 46, "haneul을 치면 함수가 여섯 번 불려요. 칠 때마다 value가 한 글자씩 길어져요", SUB, 3, 26, lead=False, w=1040))
o.append(why("칸에 친 글자는 textContent가 아니라 value에 들어 있어요", 2))
W("input", o, "글자를 치는 칸에는 input 이벤트를 붙여요. 한 글자 칠 때마다, 지울 때도 불려요. 58의 닉네임 칸에 haneul을 쳤더니 함수가 여섯 번 불렸어요. 칸에 지금 들어 있는 글자는 value로 꺼내요. 74의 textContent는 p나 버튼처럼 태그 사이에 적힌 글자예요. input 칸의 글자는 태그 사이가 아니라 칸 안에 있어서 value에 들어 있어요. 칠 때마다 아래 p의 인사말이 바로 바뀌어요. 한글을 치면 글자를 조합하는 동안에도 불려서 줄 수가 더 많아질 수 있어요." + SHOT + PRET, ("p4", "입력과 보내기"))

o = [sec("submitwhy")] + head(P4, "58의 주문서에 submit을 걸었더니, 보내자마자 페이지가 새로 열려요")
hd = hed("submitwhy", 96, 196, 21, lh=1.35, maxw=970)
o.append(hd.html())
ed = jed("submitwhy", 96, hd.top + hd.h + 24, 24, lh=1.4, maxw=970)
o.append(ed.html())
br = Br(1100, 196, 724, [("submitwhy/filled", ""), ("submitwhy/after", fade(2))], cw=420, ch=150)
o.append(br.html())
bx, by = br.at("submitwhy", "주문하기")
o.append(cursor(1, bx, by))
o.append(cursor_off(2))
cn = con(1100, br.y + br.h + 30, 724, crows("submitwhy"), 26, row_attrs={0: rise(1)})
o.append(cn.html())
o.append(f'<div{fade(2)} style="position:absolute;left:{cn.left}px;top:{cn.top + CON_TAB}px;width:{cn.w}px;height:{cn.h - CON_TAB}px;background:#FFFFFF;border-radius:0 0 14px 14px"></div>')
o.append(tag(1100, cn.top + cn.h + 40, "Console 줄도 지워지고, 주소 뒤에 ?menu=모카&qty=2가 붙어요. 고른 모카와 2도 사라져요", RED, 2, 26, lead=False, w=724))
o.append(caption("58에서는 이게 맞았어요. 받아 줄 다른 페이지(서버)로 옮겨 가는 게 form이 원래 하는 일이에요.", 950, 3))
W("submitwhy", o, "58에서 만든 주문서에 submit 이벤트를 붙였어요. submit은 form을 보낼 때 불려요. 메뉴는 모카, 잔 수는 2를 넣고 주문하기를 눌렀어요. Console에 주문서를 보냈어요가 찍히긴 해요. 그런데 바로 주소 뒤에 물음표와 menu=모카, qty=2가 붙으면서 페이지가 새로 열려요. 고른 값도, Console 줄도 사라져요. 58에서 배운 대로 form은 action 주소로 이름과 값을 실어 보내요. action을 안 적으면 지금 페이지로 보내요. 받아 줄 서버가 있을 땐 맞는 동작이지만, 오늘처럼 JS가 이 페이지에서 받으려면 이 이동을 막아야 해요." + SHOT + PRET)

o = [sec("prevent")] + head(P4, "event.preventDefault()로 원래 하던 일(페이지 이동)을 막아요")
ed = jed("prevent", 96, 200, 26, maxw=1050)
o.append(ed.html())
o.append(ed.lsp(1, 6, 1, bar=FNC))
o.append(lspot_off(3))
br = Br(1180, 200, 644, [("prevent/filled", ""), ("prevent/after", fade(2))], cw=380, ch=170)
o.append(br.html())
bx, by = br.at("prevent", "주문하기")
o.append(cursor(2, bx, by))
o.append(cursor_off(3))
cn = con(1180, br.y + br.h + 30, 644, crows("prevent"), 26, row_attrs={0: rise(2)})
o.append(cn.html())
o.append(tag(1180, cn.top + cn.h + 40, "주소 그대로, 고른 값도 그대로, 결과는 p에", GR, 3, 26, lead=False, w=644))
o.append(tag(96, ed.top + ed.h + 46, "select의 값도 input처럼 value로 꺼내요", SUB, 3, 26, lead=False))
o.append(why("받을 서버가 없으니, 페이지를 옮기지 말고 JS가 그 자리에서 받으려고요", 3))
W("prevent", o, "함수 첫 줄에 event.preventDefault()를 적어요. 브라우저가 이 일로 원래 하려던 동작을 하지 말라는 뜻이에요. form을 보내면 원래 다른 주소로 옮겨 가는데, 그걸 막아요. 이제 주문하기를 눌러도 주소가 그대로이고 고른 값도 남아 있어요. 그 자리에서 select와 input의 value를 꺼내 아래 p에 주문 받았어요를 적었어요. select도 input처럼 고른 option의 value가 value에 들어 있어요. Console에 찍힌 2는 검은 글자예요. 칸의 value는 숫자 칸이어도 글자라는 뜻이에요. 이건 오류 파트에서 다시 봐요." + SHOT + PRET)

o = [sec("required")] + head(P4, "submit은 버튼이 아니라 form에 걸어요. 58의 검사를 통과해야 불려요")
br1 = Br(96, 220, 844, [("required/bubble", "")], cw=420, ch=200)
o.append(br1.html())
br2 = Br(980, 220, 844, [("required/enter", "")], cw=420, ch=200, attrs=rise(2))
o.append(br2.html())
o.append(p(f"position:absolute;left:96px;top:180px;font-size:26px;font-weight:700;color:{RED}", "잔 수를 비우고 주문하기"))
o.append(p(f"position:absolute;left:980px;top:180px;font-size:26px;font-weight:700;color:{GR}", "2를 넣고 Enter", rise(2)))
c1 = con(96, br1.y + br1.h + 24, 844, [], 26, prompt=True)
o.append(c1.html())
o.append(tag(96 + 60, c1.top + CON_TAB + 30, "submit 함수가 불리지 않았어요", RED, 1, 24, lead=False))
c2 = con(980, br2.y + br2.h + 24, 844, crows("required"), 26)
o.append(addattr(c2.html(), rise(2)))
o.append(tag(980, c2.top + c2.h + 34, "버튼을 안 눌러도 Enter로 보내면 submit이 불려요", GR, 2, 24, lead=False, w=844))
o.append(why("버튼 click은 빈칸이어도 불리지만, form의 submit은 검사를 통과해야 불려서요", 3))
W("required", o, "submit 이벤트는 버튼이 아니라 form에 붙였어요. 이유가 두 가지예요. 첫째, 58에서 잔 수 칸에 required를 붙였어요. 비운 채 주문하기를 누르면 Chrome이 이 입력란을 작성하세요 말풍선을 띄우고 보내지 않아요. 이때 submit 함수는 불리지 않아요. 검사를 통과한 주문서만 받는 거예요. 버튼에 click을 붙였다면 빈칸이어도 불렸을 거예요. 둘째, 칸에서 Enter를 눌러 보내도 submit이 불려요. 보내는 방법이 무엇이든 form의 submit 하나로 받아요." + " 왼쪽 말풍선은 한국어로 설정한 실제 Chromium 창을 통째로 찍은 그림이에요." + SHOT + PRET)

o = [sec("three")] + head(P4, "세 이벤트를 한 장에 모았어요")
TH = [("이벤트", 300), ("언제 불려요", 420), ("어디에 붙여요", 360), ("함수 안에서 자주 쓰는 것", 648)]
xx = 96
for t_, w_ in TH:
    o.append(p(f"position:absolute;left:{xx}px;top:220px;font-size:26px;font-weight:700;color:{GRAY}", e(t_)))
    xx += w_
TR3 = [('"click"', "버튼을 누를 때", "button", "event.target.textContent"), ('"input"', "칸에 한 글자 칠 때마다", "input", "칸.value"), ('"submit"', "form을 보낼 때 (검사 통과 뒤)", "form", "event.preventDefault()")]
rows_ = []
for k, (a, b, c, d) in enumerate(TR3):
    rows_.append(f'<div style="height:150px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:300px;font-family:{MONO};font-size:36px;font-weight:700;color:{EVC}", e(a))
                 + p(f"width:420px;font-size:30px;color:{INK};word-break:keep-all;padding-right:20px;box-sizing:border-box", e(b))
                 + p(f"width:360px;font-family:{MONO};font-size:32px;font-weight:700;color:{TGC}", e(c))
                 + p(f"flex:1;font-family:{MONO};font-size:30px;color:{FNC}", e(d)) + '</div>')
o.append(f'<div{STAGGER(1, 120)} style="position:absolute;left:96px;top:270px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(caption("모양은 셋 다 같아요. 대상.addEventListener(\"이름\", 함수)", 790, 2))
W("three", o, "4파트까지 배운 세 이벤트를 모았어요. click은 버튼을 누를 때 불리고, 누른 버튼은 event.target이에요. input은 칸에 한 글자 칠 때마다 불리고, 지금 글자는 칸의 value예요. submit은 form을 보낼 때, 58의 검사를 통과한 뒤에 불려요. 함수 첫 줄에 preventDefault를 적어 페이지 이동을 막아요. 이름과 대상만 다르고 적는 모양은 셋 다 같아요.")

# =====================================================================================================================
# Part 5: compare with what we know
# =====================================================================================================================
o = [sec("onclick")] + head(P5, "HTML에 onclick을 적어도 돌아가요. 그런데 왜 main.js에 적을까요?")
hd = hed("onclick", 96, 196, 24, maxw=980)
o.append(hd.html())
o.append(hd.under(1, 0, '<button id="add" ', 'onclick="addOne()"', RED, 5))
ed = jed("onclick", 96, hd.top + hd.h + 24, 28, maxw=980)
o.append(ed.html())
o.append(tag(96, ed.top + ed.h + 40, "두 번 누르면 2잔. 잘 돌아가요", GRAY, None, 26, lead=False))
RS = [("화면과 동작을 나눠 고쳐요", "index.html은 화면, main.js는 동작. 버튼 글자를 고칠 때 JS를 건드리지 않아요"),
      ("버튼이 30개여도 한 번에 붙여요", "querySelectorAll과 for...of. onclick은 태그마다 적어야 해요"),
      ("동작을 찾을 곳이 한 군데예요", "무슨 일이 일어나는지 main.js만 보면 돼요")]
for k, (t1, t2) in enumerate(RS):
    y = 220 + k * 220
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:1120px;top:{y}px;width:704px;display:flex;flex-direction:row;gap:24px">'
             + num(k + 1, GR, 40) + '<div style="display:flex;flex-direction:column;gap:8px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t1))
             + p(f"font-size:25px;line-height:1.5;color:{SUB};word-break:keep-all", e(t2)) + '</div></div>')
o.append(why("HTML은 화면, main.js는 동작: 한쪽을 고쳐도 다른 쪽은 그대로예요", 4))
W("onclick", o, "버튼 태그에 onclick 속성을 적고 그 안에 함수를 부르는 코드를 적어도 동작해요. 옛 코드나 인터넷 예제에서 자주 보여요. 그런데 수업에서는 main.js에 addEventListener로 적어요. 74에서 파일을 나눈 이유와 같아요. index.html은 화면이고 main.js는 동작이라, 버튼 글자를 바꿀 때 JS를 건드리지 않아요. 버튼이 30개면 onclick은 30번 적어야 하지만 addEventListener는 for...of 한 번이면 돼요. 동작이 궁금하면 main.js 한 곳만 보면 돼요. onclick은 읽을 줄만 알면 돼요." + SHOT + PRET, ("p5", "앞에서 배운 것과 비교"))

o = [sec("compare")] + head(P5, "69의 setTimeout, 58의 form, node와 나란히 보면")
CMP = [("함수를 언제 불러요", ("69 setTimeout(함수, 2000)", "2초가 지나면"), ("75 addEventListener(\"click\", 함수)", "사람이 누르면")),
       ("주문서는 누가 받아요", ("58 form action", "다른 페이지(서버)로 옮겨 가서"), ("75 submit + preventDefault", "이 페이지의 JS가 그 자리에서")),
       ("프로그램은 언제 끝나요", ("66~72 node main.js", "마지막 줄까지 실행하면 끝"), ("75 브라우저의 main.js", "탭을 닫을 때까지 기다려요"))]
o.append(p(f"position:absolute;left:600px;top:200px;font-size:26px;font-weight:700;color:{GRAY}", "앞에서 배운 것"))
o.append(p(f"position:absolute;left:1220px;top:200px;font-size:26px;font-weight:700;color:{FNC}", "오늘"))
for k, (q, a, b) in enumerate(CMP):
    y = 250 + k * 220
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:200px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:504px;font-size:32px;font-weight:700;color:{INK}", e(q))
             + '<div style="width:620px;display:flex;flex-direction:column;gap:10px">' + p(f"font-family:{MONO};font-size:25px;color:{SUB};white-space:nowrap", e(a[0])) + p(f"font-size:30px;color:{INK}", e(a[1])) + '</div>'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:10px">' + p(f"font-family:{MONO};font-size:25px;color:{FNC};white-space:nowrap", e(b[0])) + p(f"font-size:30px;font-weight:700;color:{INK}", e(b[1])) + '</div></div>')
W("compare", o, "오늘 배운 것을 앞에서 배운 것과 나란히 놓았어요. 69의 setTimeout은 함수를 맡겨 두면 시간이 지나서 불러 줬어요. addEventListener도 함수를 맡겨 두는 건 같고, 부르는 때가 사람이 누를 때예요. 58의 form은 보내면 다른 페이지로 옮겨 가서 그쪽이 받았어요. 오늘은 preventDefault로 이동을 막고 이 페이지의 JS가 받아요. 66부터 72까지 node main.js는 마지막 줄까지 실행하면 끝나고 터미널에 프롬프트가 다시 나왔어요. 브라우저의 main.js는 마지막 줄을 지나도 페이지가 살아 있어서, 맡겨 둔 함수를 부를 일이 생길 때까지 기다려요.")

# =====================================================================================================================
# Part 6: mistakes
# =====================================================================================================================
o = [sec("eparen")] + head(P6, "괄호를 붙이면 열자마자 한 번 불리고, 눌러도 안 늘어요")
ed = jed("eparen", 96, 200, 26, lh=1.4, maxw=1040)
o.append(ed.html())
o.append(ed.ringw(1, 9, 'addButton.addEventListener("click", ', "addOne()", RED))
br = Br(1180, 200, 644, [("eparen/load", ""), ("eparen/c3", fade(3))], cw=340, ch=150)
o.append(br.html())
bx, by = br.at("eparen")
o.append(cursor(3, bx, by))
o.append(cursor_off(4))
cn = con(1180, br.y + br.h + 30, 644, crows("eparen"), 26)
o.append(cn.html())
o.append(tag(cn.left + 60, cn.top + CON_TAB + 34, "오류도 없어요", GRAY, 2, 24, lead=False))
o.append(tag(1180, cn.top + cn.h + 40, "열자마자 1잔, 세 번 눌러도 1잔", RED, 3, 28, lead=False))
FIX = Ed(96, ed.top + ed.h + 30, ed.w, ['addButton.addEventListener("click", addOne);'], fs=ed.fs, start=10, folder="js-web", attrs=rise(4))
o.append(FIX.html())
o.append(tag(96, FIX.top + FIX.h + 36, "고친 줄: 이름만 넘겨요", GR, 4, 26, lead=False))
o.append(caption("addOne()은 지금 불러서 나온 값(undefined)을 넘겨요. 함수를 넘기려면 괄호를 빼요.", 950, 5))
W("eparen", o, "가장 많이 하는 실수예요. 이름을 넘길 때 습관처럼 괄호를 붙였어요. addOne()은 지금 바로 함수를 부르라는 뜻이에요. 그래서 페이지를 열 때 한 번 불려서 벌써 1잔이에요. 그리고 함수가 돌려준 값을 addEventListener에 넘겨요. addOne은 return이 없으니 undefined를 돌려줘요. 브라우저는 undefined를 받고 아무것도 맡지 않아요. 오류도 안 나요. 그래서 눌러도 그대로예요. 69의 setTimeout에서 본 함정과 같아요. 괄호를 빼고 이름만 넘겨요." + SHOT + PRET, ("p6", "오류와 함정"))

o = [sec("enull")] + head(P6, "아이디 오타면 null에서 addEventListener를 찾다가 멈춰요")
ed = jed("enull", 96, 200, 26, lh=1.4, extra=1400)
o.append(ed.html())
o.append(ed.ringw(1, 0, "const addButton = document.querySelector(", '"#ad"', RED))
o.append(tag(ed.end(0) + 30, ed.cy(0), "index.html에는 id=\"add\"", RED, 1, 26))
cn = con(96, ed.top + ed.h + 30, 1728, crows("enull"), 26)
o.append(addattr(cn.html(), rise(2)))
o.append(tag(96, cn.top + cn.h + 36, "못 찾은 querySelector는 null을 돌려줘요(74). null에는 addEventListener가 없어요", SUB, 3, 28, lead=False))
o.append(tag(96, cn.top + cn.h + 86, "script를 head에 둬도 같은 오류가 나요. 태그가 아직 없을 때 찾았기 때문이에요", GRAY, 3, 26, lead=False))
o.append(caption("reading 뒤의 이름을 보고, 그 점 앞의 변수를 거슬러 올라가 확인해요.", 950, 4))
W("enull", o, "아이디를 add 대신 ad로 잘못 적었어요. 74에서 배운 것처럼 querySelector는 맞는 태그를 못 찾으면 null을 돌려줘요. 오류는 그다음 줄에서 나요. null에서 addEventListener를 꺼내려다 Cannot read properties of null이라는 TypeError가 나고, 거기서 프로그램이 멈춰요. reading 뒤 괄호 안의 이름이 꺼내려던 것이에요. 오른쪽 main.js:5가 5번 줄이라는 뜻이에요. 그 줄의 점 앞에 있는 addButton이 왜 null인지 위로 올라가 찾아요. script 태그를 head에 둔 경우도 같은 오류가 나요. 74의 오류 장을 다시 봐요." + SHOT + PRET)

o = [sec("ename")] + head(P6, "이벤트 이름이 틀려도 오류 없이 아무 일도 안 일어나요")
ed = jed("ename", 96, 200, 30)
o.append(ed.html())
o.append(ed.ringw(1, 4, "addButton.addEventListener(", '"onclick"', RED))
br = Br(1180, 200, 644, [("ename/c3", "")], cw=340, ch=150, attrs=rise(2))
o.append(br.html())
o.append(tag(1180, br.y + br.h + 40, "세 번 눌렀는데 0잔, Console도 조용해요", RED, 2, 26, lead=False, w=644))
NM = [('"click"', True), ('"onclick"', False), ('"Click"', False), ('"clik"', False)]
for k, (n_, ok) in enumerate(NM):
    x = 96 + k * 300
    o.append(f'<div{rise(3)}{DELAY(k * 70)} style="position:absolute;left:{x}px;top:{ed.top + ed.h + 60}px;width:270px;height:96px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {GR if ok else RED};display:flex;align-items:center;justify-content:center;gap:14px">'
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{GR if ok else RED}", e(n_)) + p(f"font-size:30px;font-weight:900;color:{GR if ok else RED}", "✓" if ok else "✕") + '</div>')
o.append(tag(96, ed.top + ed.h + 210, "on은 붙이지 않아요. 모두 소문자이고, 철자가 하나만 달라도 다른 이름이에요", SUB, 3, 26, lead=False, w=1100))
o.append(caption("브라우저는 모르는 이름도 그냥 받아 둬요. 그런 일이 안 생길 뿐이라 오류가 없어요.", 950, 4))
W("ename", o, "이벤트 이름을 onclick으로 적었어요. 옛 코드의 onclick 속성과 헷갈린 거예요. addEventListener에 적는 이름에는 on을 붙이지 않아요. 대문자 Click이나 철자가 틀린 clik도 마찬가지예요. 이런 이름은 오류가 나지 않아요. 브라우저는 그런 이름의 이벤트가 나면 부르겠다고 받아 두지만, 그런 이벤트가 생기지 않으니 함수가 영영 불리지 않아요. 눌러도 아무 일이 없고 Console도 조용하면 이벤트 이름 철자부터 봐요." + SHOT + PRET)

o = [sec("eprevent")] + head(P6, "preventdefault 오타: 페이지가 넘어가며 오류가 지워져요")
ed = jed("eprevent", 96, 200, 26, lh=1.4)
o.append(ed.html())
o.append(ed.ringw(1, 4, "  event.", "preventdefault", RED))
o.append(tag(96, ed.top + ed.h + 46, "D는 대문자: preventDefault", GR, 1, 28, lead=False))
cn = con(96, ed.top + ed.h + 96, 1100, crows("eprevent"), 24, row_attrs={0: rise(2)})
o.append(cn.html())
o.append(f'<div{fade(3)} style="position:absolute;left:{cn.left}px;top:{cn.top + CON_TAB}px;width:{cn.w}px;height:{cn.h - CON_TAB}px;background:#FFFFFF;border-radius:0 0 14px 14px"></div>')
o.append(tag(cn.left + 60, cn.top + CON_TAB + 40, "0.1초 만에 사라져요", RED, 3, 26, lead=False))
br = Br(1240, 200, 584, [("eprevent/after", rise(3))], cw=360, ch=150)
o.append(br.html())
o.append(tag(1240, br.y + br.h + 40, "막지 못해서 ?menu=모카&qty=2로 넘어갔어요", RED, 3, 24, lead=False, w=584))
o.append(f'<div{rise(4)} style="position:absolute;left:1240px;top:{br.y + br.h + 140}px;width:584px;box-sizing:border-box;padding:22px 26px;border-radius:14px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:18px">'
         + f'<div style="width:28px;height:28px;flex:none;border-radius:6px;background:#1A73E8;display:flex;align-items:center;justify-content:center;color:#FFFFFF;font-size:22px;font-weight:900">✓</div>'
         + p(f"font-size:26px;line-height:1.45;color:{INK};word-break:keep-all", "Console 톱니바퀴 → <b>Preserve log</b>를 켜면 넘어가도 줄이 남아요") + '</div>')
o.append(caption("함수가 오류로 멈춰도 원래 하던 일은 해요. 막는 줄이 실행되지 않았으니까요.", 950, 5))
W("eprevent", o, "preventDefault의 D를 소문자로 적었어요. 그런 함수는 없어서 TypeError가 나고 함수가 거기서 멈춰요. 문제는 막는 줄이 실행되지 못했다는 거예요. 그래서 브라우저는 원래 하던 대로 페이지를 옮겨요. 오류 줄은 찍히자마자 페이지가 새로 열리며 Console과 함께 지워져요. 눈으로는 그냥 페이지가 새로 열린 것처럼 보여요. 이럴 땐 Console 오른쪽 위 톱니바퀴를 눌러 Preserve log를 켜요. 페이지를 옮겨도 Console 줄이 남아서 오류를 읽을 수 있어요." + SHOT + PRET)

o = [sec("estring")] + head(P6, "칸의 value는 늘 글자라서, 1 + \"2\"가 12가 돼요")
ed = jed("estring", 96, 200, 25, lh=1.45)
o.append(ed.html())
o.append(ed.under(1, 6, "  count = count + ", "moreInput.value", RED, 5))
br = Br(1140, 200, 684, [("estring/load", ""), ("estring/c1", fade(2))], cw=380, ch=150)
o.append(br.html())
bx, by = br.at("estring", "더 담기")
o.append(cursor(2, bx, by))
o.append(cursor_off(3))
cn = con(1140, br.y + br.h + 24, 684, crows("estring"), 26, row_attrs={0: rise(2)})
o.append(cn.html())
FX = jed("estringfix", 96, ed.top + ed.h + 40, 25, a=7, b=7, attrs=rise(3))
o.append(FX.html())
o.append(FX.under(3, 0, "  count = count + ", "Number(moreInput.value)", GR, 5))
cn2 = con(1140, cn.top + cn.h + 24, 684, crows("estringfix"), 26)
o.append(addattr(cn2.html(), rise(3)))
o.append(tag(cn2.left + 400, cn2.cy(0), "고친 뒤: 3잔", GR, 3, 24, lead=False))
o.append(caption("숫자 칸(type=\"number\")이어도 value는 글자예요. 67의 Number()로 바꿔서 더해요.", 950, 4))
W("estring", o, "1잔이 있을 때 2잔을 더 담았더니 3잔이 아니라 12잔이 나왔어요. input 칸의 value는 숫자 칸이어도 늘 글자예요. Console에 typeof를 찍으면 string이에요. 67에서 숫자와 글자를 더하면 글자로 이어 붙인다고 배웠어요. 그래서 1과 글자 2가 이어져 12가 돼요. 오류가 없어서 알아채기 어려워요. 67의 Number로 글자를 숫자로 바꾼 뒤 더하면 3이 돼요. Console에서 12는 검은 글자, 3은 파란 숫자로 보이는 차이도 단서예요." + SHOT + PRET)

# =====================================================================================================================
# Part 7: real situations
# =====================================================================================================================
o = [sec("xcart")] + head(P7, "담기와 빼기가 되는 장바구니 합계")
ed = jed("xcart", 96, 196, 21, a=7, lh=1.42)
o.append(ed.html())
o.append(p(f"position:absolute;left:{ed.left + 20}px;top:{ed.top + ed.h + 16}px;font-size:22px;color:{GRAY}", "1~6번 줄은 74와 같은 menus 배열이에요"))
br = Br(1290, 196, 534, [("xcart/three", ""), ("xcart/undo", fade(5))], cw=300, ch=200)
o.append(br.html())
ux, uy = br.at("xcart", "마지막 빼기")
o.append(cursor(5, ux, uy))
o.append(cursor_off(6))
o.append(ed.lsp(1, 13, 1, bar=TGC))
o.append(ed.lsp(2, 6, 1, bar=GR))
o.append(ed.lsp(3, 4, 6, bar=FNC))
o.append(ed.lsp(4, 19, 4, bar=RED))
o.append(lspot_off(6))
LB = [(1, "누른 버튼 글자로 71의 find", TGC), (2, "71의 reduce로 합계", GR), (3, "화면 다시 그리기는 함수 하나로", FNC), (4, "70의 pop으로 마지막 빼기", RED)]
for k, (o_, t_, c_) in enumerate(LB):
    o.append(tag(1290, br.y + br.h + 50 + k * 70, t_, c_, o_, 26, lead=False, w=534))
o.append(tag(1290, br.y + br.h + 330, "14800원에서 빼기를 누르면 10000원", RED, 5, 24, lead=False, w=534))
W("xcart", o, "메뉴 버튼으로 담고, 마지막 빼기로 빼는 장바구니예요. 메뉴 데이터는 74와 같은 menus 배열이에요. 담기 버튼 셋은 class가 add라서 querySelectorAll과 for...of로 같은 함수를 붙였어요. 함수 안에서는 누른 버튼의 글자로 71의 find를 써서 menus에서 그 메뉴 객체를 찾아 cart에 push해요. 화면을 다시 그리는 일은 render 함수 하나에 모았어요. 이름은 map과 join으로, 합계는 71의 reduce로 구해요. 빼기 버튼은 70의 pop으로 마지막 메뉴를 빼고 render를 불러요. 아메리카노, 모카, 녹차를 담으면 14800원, 빼기를 누르면 10000원이에요." + SHOT + PRET, ("p7", "실제 상황"))

o = [sec("xorder")] + head(P7, "58 주문서를 페이지 이동 없이 받아 목록에 쌓아요")
ed = jed("xorder", 96, 196, 23, a=7, lh=1.45)
o.append(ed.html())
o.append(p(f"position:absolute;left:{ed.left + 20}px;top:{ed.top + ed.h + 16}px;font-size:22px;color:{GRAY}", "1~6번 줄은 74와 같은 menus 배열이에요"))
br = Br(1220, 196, 604, [("xorder/one", ""), ("xorder/two", fade(4))], cw=360, ch=230)
o.append(br.html())
o.append(ed.lsp(1, 7, 1, bar=FNC))
o.append(ed.lsp(2, 9, 1, bar=RED))
o.append(ed.lsp(3, 10, 3, bar=GR))
o.append(lspot_off(5))
LB = [(1, "4파트의 preventDefault", FNC), (2, "6파트의 Number()", RED), (3, "74의 createElement와 append", GR), (4, "녹차 1잔을 더 보내면 한 줄 더", INK)]
for k, (o_, t_, c_) in enumerate(LB):
    o.append(tag(1220, br.y + br.h + 50 + k * 70, t_, c_, o_, 26, lead=False, w=604))
W("xorder", o, "4파트의 주문서를 완성해요. submit 함수 첫 줄에서 preventDefault로 페이지 이동을 막아요. 고른 메뉴 이름으로 menus에서 메뉴 객체를 찾고, 잔 수는 Number로 숫자로 바꿔요. 6파트에서 본 12잔 함정을 피하는 거예요. 74의 createElement로 li를 만들어 메뉴, 잔 수, 금액을 적고 append로 ol 끝에 붙여요. 그래서 주문할 때마다 목록이 한 줄씩 쌓여요. 모카 2잔, 녹차 1잔을 차례로 보냈어요. 주소는 끝까지 그대로예요." + SHOT + PRET)

o = [sec("xsearch")] + head(P7, "검색 칸에 칠 때마다 메뉴를 걸러 보여 줘요")
ed = jed("xsearch", 96, 196, 22, a=7, lh=1.34)
o.append(ed.html())
o.append(p(f"position:absolute;left:{ed.left + 20}px;top:{ed.top + ed.h + 16}px;font-size:22px;color:{GRAY}", "1~6번 줄은 74와 같은 menus 배열이에요"))
br = Br(1260, 196, 564, [("xsearch/load", ""), ("xsearch/ra", fade(3)), ("xsearch/ka", fade(4))], cw=320, ch=250)
o.append(br.html())
o.append(ed.lsp(1, 5, 1, bar=GRAY))
o.append(ed.lsp(2, 17, 4, bar=EVC))
o.append(ed.lsp(3, 22, 1, bar=GR))
o.append(lspot_off(5))
LB = [(1, '목록 비우기: textContent = ""', GRAY), (2, "칠 때마다 70의 filter와 66의 includes", EVC), (3, "열 때 한 번은 메뉴 넷 모두", GR), (4, "라떼는 74의 .soldout으로 줄 긋기", PUR)]
for k, (o_, t_, c_) in enumerate(LB):
    o.append(tag(1260, br.y + br.h + 50 + k * 70, t_, c_, o_, 26, lead=False, w=564))
W("xsearch", o, "검색 칸에 글자를 칠 때마다 메뉴판을 걸러 보여 줘요. show 함수는 받은 메뉴 배열로 목록을 그려요. 먼저 ul의 textContent를 빈 글자로 바꿔 안의 li를 모두 지우고, 74처럼 li를 만들어 붙여요. 품절이면 74의 soldout class를 붙여 줄을 그어요. 검색 칸에는 input 이벤트를 붙였어요. 칠 때마다 value를 꺼내 70의 filter와 66의 includes로 이름에 그 글자가 든 메뉴만 골라 show에 넘겨요. 페이지를 열 때는 맨 아래 줄이 한 번 실행돼서 메뉴 넷이 다 보여요. 라를 치면 라떼, 카를 치면 아메리카노와 모카가 남아요." + SHOT + PRET)

# =====================================================================================================================
# end
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("눌러도 아무 일이 없어요", "이벤트 이름 오타 (onclick, Click)", '"click" "input" "submit" 소문자로'),
      ("열자마자 한 번 실행되고 끝나요", "함수 이름 뒤에 괄호를 붙였어요", "addEventListener(\"click\", addOne)"),
      ("Cannot read properties of null", "querySelector가 못 찾았어요", "id 철자, script가 body 맨 끝인지"),
      ("페이지가 새로 열리고 값이 사라져요", "submit에 preventDefault가 없어요", "함수 첫 줄에 event.preventDefault()"),
      ("오류가 보였다가 사라져요", "페이지가 넘어가며 Console이 지워져요", "Console 톱니바퀴 → Preserve log"),
      ("1 + 2가 12가 돼요", "칸의 value는 늘 글자예요", "Number(칸.value)"),
      ("늘 1잔이에요", "count를 함수 안에서 만들었어요", "let count = 0을 함수 밖으로"),
      ("빈칸인데 주문이 받아져요", "버튼 click에 걸었어요", "form의 submit에 걸고 required")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:740px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1290px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = not re.search("[가-힣]", a)
    rows_.append(f'<div style="height:86px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:644px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{26 if mono_a else 28}px;font-weight:700;color:{RED};word-break:keep-all", e(a))
                 + p(f"width:550px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB};word-break:keep-all", e(b))
                 + p(f"flex:1;font-family:{SANS if re.search("[가-힣]", c) else MONO};font-size:{26 if re.search("[가-힣]", c) else 24}px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 눌러도 아무 일이 없으면 이벤트 이름 철자부터 봐요. 열자마자 한 번 실행되고 끝나면 함수 이름 뒤에 괄호가 있는지 봐요. Cannot read properties of null은 querySelector가 태그를 못 찾은 거예요. 페이지가 새로 열리면 preventDefault를 빼먹은 거예요. 오류가 보였다 사라지면 Preserve log를 켜요. 숫자 더하기가 이상하면 value를 Number로 바꿔요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("누를 때 할 일을 맡기기", "addEventListener", 'button.addEventListener("click", () => { … });', FNC),
      ("함수 이름으로 맡기기", "괄호 없이 이름만", 'button.addEventListener("click", addOne);', FNC),
      ("무엇이 눌렸는지 알기", "event.target", "(event) => event.target.textContent", TGC),
      ("여러 버튼에 한 번에", "querySelectorAll", 'for (const b of document.querySelectorAll(".menu"))', TGC),
      ("칸에 칠 때마다", '"input"과 value', "nickInput.value", EVC),
      ("페이지 이동 없이 주문서 받기", '"submit"과 preventDefault', "event.preventDefault();", EVC)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:560px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:440px;font-size:28px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:23px;color:{SUB};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:110px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{JSC};white-space:nowrap", "다음 챕터")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "76 예외 처리: 오늘 본 TypeError 같은 오류를 try와 catch로 잡아서 프로그램이 멈추지 않게 해요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 누를 때 할 일은 addEventListener로 맡겨요. 함수 이름으로 맡길 땐 괄호를 빼요. 무엇이 눌렸는지는 event.target, 여러 버튼은 querySelectorAll과 for...of예요. 칸에 칠 때마다는 input 이벤트와 value, 주문서는 submit과 preventDefault예요. 다음 76에서는 오늘 여러 번 본 TypeError 같은 오류를 try와 catch로 잡아서, 오류가 나도 프로그램이 멈추지 않게 하는 법을 배워요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "이벤트에서 자주 쓰는 줄")
CA = [("맡기기", 'el.addEventListener("click", () => { … });'), ("이름으로", 'el.addEventListener("click", addOne);'), ("이벤트 객체", "(event) => { … }"),
      ("무슨 일", "event.type"), ("어디서", "event.target"), ("여러 개 찾기", 'document.querySelectorAll(".menu")'), ("하나씩 붙이기", "for (const b of buttons) { … }")]
CB = [("칸의 글자", "input.value"), ("숫자로", "Number(input.value)"), ("칠 때마다", 'input.addEventListener("input", …)'), ("보낼 때", 'form.addEventListener("submit", …)'),
      ("이동 막기", "event.preventDefault();"), ("목록 비우기", 'list.textContent = "";'), ("오류 남기기", "Console 톱니바퀴 → Preserve log")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:200px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 262 + k * 86
        mono = b[0].isascii()
        body = (jsyn(b).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99")) if mono else e(b)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:86px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:200px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO if mono else SANS};font-size:23px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "click과 event", FNC, CA)
o += sheet(984, "input과 submit", EVC, CB)
W("cheatsheet", o, "이벤트에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 click과 이벤트 객체, 오른쪽은 input과 submit이에요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요.")

# ---------- order and toc ----------
PARTS = [("Activity", FNC, "누르면 실행하기", "why", "lab"), ("Star", GR, "클릭으로 화면 바꾸기", "counter", "named"), ("Key", TGC, "이벤트 객체와 target", "eventobj", "target"),
         ("Database", EVC, "입력과 보내기", "input", "three"), ("Archive", BL, "앞에서 배운 것과 비교", "onclick", "compare"), ("Warning", RED, "오류와 함정", "eparen", "estring"),
         ("Star", OR, "실제 상황", "xcart", "xsearch")]
want = ["cover", "toc", "why", "setup", "big", "smallest", "read", "order", "lab",
        "counter", "minus", "named", "eventobj", "target",
        "input", "submitwhy", "prevent", "required", "three",
        "onclick", "compare",
        "eparen", "enull", "ename", "eprevent", "estring",
        "xcart", "xorder", "xsearch",
        "trouble", "recap", "cheatsheet"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(PARTS):
    x, y = 96 + (i // 4) * 884, 220 + (i % 4) * 160
    rng = f"{page.get(a, 0)}–{page.get(b, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:140px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:64px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:48px;height:48px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:38px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:{96 + 884}px;top:{220 + 3 * 160 + 50}px;font-size:28px;color:{SUB}">{page.get("setup", 0)}쪽은 실습 준비, {page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때와 정리예요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 누르면 실행되는 함수를 맡기는 법과 실행 순서를 봐요. 2파트는 잔 수 카운터를 완성하고, 3파트는 브라우저가 넣어 주는 이벤트 객체와 event.target이에요. 4파트는 칸에 치는 input과 주문서를 보내는 submit, preventDefault예요. 5파트에서 HTML의 onclick, 69의 setTimeout, 58의 form과 비교하고, 6파트는 자주 나는 실수, 7파트는 장바구니, 주문서, 메뉴 검색이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T09:00:00Z"}, "lists": "js", "title": "JS 10: 이벤트로 버튼에 반응하기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
