"""Generates every slide of the JS 1 deck (66: starting JavaScript, values and variables) and slides/deck.json.

Story: after HTML (54-59) and CSS (60-61) the 우리 카페 page has a button that does nothing when pressed. JavaScript is
what makes it move, and it runs in two places: the browser (70) and Node.js on your own computer (from today). Part 1:
why (the button, the big picture of main.js in a browser and in Node.js, uv run beside node). Part 2: running it
(installing Node.js and node -v, ~/js-basics with main.js only, the VS Code terminal, node main.js, the Node REPL,
console.log, comments, semicolons and what Prettier does). Part 3: variables (let, const, var only to read, names).
Part 4: kinds of values (number, string, boolean, undefined and null, typeof). Part 5: strings (template literals beside
Python f-strings, length, s[0] and at(-1), toUpperCase, includes, split) and the whole Python comparison. Part 6: four
mistakes with their real messages, a trouble table, then three real situations at 우리 카페. Recap and cheat sheet.

Every terminal line in the deck is real: tools/node_demo.py copies each tools/steps/*/main.js into
/Users/haneul/js-basics and runs node main.js (Node.js 22) in a pseudo terminal, so the colours are the ones the VS Code
terminal shows; the REPL lines run in node's own REPL with colours on. Output is in tools/out/node.json. The two browser
pages on the "why" slide are real Chromium shots from tools/demo.js. The Prettier and Python output comes from
tools/demo.sh. The VS Code terminal panel is drawn from those lines.

Layout rules (Stageshow skill, github.com/benjitaylor/skills: SKILL.md, craft.md, framing.md, annotations.md,
motion.md, teaching.md, verify.md, review.md read for this deck):
1. one focal object per slide: the editor, the terminal or one diagram; the rest small and quiet (framing.md 1)
2. terms are labelled on the code with leader tags, not in cards (annotations.md: a leader explains one value)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. real strings only where the eye lands; the terminal holds only the lines the step prints (craft.md, Restraint)
5. values move instead of swapping: the let box changes its value in place, + morphs into a template literal
6. a comparison changes one thing (teaching.md): the same line in Python and in JavaScript, side by side
7. one colour per meaning on every slide: Python blue-grey, JavaScript mustard, error red, the value box green
8. real chrome only where it helps: VS Code dark editor (54's look), the VS Code terminal panel, a browser bar
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: bash tools/demo.sh > tools/demo.log 2>&1 && python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "out")
D = json.load(open(os.path.join(SHOTS, "demo.json")))
N = json.load(open(os.path.join(SHOTS, "node.json")))
DEMOLOG = open(os.path.join(HERE, "demo.log")).read()
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"           # JavaScript chapters' eyebrow and JS colour (agreed with 67-70)
PYC = SLATE               # Python side of every comparison
JSBG, PYBG = "#F6EED8", "#E6EBF1"
K1, K2, K3, K4, K5, K6 = JSC, BL, TEAL, MAG, PUR, RED
REAL = " 터미널 출력은 Node.js 22로 main.js를 실제로 실행한 결과예요. 파일 경로는 컴퓨터마다 달라요."
REALB = " 브라우저 화면은 실제 Chromium으로 연 캡처예요. 리눅스에서 찍어서 맑은 고딕 대신 나눔고딕으로 보여요."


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
    return p(f"position:absolute;left:{left}px;top:{top}px;width:{w}px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def fly(order, src):
    return f' data-build-in="fly order {order}" data-from="{src}"'


def label(x, y, text, color, size=28, attrs="", mono=False, w=None, weight=700):
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:{weight};line-height:1.4;color:{color}", e(text), attrs)


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, mono=False):
    """A leader label '← text' centred on y. No box."""
    at = fade(order) if order else ""
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.72:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def note(x, y, w, text, color=SUB, size=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


def chip(text, color, bg, fs=28, attrs="", mono=True):
    return p(f"display:inline-block;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.25;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:nowrap", e(text), attrs)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def arrow(w=60, color="#C9CED8", attrs="", style=""):
    return f'<x-shape{attrs} kind="arrow-right" style="width:{w}px;height:30px;flex:none;background:{color};{style}"></x-shape>'


def tw(s, fs):
    """Rendered width of a code string: Hangul about one em, the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (1.0 if '가' <= ch <= '힣' else 0.6) for ch in s)


def mono(s, color=INK, fs=28, w=700):
    return f'<span style="font-family:{MONO};font-size:{fs}px;font-weight:{w};color:{color}">{e(s)}</span>'


def tint_x(order, x, y, w, h, color, alpha=0.22, r=6):
    """A colour band that fades in with MARK, for pairing code with code."""
    c = color.lstrip("#")
    rr, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f'<div{MARK(order)} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{r}px;background:rgba({rr},{g},{b},{alpha})"></div>'


def band(x, y, w, h, color, alpha=0.18, attrs=""):
    c = color.lstrip("#")
    rr, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:rgba({rr},{g},{b},{alpha});border-left:6px solid {color}"></div>'


def card(x, y, w, h, inner, attrs="", border=LINE, bg="#FFFFFF", pad=28, gap=14, r=18, extra=""):
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border:3px solid {border};border-radius:{r}px;padding:{pad}px;'
            f'display:flex;flex-direction:column;gap:{gap}px;{extra}">{inner}</div>')


# ---------- syntax colours (VS Code Dark Modern) ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
C = {"kw": "#569CD6", "ctl": "#C586C0", "str": "#CE9178", "num": "#B5CEA8", "fn": "#DCDCAA", "var": "#9CDCFE", "cls": "#4EC9B0",
     "punct": "#CCCCCC", "com": "#6A9955", "text": "#CCCCCC", "tag": "#569CD6", "attr": "#9CDCFE", "angle": "#808080"}
JS_KW = {"const", "let", "var", "typeof", "true", "false", "null", "undefined", "new", "function", "return"}
PY_KW = {"True", "False", "None", "def", "return", "in", "if", "for", "import"}
PY_BI = {"print", "len", "type", "str", "int", "float"}


def sp(kind, s):
    return f'<span style="color:{C[kind]}">{e(s)}</span>'


JS_TOK = re.compile(r'(//.*$|/\*.*?\*/|`(?:\\.|[^`])*`|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\d+(?:\.\d+)?|[A-Za-z_$][\w$]*|\s+|.)')


def jsyn(line, in_comment=False):
    """One JavaScript line to coloured spans."""
    if in_comment:
        return sp("com", line)
    out, toks = [], [t for t in JS_TOK.findall(line)]
    for i, t in enumerate(toks):
        prev = next((x for x in reversed(toks[:i]) if not x.isspace()), "")
        nxt = next((x for x in toks[i + 1:] if not x.isspace()), "")
        if t.startswith("//") or t.startswith("/*"):
            out.append(sp("com", t))
        elif t.startswith("`"):
            parts = re.split(r"(\$\{[^}]*\})", t)
            for q in parts:
                if q.startswith("${"):
                    out.append(sp("kw", "${") + jsyn(q[2:-1]) + sp("kw", "}"))
                elif q:
                    out.append(sp("str", q))
        elif t[0] in "\"'":
            out.append(sp("str", t))
        elif re.match(r"\d", t):
            out.append(sp("num", t))
        elif re.match(r"[A-Za-z_$]", t):
            if t in JS_KW:
                out.append(sp("kw", t))
            elif t == "console":
                out.append(sp("cls", t))
            elif nxt == "(":
                out.append(sp("fn", t))
            else:
                out.append(sp("var", t))
        elif t.isspace():
            out.append(t)
        else:
            out.append(sp("punct", t))
    return "".join(out)


PY_TOK = re.compile(r'(#.*$|f"(?:\\.|[^"])*"|"(?:\\.|[^"])*"|\d+(?:\.\d+)?|[A-Za-z_]\w*|\s+|.)')


def pysyn(line):
    out = []
    toks = PY_TOK.findall(line)
    for i, t in enumerate(toks):
        nxt = next((x for x in toks[i + 1:] if not x.isspace()), "")
        if t.startswith("#"):
            out.append(sp("com", t))
        elif t.startswith('f"'):
            out.append(sp("kw", "f"))
            for q in re.split(r"(\{[^}]*\})", t[1:]):
                if q.startswith("{"):
                    out.append(sp("kw", "{") + sp("var", q[1:-1]) + sp("kw", "}"))
                elif q:
                    out.append(sp("str", q))
        elif t.startswith('"'):
            out.append(sp("str", t))
        elif re.match(r"\d", t):
            out.append(sp("num", t))
        elif re.match(r"[A-Za-z_]", t):
            if t in PY_KW:
                out.append(sp("kw", t))
            elif t in PY_BI or nxt == "(":
                out.append(sp("fn", t))
            else:
                out.append(sp("var", t))
        elif t.isspace():
            out.append(t)
        else:
            out.append(sp("punct", t))
    return "".join(out)


def hsyn(line):
    """HTML line to coloured spans (VS Code's default HTML colours)."""
    out = []
    for chunk in re.split(r"(<!--.*?-->|<[^>]*>)", line):
        if not chunk:
            continue
        if chunk.startswith("<!--"):
            out.append(sp("com", chunk))
        elif chunk.startswith("<"):
            m = re.match(r"<(/?)([!a-zA-Z0-9]+)(.*?)(/?)>$", chunk, re.S)
            if not m:
                out.append(sp("text", chunk))
                continue
            sl, name, rest, end = m.groups()
            out.append(f'<span style="color:{C["angle"]}">&lt;{sl}</span>{sp("tag", name)}')
            for a in re.split(r'(\s+|[a-zA-Z-]+="[^"]*"|[a-zA-Z-]+)', rest):
                if not a:
                    continue
                am = re.match(r'([a-zA-Z-]+)="([^"]*)"$', a)
                if am:
                    out.append(sp("attr", am.group(1)) + sp("text", "=") + sp("str", f'"{am.group(2)}"'))
                elif a.strip():
                    out.append(sp("attr", a))
                else:
                    out.append(a)
            out.append(f'<span style="color:{C["angle"]}">{end}&gt;</span>')
        else:
            out.append(sp("text", chunk))
    return "".join(out)


ED_TABH, ED_PAD = 54, 18
ICON = {"js": ("JS", "#CBCB41"), "html": ("&lt;/&gt;", "#E8590C"), "py": ("py", "#3B8EDB"), "css": ("#", "#3A9BDC")}


