"""Generates every slide of the JSON deck (72) and slides/deck.json.

Story: 70 kept the cart in an array of objects, but an object only lives while the program runs. Glued to a string it
turns into [object Object], so it cannot be saved or sent. Part 1 turns an object into JSON text with JSON.stringify and
shows that the result is a string (typeof, text[0], length). Part 2: arrays and the cart become one line too, null and 2
indent it, JSON holds six kinds of value, its rules are stricter than a JS object literal (quotes, trailing comma,
comments), undefined and functions are dropped or become null, and Python's printed dict (15) differs from JSON.
Part 3 brings text back with JSON.parse and uses 70's filter and map on the result. Part 4 writes and reads a .json file
with Node's fs. Part 5: reading a key off the text (undefined, NaN), single quotes, a trailing comma, parsing an object,
a wrong file name (ENOENT). Part 6: a server's order list, a settings file changed and saved, a cart that survives runs.

Every code box is the file after Prettier 3.8.1, and every terminal line is what `node main.js` (Node.js v22.23.5)
printed in ~/js-basics: tools/demo.js formats each snippet, copies it with its starting .json files into the folder,
runs it (twice for the cart), and keeps the .json files the run left behind. Node's own `at` lines are folded into one.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: main.js and its terminal as one pair, or one drawing; the .json file, the file list and
   Python are smaller satellites at the side (framing.md 1, 17)
2. terms are labelled on the code or output with leader tags and pen marks, not in cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the code grows to fill its column (craft.md, Restraint; framing.md 4)
5. the same thing keeps its look: an object in memory is always the blue card, JSON text is always the orange strip
   (craft.md, Color and looks); a written file flies into the file list instead of popping (motion.md)
6. a comparison changes one thing (teaching.md, Making a comparison): the same latte in Python, Node and JSON
7. real chrome only where it helps: VS Code editor, its file list and terminal (craft.md, Chrome and devices)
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
NODE = json.load(open(os.path.join(HERE, "out", "node.json")))
SN = NODE["snippets"]
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"    # JS chapters' eyebrow color (66 to 73)
WEB = "#E8590C"    # web chapters' eyebrow color
PYC = "#3F5873"    # Python satellite
IDX, KEY, VAL = BL, PUR, TEAL   # index numbers, object keys, values
OBJ, TXT = BL, OR   # an object in memory (blue), JSON text (orange): the same two colors on every slide
REAL = " 터미널 줄은 ~/js-basics에서 node main.js(Node.js v22.23.5)로 이 main.js를 실제로 실행한 출력 그대로이고, 터미널 창은 그 출력으로 그린 그림이에요."
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
FOLD = " 오류 아래의 회색 at 줄(Node 안쪽 기록)은 한 줄로 줄였어요."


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
KW = {"const", "let", "var", "true", "false", "null", "undefined", "new", "typeof", "delete", "in", "of", "function", "this", "NaN"}
CTL = {"for", "if", "else", "return", "while", "break", "continue"}
TOKRE = re.compile(r'(//.*$|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|`(?:[^`\\]|\\.)*`|\d+(?:\.\d+)?|[A-Za-z_$가-힣][\w$가-힣]*|=>|===|!==|[^\s\w])|(\s+)')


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
        elif t[0] in "\"'":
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
        elif t in ("console", "document", "Object", "JSON", "fs") and nxt == ".":
            c = JS["cls"] if t in ("Object", "JSON") else JS["var"]
        elif re.match(r"[A-Za-z_$가-힣]", t):
            c = JS["fn"] if nxt == "(" else JS["var"]
        else:
            c = JS["punc"]
        out.append(f'<span style="color:{c}">{e(t)}</span>')
    return "".join(out)


ED_TABH, ED_PAD = 54, 18


JSONRE = re.compile(r'("(?:[^"\\]|\\.)*")(\s*:)?|(-?\d+(?:\.\d+)?)|(true|false|null)|([^\s"])|(\s+)')


def jsonsyn(line):
    """VS Code's JSON colors: keys light blue, string values orange, numbers green, true/false/null blue."""
    out = []
    for m in JSONRE.finditer(line):
        if m.group(1):
            c = JS["var"] if m.group(2) else JS["str"]
            out.append(f'<span style="color:{c}">{e(m.group(1))}</span>' + (f'<span style="color:{JS["punc"]}">{e(m.group(2))}</span>' if m.group(2) else ""))
        elif m.group(3):
            out.append(f'<span style="color:{JS["num"]}">{m.group(3)}</span>')
        elif m.group(4):
            out.append(f'<span style="color:{JS["kw"]}">{m.group(4)}</span>')
        elif m.group(6):
            out.append(m.group(6).replace(" ", "&#160;"))
        else:
            out.append(f'<span style="color:{JS["punc"]}">{e(m.group(5))}</span>')
    return "".join(out)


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
            body = self.raw_html.get(k) or ((jsonsyn(l) if self.fname.endswith(".json") else jsyn(l)) if l else "&#160;")
            rows.append(f'<div style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;box-sizing:border-box;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.start + k))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{JS['punc']}", body) + '</div>')
        icon = "JS" if self.fname.endswith(".js") else ("{ }" if self.fname.endswith(".json") else "&lt;/&gt;")
        icol = "#CBCB41" if self.fname.endswith((".js", ".json")) else "#E8590C"
        dot = '<div style="width:14px;height:14px;border-radius:50%;background:#FFFFFF;margin-left:6px"></div>' if self.unsaved else ""
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:{icol}", icon)
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + dot + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


# ---------- VS Code terminal (where the class runs `node main.js`) ----------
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


def fold(lines):
    """Node's gray `at` lines (its own internals) are folded into one quiet line."""
    out, n, tail = [], 0, ""
    for l in lines:
        if plain(l).startswith("    at ") and ("node:" in plain(l) or "<anonymous>" in plain(l)):
            n += 1
            tail = " {" if plain(l).endswith(" {") else ""
            continue
        if n:
            out.append(f"\x1b[90m    … Node 안쪽 기록 {n}줄\x1b[39m{tail}")
            n = 0
        out.append(l)
    if n:
        out.append(f"\x1b[90m    … Node 안쪽 기록 {n}줄\x1b[39m{tail}")
    return out


def term_rows(name, only=None, run=0):
    """One row per console call (its lines), and one row for an uncaught error (blank lines and the version kept)."""
    r = NS[name]["runs"][run]
    rows = []
    for k, c in enumerate(r["logs"]):
        if only is None or k in only:
            rows.append(("out", c.rstrip("\n").split("\n")))
    if r["stderr"] and (only is None or "err" in only):
        rows.append(("err", fold(r["stderr"].rstrip("\n").split("\n"))))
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


def fed(name, fname, left, top, w, fs=28, after=True, **kw):
    """A .json file the snippet started with (after=False) or left behind (after=True), in the editor."""
    t = SN[name]["after" if after else "before"][fname]
    return Ed(left, top, w, t.rstrip("\n").split("\n"), fname=fname, fs=fs, **kw)


def pair(name, ed_w=1000, fs=30, con_fs=26, top=200, con_left=None, only=None, ed_kw=None, con_kw=None, gap=40):
    """The usual pair: main.js on the left, the terminal that ran it on the right."""
    ed = eds(name, 96, top, ed_w, fs, **(ed_kw or {}))
    cl = con_left or 96 + ed_w + gap
    con = Term(cl, top, 1824 - cl, term_rows(name, only), con_fs, **(con_kw or {}))
    return ed, con




def arrow(x1, y1, x2, y2, color, order=None, width=5, head=18, dash=False):
    """A straight arrow drawn as an SVG line with a head; WIPE-free (it fades in with its step)."""
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45)
    hx2, hy2 = x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45)
    at = fade(order) if order else ""
    da = ' stroke-dasharray="12 10"' if dash else ""
    return (f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
            f'<g fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path{da} d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}"/><path d="M{hx1:.0f},{hy1:.0f} L{x2:.0f},{y2:.0f} L{hx2:.0f},{hy2:.0f}"/></g></svg>')


def strip(x, y, w, text, fs=30, attrs="", tid=None, h=None):
    """JSON text drawn as one orange strip: a string of letters, not an object."""
    idt = f' id="{tid}"' if tid else ""
    hh = h or int(fs * 2.2)
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;box-sizing:border-box;border:3px solid {TXT};border-radius:12px;background:#FFF6EA;display:flex;align-items:center;padding:0 22px">'
            + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;color:{TXT};white-space:nowrap", e(text)) + '</div>')


