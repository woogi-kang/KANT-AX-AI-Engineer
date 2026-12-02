"""Generates every slide of the JS operators and conditions deck (67) and slides/deck.json.

Story: chapter 66 set up ~/js-basics (main.js, opened in VS Code, run with `node main.js` in the VS Code terminal; short
expressions typed after the > of Node's REPL) and the values of JS. The cafe's order total gets the group discount even
for one cup: the code has no condition. Part 1: the problem, where operators and conditions sit (value, comparison, true
or false, a fork), the smallest if. Part 2: arithmetic in the REPL, += and ++, "1" + 1 against Python's TypeError,
Number() and String(). Part 3: comparisons with lowercase true and false, === against ==, && || ! next to and or not,
truthy and falsy (an empty array is true). Part 4: if and else beside Python 17, else if, the ternary beside Python's
one-line if, switch with break and default, the same switch as else if, a missing break, two cases on one block, the
Python and JS table. Part 5: = inside if, Python's 9 <= hour < 18, "10" > "9", three Python habits and how to read a Node
error, switch comparing with ===. Part 6: an order total, opening hours, form text to a number. Then trouble, recap and
a cheat sheet.

Every terminal line is real: tools/demo_node.js runs each main.js as `node main.js` (Node.js 22.23.5) in a pseudo
terminal so the colors are Node's own (numbers and true yellow, REPL strings green, undefined gray), and feeds each REPL
expression to Node's REPL (tools/out/node.json). The VS Code terminal panel is drawn (Dark Modern), and the notes say so.
A Node error's `at ...` stack lines are folded into one gray row, and the notes say so. Python lines were run with
python3 3.13.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the editor, the terminal or the Python table; the rest small (framing.md 1)
2. terms are labelled beside the code line with leader tags, not in cards (annotations.md, a leader explains one value)
3. say it once: the notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the editor and the terminal run down to the caption line (craft.md, Restraint; framing.md 4)
5. values move instead of swapping: the quantity 12 becomes 1 and the total follows; the order total counts up
   (motion.md, Changing text and values)
6. a comparison changes one thing (teaching.md, Making a comparison): the same switch with and without break, the
   same if in Python and JS
7. one color per meaning on every slide: true green, false red, terminal values in Node's colors
   (craft.md, Color and looks)
8. real chrome only where it helps: VS Code dark editor (54's look) and its TERMINAL panel (craft.md, Chrome)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""

import json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
NODE = json.load(open(os.path.join(HERE, "out", "node.json")))
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG = "#A23B72"
JSC = "#A67C00"   # JS chapters' eyebrow color (same as 66 and 70)
TRUE_C, FALSE_C = GR, RED
TRUE_BG, FALSE_BG = "#E6F4EC", "#F8E6E6"
CONN = " 터미널 줄은 main.js를 실제 Node.js 22로 실행한 출력 그대로이고, VS Code 터미널 창은 그 출력을 옮겨 그린 그림이에요."
CONR = " 꺾쇠 뒤의 결과는 실제 Node.js 22 REPL에 같은 식을 넣어 받은 값이고, 터미널 창은 옮겨 그린 그림이에요."
PYN = " 파이썬 결과는 python3로 실제로 실행한 출력이에요."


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


def caption(text, top=962, order=None, left=96, w=1560):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:{left}px;top:{top}px;width:{w}px;font-size:32px;font-weight:700;line-height:1.4;color:{INK};word-break:keep-all", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def tw(s, fs):
    """Rendered width of a code string: Hangul about one em, the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (0.98 if '가' <= ch <= '힣' else 0.6) for ch in s)


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, mono=False, delay=None):
    """A leader label '← text' centred on y. No box."""
    at = (fade(order) if order else "") + (DELAY(delay) if delay else "")
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.72:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def note(x, y, w, text, color=SUB, size=28, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


def chip(text, color, bg, fs=28, attrs="", mono=True, extra=""):
    return p(f"display:inline-block;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.3;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:nowrap;{extra}", e(text), attrs)


def achip(x, y, text, color, bg, fs=28, attrs="", mono=True):
    return chip(text, color, bg, fs, attrs, mono, f"position:absolute;left:{x:.0f}px;top:{y:.0f}px")


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def arrow(w=60, color="#C9CED8", attrs="", style=""):
    return f'<x-shape{attrs} kind="arrow-right" style="width:{w}px;height:30px;flex:none;background:{color};{style}"></x-shape>'


def tint(order, x, y, w, h, color, alpha=0.20, attrs=""):
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = fade(order) if order else ""
    return f'<div{at}{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},{alpha})"></div>'


def label(x, y, text, color, size=26, attrs="", w=None, mono=False, weight=700):
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:{weight};line-height:1.4;color:{color}", e(text), attrs)


# ---------- JS in the VS Code editor (54's Dark Modern colors) ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
JS = {"kw": "#569CD6", "ctl": "#C586C0", "str": "#CE9178", "num": "#B5CEA8", "com": "#6A9955", "var": "#9CDCFE", "fn": "#DCDCAA", "cls": "#4EC9B0", "op": "#D4D4D4", "lit": "#569CD6", "err": "#F48771"}
KW = {"const", "let", "var", "typeof"}
CTL = {"if", "else", "switch", "case", "break", "default", "return"}
LIT = {"true", "false", "null", "undefined", "NaN"}
PYKW = {"if", "else", "elif", "and", "or", "not", "print", "True", "False", "None", "bool"}
JS_TOK = re.compile(r'(//.*$|"[^"]*"|\'[^\']*\'|\b\d+(?:\.\d+)?\b|[A-Za-z_$가-힣][A-Za-z0-9_$가-힣]*|\s+|.)')


def jsyn(line, dark=True):
    out = []
    toks = JS_TOK.findall(line)
    for k, t in enumerate(toks):
        if t.startswith("//"):
            c = JS["com"] if dark else "#008000"
        elif t[0] in "\"'":
            c = JS["str"] if dark else "#A31515"
        elif re.match(r"\d", t):
            c = JS["num"] if dark else "#098658"
        elif t in KW:
            c = JS["kw"] if dark else "#0000FF"
        elif t in CTL:
            c = JS["ctl"] if dark else "#AF00DB"
        elif t in LIT:
            c = JS["lit"] if dark else "#0000FF"
        elif t in ("console", "Number", "String", "Boolean"):
            c = JS["cls"] if dark else "#267F99"
        elif re.match(r"[A-Za-z_$가-힣]", t):
            nxt = next((x for x in toks[k + 1:] if not x.isspace()), "")
            c = (JS["fn"] if dark else "#795E26") if nxt == "(" and toks[k - 1:k] == ["."] else (JS["var"] if dark else "#001080")
            if t in ("True", "elif", "qty") and False:
                c = JS["err"]
        elif t.isspace():
            out.append(t.replace(" ", "&#160;"))
            continue
        else:
            c = JS["op"] if dark else "#000000"
        out.append(f'<span style="color:{c}">{e(t)}</span>')
    return "".join(out)


PY_TOK = re.compile(r'(#.*$|"[^"]*"|\'[^\']*\'|\b\d+(?:\.\d+)?\b|//|\*\*|[A-Za-z_가-힣][A-Za-z0-9_가-힣]*|\s+|.)')


def pysyn(line):
    out = []
    for t in PY_TOK.findall(line):
        if t.startswith("#"):
            out.append(f'<span style="color:#008000">{e(t).replace(" ", "&#160;")}</span>')
            continue
        if t[0] in "\"'":
            c = "#A31515"
        elif re.match(r"\d", t):
            c = "#098658"
        elif t in ("if", "else", "elif"):
            c = "#AF00DB"
        elif t in ("and", "or", "not", "True", "False", "None"):
            c = "#0000FF"
        elif t in ("print", "bool"):
            c = "#795E26"
        elif t.isspace():
            out.append(t.replace(" ", "&#160;"))
            continue
        elif re.match(r"[A-Za-z_가-힣]", t):
            c = "#001080"
        else:
            c = "#1D2330"
        out.append(f'<span style="color:{c}">{e(t)}</span>')
    return "".join(out)


class Ed:
    """An editor box; remembers its geometry so overlays can be placed on line i (0-based)."""
    def __init__(self, left, top, w, lines, fname="main.js", fs=26, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", spans=None, ln0=0):
        self.left, self.top, self.w, self.lines, self.fs, self.lh = left, top, w, lines, fs, lh
        self.gut = int(fs * 0.6 * len(str(len(lines) + ln0)) + 44)
        self.h = h or int(54 + 36 + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder = tid, attrs, fname, folder
        self.spans = spans or {}
        self.ln0 = ln0

    def ly(self, i):
        return self.top + 54 + 18 + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, prefix):
        return self.left + self.gut + tw(prefix, self.fs)

    def band(self, i, n=1):
        return (self.left + self.gut - 8, self.ly(i), self.w - self.gut, n * self.fs * self.lh)

    def end(self, i):
        return self.cx(i, self.lines[i])

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lh = self.fs * self.lh
        rows = []
        for k, l in enumerate(self.lines):
            body = self.spans.get(k) or (jsyn(l) if self.fname.endswith(".js") else (htmlsyn(l) if self.fname.endswith(".html") else e(l))) or "&#160;"
            rows.append(f'<div style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(k + 1 + self.ln0))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{JS['op']}", body) + '</div>')
        icon = ("JS", "#E8C33F") if self.fname.endswith(".js") else ("&lt;/&gt;", "#E8590C")
        tab = (f'<div style="height:54px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
               f'<div style="height:46px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:{icon[1]}", icon[0])
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + '<div style="padding:18px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


def htmlsyn(line):
    out = []
    for chunk in re.split(r"(<[^>]*>)", line):
        if not chunk:
            continue
        if chunk.startswith("<"):
            m = re.match(r"<(/?)([!a-zA-Z0-9]+)(.*?)(/?)>$", chunk, re.S)
            if not m:
                out.append(e(chunk))
                continue
            sl, name, rest, end = m.groups()
            out.append(f'<span style="color:#808080">&lt;{sl}</span><span style="color:#569CD6">{e(name)}</span>')
            for a in re.split(r'(\s+|[a-zA-Z-]+="[^"]*"|[a-zA-Z-]+)', rest):
                if not a:
                    continue
                am = re.match(r'([a-zA-Z-]+)="([^"]*)"$', a)
                if am:
                    out.append(f'<span style="color:#9CDCFE">{am.group(1)}</span><span style="color:#CCCCCC">=</span><span style="color:#CE9178">"{e(am.group(2))}"</span>')
                elif a.strip():
                    out.append(f'<span style="color:#9CDCFE">{e(a)}</span>')
                else:
                    out.append(a.replace(" ", "&#160;"))
            out.append(f'<span style="color:#808080">{end}&gt;</span>')
        else:
            out.append(f'<span style="color:#CCCCCC">{e(chunk).replace(" ", "&#160;")}</span>')
    return "".join(out)


def code(cid):
    return NODE["files"][cid]["code"].split("\n")


# light-slide value colors (tables outside the terminal)
DT = {"str": "#A33131", "num": "#2459C9", "ink": "#1F1F1F"}


# ---------- VS Code terminal panel (Dark Modern, 54's editor look) ----------
TM = {"bg": "#181818", "fg": "#CCCCCC", "yellow": "#E5E510", "green": "#23D18B", "gray": "#8C8C8C", "red": "#F14C4C",
      "cyan": "#29B8DB", "magenta": "#D670D6", "line": "#2B2B2B", "tab": "#9D9D9D", "accent": "#0078D4", "prompt": "#4FC1FF"}
NODEV = NODE["node"]


def segline(sg):
    out = []
    for t, c in sg:
        col = TM.get(c, TM["fg"]) if c else TM["fg"]
        out.append(f'<span style="color:{col}">{e(t).replace(" ", "&#160;")}</span>')
    return "".join(out) or "&#160;"


class Con:
    """A VS Code TERMINAL panel. rows: ('seg', segments) | ('in', expr) | ('fold', text).
    cmd: the command typed first (`node main.js`), drawn as an extra row before row 0, so row numbers stay the same.
    repl: the panel shows Node's REPL (`node` with no file), prompt `>`."""
    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", prompt=True, row_attrs=None, tabs=True, rh=None, cmd=None, repl=False):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.rh = rh or int(fs * 1.3 + 14)
        self.hb = 48 if tabs else 0
        self.tabs, self.prompt, self.cmd, self.repl = tabs, prompt, cmd, repl
        self.pre = 1 if cmd else 0
        n = len(rows) + self.pre + (1 if prompt else 0)
        self.h = h or (self.hb + 10 + n * self.rh + 10)
        self.tid, self.attrs, self.row_attrs = tid, attrs, row_attrs or {}

    def ry(self, i):
        return self.top + self.hb + 10 + (i + self.pre) * self.rh

    def rcy(self, i):
        return self.ry(i) + self.rh / 2

    def tx(self):
        return self.left + 24

    def txi(self):
        return self.left + 24 + tw("> ", self.fs)

    def _ps(self):
        return f'<span style="color:{TM["prompt"]}">~/js-basics</span><span style="color:{TM["fg"]}">&#160;$&#160;</span>'

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        fs = self.fs
        out = []
        rows = ([("cmd",)] if self.cmd else []) + list(self.rows) + ([("prompt",)] if self.prompt else [])
        cur = f'<span style="display:inline-block;width:{fs * 0.55:.0f}px;height:{fs * 1.1:.0f}px;background:{TM["fg"]};vertical-align:middle"></span>'
        for i, r in enumerate(rows):
            ra = self.row_attrs.get(i - self.pre, "") if r[0] not in ("cmd",) else ""
            kind = r[0]
            if kind == "cmd":
                body = self._ps() + f'<span style="color:{TM["fg"]}">{e(self.cmd)}</span>'
            elif kind == "seg":
                body = segline(r[1])
            elif kind == "in":
                body = f'<span style="color:{TM["fg"]}">&gt;&#160;{e(r[1]).replace(" ", "&#160;")}</span>'
            elif kind == "fold":
                body = f'<span style="color:{TM["gray"]};font-family:{SANS};font-size:{fs * 0.8:.0f}px">{e(r[1])}</span>'
            elif kind == "prompt":
                body = (f'<span style="color:{TM["fg"]}">&gt;&#160;</span>' if self.repl else self._ps()) + cur
            out.append(f'<div{ra} style="height:{self.rh}px;display:flex;flex-direction:row;align-items:center;padding:0 24px">'
                       + p(f"flex:1;font-family:{MONO};font-size:{fs}px;line-height:1.3;white-space:pre;color:{TM['fg']};overflow:hidden", body) + '</div>')
        tabs = ""
        if self.tabs:
            t = lambda s, on=False: p(f"font-family:{SANS};font-size:18px;letter-spacing:0.5px;color:{'#FFFFFF' if on else TM['tab']};line-height:{39 if on else 44}px;{'border-bottom:2px solid ' + TM['accent'] + ';' if on else ''}white-space:nowrap", s)
            right = p(f"margin-left:auto;font-family:{SANS};font-size:18px;color:{TM['tab']};line-height:44px;white-space:nowrap", "node" if self.repl else "bash")
            tabs = (f'<div style="height:{self.hb}px;flex:none;display:flex;flex-direction:row;align-items:flex-end;gap:26px;padding:0 22px;border-bottom:1px solid {TM["line"]}">'
                    + t("PROBLEMS") + t("OUTPUT") + t("DEBUG CONSOLE") + t("TERMINAL", True) + right + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{TM["bg"]};border:1px solid #2B2B2B;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 18px 40px rgba(29,35,48,0.12)">'
                + tabs + '<div style="padding:10px 0;display:flex;flex-direction:column">' + "".join(out) + '</div></div>')


def runrows(cid, fold=True):
    """Terminal lines of `node main.js`. A Node error's stack lines (`    at ...`) fold into one gray row."""
    rows, lines = [], NODE["files"][cid]["lines"]
    i = 0
    while i < len(lines):
        txt = "".join(t for t, _ in lines[i])
        if fold and txt.startswith("    at "):
            j = i
            while j < len(lines) and "".join(t for t, _ in lines[j]).startswith("    at "):
                j += 1
            rows.append(("fold", f"(at으로 시작하는 줄 {j - i}개 생략)"))
            i = j
            continue
        rows.append(("seg", lines[i]))
        i += 1
    return rows


def replrows(rid, idx=None):
    rows = []
    for k, r in enumerate(NODE["repl"][rid]):
        if idx is not None and k not in idx:
            continue
        rows.append(("in", r["expr"]))
        for l in r["out"]:
            rows.append(("seg", l))
    return rows


def rv(rid, expr):
    r = next(r for r in NODE["repl"][rid] if r["expr"] == expr)
    return "".join(t for t, _ in r["out"][0])


def logv(cid, i=0):
    return "".join(t for t, _ in NODE["files"][cid]["lines"][i])


# ---------- Python cell (light, like the notebook of 10) ----------
def pycell(left, top, w, lines, out=None, err=False, title="파이썬", fs=26, attrs="", tid=None, h=None):
    lh = fs * 1.5
    nout = sum(max(1, -(-int(tw(x, fs * 0.92)) // (w - 88))) for x in out) if out else 0
    oh = (nout * lh * 0.92 + 36) if out else 0
    hh = h or int(52 + 20 + len(lines) * lh + oh + 16)
    idt = f' id="{tid}"' if tid else ""
    rows = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;white-space:pre;color:#1D2330", pysyn(l) or "&#160;") for l in lines)
    o = ""
    if out:
        oc = "#C5221F" if err else "#1D2330"
        obg = "#FCEBEB" if err else "#F4F5F7"
        o = (f'<div style="margin-top:12px;padding:12px 20px;background:{obg};border-radius:8px">'
             + "".join(p(f"font-family:{MONO};font-size:{fs * 0.92:.0f}px;line-height:{lh * 0.92:.0f}px;white-space:pre-wrap;overflow-wrap:anywhere;color:{oc}", e(x)) for x in out) + '</div>')
    return (f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{hh}px;background:#FFFFFF;border:2px solid #D7DBE3;border-radius:14px;overflow:hidden">'
            + f'<div style="height:50px;display:flex;flex-direction:row;align-items:center;gap:12px;padding:0 22px;background:#EEF1F6;border-bottom:1px solid #D7DBE3">'
            + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:#3572A5", "Py") + p(f"font-family:{SANS};font-size:22px;color:{SUB}", e(title)) + '</div>'
            + f'<div style="padding:10px 22px">{rows}{o}</div></div>')


def fix(left, top, bad, good, order, size=30, w=None):
    ww = f"width:{w}px;" if w else ""
    return (f'<div{rise(order)} style="position:absolute;left:{left}px;top:{top}px;{ww}display:flex;flex-direction:row;align-items:center;gap:20px">'
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};background:{FALSE_BG};border-radius:10px;padding:6px 18px;white-space:pre", e(bad))
            + arrow(54, "#B4B9C3")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{GR};background:{TRUE_BG};border-radius:10px;padding:6px 18px;white-space:pre", e(good)) + '</div>')


def tf_chip(v, fs=28):
    return chip(v, TRUE_C if v == "true" else FALSE_C, TRUE_BG if v == "true" else FALSE_BG, fs)


# =====================================================================
# cover
# =====================================================================
o = [f'<section id="cover" data-transition="fade" style="background:#1D2330;color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
     p(f"font-size:28px;font-weight:700;color:#E8C33F;letter-spacing:2px", "풀스택 AI/AX 엔지니어 · 67"),
     f'<h1 id="cov-h1" data-build-in="slam order 1" style="font-size:96px;font-weight:900;line-height:1.4;color:#F6F5F1">연산과 조건</h1>',
     p(f"font-size:38px;line-height:1.45;color:#BFC6D4", "값을 계산하고 비교해서<br>주문마다 다른 길로 보내요")]
CL = ["const qty = 12;", "", "if (qty >= 10) {", "  total *= 0.9;", "} else {", "  total += 0;", "}"]
ed = Ed(1130, 210, 690, CL, fs=30, tid="cov-ed", attrs=rise(2))
o.append(ed.html())
o.append(f'<div{rise(3)} style="position:absolute;left:1130px;top:{ed.top + ed.h + 36}px;display:flex;flex-direction:row;gap:18px">'
         + chip("qty >= 10", "#1D2330", "#F6F5F1", 34) + chip("true", TRUE_C, TRUE_BG, 34) + '</div>')
o.append(f'<div data-build-in="shine order 4" data-target="cov-h1" style="position:absolute;left:0px;top:0px;width:1px;height:1px"></div>')
W("cover", o, "조건은 값을 비교해서 true와 false를 얻고, 그 결과로 다음에 실행할 코드를 고르는 일이에요. 66에서 값과 변수를 만들었어요. 오늘은 그 값으로 계산하고 비교해서 카페 주문마다 다른 금액을 내요. 파이썬 17에서 배운 if와 거의 같은데 괄호와 중괄호, 비교 연산자가 달라요.")

# =====================================================================
# setup
# =====================================================================
o = [sec("setup")] + head("준비", "main.js를 저장하고 터미널에서 node로 실행해요")
L = code("small12")
ed = Ed(96, 200, 960, L, fs=28, tid="ed-setup")
o.append(ed.html())
c = Con(96, ed.top + ed.h + 24, 960, runrows("small12"), fs=28, tid="con-setup", cmd="node main.js")
o.append(c.html())
o.append(box(3, c.tx() + tw("~/js-basics $ ", 28) - 8, c.ry(-1) + 5, tw("node main.js", 28) + 16, c.rh - 10, "#E8C33F", 4))
o.append(tint(4, c.left + 8, c.ry(0), c.w - 16, 2 * c.rh, GR, 0.25))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("main.js를 고치고 저장", "Windows Ctrl+S, Mac cmd+S"),
         ("터미널 열기", "Terminal > New Terminal"), ("node main.js 치기", "console.log 결과가 아래에 찍혀요")]
for i, (a, b) in enumerate(STEPS):
    y = 210 + i * 112
    o.append(f'<div{rise(2)}{DELAY(i * 90)} style="position:absolute;left:1110px;top:{y}px;width:714px;display:flex;flex-direction:row;gap:24px;align-items:flex-start">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">'
             + p(f"font-size:30px;font-weight:700;color:{INK};word-break:keep-all", e(a)) + p(f"font-size:24px;color:{SUB}", e(b)) + '</div></div>')
o.append(keys(3, 1182, 650, "Ctrl+`", 26))
o.append(label(1182 + 210, 660, "Mac은 control+`", SUB, 24, fade(3)))
o.append(label(1110, 740, "짧은 식은 node만 치고 > 뒤에 쳐요 (66)", SUB, 26, rise(5)))
rp = Con(1110, 790, 714, replrows("arith", [0]), fs=26, tid="con-setup-r", repl=True, prompt=False)
o.append(f'<div{rise(5)}>' + rp.html() + '</div>')
o.append(caption("고칠 때마다 저장하고 node main.js를 다시 쳐요.", 962, 4))
W("setup", o, "66에서 만든 js-basics 폴더와 main.js를 그대로 써요. VS Code에서 폴더를 열고 main.js를 고쳐 저장해요. Terminal 메뉴의 New Terminal을 누르면 아래쪽에 터미널이 열려요. 단축키는 Windows가 Ctrl과 백틱, Mac이 control과 백틱이에요. 터미널에 node main.js를 치면 console.log 결과가 그 아래에 찍혀요. 파일을 고치면 저장한 뒤 node main.js를 다시 쳐요. 7 + 2처럼 짧은 식은 터미널에 node만 쳐서 꺾쇠가 나오면 바로 쳐요. 66에서 본 것처럼 .exit를 치면 나와요." + CONN + CONR)

# =====================================================================
# why
# =====================================================================
o = [sec("why")] + head("왜 필요한가", "한 잔을 시켜도 단체 할인이 붙어요")
L = code("why12")
spans = {1: jsyn("const qty = ").replace("</span>", "</span>", 1) + f'<span id="why-qty" data-start="12" style="color:{JS["num"]}">1</span><span style="color:{JS["op"]}">;</span>'}
ed = Ed(96, 210, 1000, L, fs=30, tid="ed-why", spans=spans)
o.append(ed.html())
bx, by, bw, bh = ed.band(3)
o.append(tint(None, bx, by, bw, bh, OR, 0.18))
o.append(label(ed.left + 24, ed.top + ed.h + 18, "4번 줄: 수량과 상관없이 모든 주문에 0.9를 곱해요", OR, 28))
c = Con(1160, 210, 664, runrows("why1"), fs=30, tid="con-why", cmd="node main.js", prompt=False)
o.append(c.html().replace(">4050</span>", f' id="why-total" data-start="48600">4050</span>', 1))
o.append(text(2, "why-qty", "1"))
o.append(text(2, "why-total", "4050"))
o.append(box(3, c.tx() + tw("합계 ", 30) - 6, c.ry(0) + 6, tw("4050", 30) + 12, c.rh - 12, RED, 4))
TY = 640
o.append(f'<div style="position:absolute;left:96px;top:{TY}px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:3px solid {INK}">'
         + p(f"width:300px;font-size:28px;font-weight:700;color:{SUB}", "qty") + p(f"width:500px;font-size:28px;font-weight:700;color:{SUB}", "터미널 합계") + p(f"flex:1;font-size:28px;font-weight:700;color:{SUB}", "맞나요?") + '</div>')
for k, (q, tot, ok, col, od) in enumerate((("12", logv("why12"), "12잔이라 10% 빼는 게 맞아요", GR, 1), ("1", logv("why1"), "한 잔은 4500원이어야 해요", RED, 3))):
    o.append(f'<div{rise(od)} style="position:absolute;left:96px;top:{TY + 62 + k * 104}px;width:1728px;height:98px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;font-family:{MONO};font-size:32px;font-weight:700;color:{DT['num']}", q) + p(f"width:500px;font-family:{MONO};font-size:32px;color:{DT['ink']}", e(tot))
             + p(f"flex:1;font-size:30px;font-weight:700;color:{col}", e(ok)) + '</div>')
o.append(caption("10잔 이상일 때만 할인하려면 값을 비교하고 결과에 따라 갈라지는 코드가 필요해요.", 962, 4))
W("why", o, "조건이 없으면 모든 주문이 똑같이 계산돼요. 이 main.js는 가격에 수량을 곱한 뒤 0.9를 곱해 10%를 빼요. 12잔이면 48600원으로 맞아요. 그런데 수량을 1로 바꾸면 한 잔인데도 4050원이 찍혀요. 10잔 이상일 때만 할인하려면 수량을 10과 비교하고, 맞을 때만 할인하는 코드가 필요해요. 오늘 그 방법을 배워요." + CONN)

# =====================================================================
# big picture
# =====================================================================
o = [sec("bigpic")] + head("큰 그림", "값을 계산하고, 비교하고, 갈림길을 골라요")
NODES = [("값과 연산", "price * qty", "54000", BL, "2파트"), ("비교", "qty >= 10", "true", TEAL, "3파트"), ("갈림길", "if / switch", "할인할까?", PUR, "4파트")]
xs = [96, 700, 1304]
for i, (h, cde, val, col, part) in enumerate(NODES):
    x = xs[i]
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:{x}px;top:250px;width:520px;height:300px;background:#FFFFFF;border-radius:20px;border-top:10px solid {col};box-shadow:0 2px 0 #D9D6CE;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">'
             + p(f"font-size:36px;font-weight:900;color:{col}", e(h)) + chip(cde, INK, "#F1F2F5", 34)
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{TRUE_C if val == 'true' else INK}", e(val)) + '</div>')
    o.append(label(x + 20, 568, part, GRAY, 26, rise(1 + i)))
    if i < 2:
        o.append(f'<svg{WIPE(2 + i)} style="position:absolute;left:{x + 528}px;top:375px;width:68px;height:50px" viewBox="0 0 68 50"><path d="M4,25 H40" stroke="#B4B9C3" stroke-width="8" stroke-linecap="round"/><path d="M34,8 L64,25 L34,42 Z" fill="#B4B9C3"/></svg>')
# the fork
o.append('<svg' + WIPE(4) + ' style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible" viewBox="0 0 1920 1080"><path id="fork-a" d="M1564,560 C1564,660 1300,660 1300,740" fill="none" stroke="#1F8A4C" stroke-width="6"/><path id="fork-b" d="M1564,560 C1564,660 1824,660 1824,740" fill="none" stroke="#A33131" stroke-width="6" stroke-dasharray="4 12" stroke-linecap="round"/></svg>')
o.append(f'<div{rise(4)} style="position:absolute;left:1060px;top:760px;width:480px;height:120px;border-radius:16px;background:{TRUE_BG};display:flex;align-items:center;justify-content:center;flex-direction:column">'
         + p(f"font-size:28px;font-weight:700;color:{TRUE_C}", "true면") + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "total *= 0.9") + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1584px;top:760px;width:240px;height:120px;border-radius:16px;background:{FALSE_BG};display:flex;align-items:center;justify-content:center;flex-direction:column">'
         + p(f"font-size:28px;font-weight:700;color:{FALSE_C}", "false면") + p(f"font-size:28px;font-weight:700;color:{INK}", "그대로") + '</div>')
o.append(note(96, 680, 880, "2파트에서 값을 계산하고, 3파트에서 두 값을 비교해 true나 false를 얻어요. 4파트의 if와 switch가 그 결과로 실행할 줄을 골라요.", SUB, 30, fade(5)))
o.append(caption("파이썬 17의 if와 하는 일은 같아요. 적는 모양이 조금 달라요.", 962, 5))
W("bigpic", o, "오늘 배우는 것은 세 단계로 이어져요. 첫째, 숫자와 글자로 계산해요. 둘째, 두 값을 비교해서 true나 false를 얻어요. 셋째, if나 switch가 그 결과를 보고 어느 줄을 실행할지 골라요. 할인은 비교 결과가 true일 때만 붙어요. 파이썬 17에서 if와 elif를 배웠으니 하는 일은 익숙해요. 괄호, 중괄호, 비교 연산자 모양만 새로 익히면 돼요.", ("p1", "왜 필요한가와 큰 그림"))

# =====================================================================
# smallest
# =====================================================================
o = [sec("smallest")] + head("가장 작은 예제", "조건이 true일 때만 중괄호 안이 실행돼요")
for k, (cid, x) in enumerate((("small12", 96), ("small3", 980))):
    L = code(cid)
    ed = Ed(x, 210, 844, L, fs=30, tid=f"ed-s{k}")
    o.append(ed.html())
    run_ = [0, 1, 2, 4] if cid == "small12" else [0, 1, 4]
    for i in range(len(L)):
        bx, by, bw, bh = ed.band(i)
        if i in run_:
            o.append(tint(1 + k, bx, by, bw, bh, GR, 0.22))
        elif i == 2:
            o.append(tint(1 + k, bx, by, bw, bh, "#8B949E", 0.25))
    c = Con(x, ed.top + ed.h + 30, 844, runrows(cid), fs=30, tid=f"con-s{k}", attrs=rise(1 + k), cmd="node main.js", prompt=False)
    o.append(c.html())
    v = "true" if cid == "small12" else "false"
    o.append(f'<div{fade(1 + k)} style="position:absolute;left:{ed.end(1) + 30:.0f}px;top:{ed.cy(1) - 24:.0f}px">' + tf_chip(v, 28) + '</div>')
    o.append(label(ed.left + 24, c.top + c.h + 20, "줄 3이 실행됐어요" if k == 0 else "줄 3을 건너뛰었어요", GR if k == 0 else GRAY, 28, fade(1 + k)))
o.append(caption("괄호 안 조건이 false면 중괄호 블록을 통째로 건너뛰고 다음 줄로 가요.", 962, 3))
W("smallest", o, "if 뒤 괄호 안의 조건이 true면 중괄호 안의 줄을 실행해요. 왼쪽은 qty가 12라서 qty >= 10이 true예요. 3번 줄이 실행돼서 단체 주문이라고 찍혀요. 오른쪽은 qty가 3이라 false예요. 중괄호 블록을 건너뛰고 5번 줄로 가요. 초록 줄이 실행된 줄, 회색 줄이 건너뛴 줄이에요. 파이썬은 콜론과 들여쓰기로 범위를 정했는데, JS는 괄호와 중괄호로 정해요." + CONN)

# =====================================================================
# Part 2: arithmetic
# =====================================================================
o = [sec("arith")] + head("산술 연산", "더하기부터 거듭제곱까지 파이썬과 같아요")
rows = replrows("arith", [0, 3, 4, 5, 6])
c = Con(96, 210, 900, rows, fs=30, tid="con-ar", repl=True)
o.append(c.html())
NAMES = ["더하기", "나누기, 소수까지 나와요", "나머지", "거듭제곱"]
for k, nm in enumerate(NAMES):
    o.append(tag(1030, c.rcy(2 * k + 1), nm, SUB, 2, 28, delay=k * 70))
o.append(box(3, c.txi() - 8, c.ry(8) + 6, tw("7 // 2", 30) + 16, c.rh - 12, RED, 4))
o.append(box(3, c.tx() - 8, c.ry(9) + 6, tw("7", 30) + 16, c.rh - 12, RED, 4))
o.append(tag(1030, c.rcy(9), "// 뒤는 주석이라 7만 남아요", RED, 3, 28))
o.append(label(96, c.top + c.h + 20, "빼기 - 와 곱하기 * 도 파이썬과 같아요", SUB, 28, fade(2)))
o.append(pycell(1440, 210, 384, ["7 // 2  # 몫"], ["3"], title="파이썬 (12)", fs=26, attrs=fade(4)))
o.append(note(1440, 430, 384, "JS에는 몫 연산자가 없어요.", SUB, 26, fade(4)))
o.append(caption("% 나머지는 짝수와 홀수, 10잔마다 한 잔 같은 계산에 써요.", 962, 5))
W("arith", o, "더하기, 빼기, 곱하기, 나누기, 나머지, 거듭제곱은 파이썬과 기호와 결과가 같아요. 7 나누기 2는 3.5처럼 소수까지 나와요. 7 나머지 2는 1이에요. 다른 점은 몫 연산자가 없다는 거예요. 파이썬 습관대로 7 // 2를 치면 // 뒤가 주석이 돼서 7만 남아요. 오류도 안 나니 조심해요. 몫을 구하는 Math 함수는 이 챕터에서 다루지 않아요." + CONR)

# =====================================================================
# assign
# =====================================================================
o = [sec("assign")] + head("값 바꾸기", "+= 는 더해서 다시 담고, ++ 는 1을 더해요")
L = code("assign")
ed = Ed(96, 210, 820, L, fs=30, tid="ed-as")
o.append(ed.html())
c = Con(1180, 210, 644, runrows("assign"), fs=30, tid="con-as", prompt=False, cmd="node main.js")
o.append(c.html())
for k, li in enumerate((2, 4, 6, 8)):
    o.append(link(k + 1, ed.end(li) + 16, ed.cy(li), c.left - 8, c.rcy(k), [BL, TEAL, PUR, OR][k], 4))
WHAT = [(1, "stamp = stamp + 1"), (3, "1 더하기"), (5, "stamp = stamp * 10"), (7, "1 빼기")]
for k, (li, t) in enumerate(WHAT):
    o.append(label(ed.end(li) + 24, ed.ly(li) + 4, t, [BL, TEAL, PUR, OR][k], 24, fade(k + 1), mono=True))
o.append(pycell(1180, 560, 644, ["stamp += 1   # 같아요", "stamp++      # 없어요"], ["SyntaxError: invalid syntax"], err=True, title="파이썬", fs=26, attrs=fade(5)))
o.append(caption("++ 와 -- 는 이 챕터에서 count++ 처럼 한 줄에 혼자 쓰는 모양만 써요.", 962, 5))
W("assign", o, "변수에 계산한 값을 다시 담는 줄임 표기예요. stamp += 1은 stamp = stamp + 1과 같아요. 빼기, 곱하기, 나누기도 같은 모양이에요. stamp++는 1을 더하고, stamp--는 1을 빼요. 파이썬에도 +=는 있지만 ++는 없어서 쓰면 문법 오류가 나요. 반복문 68에서 i++를 많이 써요. ++를 변수 앞에 붙이는 모양은 다루지 않아요." + CONN + PYN)

# =====================================================================
# "1" + 1
# =====================================================================
o = [sec("plus")] + head("자동 형 변환", '글자 "1"과 숫자 1을 더하면 글자 "11"이 돼요')
rows = replrows("plus")
c = Con(96, 210, 900, rows, fs=30, tid="con-pl", repl=True)
o.append(c.html())
o.append(underline(1, c.tx(), c.tx() + tw("'11'", 30), c.ry(3) + c.rh - 10, RED, 5))
o.append(tag(1030, c.rcy(3), "+ 에 글자가 끼면 이어 붙여요", RED, 1, 28))
o.append(tag(1030, (c.rcy(5) + c.rcy(7)) / 2, "- * / 는 글자를 숫자로 바꿔 계산해요", BL, 2, 28))
o.append(tag(1030, c.rcy(9), "숫자로 못 바꾸면 NaN", PUR, 3, 28))
o.append(note(1030, c.ry(9) + c.rh + 10, 790, "NaN은 Not a Number, 숫자가 아니라는 표시예요.", SUB, 26, fade(3)))
o.append(pycell(96, 880 - 0, 900, ['"1" + 1'], ['TypeError: can only concatenate str (not "int") to str'], err=True, title="파이썬 (12)", fs=24, attrs=fade(4), h=0) if False else "")
o.append(pycell(1030, 210, 794, ['print("1" + 1)'], ['TypeError: can only concatenate str (not "int") to str'], err=True, title="파이썬은 오류로 멈춰요", fs=22, attrs=fade(4)))
o.append(caption("JS는 오류 없이 알아서 바꿔요. 그래서 글자로 온 숫자는 먼저 숫자로 바꿔야 해요.", 962, 5))
W("plus", o, "JS는 서로 다른 타입끼리 계산하면 한쪽을 알아서 바꿔요. 이걸 자동 형 변환이라고 해요. 더하기에 글자가 하나라도 끼면 숫자를 글자로 바꿔서 이어 붙여요. 그래서 글자 1 더하기 숫자 1은 글자 11이에요. 빼기, 곱하기, 나누기는 반대로 글자를 숫자로 바꿔서 계산해요. 카페 곱하기 2처럼 숫자로 못 바꾸면 NaN이 나와요. 파이썬은 같은 코드에서 TypeError로 멈춰요. JS는 오류 없이 엉뚱한 값을 내니까 더 조심해야 해요. REPL은 글자를 작은따옴표와 초록색으로, 숫자를 노란색으로 보여 줘요." + CONR + PYN)

# =====================================================================
# Number() String()
# =====================================================================
o = [sec("convert")] + head("직접 바꾸기", "Number()는 숫자로, String()은 글자로 바꿔요")
rows = replrows("convert")
c = Con(96, 210, 900, rows, fs=30, tid="con-cv", repl=True)
o.append(c.html())
MEAN = [(1, "숫자 3이 돼서 4", BL), (3, '글자 "3"이 돼서 "31"', RED), (5, '"3잔"은 숫자가 아니라 NaN', PUR), (7, "NaN도 타입은 number예요", PUR), (9, "빈 글자는 0이 돼요", OR)]
for k, (ri, t, col) in enumerate(MEAN):
    o.append(tag(1030, c.rcy(ri), t, col, 1 + k if k < 3 else 3, 28, delay=(k - 2) * 120 if k >= 3 else None))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:890px;display:flex;flex-direction:row;gap:20px;align-items:center">'
         + p(f"font-size:28px;font-weight:700;color:{SUB}", "파이썬과 짝") + chip("Number(x)", BL, "#E5ECFA", 28) + p(f"font-size:28px;color:{SUB}", "≈") + chip("int(x) float(x)", BL, "#E5ECFA", 28)
         + chip("String(x)", RED, FALSE_BG, 28) + p(f"font-size:28px;color:{SUB}", "≈") + chip("str(x)", RED, FALSE_BG, 28) + '</div>')
o.append(caption("폼이나 주소에서 온 값은 늘 글자예요. 계산하기 전에 Number()로 바꿔요.", 962, 5))
W("convert", o, "자동 형 변환에 맡기지 말고 직접 바꾸면 결과가 분명해요. Number에 글자 3을 넣으면 숫자 3이 돼서 1을 더하면 4예요. String에 숫자 3을 넣으면 글자가 돼서 1을 붙이면 31이에요. 3잔처럼 숫자가 아닌 글자는 NaN이 돼요. NaN의 typeof는 이상하게도 number예요. 빈 글자는 0이 되니 이건 기억해 둬요. 파이썬의 int, float, str과 같은 일을 해요. 58에서 폼 값이 주소에 글자로 실렸던 것처럼, 화면에서 받은 값은 늘 글자라서 이 변환을 자주 써요." + CONR, ("p2", "연산과 형 변환"))

# =====================================================================
# Part 3: comparisons
# =====================================================================
o = [sec("compare")] + head("비교 연산", "비교한 결과는 true 아니면 false예요")
rows = replrows("compare")
c = Con(96, 210, 900, rows, fs=30, tid="con-cmp", repl=True)
o.append(c.html())
CM = [(1, "크다", None), (3, "작거나 같다", None), (5, "같다 (= 세 개)", BL), (7, "다르다", BL), (9, "결과의 타입은 boolean", None)]
for k, (ri, t, col) in enumerate(CM):
    o.append(tag(1030, c.rcy(ri), t, col or SUB, 1, 28, delay=k * 80))
o.append(f'<div{rise(2)} style="position:absolute;left:1360px;top:210px;width:464px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">'
         + p(f"font-size:28px;font-weight:700;color:{SUB}", "글자 모양이 달라요")
         + '<div style="display:flex;flex-direction:row;gap:16px;align-items:center">' + chip("true", TRUE_C, TRUE_BG, 32) + p(f"font-size:28px;color:{SUB}", "JS 소문자") + '</div>'
         + '<div style="display:flex;flex-direction:row;gap:16px;align-items:center">' + chip("True", "#0000FF", "#E9ECF5", 32) + p(f"font-size:28px;color:{SUB}", "파이썬 대문자") + '</div></div>')
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:890px;display:flex;flex-direction:row;gap:14px;align-items:center">'
         + "".join(chip(s, INK, "#FFFFFF", 30, extra="border:2px solid #D5D8DE") for s in (">", "<", ">=", "<=", "===", "!=="))
         + p(f"font-size:28px;color:{SUB};margin-left:12px", "여섯 개면 충분해요") + '</div>')
o.append(caption("같다는 = 세 개, 다르다는 ! 와 = 두 개예요. 다음 장에서 이유를 봐요.", 962, 4))
W("compare", o, "비교 연산자는 두 값을 견주고 true나 false를 돌려줘요. 크다, 작다, 크거나 같다, 작거나 같다는 파이썬과 같아요. 같다는 등호 세 개, 다르다는 느낌표와 등호 두 개로 써요. 결과는 소문자 true, false예요. 파이썬의 대문자 True를 JS에 쓰면 오류가 나요. 오류 파트에서 다시 봐요. 이 여섯 개만 쓰면 돼요." + CONR, ("p3", "비교와 논리"))

# =====================================================================
# === vs ==
# =====================================================================
o = [sec("eq")] + head("=== 와 ==", "== 는 타입을 바꿔서 비교해서 1과 \"1\"도 같다고 해요")
rows = replrows("eq")
c = Con(96, 210, 900, rows, fs=30, tid="con-eq", repl=True)
o.append(c.html())
o.append(tag(1030, c.rcy(1), "타입이 달라서 false. 우리가 원하는 답", GR, 1, 28))
o.append(box(2, c.txi() - 8, c.ry(2) + 6, tw('1 == "1"', 30) + 16, c.rh - 12, RED, 4))
o.append(tag(1030, c.rcy(3), "글자를 숫자로 바꾼 뒤 비교해서 true", RED, 2, 28))
o.append(tag(1030, c.rcy(5), "빈 글자 → 0 이라 true", RED, 3, 28))
o.append(tag(1030, c.rcy(9), "null과 undefined도 같다고 해요", RED, 3, 28, delay=120))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:890px;display:flex;flex-direction:row;gap:20px;align-items:center">'
         + chip("===  !==", GR, TRUE_BG, 32) + p(f"font-size:30px;font-weight:700;color:{INK}", "만 써요") + chip("==  !=", GRAY, "#ECEDEF", 32, extra="text-decoration:line-through") + p(f"font-size:30px;color:{SUB}", "는 읽을 줄만 알면 돼요") + '</div>')
o.append(caption("파이썬의 == 는 1 == \"1\" 이 False예요. JS에서 그 뜻은 === 예요.", 962, 5))
W("eq", o, "JS에는 같다가 두 가지예요. 등호 세 개는 타입과 값이 모두 같아야 true예요. 숫자 1과 글자 1은 타입이 달라서 false예요. 등호 두 개는 비교하기 전에 타입을 바꿔요. 그래서 숫자 1과 글자 1이 같다고 하고, 0과 빈 글자도 같다고 해요. 이런 결과는 실수를 숨겨요. 그래서 늘 등호 세 개와 느낌표 등호 두 개를 써요. 등호 두 개는 남이 쓴 코드에서 읽을 줄만 알면 돼요. 파이썬의 등호 두 개와 같은 뜻이 JS의 등호 세 개예요." + CONR)

# =====================================================================
# logic && || !
# =====================================================================
o = [sec("logic")] + head("논리 연산", "&& 는 and, || 는 or, ! 는 not이에요")
L = code("logic")
ed = Ed(96, 210, 1000, L, fs=30, tid="ed-lg")
o.append(ed.html())
c = Con(1160, 210, 664, runrows("logic"), fs=30, tid="con-lg", prompt=False, cmd="node main.js")
o.append(c.html())
for k, li in enumerate((2, 3, 4, 5)):
    o.append(f'<div{fade(1 + k if k < 3 else 3)} style="position:absolute;left:{ed.end(li) + 24:.0f}px;top:{ed.cy(li) - 22:.0f}px">' + tf_chip(logv("logic", k), 24) + '</div>')
PAIRS = [("&&", "and", "둘 다 true일 때만 true", BL), ("||", "or", "하나만 true여도 true", TEAL), ("!", "not", "true와 false를 뒤집어요", PUR)]
for k, (js, py, d, col) in enumerate(PAIRS):
    y = 580 + k * 110
    o.append(f'<div{rise(4)}{DELAY(k * 90)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:92px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             + p(f"width:110px;font-family:{MONO};font-size:40px;font-weight:700;color:{col}", e(js))
             + p(f"width:60px;font-size:30px;color:{GRAY}", "=")
             + p(f"width:160px;font-family:{MONO};font-size:34px;font-weight:700;color:{col}", e(py))
             + p(f"flex:1;font-size:30px;color:{INK}", e(d)) + '</div>')
o.append(caption("단체(10잔 이상)이면서 회원일 때만 할인한다면 qty >= 10 && member 로 써요.", 962, 5))
W("logic", o, "조건 두 개를 묶을 때 논리 연산자를 써요. 앰퍼샌드 두 개는 파이썬의 and예요. 양쪽이 모두 true여야 true예요. 세로 막대 두 개는 or예요. 한쪽만 true여도 true예요. 느낌표는 not이에요. true를 false로 뒤집어요. 12잔이고 회원이면 첫 줄이 true예요. 20잔 이상인지 묻는 둘째 줄은 앞이 false라 false예요. 셋째 줄은 or라서 회원만으로 true예요." + CONN)

# =====================================================================
# truthy / falsy
# =====================================================================
o = [sec("truthy")] + head("참 같은 값, 거짓 같은 값", "빈 배열 [ ] 는 JS에서 true예요. 파이썬과 반대예요")
FALSY = ["false", "0", '""', "null", "undefined", "NaN"]
TRUTHY = ['"0"', '" "', "[]", '"카페"', "12"]
o.append(label(96, 204, "if 안에서 false로 보는 값 여섯 개", FALSE_C, 30, fade(1)))
for k, v in enumerate(FALSY):
    x = 96 + k * 164
    o.append(f'<div{rise(1)}{DELAY(k * 60)} style="position:absolute;left:{x}px;top:262px;width:150px;height:110px;border-radius:14px;background:{FALSE_BG};display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:{30 if len(v) < 6 else 22}px;font-weight:700;color:{FALSE_C}", e(v)) + '</div>')
o.append(label(96, 420, "나머지는 모두 true로 봐요", TRUE_C, 30, fade(2)))
for k, v in enumerate(TRUTHY):
    x = 96 + k * 164
    o.append(f'<div{rise(2)}{DELAY(k * 60)} id="tv-{k}" style="position:absolute;left:{x}px;top:478px;width:150px;height:110px;border-radius:14px;background:{TRUE_BG};display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{TRUE_C}", e(v)) + '</div>')
o.append(pulse(3, "tv-2"))
o.append(pycell(96, 640, 1000, ["bool([]), bool(\"\"), bool(0), bool(\"0\")"], ["False False False True"], title="파이썬 (17)에서는 [ ] 가 False", fs=26, attrs=fade(3)))
c = Con(1180, 204, 644, replrows("bool"), fs=26, tid="con-tr", prompt=False, repl=True)
o.append(c.html())
L = code("truthy")
o.append(note(1180, c.top + c.h + 20, 644, "Boolean(값)으로 true인지 false인지 확인해요. 파이썬의 bool()과 같아요.", SUB, 26, fade(1)))
o.append(caption("배열은 70에서 배워요. 지금은 [ ] 도 true라는 것만 기억해 둬요.", 962, 4))
W("truthy", o, "if의 괄호 안에는 true, false가 아닌 값도 넣을 수 있어요. 그때 JS는 값을 true나 false로 봐요. false로 보는 값은 false, 0, 빈 글자, null, undefined, NaN 여섯 개예요. 나머지는 모두 true예요. 글자 0이나 띄어쓰기 한 칸도 빈 글자가 아니라서 true예요. 파이썬과 크게 다른 곳은 빈 배열이에요. 파이썬 17에서 빈 리스트는 False였지만 JS의 빈 배열은 true예요. Boolean 함수로 확인할 수 있어요." + CONR + PYN)

# =====================================================================
# Part 4: if else
# =====================================================================
o = [sec("ifelse")] + head("if와 else", "괄호는 조건을, 중괄호는 실행할 범위를 감싸요")
L = code("ifelse")
sp = {1: f'<span style="color:{JS["ctl"]}">if</span>&#160;<span data-build-in="mark order 1" style="color:{JS["op"]};background:rgba(36,89,201,0.55);border-radius:4px">(</span><span style="color:{JS["var"]}">qty</span>&#160;<span style="color:{JS["op"]}">&gt;=</span>&#160;<span style="color:{JS["num"]}">10</span><span data-build-in="mark order 1" style="color:{JS["op"]};background:rgba(36,89,201,0.55);border-radius:4px">)</span>&#160;<span data-build-in="mark order 2" style="color:{JS["op"]};background:rgba(178,106,0,0.6);border-radius:4px">{{</span>',
      3: f'<span data-build-in="mark order 2" style="color:{JS["op"]};background:rgba(178,106,0,0.6);border-radius:4px">}}</span>&#160;<span style="color:{JS["ctl"]}">else</span>&#160;<span data-build-in="mark order 2" style="color:{JS["op"]};background:rgba(178,106,0,0.6);border-radius:4px">{{</span>',
      5: f'<span data-build-in="mark order 2" style="color:{JS["op"]};background:rgba(178,106,0,0.6);border-radius:4px">}}</span>'}
ed = Ed(96, 210, 900, L, fs=30, tid="ed-ie", spans=sp)
o.append(ed.html())
c = Con(96, ed.top + ed.h + 30, 900, runrows("ifelse"), fs=30, tid="con-ie", prompt=False, cmd="node main.js")
o.append(c.html())
PY = ["qty = 3", "if qty >= 10:", '    print("단체 주문이에요")', "else:", '    print("일반 주문이에요")']
o.append(pycell(1060, 210, 764, PY, ["일반 주문이에요"], title="같은 코드를 파이썬(17)으로", fs=30))
o.append(label(1060, 640, "괄호 없이 조건, 끝에 콜론", BL, 28, fade(1)))
o.append(label(1060, 690, "중괄호 대신 4칸 들여쓰기", OR, 28, fade(2)))
o.append(label(1060, 740, "else 뒤에도 조건은 안 적어요", SUB, 28, fade(3)))
o.append(caption("JS는 들여쓰기가 아니라 중괄호로 범위를 정해요. 들여쓰기는 읽기 좋으라고 맞춰요.", 962, 4))
W("ifelse", o, "if 뒤 괄호에 조건을 쓰고, 중괄호 안에 true일 때 실행할 줄을 써요. else 블록은 false일 때 실행돼요. qty가 3이라 else 쪽이 찍혔어요. 파이썬 17과 비교하면 파란 괄호가 콜론 앞의 조건 자리, 주황 중괄호가 들여쓰기 자리예요. JS는 들여쓰기가 틀려도 오류가 나지 않아요. 그래도 Prettier가 저장할 때 두 칸으로 맞춰 줘서 읽기 쉬워요." + CONN + PYN, ("p4", "if와 switch"))

# =====================================================================
# else if
# =====================================================================
o = [sec("elseif")] + head("else if", "위에서부터 처음 true인 블록 하나만 실행돼요")
L = code("elseif")
ed = Ed(96, 210, 960, L, fs=30, tid="ed-ei")
o.append(ed.html())
EX, EY, EW, EH = ed.left, ed.top + 54, ed.w, ed.h - 54
o.append(lspot(1, EX, EY, EW, EH, ed.ly(1) - 2, ed.fs * ed.lh + 4, bg=ED_BG))
o.append(label(1090, ed.ly(1) + 2, "7 >= 10 → false", FALSE_C, 28, fade(1), mono=True))
o.append(lspot(2, EX, EY, EW, EH, ed.ly(3) - 2, ed.fs * ed.lh + 4, bg=ED_BG))
o.append(label(1090, ed.ly(3) + 2, "7 >= 5 → true", TRUE_C, 28, fade(2), mono=True))
o.append(lspot(3, EX, EY, EW, EH, ed.ly(4) - 2, ed.fs * ed.lh + 4, bg=ED_BG))
o.append(label(1090, ed.ly(4) + 2, "실행", TRUE_C, 28, fade(3)))
o.append(label(1090, ed.ly(5) + 2, "나머지는 건너뛰어요", GRAY, 28, fade(3)))
o.append(lspot_off(4))
c = Con(96, ed.top + ed.h + 30, 960, runrows("elseif"), fs=30, tid="con-ei", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(f'<div{rise(4)} style="position:absolute;left:1090px;top:{ed.top + ed.h + 30}px;display:flex;flex-direction:row;gap:16px;align-items:center">'
         + chip("else if", PUR, "#ECE7F8", 32) + p(f"font-size:30px;color:{SUB}", "=") + chip("elif", "#AF00DB", "#F3E5F7", 32) + p(f"font-size:28px;color:{SUB}", "파이썬 17") + '</div>')
o.append(caption("좁은 조건부터 위에 써요. stamp >= 5 를 먼저 쓰면 12개여도 사이즈 업에서 멈춰요.", 962, 5))
W("elseif", o, "조건이 셋 이상이면 else if를 이어 붙여요. 파이썬의 elif와 같아요. 위에서부터 차례로 묻고, 처음 true가 나온 블록 하나만 실행한 뒤 나머지는 모두 건너뛰어요. 도장이 7개면 첫 조건 10개 이상은 false, 둘째 조건 5개 이상은 true라서 사이즈 업 무료가 찍혀요. 그래서 좁은 조건을 위에 둬야 해요. 순서를 바꿔 5개 이상을 먼저 쓰면 도장 12개도 사이즈 업에서 멈춰요. 17에서 본 조건 순서와 같은 이야기예요." + CONN)

# =====================================================================
# ternary
# =====================================================================
o = [sec("ternary")] + head("삼항 연산자", "조건 ? 참일 때 값 : 거짓일 때 값")
LONG = ["const member = true;", "let discount;", "if (member) {", "  discount = 500;", "} else {", "  discount = 0;", "}"]
o.append(f'<div id="tn-a"{MORPH_FROM()} style="position:absolute;left:96px;top:210px;width:1000px;height:330px;background:{ED_BG};border-radius:16px;padding:24px 36px;display:flex;flex-direction:column">'
         + "".join(p(f"font-family:{MONO};font-size:32px;line-height:42px;white-space:pre", tok(f"l{k}", jsyn(l)) if k in (0,) else jsyn(l)) for k, l in enumerate(LONG))
         .replace(jsyn("  discount = 500;"), "&#160;&#160;" + tok("v1", jsyn("discount")) + jsyn(" = ") + tok("a", jsyn("500")) + jsyn(";"))
         .replace(jsyn("  discount = 0;"), "&#160;&#160;" + jsyn("discount = ") + tok("b", jsyn("0")) + jsyn(";"))
         .replace(jsyn("if (member) {"), jsyn("if (") + tok("c", jsyn("member")) + jsyn(") {")) + '</div>')
SHORT = f'{tok("l0", jsyn("const member = true;"))}<br>' + jsyn("const ") + tok("v1", jsyn("discount")) + jsyn(" = ") + tok("c", jsyn("member")) + f' <span style="color:{OR};font-weight:700">?</span> ' + tok("a", jsyn("500")) + f' <span style="color:{OR};font-weight:700">:</span> ' + tok("b", jsyn("0")) + jsyn(";")
o.append(f'<div id="tn-b"{MORPH(1, "tn-a")} style="position:absolute;left:96px;top:210px;width:1000px;height:330px;background:{ED_BG};border-radius:16px;padding:24px 36px;display:flex;flex-direction:column;justify-content:center">'
         + p(f"font-family:{MONO};font-size:36px;line-height:64px;white-space:pre", SHORT) + '</div>')
o.append(label(110, 560, "if와 else 여섯 줄이 한 줄이 돼요", SUB, 28, fade(1)))
c = Con(1160, 210, 664, runrows("ternary"), fs=30, tid="con-tn", prompt=False, cmd="node main.js")
o.append(c.html())
c2 = Con(1160, c.top + c.h + 16, 664, runrows("ternary2"), fs=30, tid="con-tn2", prompt=False, tabs=False, cmd="node main.js")
o.append(c2.html())
o.append(label(1160, c2.top + c2.h + 12, "위는 member가 true, 아래는 false로 바꿔 실행했어요", SUB, 26))
# order comparison
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:660px;width:1728px;height:120px;display:flex;flex-direction:row;align-items:center;gap:26px;border-top:2px solid {LINE};padding-top:20px">'
         + p(f"width:190px;font-size:30px;font-weight:700;color:{INK}", "JS")
         + chip("member", BL, "#E5ECFA", 32) + chip("?", OR, "#F7EEDD", 32) + chip("500", GR, TRUE_BG, 32) + chip(":", OR, "#F7EEDD", 32) + chip("0", RED, FALSE_BG, 32) + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:790px;width:1728px;height:110px;display:flex;flex-direction:row;align-items:center;gap:26px">'
         + p(f"width:190px;font-size:30px;font-weight:700;color:{INK}", "파이썬 17")
         + chip("500", GR, TRUE_BG, 32) + chip("if", "#AF00DB", "#F3E5F7", 32) + chip("member", BL, "#E5ECFA", 32) + chip("else", "#AF00DB", "#F3E5F7", 32) + chip("0", RED, FALSE_BG, 32) + '</div>')
o.append(caption("파이썬은 값이 먼저, JS는 조건이 먼저예요. 둘 중 하나를 고를 때만 써요.", 962, 4))
W("ternary", o, "값 두 개 중 하나를 고를 때는 삼항 연산자로 한 줄에 써요. 조건 뒤에 물음표, 참일 때 값, 쌍점, 거짓일 때 값 순서예요. 회원이면 500, 아니면 0이에요. 왼쪽의 if와 else 여섯 줄과 같은 일을 해요. 파이썬 17의 한 줄 if와 견주면 순서가 달라요. 파이썬은 참일 때 값을 먼저 쓰고 if 뒤에 조건을 써요. JS는 조건부터 써요. 고를 것이 셋 이상이면 삼항을 겹치지 말고 else if를 써요." + CONN)

# =====================================================================
# switch
# =====================================================================
o = [sec("switch")] + head("switch", "값 하나를 여러 경우와 견줄 때 switch를 써요")
L = code("switch")
ed = Ed(96, 200, 900, L, fs=26, tid="ed-sw", lh=1.42)
o.append(ed.html())
o.append(spot(1, ed.left, ed.ly(1) - 4, ed.w, ed.fs * ed.lh + 8, pad=4))
o.append(tag(ed.end(1) + 30, ed.cy(1), "견줄 값", "#E8C33F", 1, 26))
o.append(spot(2, ed.left, ed.ly(5) - 4, ed.w, ed.fs * ed.lh * 3 + 8, pad=4))
o.append(tag(ed.end(5) + 30, ed.cy(5), 'size === "M" 이면 여기부터', "#E8C33F", 2, 26))
o.append(tag(ed.end(7) + 30, ed.cy(7), "break로 switch를 빠져나가요", "#E8C33F", 2, 26, delay=150))
o.append(spot(3, ed.left, ed.ly(11) - 4, ed.w, ed.fs * ed.lh * 2 + 8, pad=4))
o.append(tag(ed.end(11) + 30, ed.cy(11), "맞는 case가 없을 때", "#E8C33F", 3, 26))
o.append(spot_off(4))
c = Con(1060, 200, 764, runrows("switch"), fs=28, tid="con-sw", prompt=False, cmd="node main.js")
o.append(c.html())
c2 = Con(1060, c.top + c.h + 20, 764, runrows("switchX"), fs=28, tid="con-sw2", prompt=False, tabs=False, cmd="node main.js")
o.append(c2.html())
o.append(label(1060, c2.top + c2.h + 12, 'size가 "XL"이면 default로 가요', SUB, 26, fade(4)))
o.append(note(1060, 620, 764, "case 뒤에는 값과 쌍점(:)을 써요. 블록 중괄호는 switch 전체에 한 쌍만 있어요.", SUB, 28, fade(4)))
o.append(caption("파이썬에서는 배우지 않은 문법이에요. 사이즈, 요일처럼 정해진 값 몇 개 중 하나일 때 써요.", 962, 5))
W("switch", o, "switch는 값 하나를 여러 case와 차례로 견줘요. 괄호 안의 size가 견줄 값이에요. case M과 같으니 그 아래부터 실행해서 추가 요금 500원이 찍혀요. 그다음 break를 만나 switch 밖으로 나가요. 맞는 case가 없으면 default 아래를 실행해요. size가 XL이면 없는 사이즈라고 찍혀요. 파이썬에서는 배우지 않은 문법이에요. 사이즈나 요일처럼 정해진 값 몇 개 중 하나를 고를 때 읽기 좋아요." + CONN)

# =====================================================================
# switch vs else if
# =====================================================================
o = [sec("switchif")] + head("switch와 else if", "같은 일을 두 가지로 쓸 수 있어요")
LS = code("switch")
LI = code("switchif")
eda = Ed(96, 200, 860, LS, fs=26, tid="ed-sa", lh=1.4)
edb = Ed(990, 200, 834, LI, fs=26, tid="ed-sb", lh=1.4)
o.append(eda.html())
o.append(edb.html())
PAIR = [((1, "switch (size)"), (1, "if (size")), ((5, 'case "M"'), (3, 'size === "M"')), ((11, "default"), (7, "} else {"))]
COLS = [BL, OR, PUR]
for k, ((ai, at), (bi, bt)) in enumerate(PAIR):
    la = eda.lines[ai]
    lb = edb.lines[bi]
    xa = eda.cx(ai, la[:la.index(at)])
    xb = edb.cx(bi, lb[:lb.index(bt)])
    o.append(box(1 + k, xa - 3, eda.ly(ai) + 2, tw(at, 26) + 6, eda.fs * eda.lh - 4, COLS[k], 4))
    o.append(box(1 + k, xb - 3, edb.ly(bi) + 2, tw(bt, 26) + 6, edb.fs * edb.lh - 4, COLS[k], 4))
o.append(label(990, edb.top + edb.h + 24, "터미널 결과는 둘 다 '추가 요금 500원'", SUB, 28, fade(4)))
o.append(caption("한 값을 같은지로만 견주면 switch가 읽기 쉽고, 범위나 여러 값을 섞으면 else if를 써요.", 962, 4))
W("switchif", o, "왼쪽 switch와 오른쪽 else if는 같은 결과를 내요. 파랑은 견줄 값, 주황은 M과 같은지 묻는 곳, 보라는 아무것도 안 맞을 때예요. switch는 size를 한 번만 쓰고 case에 값만 늘어놓아서 읽기 쉬워요. 대신 switch는 같은지만 물어요. 10잔 이상처럼 범위를 묻거나 회원이면서 단체인지처럼 조건을 섞으면 else if를 써요." + CONN)

# =====================================================================
# missing break
# =====================================================================
o = [sec("nobreak")] + head("break를 빼먹으면", "맞는 case부터 아래 case까지 이어서 실행돼요")
L = code("nobreak")
ed = Ed(96, 200, 900, L, fs=28, tid="ed-nb", lh=1.42)
o.append(ed.html())
for k, li in enumerate((4, 5, 6, 7, 8, 9)):
    bx, by, bw, bh = ed.band(li)
    o.append(run(1 + k // 2, bx, by, bw, bh))
o.append(run_off(4))
for li in (4, 6, 8):
    bx, by, bw, bh = ed.band(li)
    o.append(tint(4, bx, by, bw, bh, RED, 0.22))
c = Con(1060, 200, 764, runrows("nobreak"), fs=28, tid="con-nb", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(shake(4, "con-nb"))
o.append(tag(1060 + 20, c.top + c.h + 34, "M 하나를 골랐는데 세 줄이 찍혀요", RED, 4, 28, lead=False))
o.append(fix(1060, 620, "console.log(...);", "console.log(...);\nbreak;", 5, 28))
o.append(caption("case마다 끝에 break를 붙여요. 오류 메시지가 없어서 터미널 결과로만 알 수 있어요.", 962, 5))
W("nobreak", o, "break가 없으면 맞는 case에서 시작해 switch 끝까지 아래로 계속 실행해요. size가 M이라 4번째 case M부터 시작했는데, 멈추라는 break가 없어서 L과 default 아래 줄까지 모두 실행됐어요. 그래서 세 줄이 찍혔어요. 오류 메시지가 없어서 결과를 보고 나서야 알아요. case마다 마지막 줄 뒤에 break를 붙여요." + CONN)

# =====================================================================
# grouped cases
# =====================================================================
o = [sec("group")] + head("case 겹쳐 쓰기", "토요일과 일요일처럼 같은 일을 하는 case는 붙여 써요")
L = code("group")
ed = Ed(96, 210, 1000, L, fs=30, tid="ed-gr")
o.append(ed.html())
o.append(f'<div{fade(1)} style="position:absolute;left:{ed.end(3) + 40:.0f}px;top:{ed.ly(2) + 6:.0f}px;width:28px;height:{ed.fs * ed.lh * 2 - 12:.0f}px;border:4px solid {TEAL};border-left:none;border-radius:0 14px 14px 0"></div>')
o.append(tag(ed.end(3) + 84, ed.ly(3), "둘 다 이 블록을 써요", TEAL, 1, 28))
c = Con(1160, 210, 664, runrows("group"), fs=30, tid="con-gr", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(note(1160, c.top + c.h + 24, 664, 'day가 "일"이면 case "일"에서 시작해 바로 아래 줄을 실행하고 break에서 멈춰요.', SUB, 28, fade(2)))
o.append(note(96, ed.top + ed.h + 40, 1000, "case \"토\": 아래에 아무 줄도 없으니 다음 case로 이어져요. 앞 장의 이어서 실행되는 성질을 일부러 쓰는 거예요.", INK, 30, fade(3)))
o.append(caption("일부러 붙여 쓴 case 말고는 모두 break로 끝내요.", 962, 4))
W("group", o, "case 두 개를 위아래로 붙이면 같은 블록을 나눠 써요. 토요일과 일요일은 둘 다 10시에 열어요. day가 일이면 case 일에서 시작해서 console.log를 실행하고 break에서 멈춰요. day가 토였다면 case 토 아래에 줄이 없으니 바로 다음 줄로 이어져서 같은 블록을 실행해요. 앞 장에서 실수였던 이어서 실행되는 성질을 일부러 쓰는 모양이에요." + CONN)

# =====================================================================
# Python vs JS table
# =====================================================================
o = [sec("pyjs")] + head("파이썬과 비교", "하는 일은 같고 적는 모양이 달라요")
TB = [("참과 거짓", "True  False", "true  false"), ("같다, 다르다", "==  !=", "===  !=="), ("그리고, 또는, 아니다", "and  or  not", "&&  ||  !"),
      ("조건과 범위", "if 조건:  + 들여쓰기", "if (조건) { }"), ("그 밖의 조건", "elif", "else if"), ("한 줄로 고르기", "A if 조건 else B", "조건 ? A : B"),
      ("빈 리스트, 빈 배열", "False", "true"), ("값 여러 개 중 하나", "elif 이어 쓰기", "switch  case  break")]
o.append(f'<div style="position:absolute;left:96px;top:196px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:3px solid {INK}">'
         + p(f"width:460px;font-size:28px;font-weight:700;color:{SUB}", "하는 일") + p(f"width:600px;font-size:28px;font-weight:700;color:#3572A5", "파이썬 (12~28)") + p(f"flex:1;font-size:28px;font-weight:700;color:{JSC}", "JS (67)") + '</div>')
for k, (a, b, cc) in enumerate(TB):
    y = 258 + k * 84
    o.append(f'<div{rise(1 + k // 3)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:84px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">'
             + p(f"width:460px;font-size:30px;color:{INK}", e(a)) + p(f"width:600px;font-family:{MONO};font-size:30px;font-weight:700;color:#3572A5;white-space:pre", e(b))
             + p(f"flex:1;font-family:{MONO};font-size:30px;font-weight:700;color:{JSC};white-space:pre", e(cc)) + '</div>')
o.append(box(4, 88, 258 + 84 + 4, 1744, 76, RED, 4))
o.append(box(4, 88, 258 + 6 * 84 + 4, 1744, 76, RED, 4))
o.append(caption("헷갈리면 이 표로 돌아와요. 특히 === 와 빈 배열은 파이썬과 다르게 동작해요.", 962, 4))
W("pyjs", o, "파이썬과 JS의 조건문을 한 표에 모았어요. 참과 거짓은 소문자로, 같다는 등호 세 개로 써요. and, or, not은 기호로 바뀌어요. 범위는 콜론과 들여쓰기 대신 괄호와 중괄호로 정해요. elif는 else if, 한 줄 if는 물음표와 쌍점이에요. 빈 배열은 파이썬과 반대로 true예요. switch는 파이썬 수업에서 배우지 않은 문법이에요.")

# =====================================================================
# Part 5: errors
# =====================================================================
o = [sec("e-assign")] + head("오류와 함정 1", "if 안에 = 하나를 쓰면 비교가 아니라 값을 넣어요")
L = code("eassign")
ed = Ed(96, 210, 900, L, fs=30, tid="ed-ea")
o.append(ed.html())
xq = ed.cx(1, "if (qty ")
o.append(box(1, xq - 8, ed.ly(1) + 6, tw("=", 30) + 16, ed.fs * ed.lh - 12, RED, 4))
o.append(tag(ed.end(1) + 30, ed.cy(1), "qty에 10을 넣어요", RED, 1, 28))
c = Con(96, ed.top + ed.h + 30, 900, runrows("eassign"), fs=30, tid="con-ea", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(tag(1010, c.rcy(1), "3이었던 qty가 10으로 바뀌었어요", RED, 2, 28))
o.append(pycell(1060, 210, 764, ["qty = 3", "if qty = 10:", '    print("단체 주문이에요")'], ["SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?"], err=True, title="파이썬은 바로 알려 줘요", fs=24, attrs=fade(3)))
o.append(fix(1060, 560, "if (qty = 10)", "if (qty === 10)", 4, 30))
o.append(caption("JS는 오류 없이 넘어가요. 조건 자리에는 늘 === 를 써요.", 962, 5))
W("e-assign", o, "if 괄호 안에 등호 하나를 쓰면 비교가 아니라 넣기가 돼요. qty에 10이 들어가고, 10은 true로 보는 값이라 블록이 실행돼요. 오류 메시지도 없어요. 그 뒤로 qty는 3이 아니라 10이에요. 파이썬은 같은 코드를 문법 오류로 막고 등호 두 개를 쓰라고 알려 줘요. JS에서는 늘 등호 세 개를 써요." + CONN + PYN, ("p5", "오류와 함정"))

o = [sec("e-chain")] + head("오류와 함정 2", "9 <= hour < 18 은 JS에서 늘 true가 돼요")
L = code("echain")
ed = Ed(96, 210, 900, L, fs=32, tid="ed-ec")
o.append(ed.html())
c = Con(1060, 210, 764, runrows("echain"), fs=32, tid="con-ec", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(box(1, c.tx() - 8, c.ry(0) + 6, tw("true", 32) + 16, c.rh - 12, RED, 4))
o.append(tag(c.tx() + tw("true", 32) + 30, c.rcy(0), "20시인데 true", RED, 1, 28))
STEP = [("9 <= hour < 18", INK, "#FFFFFF"), ("true < 18", OR, "#F7EEDD"), ("1 < 18", OR, "#F7EEDD"), ("true", RED, FALSE_BG)]
for k, (s, col, bg) in enumerate(STEP):
    x = 96 + k * 440
    o.append(f'<div{rise(2 + (k > 1))}{DELAY((k % 2) * 120)} style="position:absolute;left:{x}px;top:490px;width:{380}px;height:110px;border-radius:16px;background:{bg};border:2px solid {LINE};display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{col}", e(s)) + '</div>')
    if k < 3:
        o.append(f'<div{rise(2 + (k > 0))} style="position:absolute;left:{x + 388}px;top:530px">' + arrow(44, "#B4B9C3") + '</div>')
o.append(label(96, 616, "앞에서부터 둘씩 풀어요", SUB, 28, fade(2)))
o.append(label(536, 616, "true를 숫자로 바꾸면 1", OR, 28, fade(3)))
o.append(pycell(96, 690, 860, ["hour = 20", "print(9 <= hour < 18)"], ["False"], title="파이썬은 범위로 읽어요", fs=24, attrs=fade(4)))
o.append(fix(1060, 760, "9 <= hour < 18", "hour >= 9 && hour < 18", 4, 28))
o.append(caption("범위는 비교 두 개를 && 로 이어요.", 962, 5))
W("e-chain", o, "파이썬 17에서 9 <= hour < 18로 범위를 썼어요. JS에 그대로 쓰면 오류 없이 엉뚱한 답이 나와요. JS는 앞에서부터 둘씩 계산해요. 9 <= 20은 true이고, true와 18을 비교할 때 true를 숫자 1로 바꿔요. 1 < 18이니 결과는 true예요. 저녁 8시인데 영업 중이라고 나와요. 범위는 hour >= 9 && hour < 18처럼 비교 두 개를 앰퍼샌드 두 개로 이어요." + CONN + PYN)

o = [sec("e-strcmp")] + head("오류와 함정 3", '글자 "10"과 "9"를 비교하면 "10"이 더 작아요')
rows = replrows("strcmp")
c = Con(96, 210, 980, rows, fs=30, tid="con-sc", repl=True)
o.append(c.html())
o.append(box(1, c.tx() - 10, c.ry(1) + 2, tw("false", 30) + 24, c.rh - 4, RED, 4))
o.append(tag(1110, c.rcy(1), "글자끼리는 첫 글자부터 견줘요", RED, 1, 28))
o.append(tag(1110, c.rcy(5), "숫자로 바꾸면 맞게 나와요", GR, 2, 28))
o.append(tag(1110, c.rcy(7), "사전 순서 비교", SUB, 3, 28))
CH = [('"1"', '"9"'), ("1", "9")]
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:850px;display:flex;flex-direction:row;gap:18px;align-items:center">'
         + chip('"10"', DT["str"], "#FFFFFF", 32, extra="border:2px solid #D5D8DE") + p(f"font-size:30px;color:{SUB}", "의 첫 글자") + chip('"1"', DT["str"], FALSE_BG, 32)
         + p(f"font-size:30px;color:{SUB}", "<") + chip('"9"', DT["str"], FALSE_BG, 32) + p(f"font-size:30px;color:{SUB}", "에서 이미 작아서 끝나요") + '</div>')
o.append(caption("폼에서 온 숫자 글자는 Number()로 바꾼 뒤 비교해요.", 962, 5))
W("e-strcmp", o, "글자끼리 비교하면 사전처럼 첫 글자부터 견줘요. 10의 첫 글자 1이 9보다 작아서 거기서 끝나고 false가 나와요. 숫자 10과 9는 당연히 10이 커요. 폼이나 주소에서 온 수량은 글자라서, 비교하기 전에 Number로 바꿔야 해요. apple과 banana처럼 영어 단어의 순서를 볼 때는 이 성질이 쓸모 있어요." + CONR)

o = [sec("e-python")] + head("오류와 함정 4", "파이썬 습관 세 가지가 터미널에 오류로 나와요")
c = Con(96, 196, 820, runrows("epy1"), fs=22, tid="con-py", prompt=False, rh=40, cmd="node main.js")
o.append(c.html())
for k, (ri, t, col) in enumerate(((0, "어느 파일의 몇째 줄인지", BL), (2, "^ 표시가 문제 자리를 가리켜요", OR), (4, "오류 이름과 설명", RED), (5, "Node가 거친 길이라 지금은 건너뛰어요", GRAY))):
    o.append(tag(950, c.rcy(ri), t, col, 1 + min(k, 2), 26, delay=120 if k == 3 else None))
o.append(box(3, c.tx() - 8, c.ry(4) + 4, tw(logv("epy1", 4), 22) + 16, c.rh - 8, RED, 4))
def errmsg(cid):
    return next(logv(cid, i) for i in range(len(NODE["files"][cid]["lines"])) if re.match(r"\w+Error: ", logv(cid, i)))
TY = 652
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{TY}px;width:1728px;height:50px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:3px solid {INK}">'
         + p(f"width:470px;font-size:26px;font-weight:700;color:{SUB}", "파이썬 습관") + p(f"width:640px;font-size:26px;font-weight:700;color:{SUB}", "터미널에 나오는 오류") + p(f"flex:1;font-size:26px;font-weight:700;color:{SUB}", "고치면") + '</div>')
ITEMS = [("epy1", 1, "if (qty > 3) {"), ("epy2", 3, "} else if (qty > 2) {"), ("epy3", 0, "const member = true;")]
for k, (cid, bi, good) in enumerate(ITEMS):
    o.append(f'<div{rise(4)}{DELAY(k * 100)} style="position:absolute;left:96px;top:{TY + 54 + k * 76}px;width:1728px;height:72px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + p(f"width:470px;font-family:{MONO};font-size:24px;font-weight:700;color:{RED};white-space:pre", e(code(cid)[bi]))
             + p(f"width:640px;font-family:{MONO};font-size:22px;color:{INK};white-space:pre", e(errmsg(cid)))
             + p(f"flex:1;font-family:{MONO};font-size:24px;font-weight:700;color:{GR};white-space:pre", e(good)) + '</div>')
o.append(caption("문법 오류가 있으면 파일 전체가 실행되지 않아서 위쪽 줄의 결과도 안 찍혀요.", 962, 5))
W("e-python", o, "파이썬 습관이 섞이면 node main.js를 쳤을 때 터미널에 오류가 나와요. 위 터미널은 첫째 경우예요. 맨 윗줄이 파일과 줄 번호, 그다음 줄이 그 줄의 코드, 꺾쇠 표시가 문제 자리예요. 빈 줄 아래가 오류 이름과 설명이에요. at으로 시작하는 줄은 Node가 파일을 읽어 들인 길이라 지금은 건너뛰어요. 첫째, if 뒤 조건에 괄호를 빼면 qty가 뜻밖의 이름이라는 SyntaxError가 나요. 둘째, elif를 쓰면 JS는 elif를 모르는 이름으로 읽고 뒤의 중괄호에서 SyntaxError를 내요. 셋째, 대문자 True는 정의되지 않은 이름이라 ReferenceError예요. 문법 오류가 있으면 파일 전체가 실행되지 않으니 위쪽 줄의 결과도 안 찍혀요." + CONN + " at으로 시작하는 줄 8개는 회색 한 줄로 줄여 그렸어요.")

o = [sec("e-switchnum")] + head("오류와 함정 5", 'switch는 === 로 견줘서 숫자 2와 글자 "2"가 안 맞아요')
L = code("switchnum")
ed = Ed(96, 210, 960, L, fs=30, tid="ed-sn")
o.append(ed.html())
o.append(underline(1, ed.cx(0, "const size = "), ed.cx(0, "const size = 2"), ed.ly(1) - 4, BL, 5))
o.append(underline(1, ed.cx(2, "  case "), ed.cx(2, '  case "2"'), ed.ly(3) - 4, RED, 5))
o.append(tag(ed.end(0) + 30, ed.cy(0), "숫자", BL, 1, 28))
o.append(tag(ed.end(2) + 30, ed.cy(2), "글자", RED, 1, 28))
c = Con(1120, 210, 704, runrows("switchnum"), fs=30, tid="con-sn", prompt=False, cmd="node main.js")
o.append(c.html())
o.append(tag(1140, c.top + c.h + 34, "2 === \"2\" 는 false", RED, 2, 28, lead=False, mono=True))
o.append(fix(1120, c.top + c.h + 100, 'case "2":', "case 2:", 3, 30))
o.append(note(1120, c.top + c.h + 190, 704, "글자로 받은 값이면 switch (Number(size))처럼 먼저 바꿔요.", SUB, 28, fade(3)))
o.append(caption("case 값과 견줄 값의 타입을 맞춰요.", 962, 4))
W("e-switchnum", o, "switch는 case를 견줄 때 등호 세 개를 써요. 그래서 타입이 다르면 안 맞아요. size는 숫자 2인데 case는 글자 2라서 default로 갔어요. 오류는 없어요. case를 숫자 2로 고치거나, 글자로 받은 값이면 Number로 바꾼 뒤 switch에 넣어요." + CONN)

# =====================================================================
# Part 6: real situations
# =====================================================================
o = [sec("x-order")] + head("실제 상황 1", "주문 금액을 사이즈, 단체 할인, 쿠폰까지 계산해요")
L = code("xorder")
ed = Ed(96, 196, 900, L, fs=24, tid="ed-xo", lh=1.38)
o.append(ed.html())
TRAIL = [(4, "54000", "4500 × 12"), (9, "66000", "L은 잔마다 +1000"), (13, "59400", "12잔 ≥ 10 → 10% 할인"), (16, "58400", "쿠폰이 있으면 -1000")]
for k, (li, v, why) in enumerate(TRAIL):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:1040px;top:{200 + k * 150}px;width:784px;height:126px;border-radius:16px;background:#FFFFFF;border-left:8px solid {[BL, PUR, TEAL, OR][k]};display:flex;flex-direction:column;justify-content:center;padding:0 28px;gap:6px">'
             + p(f"font-family:{MONO};font-size:38px;font-weight:700;color:{INK}", f"total = {v}") + p(f"font-size:26px;color:{SUB}", e(why)) + '</div>')
    bx, by, bw, bh = ed.band(li)
    o.append(tint(1 + k, bx, by, bw, bh, [BL, PUR, TEAL, OR][k], 0.25))
c = Con(1040, 810, 784, runrows("xorder"), fs=30, tid="con-xo", prompt=False, tabs=False, cmd="node main.js")
o.append(c.html().replace(">58400</span>", f'{COUNT(5)}>58400</span>', 1))
o.append(caption("switch로 사이즈, if로 할인, 참 같은 값으로 쿠폰을 봤어요.", 962, 5))
W("x-order", o, "오늘 배운 것을 섞어서 주문 금액을 계산해요. 먼저 가격과 수량을 곱해 54000원이에요. switch로 사이즈를 봐서 L이면 잔마다 1000원을 더해 66000원이 돼요. 12잔이라 단체 할인 조건이 true여서 0.9를 곱해 59400원이에요. 쿠폰 글자가 비어 있지 않으니 참으로 보고 1000원을 빼서 58400원이에요. 쿠폰이 빈 글자였다면 거짓으로 보고 건너뛰었을 거예요." + CONN, ("p6", "실제 상황"))

o = [sec("x-hours")] + head("실제 상황 2", "요일과 시간으로 지금 주문할 수 있는지 알려 줘요")
L = code("xhours")
ed = Ed(96, 200, 1060, L, fs=26, tid="ed-xh")
o.append(ed.html())
c = Con(96, ed.top + ed.h + 24, 1060, runrows("xhours"), fs=28, tid="con-xh", prompt=False, cmd="node main.js")
o.append(c.html())
# timeline
TX, TW_ = 1220, 600
def hx(h):
    return TX + (h - 6) / 18 * TW_
o.append(label(TX, 200, "영업 시간", SUB, 28, fade(1)))
for k, (nm, op, col) in enumerate((("평일", 8, BL), ("주말", 10, TEAL))):
    y = 310 + k * 140
    o.append(label(TX, y - 46, nm, col, 28, fade(1)))
    o.append(f'<div{fade(1)} style="position:absolute;left:{TX}px;top:{y}px;width:{TW_}px;height:40px;border-radius:20px;background:#E6E3DC"></div>')
    o.append(f'<div{WIPE(1 + k)} style="position:absolute;left:{hx(op):.0f}px;top:{y}px;width:{hx(22) - hx(op):.0f}px;height:40px;border-radius:20px;background:{col}"></div>')
    o.append(label(hx(op) - 14, y + 48, str(op), col, 24, fade(1 + k), mono=True))
    o.append(label(hx(22) - 20, y + 48, "22", col, 24, fade(1 + k), mono=True))
o.append(f'<div{rise(3)} style="position:absolute;left:{hx(9) - 2:.0f}px;top:280px;width:4px;height:280px;background:{RED}"></div>')
o.append(label(hx(9) - 70, 570, "토요일 9시", RED, 26, rise(3)))
o.append(note(TX, 640, 600, "weekend가 true라 여는 시간은 10이에요. 9시는 10시 전이라 else로 가요.", INK, 28, fade(4)))
o.append(caption("|| 로 주말을 묻고, 삼항으로 여는 시간을 골라, && 로 범위를 확인했어요.", 962, 5))
W("x-hours", o, "카페는 평일 8시, 주말 10시에 열고 모두 22시에 닫아요. day가 토 또는 일이면 weekend가 true예요. 삼항 연산자로 주말이면 10, 아니면 8을 여는 시간으로 골라요. 지금 시간이 여는 시간 이상이고 22시보다 작으면 주문할 수 있어요. 토요일 9시는 여는 시간 10보다 일러서 문을 닫았다고 나와요. 범위는 앞에서 본 것처럼 && 로 이었어요." + CONN)

o = [sec("x-form")] + head("실제 상황 3", "폼에서 온 수량 글자를 검사하고 숫자로 바꿔요")
L = code("xform_3")
spans = {0: jsyn("const qtyText = ") + f'<span id="xf-v" style="color:{JS["str"]}">"3"</span>' + jsyn(";")}
ed = Ed(96, 200, 900, L, fs=28, tid="ed-xf", spans=spans)
o.append(ed.html())
RUNS = [("xform_3", '"3"'), ("xform_empty", '""'), ("xform_bad", '"3잔"')]
o.append(f'<div style="position:absolute;left:1040px;top:200px;width:784px;height:56px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:220px;font-size:28px;font-weight:700;color:{SUB}", "qtyText") + p(f"flex:1;font-size:28px;font-weight:700;color:{SUB}", "터미널") + '</div>')
for k, (cid, v) in enumerate(RUNS):
    y = 262 + k * 110
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:1040px;top:{y}px;width:784px;height:104px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:220px;font-family:{MONO};font-size:32px;font-weight:700;color:{DT['str']}", e(v))
             + p(f"flex:1;font-family:{MONO};font-size:30px;color:{DT['ink']}", e(logv(cid))) + '</div>')
ROW_LINE = {0: 2, 1: 4, 2: 6}
for k, li in ROW_LINE.items():
    o.append(tag(ed.end(li) + 24, ed.cy(li), ["빈 글자는 거짓", "숫자면 0보다 커요", "NaN > 0 은 false"][k], [OR, GR, PUR][k], 1 + k, 24))
c = Con(1040, 656, 784, runrows("xform_plus"), fs=28, tid="con-xf", prompt=False, tabs=False, cmd="node main.js")
o.append(f'<div{rise(4)}>' + c.html() + '</div>')
o.append(label(1040, 604, 'qtyText + 1 과 Number(qtyText) + 1', SUB, 26, rise(4), mono=True))
o.append(caption("58의 폼 값은 글자로 와요. 비었는지 먼저 보고, Number()로 바꾼 뒤 계산해요.", 962, 5))
W("x-form", o, "58에서 폼을 보내면 값이 주소에 글자로 실렸어요. JS로 그 값을 받아도 글자예요. 그래서 먼저 비었는지 보고, Number로 바꾼 뒤 0보다 큰지 확인해요. 빈 글자는 거짓으로 보니 느낌표를 붙이면 true가 되어 첫 블록이 실행돼요. 3잔은 NaN이 되고, NaN은 어떤 비교도 false라서 마지막 else로 가요. 바꾸지 않고 1을 더하면 31이 되니 계산 전에는 꼭 바꿔요. 폼에서 값을 꺼내는 코드는 이후 DOM 수업에서 배워요." + CONN)

# =====================================================================
# closing
# =====================================================================
o = [sec("trouble")] + head("막힐 때", "결과가 이상하면 이 표부터 봐요")
TR = [("1 더했는데 31이 나와요", "글자 + 숫자는 이어 붙여요", "Number(값) + 1"), ("같은 값인데 다르다고 나와요", "=== 는 타입까지 견줘요", "Number()로 타입을 맞춰요"),
      ("if가 늘 실행돼요", "조건에 = 하나를 썼어요", "=== 로 고쳐요"), ("저녁인데 영업 중이래요", "9 <= hour < 18 을 썼어요", "hour >= 9 && hour < 18"),
      ("switch가 여러 줄을 찍어요", "break를 빼먹었어요", "case마다 break;"), ("SyntaxError가 나요", "괄호, 중괄호, elif", "if (조건) { } else if")]
o.append(f'<div style="position:absolute;left:96px;top:196px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:3px solid {INK}">'
         + p(f"width:560px;font-size:28px;font-weight:700;color:{SUB}", "이럴 때") + p(f"width:540px;font-size:28px;font-weight:700;color:{SUB}", "이유") + p(f"flex:1;font-size:28px;font-weight:700;color:{SUB}", "이렇게") + '</div>')
for i, (a, b, cc) in enumerate(TR):
    y = 258 + i * 110
    o.append(f'<div{rise(1)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:110px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + p(f"width:560px;font-size:30px;font-weight:700;color:{RED};word-break:keep-all", e(a)) + p(f"width:540px;font-size:28px;color:{INK};word-break:keep-all", e(b))
             + p(f"flex:1;font-family:{MONO};font-size:28px;font-weight:700;color:{GR}", e(cc)) + '</div>')
W("trouble", o, "막히면 이 표를 봐요. 1을 더했는데 31이 나오면 글자에 더한 거예요. 같은 값인데 다르다고 하면 타입이 달라요. if가 늘 실행되면 등호 하나를 썼는지 봐요. 범위 비교는 && 로 이어요. switch가 여러 줄을 찍으면 break를 확인해요. SyntaxError는 파이썬 습관에서 자주 나와요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "언제 무엇을 쓰는지 한 장에 모았어요")
RC = [("+ - * / % **", BL, "계산해요. 글자가 끼면 Number()부터", "price * qty"), ("+=  ++", BL, "변수 값을 더해서 다시 담아요", "total += 1000;"),
      ("=== !== > <", TEAL, "비교해서 true나 false를 얻어요", "qty >= 10"), ("&& || !", TEAL, "조건을 묶거나 뒤집어요", "a >= 9 && a < 18"),
      ("if / else if / else", PUR, "조건이 범위이거나 여럿 섞일 때", "if (qty >= 10) { }"), ("조건 ? A : B", PUR, "두 값 중 하나를 고를 때", "member ? 500 : 0"),
      ("switch", OR, "값 하나를 정해진 몇 개와 견줄 때", 'case "L": ... break;')]
for i, (k, c_, d, ex) in enumerate(RC):
    y = 200 + i * 104
    o.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:96px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             + p(f"width:400px;font-family:{MONO};font-size:30px;font-weight:700;color:{c_};white-space:pre", e(k))
             + p(f"flex:1;font-size:30px;color:{INK};word-break:keep-all", e(d))
             + p(f"width:500px;font-family:{MONO};font-size:28px;font-weight:700;color:{c_};background:#FFFFFF;border-radius:10px;padding:8px 18px;white-space:nowrap", e(ex)) + '</div>')
o.append(caption("다음 68에서는 조건이 true인 동안 같은 일을 되풀이하는 반복문을 배워요.", 962, 2))
W("recap", o, "오늘 쓴 것을 언제 쓰는지 정리해요. 계산은 산술 연산자로 하고, 글자가 끼면 먼저 Number로 바꿔요. 비교하면 true나 false가 나오고, 논리 연산자로 묶어요. 범위나 섞인 조건은 if와 else if, 둘 중 하나는 삼항, 정해진 값 몇 개 중 하나는 switch예요. 68에서는 조건이 true인 동안 되풀이하는 반복문을 배워요.")

o = [sec("cheatsheet")] + head("한 장 요약", "조건문 모양 한눈에 보기")
SA = ["// 비교는 늘 ===", "if (qty >= 10 && member) {", "  total *= 0.9;", "} else if (qty >= 5) {", "  total -= 500;", "} else {", "  total += 0;", "}", "", "// 둘 중 하나", "const fee = member ? 0 : 500;"]
SB = ["switch (size) {", '  case "M":', "    total += 500;", "    break;", '  case "L":', "    total += 1000;", "    break;", "  default:", "    total += 0;", "}"]
eda = Ed(96, 196, 900, SA, fs=30, tid="ed-ch1", lh=1.45)
edb = Ed(1030, 196, 794, SB, fs=30, tid="ed-ch2", lh=1.45, h=eda.h)
o.append(eda.html())
o.append(edb.html())
o.append(f'<div style="position:absolute;left:96px;top:{eda.top + eda.h + 36}px;width:1728px;display:flex;flex-direction:column;gap:14px">'
         + '<div style="display:flex;flex-direction:row;gap:14px;align-items:center">' + p(f"width:200px;font-size:26px;font-weight:700;color:{FALSE_C}", "거짓으로 봐요") + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{FALSE_C}", e('false 0 "" null undefined NaN')) + '</div>'
         + '<div style="display:flex;flex-direction:row;gap:14px;align-items:center">' + p(f"width:200px;font-size:26px;font-weight:700;color:{SUB}", "글자 → 숫자") + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{BL}", e('Number("3") → 3')) + '</div>'
         + '<div style="display:flex;flex-direction:row;gap:14px;align-items:center">' + p(f"width:200px;font-size:26px;font-weight:700;color:{SUB}", "실행하기") + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", e('node main.js')) + p(f"font-size:26px;color:{SUB}", "짧은 식은 node만 치고 &gt; 뒤에") + '</div></div>')
W("cheatsheet", o, "오늘 쓴 모양을 한 장에 모았어요. 비교는 늘 등호 세 개, 범위와 섞인 조건은 if와 else if, 둘 중 하나는 삼항, 정해진 값은 switch와 break예요. 아래에는 거짓으로 보는 값 여섯 개, 글자를 숫자로 바꾸는 법, 실행하는 명령을 적었어요. 68에서 반복문을 배워요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "bigpic", "smallest",
        "arith", "assign", "plus", "convert",
        "compare", "eq", "logic", "truthy",
        "ifelse", "elseif", "ternary", "switch", "switchif", "nobreak", "group", "pyjs",
        "e-assign", "e-chain", "e-strcmp", "e-python", "e-switchnum",
        "x-order", "x-hours", "x-form", "trouble", "recap", "cheatsheet"]
assert sorted(w for w in want if w != "toc") == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.clear()
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"}, "p1": {"description": "왜 필요한가와 큰 그림", "start": "why"}, "p2": {"description": "연산과 형 변환", "start": "arith"},
                 "p3": {"description": "비교와 논리", "start": "compare"}, "p4": {"description": "if와 switch", "start": "ifelse"}, "p5": {"description": "오류와 함정", "start": "e-assign"},
                 "p6": {"description": "실제 상황", "start": "x-order"}, "end": {"description": "정리", "start": "trouble"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", BL, "왜 필요한가와 큰 그림", "why", "smallest"), ("Code", OR, "연산과 형 변환", "arith", "convert"), ("Search", TEAL, "비교와 논리", "compare", "truthy"),
          ("Settings", PUR, "if와 switch", "ifelse", "pyjs"), ("Warning", RED, "오류와 함정", "e-assign", "e-switchnum"), ("Star", GR, "실제 상황", "x-order", "x-form")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.35;color:{INK}">오늘의 순서</h2>']
for i, (ic, c_, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c_}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c_}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 조건이 왜 필요한지 보고 가장 작은 if를 돌려요. 2파트는 산술 연산과 형 변환, 3파트는 비교와 논리, 참 같은 값이에요. 4파트에서 if, else if, 삼항, switch를 파이썬과 견줘요. 5파트는 오류 없이 틀리는 함정과 파이썬 습관, 6파트는 주문 금액, 영업 시간, 폼 값 검사예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-02T09:00:00Z"}, "lists": "js", "title": "JS 2: 연산과 조건", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