class Ed:
    """A VS Code editor box; remembers its geometry so overlays can be placed on line i."""
    def __init__(self, left, top, w, lines, fname="main.js", fs=30, nums=None, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", toks=None, dot=False):
        self.left, self.top, self.w, self.lines, self.fs, self.lh = left, top, w, lines, fs, lh
        self.nums = nums or list(range(1, len(lines) + 1))
        self.lang = fname.rsplit(".", 1)[-1]
        self.gut = int(fs * 0.6 * max(len(str(n)) for n in self.nums) + 44)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder, self.toks, self.dot = tid, attrs, fname, folder, toks, dot

    def ly(self, i):
        return self.top + ED_TABH + ED_PAD + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, prefix):
        return self.left + self.gut + tw(prefix, self.fs)

    def rect(self, i, prefix, text, pad=4):
        """(x, y, w, h) of `text` that starts after `prefix` on line i."""
        return (self.cx(i, prefix) - pad, self.ly(i) + 2, tw(text, self.fs) + 2 * pad, self.fs * self.lh - 4)

    def band(self, i, n=1):
        return (self.left + self.gut - 8, self.ly(i), self.w - self.gut + 8, n * self.fs * self.lh)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lhp = self.fs * self.lh
        rows, incom = [], False
        for k, l in enumerate(self.lines):
            if self.lang == "js":
                start_c = incom or l.strip().startswith("/*")
                c = jsyn(l, start_c) if l else "&#160;"
                if l.strip().startswith("/*") and "*/" not in l:
                    incom = True
                if incom and "*/" in l:
                    incom = False
            elif self.lang == "py":
                c = pysyn(l) if l else "&#160;"
            elif self.lang == "html":
                c = hsyn(l) if l else "&#160;"
            else:
                c = e(l) if l else "&#160;"
            if self.toks and k in self.toks:
                c = self.toks[k]
            rows.append(f'<div style="display:flex;flex-direction:row;height:{lhp:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.nums[k]))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lhp:.1f}px;white-space:pre;color:{C['text']}", c) + '</div>')
        ic, icc = ICON.get(self.lang, ("", "#FFFFFF"))
        dot = '<div style="width:14px;height:14px;border-radius:50%;background:#FFFFFF;margin-left:4px"></div>' if self.dot else ""
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:{icc}", ic)
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + dot + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


def code_of(step):
    return N["steps"][step]["code"].rstrip("\n").split("\n")


# ---------- the VS Code terminal panel with real Node.js output ----------
TC = {"": "#CCCCCC", "yellow": "#E5E510", "grey": "#8A8F98", "green": "#23D18B", "cyan": "#29B8DB", "red": "#F14C4C", "magenta": "#D670D6", "bold": "#FFFFFF"}
CON_TAB = 48


def rows_of(step, elide=True, cmd=True):
    """Terminal rows of `node main.js` for a step. elide folds Node's 'at ...' stack lines into one marked row."""
    lines = N["steps"][step]["lines"]
    return lines_rows(lines, elide, "node main.js" if cmd else None)


def lines_rows(lines, elide=True, cmd=None):
    out = [{"k": "cmd", "text": cmd}] if cmd else []
    i = 0
    while i < len(lines):
        t = "".join(s["s"] for s in lines[i])
        if elide and t.startswith("    at "):
            j = i
            while j < len(lines) and "".join(s["s"] for s in lines[j]).startswith("    at "):
                j += 1
            out.append({"k": "gap", "text": f"⋯ at 줄 {j - i}개 생략 (Node 안쪽 위치)"})
            i = j
            continue
        out.append({"k": "line", "parts": lines[i]})
        i += 1
    return out


def R(expr):
    """A line typed into the Node REPL and what came back."""
    x = next(r for r in N["repl"] if r["expr"] == expr)
    return [{"k": "in", "text": expr}] + [{"k": "line", "parts": l} for l in x["lines"]]


def rres(expr):
    x = next(r for r in N["repl"] if r["expr"] == expr)
    return " ".join("".join(s["s"] for s in l) for l in x["lines"])


def rtext(r):
    if r["k"] == "line":
        return "".join(s["s"] for s in r["parts"])
    if r["k"] == "cmd":
        return "$ " + r["text"]
    if r["k"] == "in":
        return "> " + r["text"]
    return r["text"]


class Con:
    """The VS Code terminal panel (dark). rows: dicts made by rows_of(), lines_rows() and R().
    ry(i), row_h(i) and part_x(i, k) count only the rows after the leading `$ node main.js` row, so row 0 is the
    first printed line."""
    def __init__(self, left, top, w, rows, fs=26, tid=None, attrs="", h=None, prompt=False, row_attrs=None, repl=False):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.tid, self.attrs, self.prompt, self.repl = tid, attrs, prompt, repl
        self.row_attrs = row_attrs or {}
        self.lh = round(fs * 1.45)
        self.pad = 22
        self.off = 1 if rows and rows[0]["k"] == "cmd" else 0
        avail = w - 2 * self.pad - 4
        self.n = [max(1, math.ceil((tw(rtext(r), fs) - 0.5) / avail)) if r["k"] != "gap" else 1 for r in rows]
        body = sum(self.n) * self.lh + (self.lh if prompt else 0)
        self.h = h or int(CON_TAB + 2 * 14 + body)

    def _ry(self, j):
        return self.top + CON_TAB + 14 + sum(self.n[:j]) * self.lh

    def ry(self, i):
        return self._ry(i + self.off)

    def row_h(self, i):
        return self.n[i + self.off] * self.lh

    def rcy(self, i):
        return self.ry(i) + self.row_h(i) / 2

    def text_x(self):
        return self.left + self.pad

    def row_box(self, i):
        return (self.left, self.ry(i), self.w, self.row_h(i))

    def part_x(self, i, k):
        """x where the k-th space-separated word of printed row i starts."""
        words = rtext(self.rows[i + self.off]).split(" ")
        before = " ".join(words[:k]) + (" " if k else "")
        return self.text_x() + tw(before, self.fs)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        fs = self.fs
        out = [f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:#181818;border:2px solid #2B2B2B;border-radius:14px;overflow:hidden">',
               f'<div style="height:{CON_TAB}px;background:#1F1F1F;border-bottom:1px solid #2B2B2B;display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 22px;font-family:{SANS};font-size:19px;color:#9D9D9D;letter-spacing:0.5px">'
               f'<span>PROBLEMS</span><span>OUTPUT</span><span style="color:#E7E7E7;border-bottom:2px solid #0078D4;padding:9px 0">TERMINAL</span>'
               f'<span style="margin-left:auto">{"node" if self.repl else "zsh"}</span></div>']
        for j, r in enumerate(self.rows):
            k = r["k"]
            y = self._ry(j) - self.top
            h = self.n[j] * self.lh
            if k == "cmd":
                body = f'<span style="color:#23D18B">$</span> ' + e(r["text"])
            elif k == "in":
                body = '&gt; ' + e(r["text"])
            elif k == "gap":
                body = f'<span style="font-family:{SANS};font-size:{fs * 0.78:.0f}px;color:#8A8F98;border:1px dashed #5A5F68;border-radius:8px;padding:1px 12px">{e(r["text"])}</span>'
            else:
                body = "".join(f'<span style="color:{TC.get(s["c"], "#CCCCCC")};{"font-weight:700;" if s["c"] == "bold" else ""}">{e(s["s"])}</span>' for s in r["parts"]) or "&#160;"
            ra = self.row_attrs.get(j - self.off, "")
            out.append(f'<div{ra} style="position:absolute;left:{self.pad}px;top:{y}px;width:{self.w - 2 * self.pad - 4}px;height:{h}px;font-family:{MONO};font-size:{fs}px;line-height:{self.lh}px;color:#CCCCCC;white-space:pre-wrap;word-break:break-all">{body}</div>')
        if self.prompt:
            y = self._ry(len(self.rows)) - self.top
            mk = "&gt;&#160;" if self.repl else '<span style="color:#23D18B">$</span>&#160;'
            out.append(f'<div style="position:absolute;left:{self.pad}px;top:{y}px;height:{self.lh}px;display:flex;flex-direction:row;align-items:center;font-family:{MONO};font-size:{fs}px;color:#CCCCCC;white-space:pre">'
                       f'{mk}<span style="width:{fs * 0.55:.0f}px;height:{fs * 1.1:.0f}px;background:#CCCCCC"></span></div>')
        out.append('</div>')
        return "".join(out)


# ---------- browser window with a real Chromium screenshot ----------
BR_BAR = 62
SHOT_W = 640


def crop_b64(name, y0, y1, cw=SHOT_W):
    im = Image.open(os.path.join(SHOTS, name + ".png")).convert("RGB")
    im = im.crop((0, int(y0 * 2), int(cw * 2), min(im.height, int(y1 * 2))))
    im = im.quantize(256, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


class Br:
    def __init__(self, left, top, w, h, shot, url="127.0.0.1:3000/index.html", y0=0, tid=None, attrs="", cw=SHOT_W):
        self.left, self.top, self.w, self.h, self.shot, self.url, self.y0, self.cw = left, top, w, h, shot, url, y0, cw
        self.s = w / cw
        self.tid, self.attrs = tid, attrs

    def X(self, x):
        return self.left + x * self.s

    def Y(self, y):
        return self.top + BR_BAR + (y - self.y0) * self.s

    def box(self, b, pad=0):
        x, y, w, h = b
        return (self.X(x) - pad, self.Y(y) - pad, w * self.s + 2 * pad, h * self.s + 2 * pad)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        ch = self.h - BR_BAR
        b64 = crop_b64(self.shot, self.y0, self.y0 + ch / self.s, self.cw)
        bar = (f'<div style="position:absolute;left:0;top:0;width:{self.w}px;height:{BR_BAR}px;background:#E9EBEF;border-bottom:2px solid #D3D7DE;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 20px">'
               + "".join(f'<div style="width:16px;height:16px;flex:none;border-radius:50%;background:{c}"></div>' for c in ("#EC6A5E", "#F4BF4F", "#61C554"))
               + f'<div style="margin-left:16px;flex:1;height:38px;border-radius:19px;background:#FFFFFF;display:flex;align-items:center;padding:0 20px">'
               + p(f"font-family:{SANS};font-size:21px;color:#4A5262;white-space:nowrap", e(self.url)) + '</div></div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:#FFFFFF;border-radius:14px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                + bar + f'<img src="data:image/png;base64,{b64}" style="position:absolute;left:0;top:{BR_BAR}px;width:{self.w}px">' + '</div>')


def term(x, y, w, lines, fs=28, attrs="", tid=None, h=None):
    """A dark terminal panel: lines are (kind, text) with kind 'cmd' or 'out'."""
    idt = f' id="{tid}"' if tid else ""
    lh = fs * 1.55
    hh = h or int(56 + 36 + len(lines) * lh)
    body = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;white-space:pre;color:{'#E6E9EF' if k == 'cmd' else '#BFC6D4'}",
                     (f'<span style="color:#7EE787">$</span> ' + e(t)) if k == "cmd" else e(t)) for k, t in lines)
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:#151A23;border-radius:16px;overflow:hidden">'
            f'<div style="height:44px;background:#252B36;display:flex;align-items:center;padding:0 20px;gap:10px">'
            + "".join(f'<div style="width:14px;height:14px;border-radius:50%;background:{c}"></div>' for c in ("#EC6A5E", "#F4BF4F", "#61C554"))
            + p(f"margin-left:14px;font-family:{SANS};font-size:20px;color:#8B949E", "터미널") + '</div>'
            f'<div style="padding:18px 26px">{body}</div></div>')


def pill(text, color, bg, x, y, fs=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;font-size:{fs}px;font-weight:700;color:{color};background:{bg};border-radius:999px;padding:6px 20px;white-space:nowrap", e(text), attrs)


def side_head(x, y, text, color, w=300, attrs=""):
    """The little 'Python' / 'JavaScript' label above a code box."""
    return p(f"position:absolute;left:{x}px;top:{y}px;font-size:26px;font-weight:900;color:{color};white-space:nowrap", e(text), attrs)


def logline(step, i):
    return "".join(s["s"] for s in N["steps"][step]["lines"][i])


# ======================================================================
# cover
# ======================================================================
cov_js = ['const menu = "라떼";', 'console.log(`${menu} 한 잔`);']
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       f'<p style="font-size:28px;font-weight:700;color:#E8C15A;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 66</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">자바스크립트를<br>시작해요</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">변수에 값을 담고<br>터미널에 찍어 봐요</p>',
       f'<div id="cov-code" style="position:absolute;right:128px;top:300px;width:700px;border-radius:20px;overflow:hidden;background:#1F1F1F">'
       f'<p style="font-family:{MONO};font-size:34px;font-weight:700;line-height:1.6;color:#CCCCCC;white-space:pre;padding:30px 40px">{jsyn(cov_js[0])}<br>{jsyn(cov_js[1])}</p>'
       f'<div style="background:#181818;border-top:2px solid #2B2B2B;padding:22px 40px;display:flex;flex-direction:row;align-items:center;gap:14px;flex-wrap:wrap">'
       f'<span style="font-family:{MONO};font-size:26px;font-weight:700;color:#23D18B">$</span><span style="font-family:{MONO};font-size:26px;color:#CCCCCC">node main.js</span>'
       f'<span style="width:100%;font-family:{MONO};font-size:34px;font-weight:700;color:#CCCCCC">라떼 한 잔</span></div></div>']
W("cover", cov, "오늘부터 자바스크립트를 배워요. HTML로 뼈대를, CSS로 모양을 만들었으니 이제 페이지가 움직이게 할 차례예요. 먼저 문법부터 익혀요. 변수에 값을 담고, Node.js로 실행해서 그 값을 VS Code 터미널에 찍어 봐요. 오른쪽 두 줄이 오늘 끝날 때 읽을 수 있는 코드예요. 파이썬 12에서 13까지 배운 변수, 문자열과 거의 같아서 나란히 놓고 비교하며 가요.", ("intro", "들어가기"))

# ======================================================================
# part 1: why
# ======================================================================
o = [sec("why")] + head("왜 필요한가", "HTML과 CSS만으로는 눌러도 아무 일이 안 생겨요")
bL = Br(96, 196, 820, 640, "cafe-nojs", url="127.0.0.1:3000/cafe-nojs/index.html", tid="br-nojs")
bR = Br(1004, 196, 820, 640, "cafe-js", url="127.0.0.1:3000/cafe-js/index.html", tid="br-js", attrs=rise(3))
o += [bL.html(), bR.html()]
btn = D["button"]
cb = D["countBox"]
bx, by, bw, bh = bL.box(btn)
o.append(f'<div id="why-btn" style="position:absolute;left:{bx:.0f}px;top:{by:.0f}px;width:{bw:.0f}px;height:{bh:.0f}px"></div>')
o.append(cursor(1, target="why-btn"))
cx_, cy_, cw_, ch_ = bL.box(cb)
o.append(ring(2, cx_ - 4, cy_, cw_ + 8, ch_, RED, 5))
o.append(cursor_off(3))
rx_, ry_, rw_, rh_ = bR.box(cb)
o.append(f'<div id="why-3" style="position:absolute;left:{rx_ - 4:.0f}px;top:{ry_:.0f}px;width:{rw_ + 8:.0f}px;height:{rh_:.0f}px"></div>')
o.append(pulse(4, "why-3"))
o.append(label(96, 856, "index.html + style.css", SUB, 28, mono=True))
o.append(label(96, 900, "세 번 눌렀는데 0 그대로예요", RED, 28, fade(2)))
o.append(label(1004, 856, "index.html + style.css + main.js", JSC, 28, rise(3), mono=True))
o.append(label(1004, 900, "같은 페이지에 JS 파일 하나를 더했어요", INK, 28, rise(3)))
o.append(caption("누르면 바뀌는 일은 자바스크립트(JS)가 해요.", 975, 5))
W("why", o, "60, 61에서 꾸민 것처럼 HTML과 CSS로 우리 카페 페이지를 만들었어요. 한 잔 담기 버튼도 있어요. 그런데 세 번 눌러도 담은 잔은 0 그대로예요. HTML은 무엇이 있는지, CSS는 어떻게 보이는지만 정해요. 누르면 무언가를 하는 일은 맡지 않아요. 오른쪽은 똑같은 페이지에 main.js 파일 하나를 더한 거예요. 세 번 누르니 3이 됐어요. 버튼을 누르면 숫자가 올라가는 코드는 70에서 직접 만들어요. 오늘은 그 코드를 읽을 수 있게 값과 변수부터 시작해요." + REALB, ("p1", "왜 필요한가"))

# big picture
o = [sec("big")] + head("큰 그림", "자바스크립트는 브라우저에서도, 내 컴퓨터의 Node.js에서도 돌아요")
o.append(card(96, 220, 520, 560, "", rise(1), extra="padding:0"))
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:220px;width:520px;height:560px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px">'
         + f'<div style="width:300px;height:110px;border-radius:16px;background:{JSBG};display:flex;align-items:center;justify-content:center">' + p(f"font-family:{MONO};font-size:44px;font-weight:700;color:{JSC}", "main.js") + '</div>'
         + p(f"font-size:28px;color:{SUB};word-break:keep-all;text-align:center", "const, let, typeof, 백틱 …<br>오늘 배우는 문법") + '</div>')
o.append(f'<svg{WIPE(2)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><g fill="none" stroke="#C9CED8" stroke-width="5" stroke-linejoin="round">'
         '<path d="M630,450 C720,450 720,330 810,330"/><path d="M792,316 L812,330 L792,344"/>'
         '<path d="M630,550 C720,550 720,690 810,690"/><path d="M792,676 L812,690 L792,704"/></g></svg>')
PLACES = [("브라우저", "index.html과 함께 페이지를 연 브라우저", "버튼을 누르면 화면이 바뀌어요", "70에서", "#E8590C", "#FBE7DA", 220, 2, "Globe"),
          ("Node.js", "VS Code 터미널에서 node main.js", "console.log가 터미널에 찍혀요", "오늘부터", JSC, JSBG, 580, 3, "Code")]
for nm, a, b, when, c, bg, y, od, ic in PLACES:
    o.append(f'<div{rise(od)} style="position:absolute;left:830px;top:{y}px;width:994px;height:300px;border-radius:20px;border:4px solid {c};background:#FFFFFF;display:flex;flex-direction:row;align-items:center;gap:36px;padding:0 44px">'
             + f'<x-icon name="{ic}" style="width:72px;height:72px;flex:none;color:{c}"></x-icon>'
             + f'<div style="display:flex;flex-direction:column;gap:12px;flex:1">' + p(f"font-size:44px;font-weight:900;color:{c}", e(nm))
             + p(f"font-size:28px;color:{INK};word-break:keep-all", e(a)) + p(f"font-size:28px;color:{SUB};word-break:keep-all", e(b)) + '</div>'
             + p(f"flex:none;font-size:26px;font-weight:700;color:#FFFFFF;background:{c};border-radius:999px;padding:6px 22px", e(when)) + '</div>')
o.append(note(96, 810, 700, "둘 다 안에 같은 자바스크립트 엔진이 들어 있어서 문법이 똑같아요.", SUB, 26, fade(4)))
o.append(caption("오늘은 Node.js로 터미널에서 실행하며 문법부터 익혀요.", 960, 5))
W("big", o, "큰 그림이에요. 자바스크립트를 실행하는 곳은 두 군데예요. 하나는 브라우저예요. index.html과 함께 main.js를 받아서, 버튼을 누르면 화면을 바꾸는 일을 해요. 앞 장에서 본 카운터가 그 모습이고, 70에서 직접 만들어요. 다른 하나는 Node.js예요. 내 컴퓨터에 설치해서 터미널에서 node main.js로 파일을 실행해요. 둘 다 안에 같은 자바스크립트 엔진이 들어 있어서 문법이 똑같아요. 그래서 오늘은 화면 걱정 없이 Node.js로 실행하면서 값과 변수부터 익혀요.")