def objbox(x, y, w, pairs, fs=30, attrs="", tid=None, title=None, rowh=None, keyw=None):
    """An object in memory: the blue card (keys and values), the same look on every slide."""
    rowh = rowh or int(fs * 1.9)
    keyw = keyw or int(w * 0.45)
    idt = f' id="{tid}"' if tid else ""
    th = (f'<div style="height:{int(fs * 1.6)}px;background:{OBJ};display:flex;align-items:center;padding:0 22px">' + p(f"font-family:{MONO};font-size:{fs * 0.8:.0f}px;font-weight:700;color:#FFFFFF", e(title)) + '</div>') if title else ""
    rows = "".join(f'<div style="height:{rowh}px;display:flex;flex-direction:row;align-items:center;border-top:{"2px solid " + LINE if k else "none"}">'
                   + p(f"width:{keyw}px;flex:none;box-sizing:border-box;padding-left:22px;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{OBJ};white-space:nowrap", e(kk))
                   + p(f"flex:1;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{INK};white-space:nowrap", e(vv)) + '</div>' for k, (kk, vv) in enumerate(pairs))
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;background:#FFFFFF;border:3px solid {OBJ};border-radius:14px;overflow:hidden">'
            + th + rows + '</div>')


def table(x, y, w, cols, rows, widths, fs=28, rowh=80, head_color=GRAY, attrs="", mono=None, colors=None):
    """A plain ruled table: header line, then rows; mono[i] puts column i in the code font."""
    mono = mono or []
    colors = colors or {}
    out = [f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{int(fs * 1.6)}px;display:flex;flex-direction:row;align-items:center">'
           + "".join(p(f"width:{widths[i]}px;flex:none;font-size:{fs - 4}px;font-weight:700;color:{colors.get(('h', i), head_color)}", e(c)) for i, c in enumerate(cols)) + '</div>']
    body = []
    for r in rows:
        body.append(f'<div style="height:{rowh}px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                    + "".join(p(f"width:{widths[i]}px;flex:none;box-sizing:border-box;padding-right:20px;font-family:{MONO if i in mono else SANS};font-size:{fs}px;line-height:1.35;font-weight:{700 if i == 0 else 400};color:{colors.get(i, INK)};word-break:keep-all", c) for i, c in enumerate(r)) + '</div>')
    out.append(f'<div{attrs} style="position:absolute;left:{x}px;top:{y + int(fs * 1.6)}px;width:{w}px;display:flex;flex-direction:column">' + "".join(body) + '</div>')
    return "".join(out)


def explorer(x, y, w, files, attrs="", fs=28, new=None):
    """VS Code's file list for js-basics (drawn). new: the file a run just made, it flies in on its step."""
    rows = [p(f"font-family:{SANS};font-size:18px;font-weight:700;letter-spacing:1px;color:#9D9D9D;padding:14px 20px 6px", "EXPLORER"),
            p(f"font-family:{SANS};font-size:{fs - 2}px;font-weight:700;color:#CCCCCC;padding:6px 20px", "⌄ JS-BASICS")]
    for f_ in files:
        icon, col = ("JS", "#CBCB41") if f_.endswith(".js") else ("{ }", "#CBCB41")
        a = new.get(f_, "") if new else ""
        rows.append(f'<div{a} style="display:flex;flex-direction:row;align-items:center;gap:12px;padding:6px 20px 6px 44px">'
                    + p(f"font-family:{SANS};font-size:{fs - 8}px;font-weight:900;color:{col};width:34px", icon)
                    + p(f"font-family:{SANS};font-size:{fs}px;color:#CCCCCC", e(f_)) + '</div>')
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;background:#181818;border-radius:14px;padding-bottom:14px">'
            + "".join(rows) + '</div>')


def two_runs(name):
    rows = term_rows(name, run=0)
    rows.append(("cmd", [PROMPT + " \x1b[1mnode main.js\x1b[22m"]))
    rows += term_rows(name, run=1)
    return rows


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 72</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">JSON으로<br>데이터 저장하고<br>주고받기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">객체를 글자로 바꿔 파일과 서버로 보내고<br>받은 글자를 다시 객체로 되살려요</p>']
CX = 1130


def cov_obj(y, order):
    return (f'<div{rise(order)} style="position:absolute;left:{CX}px;top:{y}px;width:560px;border-radius:16px;background:#2B3242;border:3px solid #5B82D6;overflow:hidden">'
            + "".join(f'<div style="height:80px;display:flex;align-items:center;border-top:{"2px solid #3D4558" if k else "none"}">'
                      + p(f"width:230px;padding-left:30px;box-sizing:border-box;font-family:{MONO};font-size:32px;font-weight:700;color:#8FB4F5", kk)
                      + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:#F6F5F1", vv) + '</div>'
                      for k, (kk, vv) in enumerate([("name", '"라떼"'), ("price", "5000")])) + '</div>')