# where it runs: python vs js
o = [sec("where")] + head("큰 그림", "파이썬은 uv run, 자바스크립트는 node로 터미널에서 실행해요")
o.append(side_head(96, 200, "파이썬 (09~28)", PYC))
edp = Ed(96, 250, 840, ['print("안녕하세요")'], fname="main.py", fs=32, folder="practice")
o.append(edp.html())
o.append(term(96, edp.top + edp.h + 40, 840, [("cmd", "uv run main.py"), ("out", "안녕하세요")], fs=30, tid="t-py"))
o.append(side_head(1004, 200, "자바스크립트 (오늘부터)", JSC, attrs=rise(1)))
edj = Ed(1004, 250, 820, ['console.log("안녕하세요");'], fname="main.js", fs=32, attrs=rise(1))
o.append(edj.html())
conw = Con(1004, edj.top + edj.h + 40, 820, lines_rows([[{"c": "", "s": "안녕하세요"}]], cmd="node main.js"), fs=30, tid="con-where", attrs=rise(1))
o.append(conw.html())
o.append(box(2, conw.text_x() + tw("$ ", 30) - 6, conw._ry(0) + 2, tw("node main.js", 30) + 12, conw.lh - 4, JSC, 4))
ROWS_W = [("찍는 함수", "print()", "console.log()"), ("실행 명령", "uv run main.py", "node main.js"), ("결과를 보는 곳", "터미널", "터미널 (VS Code 아래 칸)")]
for k, (a, b, c) in enumerate(ROWS_W):
    y = 700 + k * 62
    o.append(f'<div{rise(3)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;font-size:26px;font-weight:700;color:{SUB}", e(a)) + p(f"width:608px;font-family:{MONO};font-size:26px;font-weight:700;color:{PYC}", e(b))
             + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{JSC}", e(c)) + '</div>')
o.append(caption("print 자리에 console.log, uv run 자리에 node를 쓴다고 보면 돼요.", 975, 4))
W("where", o, "파이썬과 나란히 놓아 봐요. 파이썬은 main.py에 print를 쓰고 터미널에서 uv run main.py를 쳐서 결과를 봤어요. 자바스크립트는 main.js에 console.log를 쓰고, 터미널에서 node main.js를 쳐요. 결과도 똑같이 터미널에 나와요. 찍는 함수와 실행 명령 이름만 바뀌고, 쓰고 저장하고 실행하는 순서는 같아요." + REAL)

# ======================================================================
# part 2: running it
# ======================================================================
o = [sec("install")] + head("실행해 보기", "Node.js를 설치하고 node -v로 버전을 확인해요", BL)
o.append(side_head(96, 200, "Mac (터미널)", GRAY))
o.append(term(96, 250, 860, [("cmd", "brew install node")], fs=30, tid="t-mac"))
o.append(side_head(96, 420, "Windows (Git Bash)", GRAY, attrs=rise(1)))
o.append(term(96, 470, 860, [("cmd", "winget install -e --id OpenJS.NodeJS.LTS")], fs=30, tid="t-win", attrs=rise(1)))
o.append(note(96, 640, 860, "uv(09)를 설치한 것과 같은 방법이에요. 설치가 끝나면 VS Code를 껐다 켜요.", SUB, 26, rise(1)))
o.append(side_head(1004, 200, "설치됐는지 확인", BL, attrs=rise(2)))
conv = Con(1004, 250, 820, lines_rows(N["cmds"]["node -v"], cmd="node -v"), fs=34, tid="con-ver", attrs=rise(2), prompt=True)
o.append(conv.html())
o.append(box(3, conv.text_x() - 6, conv.ry(0) + 2, tw(N["node"], 34) + 12, conv.row_h(0) - 4, BL, 5))
o.append(tag(conv.text_x() + tw(N["node"], 34) + 40, conv.rcy(0), "v22 이상이면 돼요", "#7FB2FF", 3, 28))
o.append(f'<div{rise(4)} style="position:absolute;left:1004px;top:{conv.top + conv.h + 40}px;width:820px;display:flex;flex-direction:column;gap:14px;word-break:keep-all">'
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "숫자는 설치한 날에 따라 달라요. v로 시작하는 버전이 나오면 성공이에요.")
         + p(f"font-size:26px;line-height:1.5;color:{RED}", "command not found가 나오면 VS Code를 다시 켜고 한 번 더 쳐요.") + '</div>')
o.append(caption("Node.js는 내 컴퓨터에서 자바스크립트를 실행해 주는 프로그램이에요.", 975, 5))
W("install", o, "자바스크립트 파일을 내 컴퓨터에서 실행하려면 Node.js가 있어야 해요. 파이썬을 쓰려고 uv를 설치했던 것과 같아요. Mac은 터미널에서 brew install node, Windows는 Git Bash에서 winget install 명령으로 LTS 버전을 설치해요. LTS는 오래 고쳐 주는 안정판이라는 뜻이에요. 설치가 끝나면 VS Code를 껐다 켜요. 그래야 새로 설치한 node를 찾아요. 터미널에 node -v를 치고 v로 시작하는 버전이 나오면 성공이에요. 화면은 v22예요. 설치한 날에 따라 숫자가 더 클 수 있어요. 설치 명령의 출력은 컴퓨터마다 달라서 옮기지 않았어요." + REAL.replace(" 파일 경로는 컴퓨터마다 달라요.", ""), ("p2", "실행해 보기"))