cov.append(p(f"position:absolute;left:{CX}px;top:120px;font-size:26px;font-weight:700;color:#8FB4F5", "객체", rise(2)))
cov.append(cov_obj(164, 2))
cov.append(p(f"position:absolute;left:{CX + 30}px;top:356px;font-family:{MONO};font-size:28px;font-weight:700;color:#F5C77E", "↓ JSON.stringify", rise(3)))
cov.append(f'<div{rise(3)} style="position:absolute;left:{CX}px;top:420px;width:640px;height:92px;box-sizing:border-box;border-radius:14px;background:#3A2E1C;border:3px solid #E0A24A;display:flex;align-items:center;padding:0 26px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F5C77E;white-space:nowrap", e('{"name":"라떼","price":5000}')) + '</div>')
cov.append(p(f"position:absolute;left:{CX}px;top:528px;font-size:26px;font-weight:700;color:#E0A24A", "JSON 글자 · 파일과 서버로 보내고 받아요", rise(3)))
cov.append(p(f"position:absolute;left:{CX + 30}px;top:610px;font-family:{MONO};font-size:28px;font-weight:700;color:#8FB4F5", "↓ JSON.parse", rise(4)))
cov.append(cov_obj(674, 4))
cov.append(p(f"position:absolute;left:{CX}px;top:852px;font-size:26px;font-weight:700;color:#8FB4F5", "다시 객체", rise(4)))
cov.append(shine(5, "cov-h1"))
W("cover", cov, "객체를 글자로 바꾸는 약속, JSON을 배워요. 70에서 장바구니를 객체 배열에 담았어요. 그런데 프로그램을 끄면 그 객체는 사라져요. 파일에 남기거나 서버로 보내려면 글자로 바꿔야 해요. 오늘은 JSON.stringify로 객체를 글자로 바꾸고, JSON.parse로 글자를 다시 객체로 되살려요. 마지막에는 파일에 저장하고 읽어서 장바구니가 껐다 켜도 남게 만들어요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "예제마다 바꿔 저장할 파일"), ("menu.json", TXT, 1, False, "오늘 코드가 만들 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 76
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, c_, 1, 26))
st = Term(96, 500, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치기", "결과는 그 터미널에 바로 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("4파트부터는 main.js 옆에 .json 파일이 생겨요. VS Code 왼쪽 파일 목록에서 바로 열어 봐요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. node -v를 쳐서 버전이 나오면 준비가 끝났어요. 예제마다 main.js 내용을 바꿔 저장하고 node main.js를 쳐요. 4파트부터는 코드가 menu.json 같은 파일을 js-basics 폴더 안에 만들어요. VS Code 왼쪽 파일 목록에 새 파일이 보이면 눌러서 열어 봐요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: why JSON
# =====================================================================================================================
P1 = "1. 객체를 글자로"
o = [sec("why")] + head(P1, "객체를 글자에 붙이면 [object Object]가 돼요")
ed, con = pair("why", 980, 32, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 2, 2, bar=RED))
o.append(lspot_off(2))
o.append(box(2, con.left + 10, con.ry(1) + 2, ttw("주문: [object Object]", 28) + 30, con.ys[1][1] * 2 - 4, RED, 4, 8))
DY = 600
DEST = [("파일에 저장하기", "menu.json"), ("서버로 보내기", "주문 서버"), ("다른 프로그램에 넘기기", "파이썬, 앱")]
for k, (t_, s_) in enumerate(DEST):
    x = 96 + k * 584
    o.append(f'<div{rise(3)}{DELAY(k * 90)} style="position:absolute;left:{x}px;top:{DY}px;width:552px;box-sizing:border-box;border-top:4px solid {TXT};padding-top:22px;display:flex;flex-direction:column;gap:8px">'
             + p(f"font-size:34px;font-weight:700;color:{INK}", e(t_)) + p(f"font-size:26px;color:{GRAY}", e(s_)) + '</div>')
o.append(tag(96, DY + 190, "세 곳 모두 받는 쪽은 글자만 읽어요", TXT, 3, 28, lead=False))
o.append(caption("객체를 그대로 글자로 바꾸면 내용이 사라져요. 내용을 살린 채 글자로 바꾸는 약속이 JSON이에요.", 900, 4))
W("why", o, "70에서 만든 라떼 객체를 찍으면 Node가 키와 값을 보기 좋게 보여 줘요. 그런데 객체를 글자에 붙이면 주문: [object Object]가 나와요. 템플릿 문자열에 넣어도 같아요. 객체가 글자로 바뀔 때 내용 대신 이건 객체라는 이름표만 남은 거예요. 파일에 저장하거나 서버로 보내거나 다른 프로그램에 넘길 때 받는 쪽은 글자만 읽어요. 그래서 객체의 내용을 살린 채 글자로 바꾸는 약속이 필요해요. 그 약속이 오늘 배울 JSON이에요." + REAL + PRET, ("p1", "객체를 글자로"))

# big picture
o = [sec("big")] + head(P1, "객체를 JSON 글자로 바꿔 보내고, 받은 글자를 다시 객체로 되살려요")
RY1, RY2 = 290, 730
o.append(p(f"position:absolute;left:96px;top:{RY1 - 70}px;font-size:28px;font-weight:700;color:{GRAY}", "보내는 쪽 프로그램", rise(1)))
o.append(objbox(96, RY1, 420, [("name", '"라떼"'), ("price", "5000")], 30, rise(1), "big-obj"))
o.append(arrow(540, RY1 + 90, 690, RY1 + 90, OBJ, 2))
o.append(p(f"position:absolute;left:530px;top:{RY1 + 24}px;width:180px;text-align:center;font-family:{MONO};font-size:22px;font-weight:700;color:{OBJ}", "stringify", rise(2)))
o.append(strip(710, RY1 + 50, 560, '{"name":"라떼","price":5000}', 26, rise(2), "big-txt"))
o.append(p(f"position:absolute;left:710px;top:{RY1 - 4}px;font-size:28px;font-weight:700;color:{TXT}", "JSON 글자", rise(2)))
o.append(arrow(1290, RY1 + 90, 1440, RY1 + 90, TXT, 3))
o.append(f'<div{rise(3)} style="position:absolute;left:1460px;top:{RY1}px;width:364px;height:{RY2 - RY1 + 180}px;box-sizing:border-box;border-radius:16px;border:3px dashed {GRAY};background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">'
         + p(f"font-size:34px;font-weight:700;color:{INK}", "파일") + p(f"font-size:26px;color:{GRAY}", "menu.json")
         + '<div style="width:200px;height:2px;background:#E1DED6"></div>' + p(f"font-size:34px;font-weight:700;color:{INK}", "서버") + p(f"font-size:26px;color:{GRAY}", "주문 서버, 앱") + '</div>')
o.append(arrow(1440, RY2 + 90, 1290, RY2 + 90, TXT, 4))
o.append(strip(710, RY2 + 50, 560, '{"name":"라떼","price":5000}', 26, rise(4)))
o.append(p(f"position:absolute;left:710px;top:{RY2 - 4}px;font-size:28px;font-weight:700;color:{TXT}", "받은 JSON 글자", rise(4)))
o.append(arrow(690, RY2 + 90, 540, RY2 + 90, OBJ, 5))
o.append(p(f"position:absolute;left:530px;top:{RY2 + 24}px;width:180px;text-align:center;font-family:{MONO};font-size:22px;font-weight:700;color:{OBJ}", "parse", rise(5)))
o.append(objbox(96, RY2, 420, [("name", '"라떼"'), ("price", "5000")], 30, rise(5)))
o.append(p(f"position:absolute;left:96px;top:{RY2 - 70}px;font-size:28px;font-weight:700;color:{GRAY}", "받는 쪽 프로그램", rise(5)))
o.append(f'<div{rise(6)} style="position:absolute;left:96px;top:{RY1 + 240}px;width:1340px;display:flex;flex-direction:row;gap:60px">'
         + p(f"font-size:28px;line-height:1.45;color:{INK}", f'<b style="color:{OBJ}">직렬화</b> 객체를 한 줄 글자로 늘어세우기 · JSON.stringify')
         + p(f"font-size:28px;line-height:1.45;color:{INK}", f'<b style="color:{OBJ}">역직렬화</b> 글자를 객체로 되살리기 · JSON.parse') + '</div>')
W("big", o, "오늘 배우는 흐름을 그림 한 장으로 봐요. 보내는 쪽 프로그램은 객체를 JSON.stringify로 JSON 글자로 바꿔요. 이 글자를 파일에 쓰거나 서버로 보내요. 받는 쪽은 글자를 읽어서 JSON.parse로 다시 객체로 되살려요. 객체를 한 줄 글자로 늘어세우는 일을 직렬화, 글자를 객체로 되살리는 일을 역직렬화라고 불러요. 말은 어렵지만 stringify와 parse 두 함수가 하는 일이에요. JSON은 JavaScript Object Notation의 줄임말로 자바스크립트 객체를 적는 법이라는 뜻이에요. 지금은 파이썬, 서버, 휴대폰 앱이 모두 이 글자 모양으로 데이터를 주고받아요. 파란 상자는 객체, 주황 띠는 JSON 글자예요. 오늘 모든 장에서 같은 색으로 그려요.")

# smallest
o = [sec("smallest")] + head(P1, "JSON.stringify(객체)는 JSON 글자를 돌려줘요")
ed = eds("small", 96, 200, 1728, 44)
o.append(ed.html())
o.append(ed.under(1, 1, "const text = ", "JSON.stringify(latte)", TXT, 6))
con = Term(96, ed.top + ed.h + 40, 1100, term_rows("small"), 36)
o.append(con.html())
o.append(box(2, con.left + 10, con.ry(0) + 2, ttw('{"name":"라떼","price":5000}', 36) + 30, con.ys[0][1] - 4, TXT, 4, 8))
o.append(tag(1240, con.cy(0), "키에도 큰따옴표가 붙은 한 줄 글자", TXT, 2, 32))
o.append(tag(1240, con.cy(1), "typeof로 물으면 string(글자)이에요", TXT, 3, 32))
W("smallest", o, "가장 짧은 예제예요. 라떼 객체를 JSON.stringify에 넣으면 JSON 글자가 돌아와요. 돌려받은 값을 text에 담아 찍으면 키와 값이 모두 담긴 한 줄이 나와요. 키에도 큰따옴표가 붙어 있어요. typeof로 물어보면 string이에요. 66에서 배운 글자와 같은 종류라서 파일에 쓰거나 서버로 보낼 수 있어요." + REAL + PRET)

# look: object print vs JSON text
o = [sec("look")] + head(P1, "찍으면 비슷해 보여도 하나는 객체, 하나는 글자예요")
ed = eds("look", 96, 200, 1000, 28, lh=2.0)
LH_ = ed.fs * ed.lh
con = Term(1136, int(ed.ly(2) - T_TAB - 4), 688, term_rows("look"), 26, row_h=int(LH_), first=0, cmd_h=0, cmd=None)
o.append(ed.html())
o.append(con.html())
for k, (li, oi, col) in enumerate([(2, 0, OBJ), (3, 1, TXT), (4, 2, TXT), (5, 3, TXT)]):
    o.append(link(k + 1, ed.end(li) + 14, ed.cy(li), con.left + 12, con.cy(oi), col, 4))
CY = 640
o.append(p(f"position:absolute;left:96px;top:{CY}px;font-family:{MONO};font-size:28px;font-weight:700;color:{TXT}", "text", rise(3)))
CH = list('{"name":"라떼"')
o.append(cells(96, CY + 100, [e(c) for c in CH], w=84, h=84, fs=32, color=TXT, idxfs=22, attrs=[rise(3)] * len(CH)))
o.append(p(f"position:absolute;left:{96 + len(CH) * 84 + 24}px;top:{CY + 118}px;font-family:{MONO};font-size:32px;font-weight:700;color:{GRAY}", "… 37칸", rise(4)))
o.append(tag(96, CY + 250, "text[0]은 첫 글자 {, length는 글자 37개. 66의 글자 다루기가 그대로 돼요", TXT, 4, 28, lead=False))
o.append(tag(1136, 236, "파란 줄: 객체를 Node가 보기 좋게 보여 준 모양", OBJ, 1, 26, lead=False, w=688))
o.append(tag(1136, 290, "주황 줄: JSON 글자", TXT, 2, 26, lead=False, w=688))
W("look", o, "객체와 JSON 글자를 나란히 찍었어요. 첫 줄은 객체예요. Node가 키는 따옴표 없이, 글자 값은 작은따옴표로 보기 좋게 보여 줘요. 둘째 줄은 JSON 글자예요. 키와 글자 값에 모두 큰따옴표가 있고 쉼표 뒤에 띄어쓰기가 없어요. text는 글자라서 66에서 배운 대로 text[0]으로 첫 글자를 꺼내고 length로 글자 수를 셀 수 있어요. 첫 글자는 중괄호, 전체는 37글자예요. 객체처럼 보여도 칸이 37개인 글자일 뿐이에요." + REAL + PRET)

# =====================================================================================================================
# Part 2: more stringify
# =====================================================================================================================
P2 = "2. stringify 더 보기"
o = [sec("array")] + head(P2, "배열도, 객체가 담긴 배열도 한 줄 글자가 돼요")
ed, con = pair("array", 900, 30, 22, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 0, 4))
o.append(ed.lsp(2, 4))
o.append(lspot_off(3))
AY = 640
o.append(p(f"position:absolute;left:96px;top:{AY}px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "cart (배열)", rise(1)))
o.append(objbox(96, AY + 50, 420, [("name", '"아메리카노"'), ("qty", "2")], 26, rise(1), keyw=150))
o.append(objbox(540, AY + 50, 420, [("name", '"라떼"'), ("qty", "1")], 26, rise(1), keyw=150))
o.append(arrow(990, AY + 110, 1100, AY + 110, OBJ, 2))
o.append(strip(1120, AY + 70, 704, '[{"name":"아메리카노","qty":2},…]', 26, rise(2)))
o.append(tag(1120, AY + 200, "대괄호와 중괄호까지 글자 하나하나가 돼요", TXT, 2, 26, lead=False))
W("array", o, "배열도 JSON.stringify에 넣을 수 있어요. 70의 장바구니처럼 객체가 담긴 배열을 넣으면 대괄호 안에 중괄호 객체가 쉼표로 이어진 한 줄 글자가 나와요. 결과는 역시 string이에요. 장바구니 전체를 한 줄로 바꿨으니 이제 파일에 쓰거나 서버로 보낼 수 있어요." + REAL + PRET)

# pretty
o = [sec("pretty")] + head(P2, "JSON.stringify(값, null, 2)는 두 칸씩 들여 써서 읽기 좋게 해요")
ed = eds("pretty", 96, 200, 744, 24)
o.append(ed.html())
con = Term(880, 200, 944, term_rows("pretty"), 20)
o.append(con.html())
o.append(ed.lsp(1, 7))
o.append(ed.lsp(2, 8))
o.append(lspot_off(3))
o.append(box(1, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, GRAY, 4, 8))
o.append(box(2, con.left + 10, con.ry(1) + 2, 380, con.ys[1][1] - 4, TXT, 4, 8))
o.append(ed.under(3, 8, "console.log(JSON.stringify(order, ", "null", GRAY, 5))
o.append(ed.under(3, 8, "console.log(JSON.stringify(order, null, ", "2", TXT, 5))
NY = ed.top + ed.h + 50
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{NY}px;width:744px;display:flex;flex-direction:column;gap:18px">'
         + p(f"font-size:28px;line-height:1.45;color:{INK};word-break:keep-all", f'<span style="font-family:{MONO};font-weight:700;color:{GRAY}">null</span> 둘째 칸: 담을 키를 고르는 자리예요. 오늘은 비워 둬요.')
         + p(f"font-size:28px;line-height:1.45;color:{INK};word-break:keep-all", f'<span style="font-family:{MONO};font-weight:700;color:{TXT}">2</span> 셋째 칸: 들여 쓸 칸 수예요. 4를 넣으면 네 칸씩 들여 써요.') + '</div>')
W("pretty", o, "그냥 stringify하면 한 줄로 길게 붙어서 사람이 읽기 어려워요. 괄호 안에 null과 2를 더 넣으면 키마다 줄을 바꾸고 두 칸씩 들여 써요. 둘째 칸은 어떤 키만 담을지 고르는 자리인데 오늘은 쓰지 않아서 null을 넣어 비워 둬요. 셋째 칸이 들여 쓸 칸 수예요. 4를 넣으면 네 칸씩 들여 써요. 내용은 같고 줄과 띄어쓰기만 달라요. 컴퓨터는 둘 다 똑같이 읽어요. 파일로 저장해서 사람이 열어 볼 때는 들여 쓴 모양이 좋아요." + REAL + PRET)

# rules: six kinds of value
o = [sec("rules")] + head(P2, "JSON에 담을 수 있는 값은 여섯 가지예요")
PJ = plain("".join(NS["pretty"]["runs"][0]["logs"][1])).rstrip("\n").split("\n")
jd = Ed(96, 196, 780, PJ, fname="JSON.stringify(order, null, 2)", fs=32, lh=1.55, folder="앞 장의 출력")
o.append(jd.html())
KINDS = [(1, '  "menu": ', '"라떼"', "문자열", "큰따옴표만"), (2, '  "qty": ', "2", "숫자", "따옴표 없이"), (3, '  "hot": ', "true", "불리언", "true, false"),
         (4, '  "memo": ', "null", "null", "비어 있음"), (5, '  "options": ', "[", "배열", "[ ] 안에 값"), (0, "", "{", "객체", "{ } 안에 키와 값")]
KX = 940
for k, (li, pre, word, name_, sub) in enumerate(KINDS):
    y = 236 + k * 118
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{KX}px;top:{y}px;width:884px;height:96px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + num(k + 1, TXT, 32) + p(f"width:200px;font-size:34px;font-weight:700;color:{INK}", e(name_)) + p(f"font-family:{MONO};font-size:28px;color:{SUB}", e(sub)) + '</div>')
    o.append(jd.ringw(k + 1, li, pre, word, TXT))