o = [sec("setup")] + head("실행해 보기", "폴더 하나에 main.js를 만들고 VS Code 터미널을 열어요", BL)
o.append(card(96, 196, 520, 300, "", extra="background:#FFFFFF"))
o.append(label(130, 222, "~/js-basics", GRAY, 30, mono=True))
o.append(f'<div{rise(1)} style="position:absolute;left:130px;top:300px;width:452px;height:120px;border-radius:14px;background:{JSBG};display:flex;flex-direction:column;justify-content:center;padding:0 28px;gap:4px">'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{JSC}", "main.js") + p(f"font-size:24px;color:{SUB}", "오늘 쓸 파일 하나") + '</div>')
STEPS_S = [("터미널에서 mkdir ~/js-basics", ""), ("VS Code: File > Open Folder로 그 폴더 열기", ""), ("main.js 파일 만들기", ""), ("Terminal > New Terminal로 아래 칸 열기", "control+`")]
o.append(f'<div{rise(2)} style="position:absolute;left:680px;top:196px;width:1144px;display:flex;flex-direction:column;gap:22px">'
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:18px">{num(i + 1, BL, 30)}' + p(f"font-size:30px;color:{INK};white-space:nowrap", e(s)) + '</div>' for i, (s, _) in enumerate(STEPS_S)) + '</div>')
o.append(keys(3, 1500, 420, "control+`", 30))
o.append(note(1500, 500, 324, "`는 숫자 1 왼쪽 키예요. Windows와 Mac이 같아요.", SUB, 24, fade(3)))
cons_ = Con(96, 560, 1100, lines_rows(N["cmds"]["pwd"], cmd="pwd") + lines_rows(N["cmds"]["ls"], cmd="ls"), fs=32, tid="con-setup", attrs=rise(3), prompt=True)
o.append(cons_.html())
o.append(tag(cons_.left + cons_.w + 30, cons_.rcy(0), "열어 둔 폴더에서 시작해요", BL, 4, 28, w=560))
o.append(caption("VS Code 아래 칸 터미널은 열어 둔 폴더 안에서 시작해요.", 975, 5))
W("setup", o, "오늘 쓸 연습 폴더를 만들어요. 터미널에서 mkdir로 js-basics 폴더를 만들고 VS Code에서 File, Open Folder로 그 폴더를 열어요. 그 안에 main.js 파일을 하나 만들어요. 오늘은 이 파일 하나만 써요. 그다음 메뉴의 Terminal, New Terminal을 누르면 VS Code 아래에 터미널 칸이 열려요. 단축키는 control과 백틱이에요. 이 터미널은 열어 둔 폴더 안에서 시작해요. pwd를 치면 js-basics 폴더가 나오고, ls를 치면 main.js가 보여요. 01에서 배운 명령 그대로예요. 폴더 이름 앞 경로는 컴퓨터마다 달라요." + REAL)

# smallest: main.js + node main.js
o = [sec("smallest")] + head("실행해 보기", "main.js에 한 줄 쓰고 node main.js로 실행해요", BL)
HC = code_of("hello")
edh = Ed(96, 196, 1100, HC, fname="main.js", fs=34, tid="ed-hello")
o.append(edh.html())
o.append(keys(1, 1290, 210, "control+S", 34))
o.append(note(1290, 300, 534, "Mac은 command+S예요. 저장한 파일만 실행돼요.", SUB, 26, fade(1)))
conh = Con(96, edh.top + edh.h + 40, 1100, rows_of("hello"), fs=34, tid="con-hello", attrs=rise(2), prompt=True)
o.append(conh.html())
o.append(box(2, conh.text_x() + tw("$ ", 34) - 6, conh._ry(0) + 2, tw("node main.js", 34) + 12, conh.lh - 4, BL, 5))
o.append(tag(conh.text_x() + tw("$ node main.js", 34) + 40, conh._ry(0) + conh.lh / 2, "node 뒤에 파일 이름", "#7FB2FF", 2, 28))
o.append(lspot(3, conh.left, conh.top, conh.w, conh.h, conh.ry(0), conh.row_h(0), bg="#181818", bar=JSC))
o.append(lspot_off(4))
o.append(f'<div{rise(4)} style="position:absolute;left:1290px;top:420px;width:534px;display:flex;flex-direction:column;gap:22px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{BL}", "고치고 다시 보려면")
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:16px">{num(i + 1, BL, 24)}' + p(f"font-size:28px;color:{INK}", e(s)) + '</div>' for i, s in enumerate(["main.js를 고치고 저장", "터미널에서 ↑ 키", "Enter로 다시 실행"])) + '</div>')
o.append(caption("console.log가 찍은 글자가 node main.js 바로 아래에 나와요.", 975, 5))
W("smallest", o, "main.js에 console.log 한 줄을 쓰고 저장해요. 아래 터미널에 node main.js를 치고 Enter를 누르면, 바로 아래 줄에 안녕하세요, 자바스크립트예요가 찍혀요. node 뒤에는 실행할 파일 이름을 써요. 다 끝나면 다시 달러 표시가 나와서 다음 명령을 기다려요. 코드를 고친 뒤에는 꼭 저장하고, 터미널에서 위쪽 화살표 키를 누르면 방금 친 명령이 다시 나와요. Enter를 누르면 다시 실행돼요." + REAL)

# typing into the node REPL
o = [sec("console")] + head("실행해 보기", "node만 치면 한 줄씩 바로 실행하는 칸이 열려요", BL)
rows_c = [{"k": "cmd", "text": "node"}] + [{"k": "line", "parts": [{"c": "", "s": b}]} for b in N["banner"]] + R('"안녕"') + R("4500") + R('console.log("안녕")')
conc = Con(96, 196, 1100, rows_c, fs=32, tid="con-type", prompt=True, repl=True)
o.append(conc.html())
o.append(spot(1, conc.left, conc.ry(2), conc.w, conc.row_h(2) * 2, pad=6, r=10, dim=0.4))
o.append(spot(2, conc.left, conc.ry(4), conc.w, conc.row_h(4) * 2, pad=6, r=10, dim=0.4))
o.append(spot(3, conc.left, conc.ry(6), conc.w, conc.row_h(6) * 3, pad=6, r=10, dim=0.4))
o.append(spot_off(4))
o.append(box(4, conc.text_x() - 6, conc.ry(8) + 2, tw("undefined", 32) + 12, conc.row_h(8) - 4, OR, 5))
EXP = [("&gt;", "#1D2330", "내가 칠 자리예요. 치고 Enter를 누르면 그 값이 다음 줄에 나와요"), ("'안녕'", "#1F8A4C", "글자 값은 작은따옴표로 감싸서 보여 줘요"), ("undefined", "#6A7180", "console.log는 찍기만 하고 돌려주는 값이 없다는 표시예요. 오류가 아니에요")]
for k, (m_, c, d) in enumerate(EXP):
    o.append(f'<div{rise(1 + k * 2 if k < 2 else 4)} style="position:absolute;left:1260px;top:{220 + k * 210}px;width:564px;display:flex;flex-direction:column;gap:10px">'
             + p(f"font-family:{MONO};font-size:40px;font-weight:700;color:{c}", m_) + p(f"font-size:28px;line-height:1.5;color:{INK};word-break:keep-all", e(d)) + '</div>')
o.append(note(1260, 860, 564, "나갈 때는 .exit를 치거나 control+C를 두 번 눌러요.", SUB, 26, rise(5)))
o.append(caption("짧게 확인할 때는 node 칸, 남겨 둘 코드는 main.js에 써요.", 975, 5))
W("console", o, "터미널에 파일 이름 없이 node만 치면 Welcome to Node.js가 나오고 꺾쇠 표시가 생겨요. 여기에 자바스크립트를 한 줄 치고 Enter를 누르면 바로 실행해서 결과를 다음 줄에 보여 줘요. 큰따옴표 안녕을 치면 작은따옴표로 감싼 안녕이 나와요. 글자 값이라는 표시예요. 4500을 치면 4500이 그대로 나와요. console.log를 치면 안녕이 찍히고, 그 아래에 회색 undefined가 하나 더 나와요. console.log는 찍기만 하고 돌려주는 값이 없어서 그래요. 오류가 아니니 신경 쓰지 않아도 돼요. 나갈 때는 점 exit를 치거나 control C를 두 번 눌러요. 여기서 친 줄은 나가면 사라지니, 남겨 둘 코드는 main.js에 써요." + REAL)

# console.log with several values
o = [sec("log")] + head("실행해 보기", "console.log에 값을 쉼표로 여러 개 넣으면 한 칸씩 띄워 찍어요", BL)
LC = code_of("log-multi")
edm = Ed(96, 230, 1000, LC, fname="main.js", fs=32, tid="ed-log")
o.append(edm.html())
conm = Con(96, edm.top + edm.h + 40, 1000, rows_of("log-multi"), fs=32, tid="con-log", attrs=rise(1))
o.append(conm.html())
o.append(side_head(1180, 200, "파이썬 13에서는", PYC, attrs=rise(3)))
edpy = Ed(1180, 250, 644, ['menu = "아메리카노"', 'print("메뉴:", menu)'], fname="main.py", fs=28, folder="practice", attrs=rise(3))
o.append(edpy.html())
o.append(term(1180, edpy.top + edpy.h + 30, 644, [("out", "메뉴: 아메리카노")], fs=28, attrs=rise(3)))
x_, y_, w_, h_ = conm.part_x(1, 1) - 4, conm.ry(1) + 8, tw("4500 true", 32) + 8, conm.row_h(1) - 16
o.append(underline(4, x_, x_ + w_, y_ + h_ + 2, BL, 5))
o.append(note(1180, 720, 644, "숫자와 true는 노란색, 글자는 흰색 그대로 찍혀요. 터미널이 값의 종류를 색으로 알려 줘요.", INK, 28, rise(4)))
o.append(caption("파이썬 print(\"설명\", 변수)와 똑같이 써요.", 975, 5))
W("log", o, "console.log 괄호 안에 값을 쉼표로 여러 개 넣을 수 있어요. 찍을 때는 사이에 한 칸씩 띄워 줘요. 13에서 print에 설명과 변수를 같이 넣은 것과 똑같아요. 첫 줄의 const menu는 잠시 뒤 3파트에서 배울 변수 만들기예요. 두 번째 줄은 숫자 4500과 true를 같이 찍었어요. 터미널은 숫자와 true를 노란색으로, 글자를 흰색 그대로 보여 줘요. 같은 4500이라도 글자인지 숫자인지 색으로 구별할 수 있어요." + REAL)

# comments
CC = code_of("comments")
o = [sec("comments")] + head("실행해 보기", "주석은 // 한 줄, /* */ 여러 줄이에요. 파이썬의 #이에요", BL)
edc = Ed(96, 196, 1100, CC, fname="main.js", fs=30, tid="ed-com")
o.append(edc.html())
RUN_L = [1, 7]
SKIP_L = [0, 3, 4, 5, 6]
for i in RUN_L:
    x, y, w, h = edc.band(i)
    o.append(band(x, y, w, h, GR, 0.20, fade(1)))
for i in SKIP_L:
    x, y, w, h = edc.band(i)
    o.append(band(x, y, w, h, GRAY, 0.22, fade(1)))
x_, y_, w_, h_ = edc.rect(1, 'console.log("주문 시작"); ', "// 줄 끝에도 쓸 수 있어요")
o.append(underline(2, x_, x_ + w_, y_ + h_, OR, 5))
conco = Con(96, edc.top + edc.h + 30, 1100, rows_of("comments"), fs=30, tid="con-com", attrs=rise(3), prompt=False)
o.append(conco.html())
o.append(keys(4, 1260, 210, "control+/", 34))
o.append(note(1260, 300, 564, "Mac은 command + /예요. 고른 줄을 한꺼번에 주석으로 바꾸고, 한 번 더 누르면 풀어요. 54의 HTML 주석과 같은 키예요.", INK, 28, fade(4)))
o.append(f'<div{rise(4)} style="position:absolute;left:1260px;top:540px;width:564px;display:flex;flex-direction:column;gap:14px">'
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:20px">' + p(f"width:200px;font-size:26px;font-weight:700;color:{c}", e(a)) + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c}", e(b)) + '</div>'
                   for a, b, c in [("파이썬", "# 주석", PYC), ("HTML (54)", "<!-- 주석 -->", "#E8590C"), ("CSS (60)", "/* 주석 */", BL), ("자바스크립트", "// 주석", JSC)]) + '</div>')
o.append(caption("초록 줄만 실행돼요. 회색 줄은 사람이 읽는 메모예요.", 975, 5))
W("comments", o, "주석은 실행하지 않는 메모예요. 두 빗금 뒤는 그 줄 끝까지 주석이에요. 2번 줄처럼 코드 뒤에 붙여도 돼요. 빗금 별표로 시작해서 별표 빗금으로 끝나는 칸은 여러 줄 주석이에요. 60의 CSS 주석과 같은 모양이에요. 그래서 이 파일은 주문 시작과 주문 끝 두 줄만 찍혀요. 파이썬은 샵 하나였어요. VS Code에서는 줄을 고르고 control 빗금을 누르면 언어에 맞는 주석으로 바꿔 줘요. Mac은 command 빗금이에요." + REAL)

# semicolons and prettier
o = [sec("semicolon")] + head("실행해 보기", "줄 끝의 ;는 문장이 끝났다는 표시예요. 저장하면 Prettier가 붙여 줘요", BL)
MS = open(os.path.join(HERE, "samples", "messy.js")).read().rstrip("\n").split("\n")
PS = ['const menu = "라떼";', 'console.log(menu);']


def jt(key, kind, s):
    return tok(key, sp(kind, s))


A = [jt("c", "kw", "const") + " " + jt("m", "var", "menu") + " " + jt("eq", "punct", "=") + " " + jt("q1", "str", "'라떼'"),
     jt("cl", "cls", "console") + jt("d", "punct", ".") + jt("lg", "fn", "log") + jt("p1", "punct", "(") + jt("m2", "var", "menu") + jt("p2", "punct", ")")]
Bt = [jt("c", "kw", "const") + " " + jt("m", "var", "menu") + " " + jt("eq", "punct", "=") + " " + jt("q1", "str", '"라떼"') + f'<span{MARK(1)} style="color:#FFD866;background:rgba(255,216,102,.25);border-radius:4px">;</span>',
      jt("cl", "cls", "console") + jt("d", "punct", ".") + jt("lg", "fn", "log") + jt("p1", "punct", "(") + jt("m2", "var", "menu") + jt("p2", "punct", ")") + f'<span{MARK(1)} style="color:#FFD866;background:rgba(255,216,102,.25);border-radius:4px">;</span>']
eda = Ed(96, 220, 1100, MS, fname="main.js", fs=44, toks={0: A[0], 1: A[1]}, tid="ed-sa", attrs=MORPH_FROM(), dot=True)
edb = Ed(96, 220, 1100, PS, fname="main.js", fs=44, toks={0: Bt[0], 1: Bt[1]}, tid="ed-sb", attrs=MORPH(1, "ed-sa"))
o += [eda.html(), edb.html()]
o.append(keys(1, 1290, 230, "control+S", 34))
o.append(note(1290, 320, 534, "Mac은 command+S예요.", SUB, 28, fade(1)))
o.append(f'<div{rise(2)} style="position:absolute;left:1290px;top:410px;width:534px;display:flex;flex-direction:column;gap:22px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:700;color:{INK}", "줄 끝에 ;를 붙여요.") + p(f"font-size:30px;font-weight:700;color:{INK}", "작은따옴표를 큰따옴표로 바꿔요.")
         + p(f"font-size:28px;line-height:1.5;color:{SUB}", "뜻은 그대로예요. 수업 코드도 늘 이 모양으로 적어요.") + '</div>')
o.append(note(96, 500, 1100, "파이썬은 줄이 바뀌면 문장이 끝나서 ;를 안 썼어요. JS는 ;를 빼도 대부분 돌아가지만, 붙여 두면 어디서 끝나는지 헷갈릴 일이 없어요.", INK, 30, rise(4)))
o.append(caption("탭에 흰 점(●)이 있으면 아직 저장 전이에요.", 975, 5))
W("semicolon", o, "자바스크립트는 문장 끝에 세미콜론을 붙여요. 파이썬은 줄이 바뀌면 문장이 끝났지만, JS는 세미콜론으로 끝을 표시해요. 빼도 대부분 돌아가지만 붙이는 쪽이 안전해요. 54에서 저장할 때 정리하는 Prettier를 켜 뒀어요. main.js도 저장하면 Prettier가 줄 끝에 세미콜론을 붙이고 작은따옴표를 큰따옴표로 바꿔 줘요. 처음 화면이 저장 전, 바뀐 화면이 저장 후예요. 탭의 흰 점은 아직 저장하지 않았다는 표시예요. 54에서 본 것과 같아요. 출력은 Prettier 3.8.1을 실제로 실행한 결과예요.")

# ======================================================================
# part 3: variables
# ======================================================================
LET = code_of("let")
o = [sec("let")] + head("변수", "let으로 이름 붙은 칸을 만들고, 값을 바꿀 때는 let 없이 넣어요", TEAL)
edlt = Ed(96, 196, 1000, LET, fname="main.js", fs=36, tid="ed-let")
o.append(edlt.html())
BOXX, BOXY = 1240, 240
o.append(f'<div id="let-box" style="position:absolute;left:{BOXX}px;top:{BOXY}px;width:500px;height:230px;border:4px solid {GR};border-radius:22px;background:#E6F4EC;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{GR}", "price")
         + f'<p id="let-val" data-start="4500" style="font-family:{MONO};font-size:80px;font-weight:700;color:{INK}">5000</p></div>')
o.append(lspot(1, edlt.left, edlt.top, edlt.w, edlt.h, edlt.ly(0), 36 * 1.5, bg=ED_BG, bar=GR))
o.append(lspot(2, edlt.left, edlt.top, edlt.w, edlt.h, edlt.ly(3), 36 * 1.5, bg=ED_BG, bar=GR))
o.append(text(2, "let-val", "5000"))
o.append(lspot_off(3))
o.append(tag(edlt.cx(0, LET[0]) + 26, edlt.cy(0), "처음 만들 때만 let", TEAL, 1, 28))
o.append(tag(edlt.cx(3, LET[3]) + 26, edlt.cy(3), "있는 칸에 새 값", TEAL, 2, 28))
conl = Con(96, edlt.top + edlt.h + 40, 1000, rows_of("let"), fs=32, tid="con-let", attrs=rise(3), prompt=False)
o.append(conl.html())
o.append(side_head(1240, 540, "파이썬 12에서는", PYC, attrs=rise(4)))
edpl = Ed(1240, 590, 584, ["price = 4500", "price = 5000"], fname="main.py", fs=30, folder="practice", attrs=rise(4))
o.append(edpl.html())
o.append(note(1240, edpl.top + edpl.h + 24, 584, "파이썬은 처음과 나중의 모양이 같았어요. JS는 처음에만 let을 붙여요.", INK, 26, rise(4)))
o.append(caption("let price = 4500;은 price 칸을 만들고 4500을 넣어요.", 975, 5))
W("let", o, "변수는 값을 담는 이름 붙은 칸이에요. 12에서 배운 파이썬 변수와 같아요. 자바스크립트는 칸을 처음 만들 때 let을 앞에 붙여요. let price = 4500은 price라는 칸을 만들고 4500을 넣어요. 값을 바꿀 때는 let 없이 price = 5000이라고만 써요. 오른쪽 칸 안의 숫자가 4500에서 5000으로 바뀌어요. 터미널에도 4500과 5000이 차례로 찍혀요. 파이썬은 처음 넣을 때와 바꿀 때 모양이 같았는데, JS는 처음 만들 때만 let을 붙인다는 게 달라요." + REAL, ("p3", "변수"))

# const
CO = code_of("const-err")
o = [sec("const")] + head("변수", "const로 만든 칸은 값을 바꿀 수 없어요", TEAL)
edco = Ed(96, 196, 1000, CO, fname="main.js", fs=30, tid="ed-const")
o.append(edco.html())
x, y, w, h = edco.band(3)
o.append(band(x, y, w, h, RED, 0.22, fade(2)))
x, y, w, h = edco.band(4)
o.append(band(x, y, w, h, GRAY, 0.22, fade(3)))
o.append(tag(edco.cx(4, CO[4]) + 20, edco.cy(4), "실행 안 됨", GRAY, 3, 26))
conco2 = Con(96, edco.top + edco.h + 40, 1000, rows_of("const-err"), fs=22, tid="con-const", attrs=rise(1), prompt=False)
o.append(conco2.html())
o.append(f'<div id="const-err" style="position:absolute;left:{conco2.left}px;top:{conco2.ry(1)}px;width:{conco2.w}px;height:{conco2.row_h(1)}px"></div>')
o.append(shake(2, "con-const"))
o.append(f'<div{rise(1)} style="position:absolute;left:1180px;top:240px;width:644px;height:240px;border:4px solid {TEAL};border-radius:22px;background:#E3F1F2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">'
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{TEAL}", "shop  (const)") + p(f"font-family:{MONO};font-size:60px;font-weight:700;color:{INK}", "우리 카페") + '</div>')
o.append(f'<x-icon{fade(2)} name="Lock" style="position:absolute;left:1760px;top:256px;width:44px;height:44px;color:{TEAL}"></x-icon>')
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:540px;width:644px;display:flex;flex-direction:column;gap:18px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{TEAL}", "언제 const를 쓰나요")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "가게 이름, 메뉴 이름처럼 한 번 정하면 그대로인 값이요.")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "먼저 const로 쓰고, 바꿔야 하는 값만 let으로 바꿔요.") + '</div>')
o.append(caption("Assignment to constant variable.은 const 칸에 다시 넣었다는 뜻이에요.", 975, 5))
W("const", o, "const는 let처럼 칸을 만들지만, 한 번 넣은 값을 바꿀 수 없어요. 4번 줄에서 shop에 남의 카페를 넣으려고 하자 오류가 났어요. TypeError, Assignment to constant variable. 상수 칸에 값을 넣으려 했다는 뜻이에요. 맨 위 main.js:4가 오류가 난 줄이에요. 오류가 나면 그 아래 줄은 실행되지 않아서 5번 줄은 찍히지 않았어요. 파이썬에는 이런 칸이 없었어요. 가게 이름처럼 바뀌지 않는 값은 const로 쓰고, 바꿔야 할 값만 let으로 써요. 실수로 덮어쓰는 일을 오류로 막아 줘요." + REAL)

# let const var
o = [sec("var")] + head("변수", "새 코드는 const와 let만 써요. var는 옛날 코드에서 읽기만 해요", TEAL)
VT = [("const", "바꿀 수 없어요", "먼저 고르는 쪽. 가게 이름, 메뉴 이름", TEAL, "#E3F1F2"), ("let", "바꿀 수 있어요", "바뀌는 값. 담은 잔 수, 크기", GR, "#E6F4EC"), ("var", "바꿀 수 있어요", "옛날 방식. 인터넷 예제에서 보면 let으로 읽어요", GRAY, "#ECEDEF")]
for k, (kw, a, b, c, bg) in enumerate(VT):
    y = 220 + k * 175
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:96px;top:{y}px;width:1100px;height:150px;border-radius:18px;background:{bg};display:flex;flex-direction:row;align-items:center;gap:36px;padding:0 36px">'
             + p(f"width:150px;flex:none;font-family:{MONO};font-size:52px;font-weight:700;color:{c}", e(kw))
             + f'<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:32px;font-weight:900;color:{INK}", e(a)) + p(f"font-size:26px;color:{SUB};word-break:keep-all", e(b)) + '</div></div>')
TW2 = code_of("let-twice")
edtw = Ed(1260, 220, 564, TW2, fname="main.js", fs=28, tid="ed-twice", attrs=rise(4))
o.append(edtw.html())
contw = Con(1260, edtw.top + edtw.h + 24, 564, rows_of("let-twice"), fs=20, tid="con-twice", attrs=rise(4), prompt=False)
o.append(contw.html())
x_, y_, w_, h_ = edtw.rect(1, "", "let")
o.append(box(5, x_ - 2, y_ + 2, w_ + 4, h_ - 4, RED, 4))
o.append(note(1260, contw.top + contw.h + 24, 564, "let으로 같은 이름을 두 번 만들면 파일 전체가 실행되지 않아요. 4500도 찍히지 않았어요.", INK, 26, rise(5)))
o.append(caption("const 먼저, 바꿔야 하면 let. 칸은 한 이름에 한 번만 만들어요.", 975, 6, w=1100))
W("var", o, "변수를 만드는 말은 세 가지예요. const는 바꿀 수 없는 칸, let은 바꿀 수 있는 칸이에요. var도 바꿀 수 있는 칸인데 옛날 방식이에요. 인터넷의 오래된 예제에서 var를 보면 let처럼 읽으면 돼요. 새로 쓰는 코드에는 const와 let만 써요. 오른쪽은 let으로 price를 두 번 만든 파일이에요. Identifier price has already been declared, 이미 만든 이름이라는 SyntaxError가 나요. 문법 오류는 실행하기 전에 걸려서, 1번 줄의 4500조차 찍히지 않았어요. 칸은 한 이름에 한 번만 만들고, 바꿀 때는 let 없이 넣어요." + REAL)

# names
o = [sec("names")] + head("변수", "이름은 낙타 모양(camelCase)으로 지어요. 파이썬은 밑줄이었어요", TEAL)
NM = [("menuName", "자바스크립트", "두 번째 낱말부터 첫 글자를 대문자로", JSC, JSBG), ("menu_name", "파이썬 (12)", "낱말 사이에 밑줄", PYC, PYBG)]
for k, (nm, who, d, c, bg) in enumerate(NM):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{96 + k * 884}px;top:220px;width:844px;height:240px;border-radius:22px;background:{bg};display:flex;flex-direction:column;justify-content:center;gap:12px;padding:0 44px">'
             + p(f"font-size:28px;font-weight:700;color:{c}", e(who)) + p(f"font-family:{MONO};font-size:64px;font-weight:700;color:{INK}", e(nm)) + p(f"font-size:26px;color:{SUB}", e(d)) + '</div>')
o.append(tint_x(1, 96 + 44 + tw("menu", 64) - 3, 220 + 86, tw("N", 64) + 6, 74, JSC, 0.35))
RULES = [("price와 Price는 다른 칸이에요", "대문자와 소문자를 구별해요", 'const price = 4500;  // Price로 쓰면 다른 이름'), ("숫자로 시작할 수 없어요", "글자, _, $로 시작해요", "const menu2 = \"모카\";  // 2menu는 안 돼요"), ("let, const 같은 말은 이름이 못 돼요", "자바스크립트가 쓰는 말이에요", "const size = \"L\";  // const let = ... 은 안 돼요")]
for k, (a, b, code) in enumerate(RULES):
    y = 520 + k * 140
    o.append(f'<div{rise(3)}{DELAY(k * 100)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:120px;display:flex;flex-direction:row;align-items:center;gap:40px;border-bottom:2px solid {LINE}">'
             + f'<div style="width:620px;flex:none;display:flex;flex-direction:column;gap:4px">' + p(f"font-size:30px;font-weight:700;color:{INK}", e(a)) + p(f"font-size:24px;color:{SUB}", e(b)) + '</div>'
             + p(f"font-family:{MONO};font-size:28px;color:{INK};white-space:pre;background:#1F1F1F;border-radius:12px;padding:12px 24px", jsyn(code)) + '</div>')
o.append(caption("이름만 보고 무슨 값인지 알 수 있게 지어요.", 975, 4))
W("names", o, "변수 이름 짓는 법이에요. 자바스크립트는 낱말을 붙여 쓰고, 두 번째 낱말부터 첫 글자를 대문자로 써요. menuName처럼요. 낙타 등처럼 울퉁불퉁하다고 camelCase라고 불러요. 파이썬은 menu_name처럼 밑줄로 이었어요. 대문자와 소문자를 구별해서 price와 Price는 다른 칸이에요. 숫자로 시작할 수 없고, let이나 const처럼 자바스크립트가 쓰는 말은 이름으로 쓸 수 없어요. 무엇보다 이름만 보고 어떤 값인지 알 수 있게 지어요.")

# ======================================================================
# part 4: kinds of values
# ======================================================================
NU = code_of("number")
o = [sec("number")] + head("값의 종류", "정수와 소수가 모두 number 하나예요", MAG)
ednu = Ed(96, 196, 1000, NU, fname="main.js", fs=34, tid="ed-num")
o.append(ednu.html())
connu = Con(96, ednu.top + ednu.h + 40, 1000, rows_of("number"), fs=32, tid="con-num", attrs=rise(1), prompt=False)
o.append(connu.html())
o.append(f'<div id="nu-t" style="position:absolute;left:{connu.text_x() - 6}px;top:{connu.ry(1) + 6}px;width:{tw("number number", 32) + 12}px;height:{connu.row_h(1) - 12}px"></div>')
o.append(box(2, connu.text_x() - 6, connu.ry(1) + 6, tw("number number", 32) + 12, connu.row_h(1) - 12, MAG, 5))
o.append(side_head(1180, 200, "파이썬 12에서는", PYC, attrs=rise(3)))
o.append(f'<div{rise(3)} style="position:absolute;left:1180px;top:250px;width:644px;display:flex;flex-direction:column;gap:18px">'
         + "".join(f'<div style="height:110px;border-radius:16px;background:{PYBG};display:flex;flex-direction:row;align-items:center;gap:26px;padding:0 30px">'
                   + p(f"width:150px;font-family:{MONO};font-size:40px;font-weight:700;color:{INK}", e(v)) + p(f"font-family:{MONO};font-size:28px;color:{PYC}", e(t)) + '</div>'
                   for v, t in [("4500", "<class 'int'>"), ("4.5", "<class 'float'>")]) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:540px;width:644px;height:130px;border-radius:16px;background:#F6E7EF;display:flex;flex-direction:row;align-items:center;gap:26px;padding:0 30px">'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{INK}", "4500, 4.5") + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{MAG}", "number") + '</div>')
o.append(note(1180, 700, 644, "typeof는 값의 종류를 글자로 알려 줘요. 잠시 뒤에 따로 봐요.", SUB, 26, rise(4)))
o.append(caption("파이썬의 int와 float를 JS는 number 하나로 써요.", 975, 5))
W("number", o, "숫자예요. 파이썬은 4500 같은 정수를 int, 4.5 같은 소수를 float로 나눴어요. 자바스크립트는 둘 다 number 하나예요. 4번 줄의 typeof는 값의 종류를 글자로 알려 주는 말이에요. 둘 다 number라고 찍혔어요. typeof는 이 파트 끝에서 따로 모아 봐요. 숫자끼리 더하고 곱하는 계산은 67에서 배워요. 파이썬 쪽 결과는 type 함수로 실제로 찍은 값이에요." + REAL, ("p4", "값의 종류"))

# string
o = [sec("string")] + head("값의 종류", "글자는 큰따옴표, 작은따옴표, 백틱 세 가지로 감싸요", MAG)
SC = ['const a = "라떼";', "const b = '라떼';", "const c = `라떼`;", "console.log(a, b, c);", "console.log(typeof a);"]
eds1 = Ed(96, 196, 1000, SC, fname="main.js", fs=34, tid="ed-str", dot=True)
o.append(eds1.html())
for i, (q, c, d) in enumerate([('"', MAG, "큰따옴표: 수업에서 쓰는 모양"), ("'", GRAY, "작은따옴표: 저장하면 큰따옴표로 바뀌어요"), ("`", JSC, "백틱: 값을 끼워 넣을 때 (5파트)")]):
    x_, y_, w_, h_ = eds1.rect(i, "const a = ", '"라떼"')
    o.append(tint_x(1 + (i > 0) + (i > 1), x_, y_, w_, h_, c, 0.32))
    o.append(tag(eds1.cx(i, SC[i]) + 26, eds1.cy(i), d, c, 1 + (i > 0) + (i > 1), 26))
cons = Con(96, eds1.top + eds1.h + 40, 1000, rows_of("string"), fs=32, tid="con-str", attrs=rise(4), prompt=False)
o.append(cons.html())
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:640px;width:644px;height:220px;border-radius:18px;background:#ECEDEF;display:flex;flex-direction:column;justify-content:center;gap:12px;padding:0 30px">'
         + p(f"font-size:26px;font-weight:700;color:{SUB}", "백틱 키 자리") + p(f"font-size:28px;line-height:1.5;color:{INK};word-break:keep-all", "키보드 왼쪽 위, 숫자 1 왼쪽 키예요. 한글 입력 중이면 ₩가 나오니 영어로 바꿔서 쳐요.") + '</div>')
o.append(caption("세 가지 모두 typeof가 string이에요. 파이썬의 str이에요.", 975, 5))
W("string", o, "글자 값은 문자열, string이라고 불러요. 파이썬처럼 큰따옴표나 작은따옴표로 감싸요. 자바스크립트에는 하나가 더 있어요. 백틱이에요. 백틱은 5파트에서 값을 글자 사이에 끼워 넣을 때 써요. 셋 다 같은 라떼이고 typeof는 string이에요. 수업에서는 큰따옴표로 써요. 작은따옴표로 쳐도 저장하면 Prettier가 큰따옴표로 바꿔 줘요. 탭의 흰 점은 저장 전이라는 뜻이에요. 백틱 키는 키보드 왼쪽 위 숫자 1 옆에 있어요. 한글 입력 상태면 원화 표시가 나오니 영어로 바꿔서 쳐요." + REAL)

# boolean
BO = code_of("boolean")
TE = code_of("true-err")
o = [sec("boolean")] + head("값의 종류", "참과 거짓은 소문자 true, false예요", MAG)
edbo = Ed(96, 196, 840, BO, fname="main.js", fs=32, tid="ed-bool")
o.append(edbo.html())
conbo = Con(96, edbo.top + edbo.h + 30, 840, rows_of("boolean"), fs=30, tid="con-bool", attrs=rise(1), prompt=False)
o.append(conbo.html())
o.append(side_head(1004, 200, "파이썬 버릇대로 대문자로 쓰면", RED, attrs=rise(2)))
edte = Ed(1004, 250, 820, TE, fname="main.js", fs=32, tid="ed-te", attrs=rise(2))
o.append(edte.html())
conte = Con(1004, edte.top + edte.h + 30, 820, rows_of("true-err"), fs=20, tid="con-te", attrs=rise(2), prompt=False)
o.append(conte.html())
x_, y_, w_, h_ = edte.rect(0, "const isHot = ", "True")
o.append(box(3, x_, y_, w_, h_, RED, 5))
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:830px;width:1728px;display:flex;flex-direction:row;gap:30px">'
         + "".join(f'<div style="flex:1;height:120px;border-radius:16px;background:{bg};display:flex;flex-direction:row;align-items:center;justify-content:center;gap:30px">'
                   + p(f"font-size:26px;font-weight:700;color:{c}", e(who)) + p(f"font-family:{MONO};font-size:40px;font-weight:700;color:{INK}", e(v)) + '</div>'
                   for who, v, c, bg in [("파이썬", "True  False", PYC, PYBG), ("자바스크립트", "true  false", JSC, JSBG)]) + '</div>')
o.append(caption("True는 JS에게 처음 보는 이름이라 ReferenceError가 나요.", 975, 5))
W("boolean", o, "참과 거짓을 나타내는 값은 boolean이에요. 자바스크립트는 소문자 true와 false로 써요. 파이썬은 첫 글자가 대문자인 True와 False였어요. 파이썬 버릇대로 True라고 쓰면 ReferenceError, True is not defined라는 오류가 나요. 자바스크립트는 True를 값이 아니라 아직 만들지 않은 변수 이름으로 읽어요. 그래서 그런 이름이 없다고 해요. true와 false는 67에서 비교하고 조건을 따질 때 많이 써요." + REAL)

# undefined and null
EM = code_of("empty")
o = [sec("empty")] + head("값의 종류", "undefined는 아직 안 넣은 칸, null은 일부러 비운 칸이에요", MAG)
edem = Ed(96, 196, 940, EM, fname="main.js", fs=34, tid="ed-empty")
o.append(edem.html())
conem = Con(96, edem.top + edem.h + 30, 940, rows_of("empty"), fs=32, tid="con-empty", attrs=rise(1), prompt=False)
o.append(conem.html())
for k, (nm, val, d, c, bg, od) in enumerate([("memo", "", "let memo;처럼 칸만 만들고 아무것도 안 넣었어요", GRAY, "#ECEDEF", 2), ("phone", "null", "null을 넣었어요. 비어 있다는 것을 내가 정했어요", MAG, "#F6E7EF", 3)]):
    y = 196 + k * 330
    o.append(f'<div{rise(od)} style="position:absolute;left:1120px;top:{y}px;width:704px;height:300px;display:flex;flex-direction:row;gap:30px;align-items:center">'
             + f'<div style="width:260px;height:220px;flex:none;border:4px {"dashed" if not val else "solid"} {c};border-radius:22px;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c}", e(nm))
             + (p(f"font-family:{MONO};font-size:40px;font-weight:700;color:{INK};background:#FFFFFF;border:3px solid {c};border-radius:12px;padding:4px 20px", e(val)) if val else p(f"font-size:26px;color:{GRAY}", "(빈칸)")) + '</div>'
             + f'<div style="display:flex;flex-direction:column;gap:10px">' + p(f"font-family:{MONO};font-size:36px;font-weight:700;color:{c}", "undefined" if not val else "null")
             + p(f"font-size:26px;line-height:1.5;color:{INK};word-break:keep-all", e(d)) + '</div></div>')
o.append(note(96, 840, 1728, "파이썬은 둘 다 None 하나였어요. JS가 스스로 비워 두면 undefined, 내가 비우면 null이라고 기억해요.", INK, 30, rise(4)))
o.append(caption("둘 다 비어 있다는 뜻이에요. 누가 비웠는지가 달라요.", 975, 5))
W("empty", o, "비어 있다는 값이 둘이에요. let memo처럼 칸만 만들고 값을 넣지 않으면 자바스크립트가 undefined를 넣어 둬요. 아직 정해지지 않았다는 뜻이에요. null은 내가 직접 넣는 값이에요. 손님이 전화번호를 알려 주지 않았을 때처럼, 비어 있다는 것을 내가 정했다는 뜻이에요. 파이썬은 둘을 나누지 않고 None 하나만 썼어요. 자바스크립트가 비워 두면 undefined, 내가 비우면 null이라고 기억하면 돼요. 터미널은 undefined를 회색, null을 굵은 흰색으로 보여 줘요." + REAL)

# typeof
o = [sec("typeof")] + head("값의 종류", "typeof를 앞에 붙이면 값의 종류를 글자로 알려 줘요", MAG)
TY = ["typeof menu", "typeof 4500", "typeof true", "typeof undefined", "typeof null"]
rows_t = [{"k": "cmd", "text": "node"}] + [{"k": "line", "parts": [{"c": "", "s": x}]} for x in N["banner"]] + R('let menu = "라떼"')
for t in TY:
    rows_t += R(t)
cont = Con(96, 196, 980, rows_t, fs=27, tid="con-typeof", prompt=True, repl=True)
o.append(cont.html())
o.append(f'<div{STAGGER(1, 90)} style="position:absolute;left:1160px;top:{cont.ry(4):.0f}px;width:664px;display:flex;flex-direction:column;gap:0">'
         + "".join(f'<div style="height:{cont.row_h(4 + 2 * k) * 2}px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">'
                   + p(f"width:300px;font-family:{MONO};font-size:28px;font-weight:700;color:{MAG}", e(js_)) + p(f"font-family:{MONO};font-size:26px;color:{PYC}", e(py_)) + '</div>'
                   for k, (js_, py_) in enumerate([("'string'", "str"), ("'number'", "int, float"), ("'boolean'", "bool"), ("'undefined'", "None"), ("'object'", "None")])) + '</div>')
o.append(f'<div style="position:absolute;left:1160px;top:{cont.ry(4) - 56:.0f}px;width:664px;height:52px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">' + p(f"width:300px;font-size:24px;font-weight:700;color:{SUB}", "JS typeof") + p(f"font-size:24px;font-weight:700;color:{SUB}", "파이썬 type()") + '</div>')
o.append(box(2, cont.text_x() - 4, cont.ry(13) + 2, tw("'object'", 27) + 8, cont.row_h(13) - 4, RED, 5))
o.append(tag(cont.text_x() + tw("'object'", 27) + 50, cont.rcy(13), "null만 이상해요", "#FF8A80", 2, 28))
o.append(note(96, 960 - 20, 1728, "", INK, 1))
o.append(caption("typeof null이 'object'인 것은 JS의 오래된 실수예요. 외우기만 해요.", 975, 3))
W("typeof", o, "typeof 뒤에 값이나 변수를 쓰면 그 값의 종류를 글자로 돌려줘요. 파이썬의 type 함수와 같은 일이에요. 터미널에서 node를 치고, let menu = 라떼를 친 뒤 typeof를 차례로 쳐 봤어요. 문자열은 string, 숫자는 number, 참거짓은 boolean, undefined는 undefined예요. 그런데 null을 물으면 object라고 해요. 자바스크립트가 처음 만들어질 때 생긴 실수가 그대로 남은 거예요. 고치면 옛날 사이트가 깨져서 못 고쳤어요. null은 typeof가 object라고만 외워 두면 돼요. object는 70에서 배워요." + REAL)

# ======================================================================
# part 5: strings
# ======================================================================
o = [sec("template")] + head("문자열 다루기", "백틱 안에 ${변수}를 쓰면 값이 그 자리에 들어가요", PUR)
PL = code_of("plus")
TL = code_of("template")


def toks_line(line, keyp):
    return jsyn(line)


A2 = (jt("c", "cls", "console") + jt("d", "punct", ".") + jt("l", "fn", "log") + jt("o", "punct", "(") + jt("s1", "str", '"메뉴는 "') + " + " + jt("m", "var", "menu") + " + "
      + jt("sp", "str", '" "') + " + " + jt("z", "var", "size") + " + " + jt("s2", "str", '"예요"') + jt("x", "punct", ");"))
B2 = (jt("c", "cls", "console") + jt("d", "punct", ".") + jt("l", "fn", "log") + jt("o", "punct", "(") + jt("s1", "str", "`메뉴는 ") + sp("kw", "${") + jt("m", "var", "menu") + sp("kw", "}")
      + jt("sp", "str", " ") + sp("kw", "${") + jt("z", "var", "size") + sp("kw", "}") + jt("s2", "str", "예요`") + jt("x", "punct", ");"))