o.append(note(KX, 960, 884, "키는 언제나 큰따옴표로 감싼 글자예요.", INK, 28, rise(7)))
W("rules", o, "JSON 글자에 담을 수 있는 값은 여섯 가지뿐이에요. 큰따옴표로 감싼 문자열, 숫자, true와 false, 비어 있다는 뜻의 null, 대괄호 배열, 중괄호 객체예요. 배열과 객체 안에는 다시 이 여섯 가지가 들어가요. 키는 늘 큰따옴표로 감싼 글자예요. 왼쪽은 앞 장에서 찍은 JSON을 그대로 옮겨 왔어요. 66에서 배운 값의 종류와 거의 같은데, undefined와 함수는 목록에 없어요. 그 둘이 어떻게 되는지는 두 장 뒤에서 봐요." + " 왼쪽 글자는 앞 장 출력을 그대로 옮기고 VS Code의 JSON 색으로 칠했어요.")

# JS object literal vs JSON text
o = [sec("vsobj")] + head(P2, "JS 객체는 코드, JSON은 글자라서 적는 규칙이 더 엄격해요")
ed = eds("vsobj", 96, 196, 900, 30)
o.append(ed.html())
con = Term(1036, 196, 788, term_rows("vsobj"), 28)
o.append(con.html())
o.append(ed.ringw(1, 1, "  ", "name", OBJ))
o.append(ed.ringw(1, 1, '  name: "라떼", ', "// 메뉴 이름", OBJ))
o.append(ed.ringw(1, 3, "  hot: true", ",", OBJ))
CMP = [("키", "따옴표 없어도 돼요", '꼭 "큰따옴표"'), ("글자 값", '"큰" \'작은\' `백틱` 모두', '"큰따옴표"만'),
       ("맨 끝 쉼표", "돼요 (Prettier가 붙여요)", "안 돼요"), ("주석 //", "돼요", "안 돼요")]
TY = ed.top + ed.h + 40
o.append(table(96, TY, 1728, ["", "JS 객체 (main.js 코드)", "JSON 글자"], [[e(a), e(b), e(c)] for a, b, c in CMP], [360, 684, 684], 28, 74,
               attrs=STAGGER(2, 80), mono=[], colors={1: OBJ, 2: TXT, ("h", 1): OBJ, ("h", 2): TXT}))
W("vsobj", o, "main.js에 적는 JS 객체는 코드라서 조금 느슨해요. 키에 따옴표가 없어도 되고, 글자는 큰따옴표, 작은따옴표, 백틱 모두 쓸 수 있고, 맨 끝 쉼표와 주석도 괜찮아요. 저장하면 Prettier가 여러 줄 객체 끝에 쉼표를 붙여 주기도 해요. JSON은 프로그램끼리 주고받는 글자라서 규칙이 엄격해요. 키는 꼭 큰따옴표, 글자 값도 큰따옴표만, 맨 끝 쉼표와 주석은 안 돼요. stringify가 만든 오른쪽 글자를 보면 주석과 끝 쉼표가 사라지고 키에 큰따옴표가 붙었어요. 직접 JSON을 손으로 적을 때 이 규칙을 어기면 parse에서 오류가 나요. 오류 파트에서 봐요." + REAL + PRET)

# dropped
o = [sec("dropped")] + head(P2, "함수와 undefined는 JSON에 못 들어가서 빠지거나 null이 돼요")
ed, con = pair("dropped", 960, 30, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 3, "  size: ", "undefined", RED))
o.append(ed.ringw(1, 4, "  order: ", '() => "주문했어요"', RED))
o.append(box(2, con.left + 10, con.ry(1) + 2, ttw('{"name":"라떼","price":5000}', 26) + 30, con.ys[1][1] - 4, TXT, 4, 8))
o.append(tag(con.left, 548, "① 객체: size와 order 칸이 통째로 빠졌어요", RED, 2, 28, lead=False, w=con.w))
o.append(ed.lsp(3, 8))
o.append(box(3, con.left + 10, con.ry(2) + 2, ttw("[1,null,null]", 26) + 30, con.ys[2][1] - 4, TXT, 4, 8))
o.append(tag(con.left, 608, "② 배열: 자리를 지키려고 null이 돼요 (NaN도 null)", RED, 3, 28, lead=False, w=con.w))
o.append(lspot_off(4))
o.append(caption("함수는 코드라서 글자로 못 보내요. 받는 쪽에서 다시 만들어 써요.", 760, 4))
W("dropped", o, "JSON에 담을 수 있는 여섯 가지에 undefined와 함수는 없어요. 그래서 stringify는 객체에서 값이 undefined인 칸과 함수가 담긴 칸을 통째로 빼요. 오류는 나지 않아서 빠진 걸 모르고 넘어가기 쉬워요. 배열에서는 칸을 빼면 번호가 밀리니까 그 자리에 null을 넣어요. 67에서 본 NaN도 null이 돼요. 함수는 코드라서 글자로 보낼 수 없어요. 받는 쪽 프로그램에서 함수를 다시 만들어 써요." + REAL + PRET)