ed_a = Ed(96, 196, 1728, PL, fname="main.js", fs=30, toks={2: A2}, tid="ed-ta", attrs=MORPH_FROM())
ed_b = Ed(96, 196, 1728, TL, fname="main.js", fs=30, toks={2: B2}, tid="ed-tb", attrs=MORPH(1, "ed-ta"))
o += [ed_a.html(), ed_b.html()]
cont2 = Con(96, 470, 840, rows_of("template"), fs=30, tid="con-tl", attrs=rise(2), prompt=False)
o.append(cont2.html())
o.append(side_head(1004, 430, "파이썬 13의 f-string", PYC, attrs=rise(3)))
edf = Ed(1004, 480, 820, ['print(f"메뉴는 {menu} {size}예요")'], fname="main.py", fs=30, folder="practice", attrs=rise(3))
o.append(edf.html())
o.append(term(1004, edf.top + edf.h + 20, 820, [("out", "메뉴는 라떼 L예요")], fs=30, attrs=rise(3)))
CMPT = [("감싸는 것", "f\"...\"", "`...`"), ("값 자리", "{menu}", "${menu}")]
for k, (a, b, c) in enumerate(CMPT):
    o.append(f'<div{rise(4)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{800 + k * 66}px;width:1728px;height:58px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;font-size:26px;font-weight:700;color:{SUB}", e(a)) + p(f"width:608px;font-family:{MONO};font-size:30px;font-weight:700;color:{PYC}", e(b))
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{JSC}", e(c)) + '</div>')
o.append(caption("따옴표와 +를 하나하나 맞출 필요가 없어요.", 975, 5))
W("template", o, "글자 사이에 변수 값을 넣고 싶을 때가 많아요. 첫 화면은 더하기로 이은 줄이에요. 글자 조각과 변수를 더하기로 붙였어요. 따옴표와 띄어쓰기를 하나하나 맞춰야 해서 틀리기 쉬워요. 이걸 백틱으로 바꾸면 한 덩어리가 돼요. 백틱 안에서 달러 중괄호 안에 변수 이름을 쓰면 그 자리에 값이 들어가요. 이걸 템플릿 문자열이라고 불러요. 13에서 배운 파이썬 f-string과 같아요. f 대신 백틱으로 감싸고, 중괄호 앞에 달러를 붙인다는 것만 달라요. 두 방법 모두 터미널에는 메뉴는 라떼 L예요가 찍혀요." + REAL, ("p5", "문자열 다루기"))

# length
LE = code_of("length")
o = [sec("length")] + head("문자열 다루기", "글자 수는 .length예요. 괄호 없이 써요", PUR)
edle = Ed(96, 196, 1000, LE, fname="main.js", fs=36, tid="ed-len")
o.append(edle.html())
conle = Con(96, edle.top + edle.h + 30, 1000, rows_of("length"), fs=34, tid="con-len", attrs=rise(1), prompt=False)
o.append(conle.html())
x_, y_, w_, h_ = edle.rect(1, "console.log(menu", ".length")
o.append(tint_x(2, x_, y_, w_, h_, PUR, 0.35))
o.append(side_head(1180, 200, "파이썬 13에서는", PYC, attrs=rise(3)))
edpl2 = Ed(1180, 250, 644, ['menu = "아메리카노"', "print(len(menu))"], fname="main.py", fs=30, folder="practice", attrs=rise(3))
o.append(edpl2.html())
o.append(term(1180, edpl2.top + edpl2.h + 20, 644, [("out", "5")], fs=30, attrs=rise(3)))
x2_, y2_, w2_, h2_ = edpl2.rect(1, "print(", "len(menu)")
o.append(tint_x(3, x2_, y2_, w2_, h2_, PUR, 0.35))
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:640px;width:644px;display:flex;flex-direction:column;gap:16px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{PUR}", "점(.)은 '~의'로 읽어요") + p(f"font-family:{MONO};font-size:30px;color:{INK}", "menu.length") + p(f"font-size:28px;color:{SUB}", "menu의 길이. 값이 원래 가진 정보예요.") + '</div>')
o.append(caption("파이썬은 len(menu), JS는 menu.length예요.", 975, 5))
W("length", o, "문자열의 글자 수는 점 length로 알아요. 아메리카노는 다섯 글자라 5, 라떼는 2가 찍혀요. 파이썬은 len 함수에 넣었지만, 자바스크립트는 값 뒤에 점을 찍고 length라고 써요. 점은 ~의라고 읽으면 돼요. menu의 길이예요. length는 값이 원래 가지고 있는 정보라서 괄호를 붙이지 않아요. 괄호를 붙이면 오류가 나요. 그건 오류 장에서 봐요." + REAL)

# index
IX = code_of("index")
o = [sec("index")] + head("문자열 다루기", "한 글자는 menu[0]으로 꺼내요. 맨 끝은 at(-1)이에요", PUR)
edix = Ed(96, 196, 940, IX, fname="main.js", fs=34, tid="ed-ix")
o.append(edix.html())
conix = Con(96, edix.top + edix.h + 30, 940, rows_of("index"), fs=32, tid="con-ix", attrs=rise(1), prompt=False)
o.append(conix.html())
o.append(box(3, conix.text_x() - 4, conix.ry(2) + 6, tw("undefined", 32) + 8, conix.row_h(2) - 12, RED, 5))
o.append(tag(conix.text_x() + tw("undefined", 32) + 50, conix.rcy(2), "-1은 안 돼요", "#FF8A80", 3, 28))
CH = "아메리카노"
for k, ch in enumerate(CH):
    o.append(f'<div{STAGGER(2, 80) if k == 0 else ""} id="ixc{k}" style="position:absolute;left:{1120 + k * 140}px;top:240px;width:120px;height:120px;border-radius:16px;background:#EEEAF8;border:3px solid {PUR};display:flex;align-items:center;justify-content:center">'
             + p(f"font-size:56px;font-weight:700;color:{INK}", ch) + '</div>')
    o.append(label(1120 + k * 140 + 46, 376, str(k), PUR, 30, rise(2), mono=True))
o.append(label(1120 + 4 * 140 + 26, 424, "-1", GRAY, 30, rise(3), mono=True))
o.append(f'<div{rise(4)} style="position:absolute;left:1120px;top:500px;width:704px;display:flex;flex-direction:column;gap:14px">'
         + "".join(f'<div style="height:84px;border-radius:14px;background:{bg};display:flex;flex-direction:row;align-items:center;gap:24px;padding:0 26px">'
                   + p(f"width:180px;font-size:24px;font-weight:700;color:{c}", e(who)) + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", e(v)) + '</div>'
                   for who, v, c, bg in [("파이썬 13", 'menu[-1]  →  "노"', PYC, PYBG), ("자바스크립트", "menu[-1]  →  undefined", RED, "#FCEBEB"), ("자바스크립트", 'menu.at(-1)  →  "노"', JSC, JSBG)]) + '</div>')
o.append(caption("번호는 0부터 세요. 파이썬과 같아요.", 975, 5))
W("index", o, "문자열에서 한 글자를 꺼낼 때는 대괄호에 번호를 써요. 파이썬 13과 같이 번호는 0부터 세요. menu[0]은 아, menu[4]는 노예요. 그런데 파이썬에서 맨 끝 글자를 꺼내던 -1은 자바스크립트에서 통하지 않아요. menu[-1]은 오류 없이 undefined가 나와요. 그런 번호의 칸이 없다는 뜻이에요. 끝에서부터 세고 싶을 때는 at 메서드를 써요. menu.at(-1)은 노예요. 0부터 세는 번호는 70의 배열에서도 그대로 써요." + REAL)

# upper/lower
UP = code_of("upper")
o = [sec("upper")] + head("문자열 다루기", "toUpperCase()는 대문자로 바꾼 새 글자를 돌려줘요", PUR)
edup = Ed(96, 196, 1000, UP, fname="main.js", fs=36, tid="ed-up")
o.append(edup.html())
conup = Con(96, edup.top + edup.h + 30, 1000, rows_of("upper"), fs=34, tid="con-up", attrs=rise(1), prompt=False)
o.append(conup.html())
o.append(lspot(2, edup.left, edup.top, edup.w, edup.h, edup.ly(3), 36 * 1.5, bg=ED_BG, bar=PUR))
o.append(f'<div id="up-l" style="position:absolute;left:{conup.text_x() - 6}px;top:{conup.ry(2) + 4}px;width:{tw("l", 34) + 12}px;height:{conup.row_h(2) - 8}px"></div>')
o.append(box(2, conup.text_x() - 6, conup.ry(2) + 4, tw("l", 34) + 12, conup.row_h(2) - 8, OR, 5))
o.append(tag(conup.text_x() + 60, conup.rcy(2), "size는 그대로 소문자예요", "#F5B463", 2, 28))
o.append(lspot_off(3))
o.append(side_head(1180, 200, "파이썬에서는", PYC, attrs=rise(3)))
o.append(f'<div{rise(3)} style="position:absolute;left:1180px;top:250px;width:644px;display:flex;flex-direction:column;gap:14px">'
         + "".join(f'<div style="height:84px;border-radius:14px;background:{bg};display:flex;flex-direction:row;align-items:center;gap:24px;padding:0 26px">'
                   + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{c}", e(v)) + '</div>'
                   for v, c, bg in [('"l".upper()', PYC, PYBG), ('"l".toUpperCase()', JSC, JSBG), ('"LATTE".lower()', PYC, PYBG), ('"LATTE".toLowerCase()', JSC, JSBG)]) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:680px;width:644px;display:flex;flex-direction:column;gap:12px;word-break:keep-all">'
         + p(f"font-size:28px;font-weight:900;color:{PUR}", "바꾼 값을 남기려면")
         + p(f"font-family:{MONO};font-size:28px;color:{INK};background:#1F1F1F;border-radius:12px;padding:10px 20px;white-space:pre", jsyn('let size = "l";') + "<br>" + jsyn("size = size.toUpperCase();")) + '</div>')
o.append(caption("메서드는 이름 뒤에 ()를 붙여서 불러요. 원래 값은 안 바뀌어요.", 975, 5))
W("upper", o, "toUpperCase는 영어 글자를 대문자로 바꾼 새 문자열을 돌려줘요. toLowerCase는 소문자로 바꿔요. 한글에는 대소문자가 없어서 그대로예요. 이렇게 값 뒤에 점을 찍고 부르는 함수를 메서드라고 해요. length와 달리 메서드는 이름 뒤에 괄호를 붙여야 일을 해요. 4번 줄을 보면 size는 여전히 소문자 l이에요. 메서드는 원래 값을 바꾸지 않고 새 값을 돌려줘요. 22에서 본 파이썬 lower와 같아요. 바꾼 값을 남기려면 let으로 만든 칸에 다시 넣어요." + REAL)

# includes
IN = code_of("includes")
o = [sec("includes")] + head("문자열 다루기", "includes()는 글자가 들어 있으면 true, 없으면 false예요", PUR)
edin = Ed(96, 196, 1100, IN, fname="main.js", fs=34, tid="ed-in")
o.append(edin.html())
conin = Con(96, edin.top + edin.h + 30, 1100, rows_of("includes"), fs=34, tid="con-in", attrs=rise(1), prompt=False)
o.append(conin.html())
x_, y_, w_, h_ = edin.rect(1, 'console.log(memo.includes(', '"얼음"')
o.append(tint_x(2, x_, y_, w_, h_, GR, 0.35))
o.append(tint_x(2, conin.text_x() - 6, conin.ry(0) + 6, tw("true", 34) + 12, conin.row_h(0) - 12, GR, 0.25))
x_, y_, w_, h_ = edin.rect(2, 'console.log(memo.includes(', '"우유"')
o.append(tint_x(3, x_, y_, w_, h_, RED, 0.35))
o.append(tint_x(3, conin.text_x() - 6, conin.ry(1) + 6, tw("false", 34) + 12, conin.row_h(1) - 12, RED, 0.20))
o.append(side_head(1260, 200, "파이썬 14에서는", PYC, attrs=rise(4)))
o.append(f'<div{rise(4)} style="position:absolute;left:1260px;top:250px;width:564px;display:flex;flex-direction:column;gap:14px">'
         + "".join(f'<div style="height:96px;border-radius:14px;background:{bg};display:flex;flex-direction:column;justify-content:center;gap:2px;padding:0 24px">'
                   + p(f"font-size:22px;font-weight:700;color:{c}", e(who)) + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", e(v)) + '</div>'
                   for who, v, c, bg in [("파이썬", '"얼음" in memo', PYC, PYBG), ("자바스크립트", 'memo.includes("얼음")', JSC, JSBG)]) + '</div>')
o.append(note(1260, 500, 564, "결과는 참이나 거짓이에요. 파이썬은 True, JS는 소문자 true로 나와요.", INK, 28, rise(4)))
o.append(caption("주문 메모에 '얼음'이 들어 있는지 한 줄로 물어봐요.", 975, 5))
W("includes", o, "includes는 괄호 안의 글자가 들어 있는지 물어봐요. 들어 있으면 true, 없으면 false를 돌려줘요. 주문 메모 얼음 많이, 시럽 빼고에는 얼음이 있어서 true, 우유는 없어서 false예요. 14에서 배운 파이썬의 in과 같은 일이에요. 파이썬은 찾을 글자를 앞에 쓰고 in, 자바스크립트는 메모 뒤에 점 includes를 쓰고 괄호 안에 찾을 글자를 써요. true와 false는 67에서 조건을 걸 때 그대로 써요." + REAL)

# split
SPL = code_of("split")
o = [sec("split")] + head("문자열 다루기", "split()은 글자를 기준으로 잘라서 여러 조각으로 만들어요", PUR)
edsp = Ed(96, 196, 1100, SPL, fname="main.js", fs=36, tid="ed-sp")
o.append(edsp.html())
consp = Con(96, edsp.top + edsp.h + 30, 1100, rows_of("split"), fs=34, tid="con-sp", attrs=rise(2), prompt=False)
o.append(consp.html())
PIE = ["아메리카노", "L", "2"]
xx = 96
for k, pc in enumerate(PIE):
    wv = 80 + tw(pc, 44) + 20
    o.append(f'<div{rise(1)}{DELAY(k * 120)} style="position:absolute;left:{xx}px;top:{consp.top + consp.h + 40:.0f}px;width:{wv:.0f}px;height:110px;border-radius:16px;background:#EEEAF8;border:3px solid {PUR};display:flex;align-items:center;justify-content:center">'
             + p(f"font-size:44px;font-weight:700;color:{INK}", e(pc)) + '</div>')
    xx += wv + 60
    if k < 2:
        o.append(p(f"position:absolute;left:{xx - 44}px;top:{consp.top + consp.h + 60:.0f}px;font-family:{MONO};font-size:44px;font-weight:700;color:{GRAY}", "✂", fade(1)))
o.append(spot(3, consp.text_x() - 10, consp.ry(0) + 4, tw(logline("split", 0), 34) + 20, consp.row_h(0) - 8, pad=8, r=10, dim=0.35))
o.append(spot_off(4))
o.append(f'<div{rise(4)} style="position:absolute;left:1260px;top:220px;width:564px;display:flex;flex-direction:column;gap:18px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{PUR}", "[ ... ] 읽기")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "조각이 3개 든 묶음이에요. 이 묶음을 배열이라고 불러요.")
         + p(f"font-size:28px;line-height:1.5;color:{SUB}", "파이썬 13의 split도 ['아메리카노', 'L', '2'] 리스트를 돌려줬어요.")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "배열을 다루는 법은 70에서 배워요.") + '</div>')
o.append(caption("쉼표로 이은 주문 한 줄이 조각 세 개가 됐어요.", 975, 5))
W("split", o, "split은 괄호 안의 글자를 기준으로 문자열을 잘라요. 아메리카노 쉼표 L 쉼표 2를 쉼표로 자르면 아메리카노, L, 2 세 조각이 돼요. 터미널에는 대괄호 안에 작은따옴표로 감싼 조각 세 개가 찍혀요. 조각이 든 묶음이라는 뜻이고, 이런 묶음을 배열이라고 불러요. 파이썬 13에서 split이 리스트를 돌려준 것과 같아요. 조각 하나하나를 꺼내고 더하는 법은 70 배열에서 배워요. 오늘은 잘라서 찍어 보는 데까지만 해요." + REAL)

# python vs js comparison table
o = [sec("compare")] + head("파이썬과 비교", "오늘 배운 것을 파이썬 옆에 놓으면 이렇게 짝이 맞아요", PUR)
CMP = [("찍기", 'print("메뉴:", menu)', 'console.log("메뉴:", menu);'), ("주석", "# 메모", "// 메모"), ("변수", 'menu = "라떼"', 'const menu = "라떼";'),
       ("참, 거짓", "True  False", "true  false"), ("빈 값", "None", "null  undefined"), ("종류 보기", "type(menu)", "typeof menu"),
       ("값 끼우기", 'f"{menu} 한 잔"', "`${menu} 한 잔`"), ("글자 수", "len(menu)", "menu.length"), ("끝 글자", "menu[-1]", "menu.at(-1)"),
       ("대문자", "menu.upper()", "menu.toUpperCase()"), ("들어 있나", '"얼음" in memo', 'memo.includes("얼음")')]
o.append(f'<div style="position:absolute;left:96px;top:196px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:260px;font-size:26px;font-weight:700;color:{SUB}", "할 일") + p(f"width:700px;font-size:26px;font-weight:900;color:{PYC}", "파이썬") + p(f"font-size:26px;font-weight:900;color:{JSC}", "자바스크립트") + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:256px;width:1728px;display:flex;flex-direction:column">'
         + "".join(f'<div style="height:62px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
                   + p(f"width:260px;font-size:26px;font-weight:700;color:{INK}", e(a)) + p(f"width:700px;font-family:{MONO};font-size:27px;color:{PYC};white-space:pre", pysyn(b).replace("#CE9178", "#A33131").replace("#569CD6", "#2459C9").replace("#9CDCFE", PYC).replace("#DCDCAA", "#7A5A00").replace("#CCCCCC", INK).replace("#6A9955", GR).replace("#B5CEA8", "#1A1AA6"))
                   + p(f"font-family:{MONO};font-size:27px;color:{JSC};white-space:pre", jsyn(b2).replace("#CE9178", "#A33131").replace("#569CD6", "#2459C9").replace("#9CDCFE", INK).replace("#DCDCAA", "#7A5A00").replace("#CCCCCC", INK).replace("#6A9955", GR).replace("#4EC9B0", TEAL).replace("#B5CEA8", "#1A1AA6")) + '</div>'
                   for a, b, b2 in CMP) + '</div>')
for i in (3, 4, 8):
    o.append(tint_x(2, 96, 256 + i * 64 + 2, 1728, 58, RED, 0.10, 0))
o.append(caption("빨간 줄은 파이썬 버릇대로 쓰면 틀리는 곳이에요.", 975, 3))
W("compare", o, "오늘 배운 것을 파이썬 옆에 모았어요. 찍기는 print 대신 console.log, 주석은 샵 대신 두 빗금, 변수는 처음에 const나 let을 붙여요. 값 끼우기는 f-string 대신 백틱과 달러 중괄호, 글자 수는 len 대신 점 length예요. 빨갛게 칠한 세 줄은 파이썬 버릇대로 쓰면 틀리는 곳이에요. True를 대문자로 쓰면 ReferenceError, 빈 값은 둘로 나뉘고, -1 번호는 undefined가 나와요. 나머지는 이름만 다르고 하는 일은 같아요.")

# ======================================================================
# part 6: errors and real situations
# ======================================================================
ND = code_of("notdef")
o = [sec("e-notdef")] + head("오류와 함정", "없는 이름을 쓰면 ReferenceError: ... is not defined예요", RED)
connd = Con(96, 196, 1240, rows_of("notdef", elide=False), fs=21, tid="con-nd")
o.append(connd.html())
NDL = [(0, "① 오류가 난 파일과 줄 번호", BL, 1), (2, "② ^가 문제 자리를 가리켜요", OR, 2), (4, "③ 오류 종류와 뜻", RED, 3)]
for i, t_, c, od in NDL:
    o.append(tint_x(od, connd.left + 8, connd.ry(i), tw(rtext(connd.rows[i + 1]), 21) + 30 if i != 2 else 200, connd.row_h(i), c, 0.30, 4))
    o.append(label(connd.left + 660, connd.ry(i) - 4, t_, "#FFFFFF", 24, fade(od)))
o.append(band(connd.left + 4, connd.ry(5), connd.w - 12, connd.row_h(5) * 8, GRAY, 0.20, fade(4)))
o.append(label(connd.left + 660, connd.ry(13) - 4, "↑ ④ 회색 줄은 Node 안쪽이라 건너뛰어요", "#FFFFFF", 24, fade(4)))
ednd = Ed(1390, 196, 434, ND, fname="main.js", fs=28, tid="ed-nd", attrs=rise(5))
o.append(ednd.html())
x_, y_, w_, h_ = ednd.rect(1, "console.log(", "prise")
o.append(box(5, x_, y_, w_, h_, RED, 4))
o.append(f'<div{rise(5)} style="position:absolute;left:1390px;top:{ednd.top + ednd.h + 30}px;width:434px;display:flex;flex-direction:column;gap:16px;word-break:keep-all">'
         + p(f"font-size:28px;font-weight:900;color:{GR}", "고치는 법")
         + p(f"font-size:26px;line-height:1.5;color:{INK}", "2번 줄의 prise를 만든 이름 price와 똑같이 써요. 대소문자도 맞춰요.")
         + p(f"font-size:24px;line-height:1.5;color:{SUB}", "파이썬의 NameError와 같은 오류예요. 대문자 True도 이 오류였어요.") + '</div>')
o.append(caption("오류는 맨 위 파일:줄 번호와 ③ 줄의 첫 낱말부터 읽어요.", 975, 6))
W("e-notdef", o, "가장 자주 보는 오류예요. price를 만들어 놓고 2번 줄에서 prise라고 잘못 썼어요. 오류가 나면 Node가 이렇게 긴 글을 찍지만, 읽을 곳은 정해져 있어요. 첫 줄은 오류가 난 파일과 줄 번호예요. main.js 2번 줄이에요. 그 아래에 그 줄의 코드와 문제 자리를 가리키는 꺾쇠가 나와요. 그다음 줄이 오류 종류와 뜻이에요. ReferenceError, prise is not defined. prise라는 이름을 만든 적이 없다는 뜻이에요. 그 아래 at으로 시작하는 회색 줄은 Node 안쪽에서 어디를 지나왔는지 적은 거라 건너뛰어도 돼요. 맨 끝 줄은 Node 버전이에요. 파이썬의 NameError와 같은 오류고, 앞에서 본 대문자 True도 같은 이유였어요. 다른 장에서는 회색 at 줄을 점선 칸 한 줄로 접어서 보여 줘요." + REAL, ("p6", "오류와 실제 상황"))

# parentheses
LE2 = code_of("length-err")
NP = code_of("method-noparen")
UE = code_of("upper-err")
o = [sec("e-paren")] + head("오류와 함정", "length에는 괄호를 안 붙이고, 메서드에는 꼭 붙여요", RED)
COLS = [("length-err", LE2, "괄호를 붙인 length", 'console.log(menu', ".length()"), ("method-noparen", NP, "괄호를 뺀 메서드", "console.log(size", ".toUpperCase"), ("upper-err", UE, "철자가 틀린 메서드", "console.log(size", ".toUppercase()")]
CON_H = max(Con(0, 0, 560, rows_of(st), fs=18).h for st, *_ in COLS)
for k, (st, code, ttl, pre, hot) in enumerate(COLS):
    x0 = 96 + k * 584
    o.append(side_head(x0, 196, ttl, RED if k != 1 else OR, attrs=rise(1 + k)))
    ed_ = Ed(x0, 244, 560, code, fname="main.js", fs=22, tid=f"ed-pa{k}", attrs=rise(1 + k))
    o.append(ed_.html())
    con_ = Con(x0, ed_.top + ed_.h + 20, 560, rows_of(st), fs=18, tid=f"con-pa{k}", attrs=rise(1 + k), h=CON_H)
    o.append(con_.html())
    x_, y_, w_, h_ = ed_.rect(1, pre, hot)
    o.append(underline(1 + k, x_, x_ + w_, y_ + h_, RED if k != 1 else OR, 5))
    ei = next(i for i in range(len(con_.rows) - 1) if rtext(con_.rows[i + 1]).startswith(("TypeError", "[Function")))
    o.append(tint_x(1 + k, con_.left + 10, con_.ry(ei), min(tw(rtext(con_.rows[ei + 1]), 18) + 24, con_.w - 20), con_.row_h(ei), RED if k != 1 else OR, 0.32, 4))
    fix = ["menu.length", "size.toUpperCase()", "toUpperCase (C 대문자)"][k]
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{x0}px;top:{con_.top + con_.h + 24}px;width:560px;display:flex;flex-direction:column;gap:8px;word-break:keep-all">'
             + p(f"font-size:24px;font-weight:700;color:{GR}", "이렇게 고쳐요") + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", e(fix))
             + p(f"font-size:23px;line-height:1.45;color:{SUB}", ["length는 값이 가진 정보라 부르지 않아요", "오류는 없지만 메서드 자체가 찍혀요. 44의 bound method와 같은 실수예요", "is not a function은 그런 메서드가 없다는 뜻이에요"][k]) + '</div>')
o.append(caption("is not a function이 보이면 괄호와 철자부터 봐요.", 975, 4))
W("e-paren", o, "괄호 때문에 나는 실수 세 가지예요. 첫째, length에 괄호를 붙이면 TypeError, menu.length is not a function이 나요. length는 함수가 아니라 값이 가진 정보라서 괄호를 붙이면 안 돼요. 둘째, 메서드에 괄호를 빼면 오류는 안 나지만 메서드 자체가 찍혀요. 대괄호 Function toUpperCase가 보이면 괄호를 빠뜨린 거예요. 44에서 fetchall 괄호를 빼서 bound method가 찍힌 것과 같은 실수예요. 셋째, toUpperCase의 C를 소문자로 쓰면 그런 메서드가 없어서 is not a function이 나요. JS는 대문자와 소문자를 구별해요. 회색 at 줄은 점선 칸 한 줄로 접었어요." + REAL)

# template in double quotes
TE2 = code_of("template-err")
o = [sec("e-template")] + head("오류와 함정", "큰따옴표 안의 ${menu}는 값이 안 들어가고 글자 그대로 찍혀요", RED)
edte2 = Ed(96, 196, 1200, TE2, fname="main.js", fs=36, tid="ed-te2")
o.append(edte2.html())
conte2 = Con(96, edte2.top + edte2.h + 30, 1200, rows_of("template-err"), fs=36, tid="con-te2", attrs=rise(1))
o.append(conte2.html())
x_, y_, w_, h_ = conte2.text_x() + tw("메뉴는 ", 36) - 4, conte2.ry(0) + 2, tw("${menu}", 36) + 8, conte2.row_h(0) - 4
o.append(box(2, x_, y_, w_, h_, RED, 5))
xq, yq, wq, hq = edte2.rect(1, "console.log(", '"')
o.append(box(3, xq, yq, wq, hq, RED, 4))
xb, yb, wb, hb = edte2.rect(2, "console.log(", "`")
o.append(box(3, xb, yb, wb, hb, GR, 4))
o.append(f'<div{rise(4)} style="position:absolute;left:1360px;top:220px;width:464px;display:flex;flex-direction:column;gap:20px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{RED}", "오류가 없어서 더 찾기 어려워요")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "${ }는 백틱 안에서만 값 자리예요. 큰따옴표 안에서는 그냥 글자예요.")
         + p(f"font-size:26px;line-height:1.5;color:{SUB}", "파이썬에서 f를 빼먹고 \"{menu}\"가 그대로 찍히던 것과 같아요.") + '</div>')
o.append(caption("${ }를 쓸 때는 따옴표가 백틱(`)인지 먼저 봐요.", 975, 5))
W("e-template", o, "오류 메시지가 없는 함정이에요. 2번 줄은 큰따옴표 안에 달러 중괄호 menu를 썼어요. 그러면 값이 들어가지 않고 달러 중괄호 menu라는 글자가 그대로 찍혀요. 달러 중괄호는 백틱 안에서만 값 자리예요. 3번 줄처럼 백틱으로 감싸야 라떼가 들어가요. 파이썬에서 f를 빼먹었을 때 중괄호가 그대로 찍힌 것과 같은 실수예요. 큰따옴표와 백틱은 모양이 비슷해서 눈으로 잘 봐야 해요." + REAL)