# Python
o = [sec("py")] + head(P2, "파이썬 딕셔너리를 찍은 모양은 JSON과 글자가 달라요")
PYD = NODE["py"]["dict"]
PYJ = NODE["py"]["dumps"]
JSL = [plain(c).rstrip("\n") for c in NS["pyjs"]["runs"][0]["logs"]]


def hl3(s, pairs):
    """Escape s, then color the listed words (each with its own MARK step)."""
    out = e(s)
    for w_, c_, o_ in pairs:
        out = out.replace(e(w_), f'<span{MARK(o_)} style="color:{c_};background:{c_}22;border-radius:6px">{e(w_)}</span>')
    return out


ROWSY = 236
ROW3 = [("파이썬 print (15)", PYC, PYD["out"].strip(), [("'라떼'", RED, 1), ("True", RED, 2), ("None", RED, 3)]),
        ("Node가 찍은 객체", OBJ, JSL[0], [("'라떼'", RED, 1), ("true", GR, 2), ("null", GR, 3)]),
        ("JSON 글자", TXT, JSL[1], [('"라떼"', GR, 1), ("true", GR, 2), ("null", GR, 3)])]
for k, (lab, col, line, marks) in enumerate(ROW3):
    y = ROWSY + k * 150
    o.append(p(f"position:absolute;left:96px;top:{y}px;font-size:28px;font-weight:700;color:{col}", e(lab)))
    o.append(p(f"position:absolute;left:96px;top:{y + 46}px;width:1728px;height:76px;box-sizing:border-box;border-radius:12px;background:#FFFFFF;border:2px solid {LINE};padding:0 24px;font-family:{MONO};font-size:32px;line-height:72px;color:{INK};white-space:nowrap", hl3(line, marks)))
o.append(pybox(96, 720, 1100, PYJ["code"].strip().split("\n")[2:], "참고, 읽기만: 파이썬도 json 모듈로 같은 JSON을 만들어요", 24, [PYJ["out"].strip()], rise(4)))
o.append(tag(1240, 800, "글자 따옴표, True, None을 JSON 약속대로 바꿔 줘요", PYC, 4, 26, lead=False, w=584))
W("py", o, "15에서 배운 파이썬 딕셔너리를 print한 모양과 JSON을 비교해요. 파이썬은 글자를 작은따옴표로, 참을 대문자 True로, 빈 값을 None으로 찍어요. JSON은 큰따옴표, 소문자 true, null이에요. Node가 찍은 객체 모양도 JSON과 같지 않아요. 글자가 작은따옴표예요. 그래서 찍힌 모양을 복사해서 JSON 파일에 붙이면 안 되고, 꼭 stringify로 만든 글자를 써요. 파이썬에도 json이라는 모듈이 있어서 dumps로 같은 JSON 글자를 만들어요. 파이썬과 JS가 서로 데이터를 주고받을 수 있는 까닭이에요. 이 셀은 읽기만 해요." + " 파이썬 줄은 python3로, JS 줄은 Node.js v22.23.5로 실제로 실행한 출력이에요.")

# =====================================================================================================================
# Part 3: parse
# =====================================================================================================================
P3 = "3. parse로 되살리기"
o = [sec("parse")] + head(P3, "JSON.parse(글자)는 객체를 돌려줘요")
ed, con = pair("parse", 1000, 30, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 0, "const text = ", "'", TXT))
o.append(ed.ringw(1, 0, "const text = '{\"name\":\"라떼\",\"price\":5000}", "'", TXT))
o.append(tag(96, ed.top + ed.h + 50, "JSON 안에 큰따옴표가 있어서 바깥은 작은따옴표로 감쌌어요", TXT, 1, 28, lead=False))
o.append(ed.under(2, 1, "const latte = ", "JSON.parse(text)", OBJ, 6))
o.append(box(2, con.left + 10, con.ry(0) + 2, ttw("{ name: '라떼', price: 5000 }", 28) + 30, con.ys[0][1] - 4, OBJ, 4, 8))
o.append(box(3, con.left + 10, con.ry(2) + 2, ttw("5500", 28) + 30, con.ys[2][1] - 4, GR, 4, 8))
o.append(tag(con.left + ttw("5500", 28) + 60, con.cy(2), "객체라서 latte.price로 꺼내 계산해요", GR, 3, 26))
o.append(objbox(96, 720, 520, [("name", '"라떼"'), ("price", "5000")], 30, rise(2)))
o.append(p(f"position:absolute;left:96px;top:670px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "latte", rise(2)))
W("parse", o, "이번에는 거꾸로 JSON 글자를 객체로 되살려요. 서버나 파일에서 받은 글자라고 생각해요. JSON 안에 큰따옴표가 들어 있으니 코드에 적을 때는 바깥을 작은따옴표로 감쌌어요. Prettier도 이럴 때는 작은따옴표를 그대로 둬요. JSON.parse에 글자를 넣으면 객체가 돌아와요. 찍으면 Node가 객체 모양으로 보여 주고 typeof는 object예요. 이제 latte.price로 값을 꺼내 500을 더할 수 있어요." + REAL + PRET, ("p3", "parse로 되살리기"))

# parse an array, then 70's filter and map
o = [sec("parsearr")] + head(P3, "받은 배열도 parse하면 70의 filter, map을 그대로 써요")
ed = eds("parsearr", 96, 200, 1728, 26)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 30, 900, term_rows("parsearr"), 28)
o.append(con.html())
o.append(ed.lsp(1, 2))
o.append(ed.lsp(2, 4, 2))
o.append(ed.lsp(3, 6, 2, bar=GR))
o.append(lspot_off(4))
o.append(box(2, con.left + 10, con.ry(1) + 2, ttw("라떼", 28) + 30, con.ys[1][1] - 4, OBJ, 4, 8))
SX = 1040
o.append(p(f"position:absolute;left:{SX}px;top:{con.top + 10}px;font-size:28px;font-weight:700;color:{GRAY}", "70에서 배운 줄", rise(3)))
for k, (lab, col) in enumerate([("menus.length → 칸 수", IDX), ("menus[1].name → 객체 배열 꺼내기", OBJ), ("filter(…).map(…) → 고르고 뽑기", GR)]):
    o.append(p(f"position:absolute;left:{SX}px;top:{con.top + 70 + k * 70}px;font-family:{MONO};font-size:28px;font-weight:700;color:{col}", e(lab), rise(3) + DELAY(k * 80)))
W("parsearr", o, "JSON 글자가 대괄호로 시작하면 parse한 결과는 배열이에요. 글자가 길어서 Prettier가 등호 뒤에서 줄을 나눴어요. 한 번 parse하고 나면 70에서 배운 것을 그대로 써요. length로 칸 수를 세고, menus[1].name처럼 객체 배열에서 꺼내고, filter로 5000원 이상만 고른 뒤 map으로 이름만 뽑아요. 받은 데이터를 다루는 일은 대부분 parse 한 줄 다음부터 70의 배열과 객체 다루기예요." + REAL + PRET)

# =====================================================================================================================
# Part 4: files
# =====================================================================================================================
P4 = "4. 파일에 저장하고 읽기"
o = [sec("fswrite")] + head(P4, "fs.writeFileSync(파일 이름, 글자)로 파일에 저장해요")
ed = eds("fswrite", 96, 196, 1240, 28)
o.append(ed.html())
o.append(ed.lsp(1, 0, bar=GRAY))
o.append(ed.lsp(2, 2, bar=TXT))
o.append(lspot_off(3))
o.append(tag(96, ed.top + ed.h + 36, "require(\"fs\"): Node에 들어 있는 파일 도구 fs를 불러와요. 28의 import와 같은 일이에요", GRAY, 1, 26, lead=False, w=1240))
con = Term(96, ed.top + ed.h + 110, 1240, term_rows("fswrite"), 28)
o.append(con.html())
o.append(explorer(1380, 196, 444, ["main.js", "menu.json"], new={"menu.json": rise(3)}))
fj = fed("fswrite", "menu.json", 1380, 470, 444, 26)
o.append(fj.html().replace('style="position:absolute;left:1380px', f'{rise(3)} style="position:absolute;left:1380px', 1))
o.append(tag(1380, fj.top + fj.h + 40, "들여 쓴 JSON 글자가 그대로 파일에 들어갔어요", TXT, 3, 24, lead=False, w=444))
W("fswrite", o, "JSON 글자를 파일에 저장해요. 첫 줄의 require는 Node에 들어 있는 파일 도구 fs를 불러오는 줄이에요. 28에서 파이썬 모듈을 import로 불러온 것과 같은 일이에요. fs.writeFileSync에 파일 이름과 글자를 넣으면 js-basics 폴더에 그 파일이 생겨요. 글자는 stringify에 null과 2를 넣어 사람이 읽기 좋게 만들었어요. 실행하면 VS Code 왼쪽 목록에 menu.json이 생기고, 열어 보면 들여 쓴 JSON이 들어 있어요. 같은 이름 파일이 이미 있으면 새 내용으로 덮어써요." + REAL + PRET + " 파일 목록과 menu.json 창은 실행 뒤 폴더에 생긴 파일로 그린 그림이에요.", ("p4", "파일에 저장하고 읽기"))

o = [sec("fsread")] + head(P4, "fs.readFileSync는 글자를 돌려줘요. 그래서 parse해요")
fj = fed("fsread", "menu.json", 96, 196, 520, 26, after=False)
o.append(fj.html())
ed = eds("fsread", 656, 196, 1168, 28)
o.append(ed.html())
o.append(ed.ringw(1, 1, 'const text = fs.readFileSync("menu.json", ', '"utf8"', OR))
o.append(tag(656, ed.top + ed.h + 36, "\"utf8\": 글자로 읽으라는 뜻이에요 (54의 UTF-8)", OR, 1, 26, lead=False))
con = Term(656, ed.top + ed.h + 100, 1168, term_rows("fsread"), 28)
o.append(con.html())
o.append(ed.lsp(2, 2))
o.append(ed.lsp(3, 3, 2, bar=OBJ))
o.append(lspot_off(4))
o.append(box(2, con.left + 10, con.ry(0) + 2, ttw("string", 28) + 30, con.ys[0][1] - 4, TXT, 4, 8))
o.append(box(3, con.left + 10, con.ry(1) + 2, ttw("라떼 5000", 28) + 30, con.ys[1][1] - 4, OBJ, 4, 8))
o.append(arrow(96 + 260, fj.top + fj.h + 30, 96 + 260, fj.top + fj.h + 150, TXT, 2))
o.append(strip(96, fj.top + fj.h + 170, 520, "파일 → 글자 (text)", 26, rise(2)))
o.append(arrow(96 + 260, fj.top + fj.h + 250, 96 + 260, fj.top + fj.h + 330, OBJ, 3))
o.append(p(f"position:absolute;left:96px;top:{fj.top + fj.h + 350}px;width:520px;height:66px;box-sizing:border-box;border:3px solid {OBJ};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:26px;font-weight:700;line-height:60px;padding-left:22px;color:{OBJ}", "parse → 객체 (menu)", rise(3)))
W("fsread", o, "앞에서 저장한 menu.json을 읽어요. fs.readFileSync에 파일 이름과 utf8을 넣으면 파일 내용을 글자로 돌려줘요. utf8은 54에서 본 UTF-8, 글자를 숫자로 저장하는 방식이에요. 이걸 빼면 글자가 아니라 숫자 덩어리가 돌아와요. typeof로 물으면 string이에요. 파일에서 읽은 건 늘 글자라서 JSON.parse로 객체로 되살린 다음에 menu.name처럼 꺼내요. 저장은 stringify 다음 writeFileSync, 읽기는 readFileSync 다음 parse예요." + REAL + PRET)

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("e-noparse")] + head(P5, "parse를 빼먹으면 오류 없이 undefined가 나와요", RED)
ed, con = pair("enoparse", 1040, 32, 30, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 2, bar=RED))
o.append(ed.lsp(2, 3, bar=GR))
o.append(lspot_off(3))
o.append(box(1, con.left + 10, con.ry(0) + 2, 220, con.ys[0][1] * 2 - 4, RED, 4, 8))
o.append(box(2, con.left + 10, con.ry(2) + 2, 220, con.ys[2][1] - 4, GR, 4, 8))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{con.top + con.h + 70}px;width:1728px;display:flex;flex-direction:column;gap:16px">'
         + p(f"font-size:32px;font-weight:700;line-height:1.45;color:{INK};word-break:keep-all", f'text는 <span style="color:{TXT}">글자</span>라서 price라는 키가 없어요. 없는 키는 70에서 본 대로 undefined, 거기에 500을 더하면 NaN이에요.')
         + p(f"font-size:32px;font-weight:700;line-height:1.45;color:{GR};word-break:keep-all", "받은 글자는 먼저 JSON.parse로 객체로 바꾸고 꺼내요.") + '</div>')