# wrong file name
o = [sec("e-module")] + head("오류와 함정", "파일 이름을 틀리게 치면 Cannot find module이 나와요", RED)
rows_m = lines_rows(N["cmds"]["ls"], cmd="ls") + lines_rows(N["cmds"]["node mian.js"], cmd="node mian.js")
conm4 = Con(96, 196, 1240, rows_m, fs=23, tid="con-mod")
o.append(conm4.html())
xm = conm4.text_x() + tw("$ node ", 23) - 6
o.append(box(1, xm, conm4.ry(1) + 1, tw("mian.js", 23) + 12, conm4.row_h(1) - 2, RED, 4))
emi = next(i for i in range(len(rows_m) - 1) if rtext(rows_m[i + 1]).startswith("Error:"))
o.append(tint_x(2, conm4.left + 10, conm4.ry(emi), tw(rtext(rows_m[emi + 1]), 23) + 24, conm4.row_h(emi), RED, 0.32, 4))
o.append(card(1390, 196, 434, 260, p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{GRAY}", "~/js-basics")
              + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{JSC};background:{JSBG};border-radius:10px;padding:4px 14px", "main.js") + p(f"font-size:26px;color:{RED};word-break:keep-all", "mian.js는 이 폴더에 없어요"), rise(3), pad=28, gap=16))
o.append(f'<div{rise(4)} style="position:absolute;left:1390px;top:500px;width:434px;display:flex;flex-direction:column;gap:16px;word-break:keep-all">'
         + p(f"font-size:28px;font-weight:900;color:{GR}", "고치는 법")
         + p(f"font-size:26px;line-height:1.5;color:{INK}", "ls로 파일 이름을 보고 똑같이 쳐요.")
         + p(f"font-size:26px;line-height:1.5;color:{INK}", "다른 폴더에서 쳐도 같은 오류예요. pwd로 지금 폴더를 봐요.") + '</div>')
o.append(caption("Cannot find module은 그 자리에 그 파일이 없다는 뜻이에요.", 975, 5))
W("e-module", o, "node 뒤에 파일 이름을 mian.js로 잘못 쳤어요. Node가 mian.js를 찾았는데 폴더에 그런 파일이 없어서 Error, Cannot find module 오류가 나요. 따옴표 안이 Node가 찾아본 파일 자리예요. main.js의 console.log는 한 줄도 찍히지 않아요. ls로 폴더의 파일 이름을 보고 똑같이 치면 돼요. 이름이 맞는데도 이 오류가 나면 다른 폴더에서 친 거예요. pwd로 지금 폴더를 보고, VS Code에서 js-basics 폴더를 열고 터미널을 다시 열어요. 회색 at 줄은 점선 칸 한 줄로 접었어요." + REAL)

# trouble table
o = [sec("trouble")] + head("오류와 함정", "막힐 때 보는 표", RED)
TR = [("node: command not found", "Node.js가 없거나, 설치 뒤 VS Code를 다시 켜지 않았어요", "설치하고 VS Code를 다시 켜요"),
      ("Error: Cannot find module '…/mian.js'", "파일 이름이 틀렸거나 다른 폴더에서 쳤어요", "ls, pwd로 보고 맞춰요"),
      ("고쳤는데 예전 결과가 나와요", "저장하지 않았어요(탭의 흰 점)", "저장하고 다시 node main.js"),
      ("ReferenceError: prise is not defined", "만든 적 없는 이름이에요. 철자, 대소문자, True", "만든 이름과 똑같이 써요"),
      ("TypeError: Assignment to constant variable.", "const 칸에 다시 넣었어요", "바꿀 값이면 let으로 만들어요"),
      ("SyntaxError: Identifier 'price' has already been declared", "let이나 const로 같은 이름을 두 번 만들었어요", "두 번째부터는 let 없이 넣어요"),
      ("TypeError: menu.length is not a function", "length에 괄호를 붙였거나 메서드 철자가 틀렸어요", "menu.length, toUpperCase()"),
      ("${menu}가 글자 그대로 찍혀요", "큰따옴표로 감쌌어요", "백틱(`)으로 감싸요"),
      ("[Function: toUpperCase]", "메서드 뒤 괄호를 뺐어요", "toUpperCase()처럼 괄호를 붙여요")]
o.append(f'<div style="position:absolute;left:96px;top:196px;width:1728px;height:50px;display:flex;flex-direction:row;align-items:center;border-bottom:3px solid {INK}">'
         + p(f"width:780px;font-size:24px;font-weight:700;color:{SUB}", "보이는 것") + p(f"width:540px;font-size:24px;font-weight:700;color:{SUB}", "까닭") + p(f"font-size:24px;font-weight:700;color:{SUB}", "고치는 법") + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:250px;width:1728px;display:flex;flex-direction:column">'
         + "".join(f'<div style="height:78px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
                   + p(f"width:780px;padding-right:24px;font-family:{MONO};font-size:21px;font-weight:700;line-height:1.35;color:{RED};word-break:break-word", e(a))
                   + p(f"width:540px;padding-right:24px;font-size:23px;line-height:1.35;color:{INK};word-break:keep-all", e(b)) + p(f"flex:1;font-size:23px;line-height:1.35;color:{GR};font-weight:700;word-break:keep-all", e(c)) + '</div>'
                   for a, b, c in TR) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 위의 세 줄은 실행하기 전 단계예요. node를 못 찾으면 설치와 VS Code 다시 켜기, 파일을 못 찾으면 파일 이름과 폴더, 결과가 그대로면 저장부터 봐요. 그 아래는 코드 오류예요. 오류 줄의 첫 낱말로 종류를 알 수 있어요. ReferenceError는 없는 이름, TypeError는 값으로 할 수 없는 일을 시켰다는 뜻이에요. SyntaxError는 문법이 틀려서 파일 전체가 실행되지 않은 거예요. 맨 위 파일 이름과 줄 번호를 보고 그 줄로 가서 고쳐요. 마지막 두 줄은 오류 없이 결과만 이상한 경우예요. Mac 터미널은 node: command not found 대신 command not found: node라고 보여 줘요." + REAL)

# real 1: receipt
XR = code_of("x-receipt")
o = [sec("x-receipt")] + head("실제 상황", "주문 영수증 세 줄을 템플릿 문자열로 찍어요", GR)
edxr = Ed(96, 196, 1100, XR, fname="main.js", fs=30, tid="ed-xr")
o.append(edxr.html())
for i in range(4):
    nm = XR[i].split()[1]
    x_, y_, w_, h_ = edxr.rect(i, "const ", nm)
    o.append(tint_x(1, x_, y_, w_, h_, GR, 0.30))
for i in range(5, 8):
    for m_ in re.finditer(r"\$\{(\w+)\}", XR[i]):
        x_, y_, w_, h_ = edxr.rect(i, XR[i][:m_.start()], m_.group(0))
        o.append(tint_x(1, x_, y_, w_, h_, GR, 0.30))
conxr = Con(96, edxr.top + edxr.h + 30, 1100, rows_of("x-receipt"), fs=32, tid="con-xr", attrs=rise(2), prompt=False)
o.append(conxr.html())
o.append(f'<div{rise(3)} style="position:absolute;left:1280px;top:220px;width:544px;height:400px;background:#FFFFFF;border:3px dashed #C9CED8;border-radius:10px;display:flex;flex-direction:column;align-items:center;gap:22px;padding:44px 30px">'
         + p(f"font-size:34px;font-weight:900;color:{INK}", "우리 카페") + p(f"font-size:24px;color:{GRAY}", "주문 영수증")
         + f'<div style="width:100%;border-top:3px dashed #C9CED8"></div>'
         + p(f"font-size:32px;font-weight:700;color:{INK}", "아메리카노 L 한 잔") + p(f"font-size:44px;font-weight:900;color:{OR}", "4500원") + '</div>')
o.append(note(1280, 650, 544, "값만 바꾸면 같은 세 줄로 다른 주문을 찍어요. 화면에 그리는 법은 70에서 배워요.", INK, 26, rise(4)))
o.append(caption("const 네 개와 템플릿 문자열 세 줄이에요.", 975, 5))
W("x-receipt", o, "첫 번째 실제 상황이에요. 우리 카페 주문 한 건을 영수증 세 줄로 찍어요. 가게 이름, 메뉴, 크기, 가격을 const 네 개에 담았어요. 그리고 템플릿 문자열 세 줄로 값을 끼워 넣었어요. 초록으로 칠한 변수 이름과 달러 중괄호가 짝이에요. 메뉴가 라떼로 바뀌어도 const 한 줄만 고치면 돼요. 지금은 터미널에만 찍지만, 70에서는 브라우저 페이지 화면에 그리는 맛보기도 해요." + REAL, ("p7", "실제 상황"))

# real 2: memo and code
XM = code_of("x-memo")
o = [sec("x-memo")] + head("실제 상황", "주문 메모를 살피고 주문 코드를 대문자로 맞춰요", GR)
edxm = Ed(96, 196, 1160, XM, fname="main.js", fs=26, lh=1.4, tid="ed-xm")
o.append(edxm.html())
conxm = Con(96, edxm.top + edxm.h + 20, 1160, rows_of("x-memo"), fs=26, tid="con-xm", attrs=rise(1), prompt=False)
o.append(conxm.html())
SEQ = [(3, "12", ".length", "글자 수"), (4, "true", ".includes(", "들어 있나"), (7, "AME-L", ".toUpperCase()", "대문자"), (9, "['AME', 'L']", ".split(", "자르기")]
for k, (li, ri, kw, nm) in enumerate(SEQ):
    o.append(f'<div{rise(2 + k // 2)}{DELAY((k % 2) * 120)} style="position:absolute;left:1320px;top:{220 + k * 150}px;width:504px;height:126px;border-radius:16px;background:#E6F4EC;display:flex;flex-direction:column;justify-content:center;gap:6px;padding:0 26px">'
             + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{GR}", e(kw.rstrip("("))) + p(f"font-size:24px;color:{INK}", e(nm + " → " + ri)) + '</div>')
o.append(note(1320, 830, 504, "메서드 네 개로 메모와 코드를 바로 쓸 수 있는 값으로 바꿨어요.", INK, 26, rise(4)))
W("x-memo", o, "두 번째 실제 상황이에요. 주문 메모 얼음 적게, 시럽 추가의 글자 수를 length로 세고, includes로 얼음과 우유 이야기가 있는지 물어봐요. 얼음은 true, 우유는 false예요. 아래는 직원이 소문자로 친 주문 코드 ame-l이에요. toUpperCase로 대문자로 바꿔 upper에 담고, split으로 빼기 표시를 기준으로 잘라 메뉴와 크기 두 조각으로 나눴어요. 오늘 배운 메서드 네 개를 다 썼어요. 조각을 하나씩 꺼내는 법은 70에서 이어서 해요." + REAL)

# real 3: guest
XG = code_of("x-guest")
o = [sec("x-guest")] + head("실제 상황", "손님 정보의 빈칸을 null과 undefined로 나눠 적어요", GR)
edxg = Ed(96, 196, 1160, XG, fname="main.js", fs=30, tid="ed-xg")
o.append(edxg.html())
conxg = Con(96, edxg.top + edxg.h + 30, 1160, rows_of("x-guest"), fs=32, tid="con-xg", attrs=rise(1), prompt=False)
o.append(conxg.html())
o.append(box(3, conxg.part_x(1, 1) - 4, conxg.ry(1) + 6, tw("object", 32) + 8, conxg.row_h(1) - 12, RED, 5))
GU = [("name", "김하늘", "알고 있는 값", GR, "#E6F4EC"), ("phone", "null", "알려 주지 않았어요 (내가 비움)", MAG, "#F6E7EF"), ("point", "undefined", "아직 안 정했어요 (JS가 비움)", GRAY, "#ECEDEF")]
for k, (nm, v, d, c, bg) in enumerate(GU):
    o.append(f'<div{rise(2)}{DELAY(k * 100)} style="position:absolute;left:1320px;top:{220 + k * 180}px;width:504px;height:156px;border-radius:16px;background:{bg};display:flex;flex-direction:column;justify-content:center;gap:6px;padding:0 26px">'
             + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{c}", e(nm)) + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{INK}", e(v)) + p(f"font-size:22px;color:{SUB}", e(d)) + '</div>')
o.append(caption("typeof null은 이번에도 'object'예요. null인지는 값을 직접 봐요.", 975, 4))
W("x-guest", o, "세 번째 실제 상황이에요. 손님 김하늘의 정보예요. 전화번호는 손님이 알려 주지 않아서 일부러 null을 넣었어요. 포인트는 아직 정하지 않아서 let으로 칸만 만들었어요. 그래서 undefined예요. 둘 다 비어 있지만 까닭이 달라서 나눠 적었어요. typeof로 물으면 string, object, undefined가 나와요. null의 typeof가 object인 것은 앞에서 본 오래된 실수예요. null인지 알고 싶으면 typeof 대신 값을 직접 찍어 봐요. 값끼리 같은지 비교하는 법은 67에서 배워요." + REAL)

# ======================================================================
# closing
# ======================================================================
o = [sec("recap")] + head("정리", "오늘 배운 값과 변수, 언제 쓰나요")
RC = [("console.log(값, 값)", "값을 터미널에 찍어 확인할 때"), ("const 이름 = 값;", "바뀌지 않는 값을 담을 때 (먼저 고르기)"), ("let 이름 = 값;", "나중에 바꿀 값을 담을 때"),
      ("null / undefined", "내가 비운 칸 / 아직 안 넣은 칸"), ("typeof 값", "값의 종류가 궁금할 때"), ("`${이름}`", "글자 사이에 값을 끼울 때"),
      ("s.length  s[0]  s.at(-1)", "글자 수, 한 글자를 볼 때"), ("toUpperCase()  includes()  split()", "바꾸기, 찾기, 자르기")]
for i, (code, d) in enumerate(RC):
    o.append(f'<div{rise(1 + i // 4)}{DELAY((i % 4) * 70)} style="position:absolute;left:96px;top:{200 + i * 82}px;width:1150px;height:74px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + p(f"width:560px;flex:none;font-family:{MONO};font-size:27px;font-weight:700;color:{JSC};white-space:pre", e(code)) + p(f"font-size:27px;color:{INK};word-break:keep-all", e(d)) + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:1330px;top:200px;width:494px;display:flex;flex-direction:column;gap:20px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{JSC}", "코드를 쓰는 순서")
         + "".join(f'<div style="display:flex;flex-direction:row;gap:16px;align-items:center">{num(i + 1, JSC, 26)}' + p(f"font-size:27px;line-height:1.4;color:{INK}", e(s_)) + '</div>' for i, s_ in enumerate(["main.js에 쓰고 저장해요", "터미널에서 node main.js", "찍힌 값과 오류 줄을 읽어요", "오류면 파일:줄로 가서 고쳐요"]))
         + p(f"font-size:30px;font-weight:900;color:{GR};margin-top:26px", "다음 챕터")
         + p(f"font-size:27px;line-height:1.45;color:{INK}", "67 연산과 조건. 값을 더하고 비교해서 if로 갈림길을 만들어요.") + '</div>')
o.append(caption("값을 담고, 찍고, 읽는 데까지 왔어요. 다음은 값으로 계산하고 판단해요.", 975, 4))
W("recap", o, "오늘 배운 것을 정리해요. console.log로 값을 찍고, const와 let으로 칸을 만들어요. 바뀌지 않는 값은 const, 바뀌는 값은 let이에요. 비어 있는 값은 내가 비우면 null, 아직 안 넣었으면 undefined예요. typeof로 종류를 보고, 백틱과 달러 중괄호로 글자 사이에 값을 끼워요. 문자열은 length, 대괄호 번호, at, toUpperCase, includes, split으로 다뤘어요. 다음 67에서는 값을 더하고 비교해서 if로 갈림길을 만들어요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 JS 시작과 값</h2>']
MAIN = open(os.path.join(HERE, "..", "examples", "js-basics", "main.js")).read().rstrip("\n").split("\n")
edch = Ed(96, 180, 1100, MAIN, fname="main.js", fs=21, lh=1.42, tid="ed-cheat")
o.append(edch.html())
CSH = [("실행", "node main.js  (저장 먼저)\n↑ 키로 방금 명령 다시"), ("한 줄씩", "node  →  > 뒤에 치기\n.exit로 나가기"),
       ("값의 종류", "number  string  boolean\nnull(내가 비움)  undefined(아직 없음)"),
       ("파이썬과 다른 곳", "true/false 소문자, menu.length,\nmenu[-1]은 undefined → at(-1)"), ("막히면", "저장(●), 파일 이름, 맨 위 파일:줄\nReferenceError  TypeError  SyntaxError")]
y = 180
for k, d in CSH:
    n_ = d.count("\n") + 1
    h = 60 + n_ * 38
    o.append(f'<div style="position:absolute;left:1240px;top:{y}px;width:584px;height:{h}px;display:flex;flex-direction:column;gap:6px;border-bottom:2px solid {LINE}">'
             + p(f"font-size:26px;font-weight:700;color:{JSC}", e(k)) + p(f"font-family:{MONO};font-size:21px;line-height:1.75;color:{INK};white-space:pre", e(d)) + '</div>')
    y += h + 22
W("cheatsheet", o, "오늘 배운 것을 한 장에 모았어요. 왼쪽은 실습 폴더 examples/js-basics의 main.js 전체예요. 주문 한 건을 const와 let에 담고, toUpperCase로 크기를 바꿔 다시 넣고, 템플릿 문자열로 영수증을 찍고, includes와 length와 typeof까지 써 봤어요. 오른쪽은 실행하는 법, node 칸에서 한 줄씩 치는 법, 값의 종류, 파이썬과 다른 곳, 막혔을 때 볼 곳이에요.")

# ---------- order and toc ----------
want = ["cover", "toc", "why", "big", "where", "install", "setup", "smallest", "console", "log", "comments", "semicolon",
        "let", "const", "var", "names", "number", "string", "boolean", "empty", "typeof",
        "template", "length", "index", "upper", "includes", "split", "compare",
        "e-notdef", "e-paren", "e-template", "e-module", "trouble", "x-receipt", "x-memo", "x-guest", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER + ["toc"]), (set(want) ^ set(ORDER + ["toc"]))
ORDER[:] = want
SECTIONS.clear()
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"}, "p1": {"description": "왜 필요한가", "start": "why"}, "p2": {"description": "실행해 보기", "start": "install"},
                 "p3": {"description": "변수", "start": "let"}, "p4": {"description": "값의 종류", "start": "number"}, "p5": {"description": "문자열 다루기", "start": "template"},
                 "p6": {"description": "오류와 실제 상황", "start": "e-notdef"}, "recap": {"description": "정리", "start": "recap"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "where"), ("Play", K2, "실행해 보기", "install", "semicolon"), ("Archive", K3, "변수", "let", "names"),
          ("Star", K4, "값의 종류", "number", "typeof"), ("Code", K5, "문자열 다루기", "template", "compare"), ("Warning", K6, "오류와 실제 상황", "e-notdef", "x-guest")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 220 + (i % 3) * 170
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:140px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:42px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:760px;width:1728px;font-size:30px;line-height:1.5;color:{SUB}">{page["trouble"]}쪽은 막힐 때, {page["recap"]}–{page["cheatsheet"]}쪽은 정리와 한 장 요약이에요. 실습 폴더는 ~/js-basics예요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 버튼이 왜 반응하지 않는지, JS가 어디에서 도는지 봐요. 2파트는 Node.js를 설치하고 연습 폴더의 main.js를 node로 실행해 터미널에 찍어 봐요. 3파트는 const와 let으로 변수를 만들어요. 4파트는 숫자, 문자열, 참거짓, 빈 값과 typeof예요. 5파트는 문자열에 값을 끼우고 길이를 재고 바꾸고 찾고 잘라 봐요. 마지막 파트는 자주 나는 오류와 우리 카페 예제 세 개예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-02T09:00:00Z"}, "lists": "js", "title": "자바스크립트 시작과 값 (JS 1)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