W("e-noparse", o, "가장 자주 하는 실수예요. 파일이나 서버에서 받은 건 글자예요. 글자에 점을 찍고 price를 꺼내면 오류 없이 undefined가 나와요. 글자에는 price라는 칸이 없으니까요. 70에서 없는 키를 꺼내면 undefined라고 배웠어요. 거기에 500을 더하면 67에서 본 NaN이 돼요. 오류가 안 나서 한참 뒤에야 알아채요. undefined가 보이면 그 값이 글자인지 typeof로 확인하고, 글자라면 JSON.parse부터 해요. 4번 줄처럼 parse한 다음 꺼내면 5500이 나와요." + REAL + PRET)

o = [sec("e-quote")] + head(P5, "JSON 안의 작은따옴표는 SyntaxError예요", RED)
ed = eds("equote", 96, 196, 1728, 30)
o.append(ed.html())
o.append(ed.ringw(1, 0, 'const text = "{', "'name'", RED))
con = Term(96, ed.top + ed.h + 24, 1240, term_rows("equote"), 22, lh=1.4)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(2, con.left + 10, con.ly(ER, 0) - 4, 560, con.lh * 3 + 8, RED, 4, 8))
o.append(underline(2, con.lx(ER, 4, ""), con.lx(ER, 4, "SyntaxError: Expected property name or '}'"), con.ly(ER, 4) + con.lh, RED, 4))
RX = 1380
o.append(note(RX, 470, 444, e("<anonymous_script>:1은 parse에 넣은 JSON 글자 첫 줄이에요. ^가 막힌 글자를 가리켜요."), RED, 26, fade(2)))
o.append(note(RX, 610, 444, "position 1: 0부터 세서 1번 글자, 작은따옴표에서 멈췄어요. main.js:2가 parse한 줄이에요.", RED, 26, fade(3)))
o.append(f'<div{rise(4)} style="position:absolute;left:{RX}px;top:{con.top + con.h - 96}px;width:444px">' + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기")
         + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{GR};margin-top:8px;white-space:nowrap", e("'{\"name\": \"라떼\"}'")) + '</div>')
W("e-quote", o, "JSON 글자 안에 작은따옴표를 쓰면 parse가 SyntaxError를 내고 멈춰요. JSON은 큰따옴표만 받아요. 이번 오류는 맨 위 세 줄이 main.js가 아니라 parse에 넣은 JSON 글자를 보여 줘요. anonymous_script 1은 그 글자의 첫 줄이라는 뜻이고, ^가 막힌 글자 아래에 있어요. SyntaxError 줄의 position 1은 0부터 세서 1번 글자, 바로 작은따옴표에서 멈췄다는 뜻이에요. 우리 코드의 몇 번 줄인지는 main.js:2가 적힌 줄에서 봐요. 고칠 때는 JSON 안을 큰따옴표로 바꾸고 바깥을 작은따옴표로 감싸요." + REAL + PRET + FOLD)

o = [sec("e-comma")] + head(P5, "맨 끝 쉼표 하나로도 parse가 멈춰요", RED)
ed = eds("ecomma", 96, 196, 1728, 30)
o.append(ed.html())
o.append(ed.ringw(1, 0, "const text = '{\"name\":\"라떼\",\"price\":5000", ",", RED))
con = Term(96, ed.top + ed.h + 24, 1240, term_rows("ecomma"), 22, lh=1.4)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(2, con.left + 10, con.ly(ER, 0) - 4, 760, con.lh * 3 + 8, RED, 4, 8))
o.append(underline(2, con.lx(ER, 4, ""), con.lx(ER, 4, "SyntaxError: Expected double-quoted property name"), con.ly(ER, 4) + con.lh, RED, 4))
o.append(note(RX, 470, 444, "쉼표 다음에 큰따옴표 키가 올 줄 알았는데 } 가 나와서 멈췄어요.", RED, 26, fade(2)))
o.append(note(RX, 610, 444, "11쪽에서 본 규칙이에요. JS 객체는 끝 쉼표가 되지만 JSON은 안 돼요.", GRAY, 26, fade(3)))
o.append(f'<div{rise(4)} style="position:absolute;left:{RX}px;top:{con.top + con.h - 96}px;width:444px">' + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기")
         + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK};margin-top:8px;white-space:nowrap", f'…"price":5000<span{MARK(4)} style="color:{RED};text-decoration:line-through">,</span>}}') + '</div>')
W("e-comma", o, "JSON 글자 맨 끝에 쉼표를 남겨도 parse가 멈춰요. 쉼표 다음에는 큰따옴표로 감싼 키가 와야 하는데 닫는 중괄호가 나와서 Expected double-quoted property name이라고 해요. position 26이 그 중괄호 자리예요. JS 객체는 끝 쉼표가 괜찮고 Prettier가 일부러 붙이기도 해서, 손으로 JSON을 적다가 자주 남겨요. stringify로 만든 글자는 이런 실수가 없어요. JSON은 손으로 적기보다 stringify로 만드는 게 안전해요." + REAL + PRET + FOLD)

o = [sec("e-object")] + head(P5, "이미 객체인 값을 parse하면 [object Object]를 읽으려다 멈춰요", RED)
ed = eds("eobject", 96, 196, 1728, 30)
o.append(ed.html())
o.append(ed.ringw(1, 1, "const copy = JSON.parse(", "latte", RED))
con = Term(96, ed.top + ed.h + 24, 1240, term_rows("eobject"), 22, lh=1.4)
o.append(con.html())
ER = len(con.rows) - 1
o.append(underline(2, con.lx(ER, 4, ""), con.lx(ER, 4, 'SyntaxError: "[object Object]" is not valid JSON'), con.ly(ER, 4) + con.lh, RED, 4))
o.append(note(RX, con.ly(ER, 2), 444, "parse는 글자를 받아요. 객체를 넣으면 먼저 글자로 바꾸는데, 그게 첫 장의 [object Object]예요.", RED, 26, fade(2)))
o.append(note(RX, con.ly(ER, 4) + 90, 444, "이미 객체면 parse 없이 그대로 써요. typeof로 먼저 물어봐요.", GR, 26, fade(3)))
W("e-object", o, "parse는 JSON 글자를 받는 함수예요. 이미 객체인 latte를 넣으면 JS가 먼저 객체를 글자로 바꾸는데, 첫 장에서 본 것처럼 [object Object]가 돼요. 이 글자는 JSON 모양이 아니라서 is not valid JSON 오류가 나요. 이 메시지를 보면 parse에 넣은 값이 이미 객체가 아닌지 봐요. 이미 객체면 parse할 필요 없이 그대로 쓰면 돼요. 헷갈리면 typeof로 string인지 object인지 먼저 찍어 봐요." + REAL + PRET + FOLD)

o = [sec("e-nofile")] + head(P5, "파일 이름이 틀리면 ENOENT 오류가 나요", RED)
ed = eds("enofile", 96, 196, 1100, 28)
o.append(ed.html())
o.append(ed.ringw(1, 1, "const text = fs.readFileSync(", '"menus.json"', RED))
o.append(explorer(1240, 196, 584, ["main.js", "menu.json"]))
o.append(tag(1240, 196 + 270, "폴더에는 menu.json, 코드에는 menus.json", RED, 1, 26, lead=False, w=584))
con = Term(96, ed.top + ed.h + 24, 1100, term_rows("enofile"), 20, lh=1.35)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(2, con.left + 10, con.ly(ER, 0) - 4, 860, con.lh * 3 + 8, GRAY, 4, 8))
o.append(underline(3, con.lx(ER, 4, ""), con.lx(ER, 4, "Error: ENOENT: no such file or directory"), con.ly(ER, 4) + con.lh, RED, 4))
o.append(note(1240, 560, 584, "맨 위 세 줄은 Node 안쪽 코드라 건너뛰어요.", GRAY, 26, fade(2)))
o.append(note(1240, 660, 584, "ENOENT는 그런 파일이 없다는 뜻이에요. 끝의 'menus.json'이 찾던 이름이에요.", RED, 26, fade(3)))
o.append(note(1240, 800, 584, "고치기: 파일 이름 철자, 그리고 터미널이 js-basics 폴더에 있는지 봐요.", GR, 26, fade(4)))
W("e-nofile", o, "readFileSync에 없는 파일 이름을 넣으면 ENOENT 오류가 나요. Error No Entry, 그런 파일이 없다는 뜻이에요. 이번 오류는 맨 위 세 줄이 우리 코드가 아니라 Node 안쪽 코드라서 건너뛰고, Error로 시작하는 줄부터 읽어요. 줄 끝에 찾던 파일 이름이 나와요. menus.json을 찾았는데 폴더에는 menu.json뿐이에요. 철자가 맞는데도 이 오류가 나면 터미널이 js-basics 폴더에서 실행 중인지 봐요. 파일 이름은 node main.js를 친 폴더를 기준으로 찾아요." + REAL + PRET + FOLD)

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("x-api")] + head(P6, "서버가 보낸 주문 목록을 읽어 합계를 내요", GR)
fj = fed("xapi", "orders.json", 96, 196, 960, 22, after=False)
o.append(fj.html())
o.append(tag(96, fj.top + fj.h + 34, "서버가 보낸 답을 파일로 받았다고 치고 읽어요", GRAY, None, 24, lead=False))
ed = eds("xapi", 96, fj.top + fj.h + 80, 960, 22)
o.append(ed.html())
con = Term(1096, 196, 728, term_rows("xapi"), 28)
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.lsp(2, 4, 3, bar=GR))
o.append(lspot_off(3))
o.append(p(f"position:absolute;left:1096px;top:{con.top + con.h + 60}px;font-size:28px;font-weight:700;color:{GRAY}", "합계"))
o.append(p(f"position:absolute;left:1096px;top:{con.top + con.h + 100}px;font-family:{MONO};font-size:96px;font-weight:700;color:{GR}", "29000", ' id="sum"' + COUNT(3)))
o.append(tag(1096, con.top + con.h + 260, "5000 × 2 + 5500 + 4500 × 3", GRAY, 3, 28, lead=False, mono=True))
W("x-api", o, "카페 주문 서버가 오늘 주문 목록을 JSON으로 보내 줬다고 해요. 서버에서 직접 받는 방법은 브라우저 수업에서 배우니까, 오늘은 받은 글자를 orders.json 파일로 둔다고 치고 읽어요. 읽은 글자를 parse하면 shop 키와 orders 배열이 든 객체예요. 객체 안의 배열은 data.orders로 꺼내고, 68의 for...of로 돌면서 가격 곱하기 개수를 더해요. 서버가 주는 데이터는 대부분 이렇게 객체 안에 배열이 든 모양이에요. parse 한 줄 다음은 70에서 배운 대로예요." + REAL + PRET)

o = [sec("x-settings")] + head(P6, "설정 파일을 읽고 고쳐서 다시 저장해요", GR)
ed = eds("xsettings", 96, 196, 1728, 26)
o.append(ed.html())
BY = ed.top + ed.h + 36
b0 = fed("xsettings", "config.json", 96, BY + 46, 560, 26, after=False)
b1 = fed("xsettings", "config.json", 696, BY + 46, 560, 26, after=True, raw_html={3: jsonsyn('  "closeHour": ').replace("", "") + f'<span{MARK(3)} style="color:{JS["num"]};background:#1F8A4C66;border-radius:4px">21</span>' + jsonsyn(",")})
o.append(p(f"position:absolute;left:96px;top:{BY}px;font-size:26px;font-weight:700;color:{GRAY}", "실행 전"))
o.append(p(f"position:absolute;left:696px;top:{BY}px;font-size:26px;font-weight:700;color:{GR}", "실행 뒤", rise(3)))
o.append(b0.html())
o.append(b1.html().replace('style="position:absolute;left:696px', f'{rise(3)} style="position:absolute;left:696px', 1))
con = Term(1296, BY + 46, 528, term_rows("xsettings"), 26)
o.append(con.html())
o.append(ed.lsp(1, 1, 2))
o.append(ed.lsp(2, 3, 2, bar=GR))
o.append(lspot_off(3))
o.append(note(1296, con.top + con.h + 30, 528, "VS Code의 settings.json, 54의 launch.json도 JSON 파일이에요.", INK, 26, rise(4)))
W("x-settings", o, "가게 설정을 config.json에 두고 프로그램이 읽어 써요. 영업 시간을 코드에 적지 않고 파일에 두면 코드를 고치지 않고도 바꿀 수 있어요. 읽어서 parse하면 객체이니 70에서 배운 대로 config.closeHour에 21을 넣어 바꾸고, 다시 stringify해서 같은 이름으로 저장해요. 실행 뒤 파일을 열면 closeHour만 21로 바뀌었어요. 다른 줄은 그대로예요. 54에서 만든 launch.json과 Prettier 설정을 넣은 VS Code의 settings.json도 이런 JSON 파일이에요." + REAL + PRET)

o = [sec("x-cart")] + head(P6, "장바구니를 파일에 두면 프로그램을 껐다 켜도 남아요", GR)
ed = eds("xcart", 96, 196, 1120, 26)
o.append(ed.html())
con = Term(1256, 196, 568, two_runs("xcart"), 28)
o.append(con.html())
o.append(ed.lsp(1, 2, 3))
o.append(ed.lsp(2, 5))
o.append(ed.lsp(3, 6, bar=TXT))
o.append(lspot_off(4))
o.append(tag(96, ed.top + ed.h + 40, "fs.existsSync(\"cart.json\"): 파일이 있으면 true예요. 처음 실행할 때는 없어서 빈 배열로 시작해요", GRAY, 1, 26, lead=False, w=1120))
o.append(box(4, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, GR, 4, 8))
o.append(box(5, con.left + 10, con.ry(2) + 2, con.w - 20, con.ys[2][1] - 4, GR, 4, 8))
cj = fed("xcart", "cart.json", 96, ed.top + ed.h + 150, 1120, 24)
o.append(cj.html().replace('style="position:absolute;left:96px', f'{rise(5)} style="position:absolute;left:96px', 1))
o.append(tag(1256, con.top + con.h + 50, "두 번 실행했더니 라떼가 두 개예요. 첫 번째 라떼가 파일에 남아 있었어요", GR, 5, 26, lead=False, w=568))
W("x-cart", o, "70의 장바구니는 프로그램이 끝나면 사라졌어요. 이번에는 cart.json에 저장해요. 시작할 때 fs.existsSync로 파일이 있는지 물어서, 있으면 읽어 parse하고 없으면 빈 배열로 시작해요. existsSync는 파일이 있으면 true를 돌려줘요. 라떼를 하나 push하고 다시 stringify해서 저장해요. node main.js를 두 번 치면 처음에는 1개, 두 번째에는 2개가 나와요. 첫 번째 실행이 남긴 파일을 두 번째 실행이 읽었기 때문이에요. 32에서 본 데이터베이스처럼 끄고 켜도 남는 저장 공간을 파일로 만든 거예요." + REAL + PRET + " 아래 cart.json은 두 번 실행한 뒤 폴더에 남은 파일 그대로예요.")


# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("Cannot find module", "js-basics가 아닌 폴더에서 실행했어요", "cd ~/js-basics 뒤 다시 실행"),
      ("[object Object]", "객체를 글자에 그대로 붙였어요", "JSON.stringify(객체)로 바꿔요"),
      ("undefined, NaN (받은 값)", "글자에서 바로 키를 꺼냈어요", "JSON.parse부터 해요"),
      ("Expected property name or '}'", "JSON 안에 작은따옴표나 따옴표 없는 키", "키와 글자를 큰따옴표로"),
      ("Expected double-quoted property name", "JSON 맨 끝에 쉼표가 남았어요", "끝 쉼표를 지워요"),
      ('"[object Object]" is not valid JSON', "이미 객체인 값을 parse했어요", "parse 없이 그대로 써요"),
      ("Unexpected end of JSON input", "빈 글자를 parse했어요 (빈 파일)", "파일에 내용이 있는지 열어 봐요"),
      ("ENOENT: no such file or directory", "파일 이름이 틀렸거나 다른 폴더예요", "철자와 터미널 폴더를 봐요"),
      ("저장한 파일에 칸이 없어요", "값이 undefined나 함수였어요", "여섯 가지 값만 담겨요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:800px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1360px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii()
    rows_.append(f'<div style="height:80px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:704px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{24 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:560px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. [object Object]가 보이면 객체를 글자에 그대로 붙인 거예요. 받은 값에서 undefined나 NaN이 나오면 parse를 빼먹었는지 봐요. parse 오류는 대부분 JSON 글자의 따옴표와 끝 쉼표 때문이에요. Unexpected end of JSON input은 빈 글자를 parse했다는 뜻이라 파일이 비어 있지 않은지 열어 봐요. ENOENT는 파일 이름이나 터미널 폴더를 확인해요. 저장한 파일에 칸이 빠졌다면 그 값이 undefined나 함수였어요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("객체, 배열을 글자로 바꿀 때", "JSON.stringify(값)", TXT),
      ("사람이 읽을 파일로 남길 때", "JSON.stringify(값, null, 2)", TXT),
      ("받은 JSON 글자를 객체로 되살릴 때", "JSON.parse(글자)", OBJ),
      ("파일에 저장할 때", 'fs.writeFileSync("a.json", 글자)', GR),
      ("파일을 읽을 때", 'fs.readFileSync("a.json", "utf8")', GR),
      ("파일이 있는지 물을 때", 'fs.existsSync("a.json")', GR)]
rows_ = []
for k, (when, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:760px;font-size:30px;color:{INK}", e(when))
                 + p(f"flex:1;font-family:{MONO};font-size:30px;font-weight:700;color:{c};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "이어서")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "저장은 stringify 다음 writeFileSync, 읽기는 readFileSync 다음 parse예요. 브라우저 수업에서는 서버에서 JSON을 받아 와요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 객체와 배열을 글자로 바꿀 때는 stringify, 사람이 열어 볼 파일이면 null과 2를 더 넣어요. 받은 JSON 글자는 parse로 객체로 되살려요. 파일은 writeFileSync로 쓰고 readFileSync로 utf8을 넣어 읽어요. 순서만 기억하면 돼요. 저장은 stringify 다음 writeFileSync, 읽기는 readFileSync 다음 parse예요. 브라우저 수업에서는 서버에서 JSON을 받아 와요. 받은 다음은 오늘과 같아요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "JSON과 파일에서 자주 쓰는 줄")
CA = [("글자로", "JSON.stringify(latte)"), ("들여 쓰기", "JSON.stringify(latte, null, 2)"), ("객체로", "JSON.parse(text)"), ("종류 묻기", "typeof text"),
      ("파일 도구", 'const fs = require("fs");'), ("저장", 'fs.writeFileSync("menu.json", text);'), ("읽기", 'fs.readFileSync("menu.json", "utf8")'), ("있는지", 'fs.existsSync("cart.json")')]
CB = [("값 여섯 가지", '"글자"  2  true  null  [ ]  { }'), ("키", '"name": 늘 큰따옴표'), ("글자 값", '"라떼" (작은따옴표 안 돼요)'), ("끝 쉼표", '{"a": 1,} 안 돼요'),
      ("주석", "// 안 돼요"), ("빠지는 값", "undefined, 함수"), ("null이 되는 값", "배열 속 undefined, NaN"), ("파이썬", "True → true  None → null")]


def light(s):
    return (jsyn(s).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658")
            .replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99").replace("color:#4FC1FF", "color:#0070C1"))


def sheet(x, title, color, rows, code=True):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 84
        body = light(b) if code else e(b)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:84px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:220px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO};font-size:25px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "JSON 함수와 파일", TXT, CA)
o += sheet(984, "JSON 글자 규칙", OBJ, CB, code=False)
W("cheatsheet", o, "JSON과 파일에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 함수와 파일 도구, 오른쪽은 JSON 글자를 손으로 적을 때 지킬 규칙이에요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")

# ---------- order and toc ----------
PARTS = [("Archive", TXT, "객체를 글자로", "why", "look"), ("Activity", TXT, "stringify 더 보기", "array", "py"),
         ("Key", OBJ, "parse로 되살리기", "parse", "parsearr"), ("Database", GR, "파일에 저장하고 읽기", "fswrite", "fsread"),
         ("Warning", RED, "오류와 함정", "e-noparse", "e-nofile"), ("Star", GR, "실제 상황", "x-api", "x-cart")]
want = ["cover", "toc", "setup", "why", "big", "smallest", "look",
        "array", "pretty", "rules", "vsobj", "dropped", "py",
        "parse", "parsearr",
        "fswrite", "fsread",
        "e-noparse", "e-quote", "e-comma", "e-object", "e-nofile",
        "x-api", "x-settings", "x-cart",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
SECTIONS["p2"] = {"description": "stringify 더 보기", "start": "array"}
SECTIONS["p5"] = {"description": "오류와 함정", "start": "e-noparse"}
SECTIONS["p6"] = {"description": "실제 상황", "start": "x-api"}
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
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 객체를 JSON 글자로 바꾸는 stringify를 처음 써요. 2파트는 배열, 들여 쓰기, JSON에 담기는 값 여섯 가지와 빠지는 값, 파이썬과 비교예요. 3파트는 글자를 객체로 되살리는 parse, 4파트는 JSON을 파일에 저장하고 읽는 fs예요. 5파트는 parse를 빼먹거나 따옴표, 끝 쉼표, 파일 이름 때문에 나는 오류들이고, 6파트는 주문 목록 합계, 설정 파일 고치기, 껐다 켜도 남는 장바구니예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-03T06:00:00Z"}, "lists": "js", "title": "JS 7: JSON으로 데이터 저장하고 주고받기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
