"""Generates every slide of the exception-handling deck (76) and slides/deck.json.

Story: one broken config.json stops the whole cafe program, and the lines under JSON.parse never run. if can ask whether
the file exists, but whether its JSON is right is only known by trying. Part 1 shows that crash and the try/catch picture.
Part 2 takes try and catch apart: which lines run with and without an error, what error holds (name, message), three
kinds of error caught, finally (and why it is not just the next line: it runs even after return), try inside or outside a
loop. Part 3 makes errors on purpose: quantity 0 quietly gives a wrong price, new Error builds an error object, throw
stops the program unless a caller catches it, why throw beats return -1, and when to use if or try. Part 4: a const made
in try is gone outside it, a catch that hides the real cause, throwing a bare string, a syntax error try cannot catch.
Part 5: a broken config.json opened with defaults, a missing cart.json (ENOENT) started empty, an order list where bad
orders are refused and the rest go through. Python's try/except is not taught yet, so nothing is compared with it.

Every code box is the file after Prettier 3.8.1 (the one with a syntax error stays as typed, the way VS Code leaves it),
and every terminal line is what `node main.js` (Node.js v22.23.5) printed in ~/js-basics: tools/demo.js formats each
snippet, copies it with its starting .json files into the folder, runs it (twice for the cart), and keeps the files the
run left behind. Node's own `at` lines inside node: are folded into one; `at` lines that point at main.js stay.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: main.js and its terminal as one pair, or one drawing; config.json, the file list, a fixed
   version of the code are smaller satellites at the side (framing.md 1, 17)
2. terms are labelled on the code with leader tags, bars and pen marks, not in cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption or one "왜 이렇게 쓰나요?" box at most
   (craft.md, Restraint)
4. no empty bands: the code grows to fill its column (craft.md, Restraint; framing.md 4)
5. the same thing keeps its look: the try box is always a blue bar, catch orange, finally purple, a thrown error red;
   lines that ran are green, lines skipped gray (craft.md, Color and looks; HIGHLIGHT.md colors)
6. a comparison changes one thing (teaching.md, Making a comparison): the same code with and without the comma, the same
   loop with try inside and outside, the same catch with and without error.message
7. real chrome only where it helps: the VS Code editor, its file list and terminal (craft.md, Chrome and devices)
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
JSC = "#A67C00"    # JS chapters' eyebrow color (66 on)
WEB = "#E8590C"    # web chapters' eyebrow color
PYC = "#3F5873"    # Python satellite
IDX, KEY, VAL = BL, PUR, TEAL   # index numbers, object keys, values
OBJ, TXT = BL, OR
# the same four looks on every slide: the try box blue, catch orange, finally purple, a thrown error red
TRY, CAT, FIN, THR = BL, OR, PUR, RED
LIGHT = {TRY: "#7FA8FF", CAT: "#F2B45A", FIN: "#B9A3FF", THR: "#FF8A8A", GR: "#6FD39A", GRAY: "#A0A6B2", JSC: "#E6C55A"}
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
    """Rendered width of a code string: Hangul 0.92 em (measured), the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (0.92 if '가' <= ch <= '힣' else 0.6) for ch in s)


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
CTL = {"for", "if", "else", "return", "while", "break", "continue", "try", "catch", "finally", "throw"}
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
        elif t == "Error" and nxt == "(":
            c = JS["cls"]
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
    """Node's gray `at` lines inside node: (its own internals) are folded into one quiet line; main.js lines stay."""
    out, n, tail = [], 0, ""
    for l in lines:
        if plain(l).startswith("    at ") and "node:" in plain(l):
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
            rows.append(("out", fold(c.rstrip("\n").split("\n"))))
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

FOLD = " 오류 아래의 회색 at 줄 가운데 node:로 시작하는 Node 안쪽 기록은 한 줄로 줄였어요. main.js를 가리키는 at 줄은 그대로 뒀어요."


def bracket(ed, order, i0, i1, color, label=None, lx=None, attrs=""):
    """The block try, catch or finally owns: a bar in the editor's gutter beside lines i0..i1, and an optional label
    on the right of the first line (inside the dark editor, in the light version of the same color)."""
    y0, y1 = ed.ly(i0), ed.ly(i1) + ed.fs * ed.lh
    at = (fade(order) if order else "") + attrs
    out = [f'<div{at} style="position:absolute;left:{ed.left + 8}px;top:{y0 + 3:.0f}px;width:9px;height:{y1 - y0 - 6:.0f}px;border-radius:5px;background:{color}"></div>']
    if label:
        x = lx if lx is not None else ed.left + ed.w - 40 - tw(label, 24)
        out.append(p(f"position:absolute;left:{x:.0f}px;top:{ed.cy(i0) - 17:.0f}px;font-family:{SANS};font-size:24px;font-weight:700;line-height:34px;color:{LIGHT.get(color, color)};white-space:nowrap", e(label), at))
    return "".join(out)


def paint(ed, order, i, color, alpha=0.28, n=1):
    x, y, w, h = ed.band(i, n)
    return tint(order, x, y + 2, w - 8, h - 4, color, alpha, 6)


WHY_BOTTOM = 52   # the box sits in the same place on every slide: bottom left, clear of the copyright corner


def why(x, y, w, text, order=None):
    """The one-line "왜 이렇게 쓰나요?" box (CLAUDE.md 2-3). x, y, w are ignored: the place is fixed."""
    at = rise(order) if order else ""
    return (f'<div{at} style="position:absolute;left:96px;bottom:{WHY_BOTTOM}px;max-width:1420px;box-sizing:border-box;display:flex;align-items:baseline;gap:22px;background:#FFFFFF;border-radius:14px;border-left:8px solid {JSC};padding:18px 30px;box-shadow:0 10px 24px rgba(29,35,48,0.08)">'
            + p(f"font-size:24px;font-weight:700;color:{JSC};white-space:nowrap;flex:none;margin:0", "왜 이렇게 쓰나요?")
            + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all;margin:0", text) + "</div>")


WHY_TOP = 1080 - WHY_BOTTOM - 76   # keep everything else above this line on slides with a why box


def trow(con, order, i, color, w=None):
    return box(order, con.left + 10, con.ry(i) + 2, w or con.w - 20, con.ys[i][1] - 4, color, 4, 8)


def tline(con, order, i, j, n, color, w):
    return box(order, con.left + 12, con.ly(i, j) - 2, w, con.lh * n + 4, color, 4, 8)


def jump(order, x1, y1, xr, y2, x2, color=RED, width=5, head=18):
    """A dashed route from (x1, y1) right to xr, down to y2, then left to x2, ending in an arrowhead."""
    at = fade(order) if order else ""
    return (f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
            f'<g fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke-dasharray="12 10" d="M{x1:.0f},{y1:.0f} L{xr:.0f},{y1:.0f} L{xr:.0f},{y2:.0f} L{x2 + 4:.0f},{y2:.0f}"/>'
            f'<path d="M{x2 + head:.0f},{y2 - head * 0.6:.0f} L{x2:.0f},{y2:.0f} L{x2 + head:.0f},{y2 + head * 0.6:.0f}"/></g></svg>')


def flowbox(x, y, w, h, text, color, attrs="", mono=True, fs=28, bg="#FFFFFF", ink=None, dashed=False, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border:3px {"dashed" if dashed else "solid"} {color};border-radius:12px;background:{bg};display:flex;align-items:center;padding:0 22px">'
            + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{ink or INK};white-space:nowrap", text) + '</div>')


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 76</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">오류가 나도<br>멈추지 않게<br>예외 처리</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">try와 catch로 오류를 잡아 프로그램을 이어 가고<br>throw로 잘못된 값을 직접 막아요</p>']
CX = 1110
cov.append(f'<div{rise(2)} style="position:absolute;left:{CX}px;top:150px;width:620px;height:330px;box-sizing:border-box;border-radius:18px;border:3px solid #5B82D6;background:#232A39"></div>')
cov.append(p(f"position:absolute;left:{CX + 28}px;top:168px;font-family:{MONO};font-size:30px;font-weight:700;color:#8FB4F5", "try", rise(2)))
cov.append(f'<div{rise(2)} style="position:absolute;left:{CX + 28}px;top:226px;width:564px;height:84px;box-sizing:border-box;border-radius:12px;background:#2E3546;display:flex;align-items:center;padding:0 24px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#DCE3EF;white-space:nowrap", "fs.readFileSync(…)") + '</div>')
cov.append(f'<div{rise(3)} id="cov-bad" style="position:absolute;left:{CX + 28}px;top:330px;width:564px;height:84px;box-sizing:border-box;border-radius:12px;background:#3A2326;border:3px solid #E06A6A;display:flex;align-items:center;padding:0 24px;gap:18px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F3B0B0;white-space:nowrap", "JSON.parse(text)") + p("margin-left:auto;font-size:30px;font-weight:900;color:#E06A6A", "오류") + '</div>')
cov.append(jump(4, CX + 592, 372, CX + 680, 560, CX + 600, "#E0A24A", 5))
cov.append(f'<div{rise(4)} style="position:absolute;left:{CX}px;top:520px;width:600px;height:96px;box-sizing:border-box;border-radius:14px;border:3px solid #E0A24A;background:#3A2E1C;display:flex;align-items:center;padding:0 28px;gap:22px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F5C77E", "catch") + p("font-size:28px;font-weight:700;color:#F5DDB5", "기본 설정으로 열어요") + '</div>')
cov.append(f'<div{rise(5)} style="position:absolute;left:{CX}px;top:680px;width:600px;height:96px;box-sizing:border-box;border-radius:14px;border:3px solid #4FB37A;background:#1D3326;display:flex;align-items:center;padding:0 28px">'
           + p("font-size:30px;font-weight:700;color:#A6E3BF", "주문은 계속 받아요") + '</div>')
cov.append(p(f"position:absolute;left:{CX + 300}px;top:624px;font-size:34px;font-weight:900;color:#4FB37A", "↓", rise(5)))
cov.append(shine(6, "cov-h1"))
W("cover", cov, "오류가 나도 프로그램이 멈추지 않게 만드는 예외 처리를 배워요. 지금까지는 오류가 한 번 나면 node main.js가 그 자리에서 멈췄어요. 오늘은 실패할 수 있는 줄을 try로 감싸고, 실패하면 catch에서 다른 길로 가게 해요. 성공해도 실패해도 꼭 할 일은 finally에 적어요. 마지막에는 수량 0 같은 잘못된 주문을 throw로 직접 막아요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "예제마다 바꿔 저장할 파일"), ("config.json", OR, 1, False, "1파트와 5파트에서 일부러 깨 둘 설정 파일"), ("cart.json", OR, 1, False, "5파트 코드가 만들 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 76
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, c_, 1, 26))
st = Term(96, 580, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치기", "결과는 그 터미널에 바로 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("오늘은 일부러 오류를 내요. 빨간 글자가 나오면 맨 위 줄부터 읽어 봐요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 열어요. node -v를 쳐서 버전이 나오면 준비가 끝났어요. 예제마다 main.js 내용을 바꿔 저장하고 node main.js를 쳐요. 1파트와 5파트에서는 config.json을 일부러 깨 두고 실행해요. 오늘은 오류를 일부러 내는 날이라 빨간 글자가 자주 나와요. 66에서 배운 대로 맨 위 줄부터 읽으면 돼요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: a crash stops everything
# =====================================================================================================================
P1 = "1. 오류가 나면 멈춰요"
o = [sec("why")] + head(P1, "설정 파일 하나가 깨지면 프로그램이 통째로 멈춰요")
ed = eds("why", 96, 196, 1150, 26)
o.append(ed.html())
cj = fed("why", "config.json", 1286, 196, 538, 26, after=False)
o.append(cj.html())
o.append(cj.ringw(1, 3, '  "closeHour": 21', ",", RED, 4))
o.append(tag(1286, cj.top + cj.h + 34, "손으로 고치다 끝 쉼표를 남겼어요 (72)", RED, 1, 24, lead=False, w=538))
con = Term(96, ed.top + ed.h + 22, 1150, term_rows("why"), 20, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
o.append(ed.lsp(1, 3, bar=RED))
o.append(lspot_off(2))
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 20) + 16))
o.append(tline(con, 2, ER, 6, 1, RED, ttw(plain(con.rows[ER][1][6]), 20) + 16))
o.append(paint(ed, 3, 4, GRAY, 0.55, 2))
o.append(tag(1286, 640, "4번 줄에서 오류가 나서 5, 6번 줄은 실행되지 않았어요", GRAY, 3, 28, lead=False, w=538))
o.append(tag(1286, 790, "주문도 못 받고 프로그램이 끝났어요", RED, 3, 30, lead=False, w=538))
W("why", o, "우리 카페 프로그램이 켜질 때 config.json에서 영업 시간을 읽어요. 그런데 누가 파일을 손으로 고치다 맨 끝에 쉼표를 남겼어요. 72에서 본 것처럼 JSON은 끝 쉼표를 받지 않아서 4번 줄 JSON.parse가 SyntaxError를 내요. 터미널을 보면 첫 줄은 찍혔지만 영업 시간도, 주문을 받아요도 안 나왔어요. 오류가 한 번 나면 node는 그 자리에서 프로그램을 끝내요. 설정 파일 한 줄 때문에 가게 전체가 문을 닫은 셈이에요. 오늘은 이런 오류를 잡아서 프로그램을 이어 가는 법을 배워요." + REAL + PRET + FOLD, ("p1", "오류가 나면 멈춰요"))

o = [sec("ifcheck")] + head(P1, "파일이 있는지는 미리 물을 수 있어도, JSON이 맞는지는 해 봐야 알아요")
ed = eds("ifcheck", 96, 196, 1140, 28)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 22, 1140, term_rows("ifcheck"), 19, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
QX = 1290
QS = [("파일이 있나요?", "fs.existsSync → true", GR, "✓"), ("글자가 들어 있나요?", "text.length → 59", GR, "✓"), ("JSON 규칙에 맞나요?", "미리 묻는 함수가 없어요", RED, "?")]
for k, (q, a, c_, mk) in enumerate(QS):
    y = 220 + k * 170
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{QX}px;top:{y}px;width:534px;height:140px;box-sizing:border-box;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:26px">'
             + p(f"width:64px;height:64px;flex:none;border-radius:50%;background:{c_};color:#FFFFFF;font-size:36px;font-weight:900;line-height:64px;text-align:center", mk)
             + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(q)) + p(f"font-family:{MONO if k < 2 else SANS};font-size:25px;font-weight:700;color:{c_}", e(a)) + '</div></div>')
o.append(trow(con, 1, 0, GR, ttw("파일이 있나요? true", 19) + 30))
o.append(trow(con, 2, 1, GR, ttw("글자가 몇 개? 59", 19) + 30))
o.append(tline(con, 3, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 19) + 16))
o.append(note(QX, 760, 534, "그래서 이렇게 해요. 일단 parse해 보고, 실패하면 다른 길로 가요. 이것이 try와 catch예요.", INK, 30, rise(4)))
W("ifcheck", o, "67에서 배운 if로 미리 막으면 되지 않을까요? 파일이 있는지는 72의 fs.existsSync로 물을 수 있어요. 글자가 들어 있는지도 length로 알 수 있어요. 둘 다 통과했는데도 5번 줄 parse에서 멈췄어요. JSON 안이 규칙에 맞는지는 미리 물어보는 함수가 없어요. parse해 봐야 알아요. 서버에서 받은 글자, 사람이 고친 파일처럼 내 코드 밖에서 온 값은 늘 이래요. 그래서 일단 해 보고, 실패하면 다른 길로 가는 방법이 필요해요. 그게 try와 catch예요." + REAL + PRET + FOLD)

# big picture
o = [sec("big")] + head(P1, "try에서 오류가 나면 catch로 건너가고, 프로그램은 이어서 돌아요")
LX, RX0 = 96, 1000
o.append(p(f"position:absolute;left:{LX}px;top:200px;font-size:30px;font-weight:700;color:{GRAY}", "try 없이", rise(1)))
o.append(flowbox(LX, 260, 640, 92, "readFileSync(…)", GRAY, rise(1)))
o.append(arrow(LX + 320, 360, LX + 320, 410, GRAY, 1))
o.append(flowbox(LX, 420, 640, 92, "JSON.parse(text)", RED, rise(1), ink=RED))
o.append(p(f"position:absolute;left:{LX + 470}px;top:446px;font-size:30px;font-weight:900;color:{RED}", "오류", rise(1)))
o.append(p(f"position:absolute;left:{LX}px;top:552px;font-size:32px;font-weight:900;color:{RED}", "여기서 프로그램이 끝나요", rise(1)))
o.append(flowbox(LX, 640, 640, 92, 'console.log("주문을 받아요")', LINE, rise(1), ink="#B8BCC6"))
o.append(tag(LX, 780, "아래 줄은 실행되지 않아요", GRAY, 1, 26, lead=False))
o.append(f'<div{rise(2)} style="position:absolute;left:{RX0}px;top:200px;width:520px;height:400px;box-sizing:border-box;border:4px solid {TRY};border-radius:18px;background:#F3F6FD"></div>')
o.append(p(f"position:absolute;left:{RX0 + 26}px;top:214px;font-family:{MONO};font-size:32px;font-weight:700;color:{TRY}", "try { }", rise(2)))
o.append(flowbox(RX0 + 26, 270, 468, 92, "readFileSync(…)", GRAY, rise(2), fs=26))
o.append(flowbox(RX0 + 26, 420, 468, 92, "JSON.parse(text)", RED, rise(2), ink=RED, fs=26))
o.append(p(f"position:absolute;left:{RX0 + 390}px;top:445px;font-size:28px;font-weight:900;color:{RED}", "오류", rise(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:1580px;top:380px;width:244px;height:220px;box-sizing:border-box;border:4px solid {CAT};border-radius:18px;background:#FDF6EC;display:flex;flex-direction:column;justify-content:center;gap:10px;padding:0 22px">'
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{CAT}", "catch { }") + p(f"font-size:26px;font-weight:700;line-height:1.4;color:{INK};word-break:keep-all", "실패하면 할 일") + '</div>')
o.append(arrow(RX0 + 500, 466, 1572, 466, RED, 3, 5))
o.append(f'<div{rise(4)} style="position:absolute;left:{RX0}px;top:700px;width:824px;height:92px;box-sizing:border-box;border:3px solid {GR};border-radius:12px;background:#FFFFFF;display:flex;align-items:center;padding:0 24px">'
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:nowrap", 'console.log("주문을 받아요")') + p(f"margin-left:auto;font-size:26px;font-weight:700;color:{GR}", "이어서 실행") + '</div>')
o.append(arrow(RX0 + 260, 606, RX0 + 260, 690, GR, 4))
o.append(arrow(1702, 606, 1702, 690, GR, 4))
o.append(tag(RX0, 830, "오류가 없으면 catch는 건너뛰고 바로 아래로 가요", GRAY, 4, 26, lead=False))
o.append(caption("try는 해 볼 줄을 감싸는 상자, catch는 실패했을 때 갈 곳이에요.", 940, 5))
W("big", o, "오늘 배우는 흐름을 그림 한 장으로 봐요. 왼쪽은 지금까지예요. parse에서 오류가 나면 프로그램이 끝나서 아래 줄이 실행되지 않아요. 오른쪽은 try와 catch를 쓴 모양이에요. 실패할 수 있는 줄을 try 상자에 넣어요. 그 안에서 오류가 나면 프로그램을 끝내지 않고 catch 상자로 건너가요. catch에는 실패했을 때 할 일을 적어요. catch가 끝나면 상자 아래 줄을 이어서 실행해요. 오류가 없으면 catch는 통째로 건너뛰어요. 오류를 예상하고 미리 길을 만들어 두는 일을 예외 처리라고 불러요. 오늘 모든 장에서 try는 파랑, catch는 주황으로 그려요.")

# smallest
o = [sec("smallest")] + head(P1, "try { } 안에서 오류가 나면 catch (error) { }로 가요")
ed = eds("small", 96, 196, 1100, 29)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 3, TRY))
o.append(tag(1240, ed.cy(2), "try: 해 볼 줄", TRY, 1, 30))
o.append(bracket(ed, 2, 4, 6, CAT))
o.append(tag(1240, ed.cy(5), "catch: 실패하면 할 일", CAT, 2, 30))
con = Term(96, ed.top + ed.h + 22, 1100, term_rows("small"), 27)
o.append(con.html())
o.append(trow(con, 2, 0, CAT, ttw("설정이 깨져서 건너뛰어요", 27) + 30))
o.append(trow(con, 3, 1, GR, ttw("주문을 받아요", 27) + 30))
o.append(tag(con.left + ttw("주문을 받아요", 27) + 70, con.cy(1), "멈추지 않고 다음 줄까지 실행했어요", LIGHT[GR], 3, 28))
o.append(why(1240, 610, 584, "parse가 될지는 해 봐야 알아서, 해 볼 일과 실패하면 할 일을 나눠 적어요.", 4))
W("smallest", o, "가장 짧은 예제예요. 끝 쉼표가 있는 JSON을 parse하는 줄을 try 다음 중괄호 안에 넣었어요. 그 뒤에 catch, 괄호 안에 error, 다시 중괄호를 적고 실패했을 때 찍을 말을 넣어요. 실행하면 parse가 실패해서 catch 안의 줄이 찍히고, 그다음 주문을 받아요까지 찍혀요. 1파트 첫 장과 달리 프로그램이 멈추지 않았어요. 왜 이렇게 두 상자로 쓸까요? parse가 성공할지는 실행해 보기 전엔 모르니까 성공할 때 할 일과 실패할 때 할 일을 미리 나눠 적어 두는 거예요. 괄호 안 error는 3파트까지 계속 써요. 이름은 바꿔도 되지만 수업에서는 error로 적어요." + REAL + PRET)

# =====================================================================================================================
# Part 2: try and catch, one piece at a time
# =====================================================================================================================
P2 = "2. try와 catch 하나씩"
o = [sec("flow")] + head(P2, "오류가 없으면 catch를 건너뛰고, 있으면 오류 난 줄 아래를 건너뛰어요")
CW = 852
for k, (name, lab, col) in enumerate([("flowok", "오류가 없을 때", GR), ("flowbad", "오류가 날 때 (끝 쉼표 하나만 달라요)", RED)]):
    x = 96 + k * (CW + 24)
    o.append(p(f"position:absolute;left:{x}px;top:190px;font-size:30px;font-weight:700;color:{col}", e(lab), rise(k + 1) if k else ""))
    ed = eds(name, x, 240, CW, 25, attrs=rise(k + 1) if k else "")
    o.append(ed.html())
    con = Term(x, ed.top + ed.h + 22, CW, term_rows(name), 25, attrs=rise(k + 1) if k else "")
    o.append(con.html())
    if k == 0:
        for i in (0, 1, 3, 4, 8):
            o.append(paint(ed, 1, i, GR, 0.30))
        o.append(paint(ed, 1, 6, GRAY, 0.55))
        o.append(tag(x + ed.end(6) - x + 24, ed.cy(6), "건너뜀", LIGHT[GRAY], 1, 24))
    else:
        for i in (0, 1, 6, 8):
            o.append(paint(ed, 2, i, GR, 0.30))
        o.append(paint(ed, 2, 3, RED, 0.45))
        o.append(paint(ed, 2, 4, GRAY, 0.55))
        o.append(ed.ringw(2, 0, "const text = '{\"shop\": \"우리 카페\"", ",", RED, 3))
        o.append(tag(x + ed.end(4) - x + 24, ed.cy(4), "건너뜀", LIGHT[GRAY], 2, 24))
        o.append(trow(con, 3, 1, CAT, ttw("3. catch로 왔어요", 25) + 30))
W("flow", o, "두 코드는 1번 줄의 쉼표 하나만 달라요. 왼쪽은 JSON이 맞아서 try 안의 줄이 끝까지 실행되고 catch 안의 3번 안내는 건너뛰어요. 오른쪽은 4번 줄 parse에서 오류가 나요. 그러면 try 안의 5번 줄은 실행하지 않고 곧장 catch로 가서 3번 안내를 찍어요. 두 경우 모두 마지막 4번 줄은 실행돼요. 초록은 실행한 줄, 회색은 건너뛴 줄, 빨강은 오류가 난 줄이에요. 번호를 붙여 찍으면 어느 길로 갔는지 터미널에서 바로 보여요." + REAL + PRET, ("p2", "try와 catch 하나씩"))

# error object
o = [sec("errobj")] + head(P2, "catch (error)의 error에는 오류 이름과 설명이 담겨요")
ed = eds("errobj", 96, 192, 1000, 22)
o.append(ed.html())
OX = 1140
o.append(p(f"position:absolute;left:{OX}px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "error", rise(1)))
o.append(objbox(OX, 244, 684, [("name", '"SyntaxError"'), ("message", '"Expected property…"')], 28, rise(1), keyw=210))
o.append(why(OX, 430, 684, "오류도 70에서 배운 객체라서, 점을 찍어 error.name과 error.message로 꺼내요.", 3))
con = Term(96, ed.top + ed.h + 22, 1728, term_rows("errobj"), 19, lh=1.3)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=OBJ))
o.append(trow(con, 1, 0, OBJ, ttw("object", 19) + 30))
o.append(ed.lsp(2, 4, 2, bar=OBJ))
o.append(trow(con, 2, 1, OBJ, ttw("SyntaxError", 19) + 30))
o.append(trow(con, 2, 2, OBJ, ttw(plain(con.rows[2][1][0]), 19) + 30))
o.append(ed.lsp(3, 6, bar=GRAY))
o.append(trow(con, 3, 3, GRAY))
o.append(lspot_off(4))
o.append(tag(con.left + 1000, con.ly(3, 2) + con.lh / 2, "통째로 찍으면 at 줄까지 길게 나와요", LIGHT[GRAY], 4, 24))
W("errobj", o, "catch 옆 괄호 안의 error에는 무슨 오류가 났는지 담긴 값이 들어와요. typeof로 물어보면 object, 70에서 배운 객체예요. name에는 오류 종류 SyntaxError가, message에는 무엇이 틀렸는지 설명이 들어 있어요. 1번 글자에서 큰따옴표 키를 기대했는데 작은따옴표가 나왔다는 72의 그 메시지예요. error를 통째로 찍으면 오류 이름과 설명에 at 줄까지 길게 나와요. 사람에게 보여 줄 안내에는 보통 error.message만 써요." + REAL + PRET + FOLD)

# three kinds
o = [sec("kinds")] + head(P2, "어떤 오류든 catch가 잡아요. error.name으로 종류를 알아요")
ed = eds("kinds", 96, 186, 1000, 21, lh=1.32)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 16, 1728, term_rows("kinds"), 22)
o.append(con.html())
KD = [(1, 0, "SyntaxError", "JSON 규칙에 안 맞는 글자를 parse했어요", "72"), (6, 1, "TypeError", "undefined에서 값을 꺼내려 했어요", "70"), (11, 2, "ReferenceError", "만든 적 없는 이름을 썼어요", "66")]
for k, (li, ri, nm, ds, ch) in enumerate(KD):
    o.append(bracket(ed, k + 1, li, li + 2, TRY))
    y = ed.ly(li)
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:1140px;top:{y - 6:.0f}px;width:684px;display:flex;flex-direction:column;gap:6px">'
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{RED}", nm) + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all", e(ds) + f' <span style="color:{GRAY}">({ch}에서 봤어요)</span>') + '</div>')
    o.append(trow(con, k + 1, ri, RED, ttw(plain(con.rows[ri][1][0]), 22) + 30))
W("kinds", o, "지금까지 만난 오류 세 가지를 try 상자 세 개에 하나씩 넣었어요. 빈 글자를 parse하면 72에서 본 SyntaxError, 없는 칸 size에서 length를 꺼내면 70에서 본 TypeError, 만든 적 없는 price를 쓰면 66에서 본 ReferenceError예요. 셋 다 catch가 잡아서 프로그램이 끝까지 돌았어요. catch는 오류 종류를 가리지 않고 잡아요. 무슨 오류인지는 error.name과 error.message를 찍어 보면 알아요." + REAL + PRET)

# finally
o = [sec("finally")] + head(P2, "finally { }는 성공해도 실패해도 마지막에 꼭 실행돼요")
ed = eds("finally", 96, 196, 1040, 28)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 3, TRY, "try", lx=ed.left + 790))
o.append(bracket(ed, 1, 4, 5, CAT, "catch", lx=ed.left + 790))
o.append(bracket(ed, 1, 6, 7, FIN, "finally", lx=ed.left + 790))
con = Term(1180, 196, 644, term_rows("finally"), 22)
o.append(con.html())
o.append(trow(con, 2, 0, GR, ttw("메뉴: 라떼", 22) + 30))
o.append(trow(con, 2, 1, FIN, ttw("읽기 끝", 22) + 30))
o.append(trow(con, 3, 2, CAT, ttw("못 읽었어요: Unexpected end of JSON input", 22) + 30))
o.append(trow(con, 3, 3, FIN, ttw("읽기 끝", 22) + 30))
o.append(tag(1180, con.top + con.h + 36, "11번 줄: 성공 → try, finally", GR, 2, 26, lead=False))
o.append(tag(1180, con.top + con.h + 80, "12번 줄: 빈 글자라 실패 → catch, finally", CAT, 3, 26, lead=False))
o.append(why(96, ed.top + ed.h + 40, 1040, "어느 길로 가든 꼭 할 마무리를 try와 catch에 두 번 적지 않고 한 곳에 적어요.", 4))
W("finally", o, "catch 다음에 finally와 중괄호를 붙이면 그 안의 줄은 try가 성공해도, 실패해서 catch로 가도 마지막에 꼭 실행돼요. 메뉴를 읽는 loadMenu 함수를 두 번 불렀어요. 11번 줄은 JSON이 맞아서 try가 끝까지 돌고 finally의 읽기 끝이 찍혀요. 12번 줄은 빈 글자라 parse가 실패해서 catch로 갔다가 역시 읽기 끝이 찍혀요. try 안과 catch 안에 같은 줄을 두 번 적지 않고, 꼭 해야 할 마무리를 한 곳에 모아 둬요. finally는 필요할 때만 붙여요. try와 catch만 써도 돼요. 오늘 모든 장에서 finally는 보라로 그려요." + REAL + PRET)

# finally runs even after return
o = [sec("finret")] + head(P2, "return으로 함수가 끝나도 finally는 먼저 실행돼요")
ed = eds("finret", 96, 196, 1040, 28)
o.append(ed.html())
o.append(bracket(ed, None, 1, 3, TRY))
o.append(bracket(ed, None, 4, 5, CAT))
o.append(bracket(ed, None, 6, 7, FIN))
con = Term(1180, 196, 644, term_rows("finret"), 30)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=GR))
o.append(ed.lsp(2, 7, bar=FIN))
o.append(trow(con, 2, 0, FIN, ttw("읽기 끝", 30) + 30))
o.append(ed.lsp(3, 10, bar=GR))
o.append(trow(con, 3, 1, GR, ttw("라떼", 30) + 30))
o.append(lspot_off(4))
o.append(note(1180, con.top + con.h + 40, 644, "return이 함수를 끝내기 직전에 finally가 끼어들어요. 그래서 읽기 끝이 라떼보다 먼저 찍혀요.", INK, 28, fade(4)))
o.append(note(1180, con.top + con.h + 210, 644, "try 다음 줄에 적었다면 return 때문에 한 번도 실행되지 않아요.", GRAY, 26, fade(4)))
W("finret", o, "try 다음 줄에 적으면 되지 왜 finally가 따로 있을까요? 이 함수는 try와 catch 안에서 return으로 값을 돌려줘요. 69에서 배운 대로 return을 만나면 함수가 바로 끝나서 그 아래 줄은 실행되지 않아요. finally는 달라요. return이 함수를 끝내기 직전에 finally 안의 줄을 먼저 실행해요. 그래서 터미널에 읽기 끝이 먼저, 돌려받은 라떼가 다음에 찍혀요. 실패한 두 번째 호출도 읽기 끝 다음에 기본 메뉴가 찍혀요. 함수가 어떻게 끝나든 꼭 실행돼야 하는 줄이 finally 자리예요." + REAL + PRET)

# try inside or outside a loop
o = [sec("loop")] + head(P2, "반복 안에 try를 두면 하나가 실패해도 다음 칸으로 넘어가요")
top = Ed(96, 186, 1728, code_lines("inloop")[:1], fs=24, folder="두 파일 모두 1번 줄은 같아요")
o.append(top.html())
o.append(top.ringw(1, 0, "const texts = ['{\"name\": \"라떼\"}', ", '"{name: 모카}"', RED, 3))
for k, (name, lab, col) in enumerate([("inloop", "try가 반복 안에", GR), ("outloop", "try가 반복 밖에", RED)]):
    x = 96 + k * (CW + 24)
    o.append(p(f"position:absolute;left:{x}px;top:{top.top + top.h + 18}px;font-size:30px;font-weight:700;color:{col}", e(lab)))
    ed = Ed(x, top.top + top.h + 66, CW, code_lines(name)[1:], fs=20, start=2, lh=1.32)
    o.append(ed.html())
    if k == 0:
        o.append(bracket(ed, 2, 1, 6, TRY))
    con = Term(x, ed.top + ed.h + 18, CW, term_rows(name), 21)
    o.append(con.html())
    if k == 0:
        o.append(trow(con, 2, 1, CAT, ttw("건너뛰어요: {name: 모카}", 21) + 30))
        o.append(trow(con, 2, 2, GR, ttw("메뉴: 아메리카노", 21) + 30))
    else:
        o.append(trow(con, 3, 1, RED, ttw("멈췄어요: SyntaxError", 21) + 30))
        o.append(tag(con.left + ttw("멈췄어요: SyntaxError", 21) + 70, con.cy(1), "아메리카노는 읽지도 않았어요", LIGHT[THR], 3, 24))
W("loop", o, "메뉴 글자 세 개 중 가운데 모카가 깨져 있어요. 왼쪽은 try를 for 반복 안에 뒀어요. 칸마다 따로 해 보니까 모카에서 실패해도 catch가 건너뛰어요를 찍고 다음 칸 아메리카노로 넘어가요. 오른쪽은 try가 반복 전체를 감쌌어요. 모카에서 오류가 나면 반복을 통째로 빠져나와 catch로 가요. 아메리카노는 읽지도 못했어요. 칸마다 따로 해 보고 싶으면 try를 반복 안에 둬요. 하나라도 실패하면 전부 멈춰야 할 때는 밖에 둬요. 두 코드는 try의 자리만 달라요." + REAL + PRET)

# =====================================================================================================================
# Part 3: throw an error on purpose
# =====================================================================================================================
P3 = "3. throw로 직접 오류 내기"
o = [sec("noerr")] + head(P3, "수량 0이나 -2도 오류 없이 계산돼서 틀린 금액이 나와요", RED)
ed = eds("noerr", 96, 196, 1000, 36)
o.append(ed.html())
con = Term(1136, 196, 688, term_rows("noerr"), 36)
o.append(con.html())
o.append(trow(con, 1, 1, RED, ttw("0", 36) + 30))
o.append(trow(con, 1, 2, RED, ttw("-10000", 36) + 30))
o.append(ed.lsp(1, 4, 2, bar=RED))
o.append(lspot_off(2))
RY = ed.top + ed.h + 50
RC = [("라떼 × 2", "10000원", INK), ("라떼 × 0", "0원", RED), ("라떼 × -2", "-10000원", RED)]
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:{RY}px;width:620px;box-sizing:border-box;background:#FFFFFF;border:2px solid {LINE};border-radius:14px;padding:22px 32px;display:flex;flex-direction:column;gap:6px">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY};margin-bottom:6px", "오늘 주문 영수증")
         + "".join(f'<div style="display:flex;flex-direction:row;height:52px;align-items:center;border-top:2px dashed {LINE}">' + p(f"font-size:30px;color:{c_}", e(a)) + p(f"margin-left:auto;font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(b)) + '</div>' for a, b, c_ in RC) + '</div>')
o.append(note(780, RY + 20, 1044, "오류가 안 나니 잘못된 주문이 영수증에 그대로 찍혀요. 이럴 때는 함수가 스스로 \"이 값은 안 돼요\" 하고 오류를 내야 해요.", INK, 32, rise(3)))
W("noerr", o, "주문 금액을 내는 함수예요. 가격과 수량을 곱해서 돌려줘요. 2잔은 10000원으로 맞아요. 그런데 수량 0과 -2를 넣어도 오류 없이 0원, 마이너스 10000원이 나와요. 컴퓨터 입장에서는 곱셈을 잘했을 뿐이라 오류가 아니에요. 하지만 가게 입장에서는 있을 수 없는 주문이에요. 조용히 틀린 값이 나오면 영수증과 매출 합계까지 틀려요. 이럴 때는 함수가 스스로 이 값은 안 된다고 오류를 내야 해요." + REAL + PRET, ("p3", "throw로 직접 오류 내기"))

o = [sec("newerr")] + head(P3, "new Error(\"설명\")로 오류 객체를 직접 만들어요", RED)
ed = eds("newerr", 96, 196, 1100, 34)
o.append(ed.html())
o.append(ed.under(1, 0, "const err = ", 'new Error("수량은 1 이상이어야 해요")', THR, 6))
con = Term(96, ed.top + ed.h + 24, 1100, term_rows("newerr"), 32)
o.append(con.html())
o.append(trow(con, 2, 1, RED, ttw("Error", 32) + 30))
o.append(trow(con, 2, 2, RED, ttw("수량은 1 이상이어야 해요", 32) + 30))
OX = 1240
o.append(p(f"position:absolute;left:{OX}px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "err", rise(2)))
o.append(objbox(OX, 244, 584, [("name", '"Error"'), ("message", '"수량은 1 이상…"')], 28, rise(2), keyw=190))
o.append(tag(OX, 392, "JSON.parse가 만든 오류(SyntaxError)와 같은 모양이에요", GRAY, 2, 26, lead=False, w=584))
o.append(why(OX, 600, 584, "이름과 설명을 객체 하나에 담아 두면, 받는 catch가 늘 error.message로 꺼내요.", 3))
W("newerr", o, "직접 오류를 내려면 먼저 오류 객체를 만들어요. new Error 괄호 안에 무엇이 잘못됐는지 설명을 글자로 넣어요. new는 Error라는 틀로 새 객체를 하나 만든다는 뜻이에요. 지금은 이 모양 그대로 외워 둬요. 만든 err를 찍어 보면 typeof는 object, name은 Error, message에는 넣은 설명이 들어 있어요. 2파트에서 JSON.parse가 만든 오류도 name과 message를 가진 객체였어요. 같은 모양이라 catch에서 똑같이 error.message로 꺼내 쓸 수 있어요. 만들기만 해서는 아무 일도 안 일어나요. 다음 장에서 throw로 던져요." + REAL + PRET)

o = [sec("throw")] + head(P3, "throw는 오류를 던져요. 잡지 않으면 프로그램이 멈춰요", RED)
ed = eds("throw", 96, 196, 900, 28)
o.append(ed.html())
o.append(ed.lsp(1, 7, bar=RED))
o.append(ed.lsp(2, 2, bar=RED))
o.append(lspot_off(3))
con = Term(1020, 196, 804, term_rows("throw"), 18, lh=1.4)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 18) + 16))
o.append(paint(ed, 3, 8, GRAY, 0.55))
o.append(tag(96, ed.top + ed.h + 36, "9번 줄 \"다음 주문\"은 찍히지 않았어요", GRAY, 3, 28, lead=False))
o.append(why(96, ed.top + ed.h + 110, 900, "잘못된 값으로 계산을 이어 가지 않게, 그 자리에서 멈춰 세워요.", 4))
o.append(tag(1020, con.top + con.h + 36, "Error: 뒤에 우리가 적은 설명이 그대로 나와요", RED, 2, 26, lead=False, w=804))
W("throw", o, "수량이 1보다 작으면 throw new Error로 오류를 던져요. throw는 던지다라는 뜻이에요. 앞 장에서 만든 오류 객체를 던지면 JSON.parse가 실패했을 때와 똑같은 일이 일어나요. 8번 줄에서 수량 0을 넣었더니 3번 줄에서 오류가 던져졌어요. 아무도 잡지 않아서 프로그램이 멈췄고, 9번 줄 다음 주문은 찍히지 않았어요. 터미널의 Error 줄에는 우리가 적은 설명이 그대로 나와요. 아래 at orderPrice는 오류가 난 함수와 줄, 그 아래 at 줄은 그 함수를 부른 8번 줄이에요. throw도 return처럼 만나는 순간 함수가 끝나요. 그래서 5번 줄 계산은 하지 않아요." + REAL + PRET + FOLD)

o = [sec("catchthrow")] + head(P3, "함수 안에서 던진 오류는 부른 곳의 catch가 잡아요", RED)
ed = eds("catchthrow", 96, 190, 1000, 27, lh=1.45)
o.append(ed.html())
o.append(bracket(ed, None, 7, 9, TRY))
o.append(bracket(ed, None, 10, 11, CAT))
con = Term(1136, 190, 688, term_rows("catchthrow"), 26)
o.append(con.html())
o.append(ed.lsp(1, 8, bar=TRY))
o.append(ed.lsp(2, 2, bar=RED))
o.append(ed.lsp(3, 11, bar=CAT))
o.append(jump(3, ed.end(2) + 20, ed.cy(2), ed.left + ed.w - 50, ed.cy(11), ed.end(11) + 24, RED, 4))
o.append(lspot_off(4))
for i in (4, 5, 9):
    o.append(paint(ed, 4, i, GRAY, 0.55))
o.append(trow(con, 4, 0, CAT, ttw("주문 실패: 수량은 1 이상이어야 해요", 26) + 30))
o.append(trow(con, 4, 1, GR, ttw("다음 주문", 26) + 30))
SK = [("① 9번 줄", "orderPrice(5000, 0)을 불러요", TRY), ("② 3번 줄", "throw로 오류를 던져요", RED), ("③ 12번 줄", "부른 곳의 catch가 받아요", CAT), ("④ 건너뛴 줄", "5, 6, 10번 (회색)", GRAY)]
for k, (a, b, c_) in enumerate(SK):
    y = con.top + con.h + 40 + k * 104
    o.append(f'<div{fade(k + 1)} style="position:absolute;left:1136px;top:{y}px;width:688px;display:flex;flex-direction:column;gap:2px">'
             + p(f"font-size:28px;font-weight:700;color:{c_}", e(a)) + p(f"font-size:26px;color:{INK}", e(b)) + '</div>')
W("catchthrow", o, "이번에는 orderPrice를 부르는 9번 줄을 try로 감쌌어요. 함수 안 3번 줄에서 오류를 던지면 함수가 바로 끝나요. 오류는 함수를 부른 곳으로 거슬러 올라가는데, 그곳이 try 안이라서 12번 줄 catch가 받아요. 그래서 주문 실패와 우리가 적은 설명이 찍히고, 프로그램은 멈추지 않고 다음 주문까지 찍어요. 5번 줄 계산해요, 6번 줄 return, 10번 줄 합계는 모두 건너뛰었어요. 오류를 내는 쪽은 함수, 잡는 쪽은 함수를 부른 곳이에요. 함수는 무엇이 잘못됐는지만 알리고, 어떻게 할지는 부른 쪽이 정해요." + REAL + PRET)

o = [sec("vsreturn")] + head(P3, "return -1로 알리면, 확인을 빼먹은 곳에서 틀린 합계가 나와요", RED)
ed = eds("vsreturn", 96, 196, 980, 27)
o.append(ed.html())
o.append(ed.ringw(1, 2, "    return ", "-1", RED, 4))
o.append(ed.lsp(2, 8, bar=RED))
o.append(lspot_off(3))
con = Term(96, ed.top + ed.h + 24, 980, term_rows("vsreturn"), 28)
o.append(con.html())
o.append(trow(con, 2, 0, RED, ttw("합계: 9999", 28) + 30))
o.append(p(f"position:absolute;left:1140px;top:196px;font-size:28px;font-weight:700;color:{GRAY}", "합계"))
o.append(p(f"position:absolute;left:1140px;top:236px;font-family:{MONO};font-size:120px;font-weight:700;color:{RED}", "9999", ' id="sum"' + COUNT(2)))
o.append(tag(1140, 420, "10000 + (-1). -1이 금액처럼 더해졌어요", RED, 2, 28, lead=False, w=684))
CMPR = [("return -1", "부른 쪽이 if로 확인을 잊으면 틀린 값이 그대로 흘러가요", RED), ("throw", "잡지 않으면 프로그램이 멈추고 설명을 보여 줘요. 그냥 지나갈 수 없어요", GR)]
for k, (a, b, c_) in enumerate(CMPR):
    y = 520 + k * 150
    o.append(f'<div{rise(3)}{DELAY(k * 90)} style="position:absolute;left:1140px;top:{y}px;width:684px;box-sizing:border-box;border-top:4px solid {c_};padding-top:16px;display:flex;flex-direction:column;gap:6px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(a)) + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all", e(b)) + '</div>')
o.append(why(1140, 840, 684, "값으로 알리면 확인을 잊기 쉬워요. throw는 잡지 않으면 멈춰서 못 지나쳐요.", 4))
W("vsreturn", o, "오류를 내지 말고 -1 같은 표시 값을 돌려주면 안 될까요? 수량이 잘못되면 -1을 돌려주는 함수를 만들었어요. 부를 때마다 if로 -1인지 확인하면 되지만, 9번 줄처럼 확인을 빼먹으면 -1이 금액처럼 합계에 더해져요. 그래서 합계가 9999원이 됐어요. 오류도 안 나서 한참 뒤에야 알아채요. throw는 달라요. 부른 쪽이 잡지 않으면 프로그램이 멈추고 설명을 보여 줘요. 잘못된 값이 조용히 흘러갈 수 없어요. 이것이 직접 오류를 던지는 까닭이에요." + REAL + PRET)

o = [sec("vsif")] + head(P3, "미리 물을 수 있으면 if, 해 봐야 알면 try예요")
IFR = [("수량이 1보다 작나요?", "if로 묻고 throw", "직접 확인할 수 있어요 (67의 if, 오늘의 throw)"),
       ("파일이 있나요?", "if (fs.existsSync(…)) 또는 try", "72에서는 if로 물었어요. try로 잡아도 돼요"),
       ("JSON 안이 규칙에 맞나요?", "try와 catch", "묻는 함수가 없어서 parse해 봐야 알아요"),
       ("부른 함수가 throw하나요?", "try와 catch", "함수 안에서 던진 오류는 부른 곳에서 잡아요")]
o.append(table(96, 200, 1728, ["이럴 때", "쓰는 것", "까닭"], [[e(a), e(b), e(c)] for a, b, c in IFR], [560, 560, 608], 30, 104,
               attrs=STAGGER(1, 80), mono=[1], colors={1: TRY}))
FX = 96
o.append(f'<div{rise(2)} style="position:absolute;left:{FX}px;top:760px;width:1728px;height:150px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:40px;padding:0 40px">'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{THR};white-space:nowrap", "throw") + p(f"font-size:30px;color:{INK}", "오류를 내는 쪽")
         + p(f"font-size:40px;font-weight:700;color:{GRAY}", "→")
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{TRY};white-space:nowrap", "try") + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{CAT};white-space:nowrap", "catch") + p(f"font-size:30px;color:{INK}", "오류를 받는 쪽") + '</div>')
W("vsif", o, "if와 try는 언제 쓸까요? 수량처럼 내 코드가 직접 확인할 수 있으면 67의 if로 묻고, 안 되는 값이면 throw로 오류를 내요. 파일이 있는지는 72처럼 existsSync로 물어도 되고 try로 잡아도 돼요. JSON 안이 맞는지처럼 해 봐야 아는 것, 남이 만든 함수가 throw할 수 있는 것은 try와 catch로 받아요. throw는 오류를 내는 쪽, try와 catch는 받는 쪽이라고 기억해요.")

# =====================================================================================================================
# Part 4: errors and traps
# =====================================================================================================================
P4 = "4. 오류와 함정"
o = [sec("e-scope")] + head(P4, "try 안에서 만든 const는 try 밖에서 못 써요", RED)
o.append(p(f"position:absolute;left:96px;top:190px;font-size:30px;font-weight:700;color:{RED}", "틀린 코드"))
ed = eds("escope", 96, 240, CW, 22, lh=1.4)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 4, TRY))
o.append(ed.ringw(1, 3, "  ", "const cart", RED, 3))
o.append(ed.ringw(1, 7, "console.log(", "cart", RED, 3))
con = Term(96, ed.top + ed.h + 20, CW, term_rows("escope"), 20, lh=1.36)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 20) + 16))
FX = 96 + CW + 24
GRM = f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">'
fx = Ed(FX, 240, CW, code_lines("escopefix"), fs=22, lh=1.4, attrs=rise(3), raw_html={
    1: GRM + jsyn("let cart = [];") + '</span>',
    4: "&#160;&#160;" + GRM + jsyn("cart") + '</span>' + jsyn(" = JSON.parse(text);") })
o.append(p(f"position:absolute;left:{FX}px;top:190px;font-size:30px;font-weight:700;color:{GR}", "고친 코드", rise(3)))
o.append(fx.html())
fc = Term(FX, fx.top + fx.h + 20, CW, term_rows("escopefix"), 22, attrs=rise(3))
o.append(fc.html())
o.append(trow(fc, 3, 1, GR, ttw("0", 22) + 30))
o.append(note(FX, fc.top + fc.h + 26, CW, "try 앞에서 let으로 만들고, try 안에서는 값만 넣어요.", GR, 26, rise(3)))
W("e-scope", o, "try 안에서 const로 만든 cart를 try 밖 8번 줄에서 쓰면 ReferenceError가 나요. 69에서 배운 대로 중괄호 안에서 만든 let과 const는 그 중괄호 밖에서 보이지 않아요. try의 중괄호도 똑같아요. 고칠 때는 try 앞에서 let으로 cart를 먼저 만들어 빈 배열을 넣어 두고, try 안에서는 등호로 값만 바꿔 넣어요. 파일이 없으면 빈 배열 그대로 남아서 0이 찍혀요. 바꿔 넣어야 하니 const가 아니라 let이에요." + REAL + PRET + FOLD, ("p4", "오류와 함정"))

o = [sec("e-swallow")] + head(P4, "catch에서 오류 내용을 안 찍으면 엉뚱한 까닭을 믿게 돼요", RED)
for k, (name, lab, col) in enumerate([("eswallow", "안내만 찍을 때", RED), ("eswallowfix", "error.message도 찍을 때", GR)]):
    x = 96 + k * (CW + 24)
    ra = rise(2) if k else ""
    o.append(p(f"position:absolute;left:{x}px;top:190px;font-size:30px;font-weight:700;color:{col}", e(lab), ra))
    ed = eds(name, x, 240, CW, 25, attrs=ra)
    o.append(ed.html())
    o.append(ed.ringw(3, 2, "  const config = JSON.", "prase", RED, 3))
    con = Term(x, ed.top + ed.h + 22, CW, term_rows(name), 25, attrs=ra)
    o.append(con.html())
    if k == 0:
        o.append(trow(con, 1, 0, RED, ttw("설정 파일이 깨졌어요", 25) + 30))
        o.append(tag(x, con.top + con.h + 40, "1번 줄 JSON은 멀쩡한데 깨졌다고 해요", RED, 1, 28, lead=False, w=CW))
    else:
        o.append(trow(con, 2, 0, GR, ttw("못 읽었어요: JSON.prase is not a function", 25) + 30))
        o.append(tag(x, con.top + con.h + 40, "진짜 까닭: parse를 prase로 잘못 쳤어요 (TypeError)", GR, 3, 28, lead=False, w=CW))
o.append(caption("catch에는 적어도 error.message를 같이 찍어요. 오류를 숨기면 고칠 곳을 못 찾아요.", 960, 4))
W("e-swallow", o, "왼쪽 catch는 어떤 오류가 나도 설정 파일이 깨졌어요만 찍어요. 그런데 1번 줄 JSON은 멀쩡해요. 진짜 까닭은 3번 줄에서 parse를 prase로 잘못 친 거예요. catch는 오류 종류를 가리지 않고 잡아서 이런 오타 오류까지 삼켜 버려요. 오른쪽처럼 error.message를 같이 찍으면 JSON.prase is not a function, 66에서 본 메서드 철자 오류라는 게 바로 보여요. catch를 쓸 때는 적어도 error.message를 같이 찍어 두는 습관을 들여요." + REAL + PRET)

o = [sec("e-throwstr")] + head(P4, "throw에 글자만 던지면 error.message가 undefined예요", RED)
ed = eds("ethrowstr", 96, 196, 1040, 30)
o.append(ed.html())
o.append(ed.ringw(1, 2, "    throw ", '"수량은 1 이상이어야 해요"', RED, 3))
o.append(ed.under(2, 9, '  console.log("주문 실패:", ', "error.message", RED, 5))
con = Term(1180, 196, 644, term_rows("ethrowstr"), 30)
o.append(con.html())
o.append(trow(con, 2, 0, RED, ttw("주문 실패: undefined", 30) + 30))
o.append(note(1180, con.top + con.h + 30, 644, "글자에는 message라는 칸이 없어요. 70에서 본 대로 없는 칸은 undefined예요.", RED, 28, fade(2)))
FY = ed.top + ed.h + 50
o.append(p(f"position:absolute;left:96px;top:{FY}px;font-size:28px;font-weight:700;color:{GR}", "고치기", rise(3)))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{FY + 46}px;width:1728px;height:84px;box-sizing:border-box;border-radius:12px;background:{ED_BG};display:flex;align-items:center;padding:0 28px">'
         + p(f"font-family:{MONO};font-size:30px;white-space:pre;color:{JS['punc']}", jsyn("    throw ") + f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">' + jsyn("new Error(") + '</span>' + jsyn('"수량은 1 이상이어야 해요"') + f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">' + jsyn(")") + '</span>' + jsyn(";")) + '</div>')
o.append(tag(96, FY + 180, "→ 주문 실패: 수량은 1 이상이어야 해요 (17쪽과 같은 출력)", GR, 3, 28, lead=False))
W("e-throwstr", o, "throw 뒤에는 글자도 던질 수 있어서 오류 없이 실행돼요. 그런데 catch에서 error.message를 찍으면 undefined가 나와요. 던진 것이 오류 객체가 아니라 그냥 글자라서 message라는 칸이 없거든요. 70에서 배운 대로 없는 칸을 꺼내면 undefined예요. 고칠 때는 글자를 new Error 괄호 안에 넣어서 던져요. 그러면 3파트에서 본 것처럼 주문 실패 뒤에 설명이 제대로 나와요. throw 뒤에는 늘 new Error를 붙여요." + REAL + PRET)

o = [sec("e-syntax")] + head(P4, "코드의 문법 오류는 try가 못 잡아요. 파일이 아예 실행되지 않아요", RED)
ed = eds("esyntax", 96, 196, 1100, 30)
o.append(ed.html())
o.append(ed.ringw(1, 4, "", "catch", RED, 3))
con = Term(96, ed.top + ed.h + 22, 1100, term_rows("esyntax"), 22, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 1, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 22) + 16))
o.append(note(1240, 196, 584, "1번 줄 \"프로그램을 켜요\"도 안 찍혔어요. node가 실행하기 전에 파일 전체를 읽다가 멈췄어요 (66).", RED, 28, fade(2)))
PE = NODE["snippets"]["esyntax"]["prettierError"].split("\n")[0].replace("[error] tools/out/esyntax.js: ", "")
o.append(note(1240, 460, 584, f"저장할 때 Prettier도 정리하지 못하고 알려 줘요: <span style=\"font-family:{MONO};font-size:22px\">{e(PE)}</span>", GRAY, 26, fade(3)))
o.append(p(f"position:absolute;left:1240px;top:700px;font-size:28px;font-weight:700;color:{GR}", "고치기", rise(4)))
o.append(f'<div{rise(4)} style="position:absolute;left:1240px;top:746px;width:584px;height:84px;box-sizing:border-box;border-radius:12px;background:{ED_BG};display:flex;align-items:center;padding:0 24px">'
         + p(f"font-family:{MONO};font-size:30px;white-space:pre;color:{JS['punc']}", f'<span{MARK(4)} style="background:#1F8A4C66;border-radius:4px">' + jsyn("}") + '</span>' + jsyn(" catch (error) {")) + '</div>')
o.append(tag(1240, 880, "try의 중괄호를 닫고 catch를 붙여요", GR, 4, 26, lead=False, w=584))
W("e-syntax", o, "try가 모든 오류를 잡는 건 아니에요. 4번 줄 끝에서 try의 중괄호를 닫지 않고 catch를 적었어요. 이런 코드 자체의 문법 오류는 node가 실행을 시작하기 전에 파일 전체를 읽다가 찾아내요. 그래서 1번 줄 프로그램을 켜요도 찍히지 않고 SyntaxError: Unexpected token catch로 멈춰요. 66에서 같은 이름을 두 번 만들었을 때 파일 전체가 실행되지 않았던 것과 같아요. try는 실행하다가 생기는 오류만 잡아요. 저장할 때 Prettier도 정리하지 못하고 오류를 알려 주니, 저장했는데 모양이 안 바뀌면 문법부터 봐요." + REAL + " 코드는 Prettier가 정리하지 못해서 친 모양 그대로예요." + FOLD)

# =====================================================================================================================
# Part 5: real situations
# =====================================================================================================================
P5 = "5. 실제 상황"
o = [sec("x-config")] + head(P5, "깨진 설정 파일은 잡고, 기본 설정으로 가게를 열어요", GR)
ed = eds("xconfig", 96, 196, 1130, 23)
o.append(ed.html())
o.append(bracket(ed, None, 2, 4, TRY))
o.append(bracket(ed, None, 5, 7, CAT))
cj = fed("xconfig", "config.json", 1266, 196, 558, 24, after=False)
o.append(cj.html())
o.append(cj.ringw(None, 3, '  "closeHour": 21', ",", RED, 4))
o.append(tag(1266, cj.top + cj.h + 34, "1파트 첫 장의 그 파일이에요", RED, None, 24, lead=False, w=558))
con = Term(96, ed.top + ed.h + 22, 1728, term_rows("xconfig"), 23)
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.lsp(2, 4, bar=RED))
o.append(ed.lsp(3, 5, 3, bar=CAT))
o.append(lspot_off(4))
o.append(trow(con, 3, 0, CAT, ttw(plain(con.rows[0][1][0]), 23) + 30))
o.append(trow(con, 3, 1, CAT, ttw(plain(con.rows[1][1][0]), 23) + 30))
o.append(trow(con, 4, 2, GR, ttw(plain(con.rows[2][1][0]), 23) + 30))
o.append(trow(con, 4, 3, GR, ttw(plain(con.rows[3][1][0]), 23) + 30))
o.append(tag(1266, 560, "파일이 깨져도 가게는 열고, 왜 기본 설정인지도 알려 줘요", GR, 4, 28, lead=False, w=558))
W("x-config", o, "1파트 첫 장에서 프로그램을 멈춰 세운 config.json을 다시 읽어요. 이번에는 2번 줄에서 기본 설정을 let으로 먼저 만들어 둬요. try 안에서 파일을 읽고 parse해서 config를 바꿔 넣어요. 파일이 깨져 있으면 5번 줄 parse가 실패해서 catch로 가요. catch는 기본 설정으로 켠다는 안내와 까닭을 찍어요. config에는 2번 줄 기본 설정이 그대로 남아서 9시부터 21시로 가게를 열어요. 파일이 고쳐지면 try가 성공해서 파일에 적힌 설정을 써요. 실패해도 쓸 값을 try 앞에 let으로 먼저 만들어 두는 모양은 4파트 첫 장에서 봤어요." + REAL + PRET)

o = [sec("x-cart")] + head(P5, "장바구니 파일이 없으면 ENOENT를 잡고 빈 장바구니로 시작해요", GR)
ed = eds("xcart", 96, 190, 1130, 21, lh=1.38)
o.append(ed.html())
o.append(bracket(ed, None, 2, 4, TRY))
o.append(bracket(ed, None, 5, 7, CAT))
con = Term(96, ed.top + ed.h + 18, 1130, two_runs("xcart"), 20, lh=1.36)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=TRY))
o.append(lspot_off(3))
o.append(trow(con, 1, 0, CAT, ttw("새 장바구니로 시작해요", 20) + 30))
o.append(trow(con, 1, 1, CAT, ttw(plain(con.rows[1][1][0]), 20) + 30))
o.append(trow(con, 3, 4, TRY, ttw("장바구니를 이어서 써요", 20) + 30))
o.append(explorer(1266, 196, 558, ["main.js", "cart.json"], new={"cart.json": rise(2)}))
o.append(tag(1266, 470, "첫 실행이 cart.json을 만들고, 두 번째 실행이 그 파일을 읽었어요", GRAY, 2, 26, lead=False, w=558))
o.append(note(1266, 640, 558, "72에서는 fs.existsSync로 먼저 물었어요. try로 잡으면 파일이 없을 때도, 깨져 있을 때도 빈 장바구니로 시작해요.", INK, 28, rise(3)))
W("x-cart", o, "72에서 만든 껐다 켜도 남는 장바구니를 try로 바꿨어요. 처음 실행할 때는 cart.json이 없어서 readFileSync가 72에서 본 ENOENT 오류를 내요. catch가 받아서 새 장바구니로 시작한다고 알리고, cart는 2번 줄의 빈 배열 그대로예요. 라떼를 넣고 파일에 저장해요. 두 번째 실행에서는 파일이 있어서 try가 끝까지 돌고 이어서 써요가 찍혀요. 72에서는 existsSync로 파일이 있는지 먼저 물었어요. try로 잡으면 파일이 없을 때뿐 아니라 내용이 깨져 있을 때도 빈 장바구니로 시작할 수 있어요." + REAL + PRET + " 파일 목록은 실행 뒤 폴더에 남은 파일로 그린 그림이에요.")

o = [sec("x-order")] + head(P5, "잘못된 주문은 throw로 막고, 나머지 주문은 계속 받아요", GR)
ed = eds("xorder", 96, 186, 1060, 21, lh=1.36)
o.append(ed.html())
o.append(bracket(ed, None, 18, 20, TRY))
o.append(bracket(ed, None, 21, 22, CAT))
con = Term(1196, 186, 628, term_rows("xorder"), 21)
o.append(con.html())
o.append(ed.lsp(1, 2, 3, bar=RED))
o.append(trow(con, 1, 1, RED, ttw(plain(con.rows[1][1][0]), 21) + 30))
o.append(ed.lsp(2, 5, 3, bar=RED))
o.append(trow(con, 2, 2, RED, ttw(plain(con.rows[2][1][0]), 21) + 30))
o.append(ed.lsp(3, 17, 7, bar=TRY))
o.append(trow(con, 3, 0, GR, ttw(plain(con.rows[0][1][0]), 21) + 30))
o.append(trow(con, 3, 3, GR, ttw(plain(con.rows[3][1][0]), 21) + 30))
o.append(lspot_off(4))
o.append(p(f"position:absolute;left:1196px;top:{con.top + con.h + 50}px;font-size:28px;font-weight:700;color:{GRAY}", "받은 주문 합계"))
o.append(p(f"position:absolute;left:1196px;top:{con.top + con.h + 90}px;font-family:{MONO};font-size:96px;font-weight:700;color:{GR}", "23500", ' id="sum2"' + COUNT(4)))
o.append(tag(1196, con.top + con.h + 250, "라떼 2잔 10000 + 아메리카노 3잔 13500", GRAY, 4, 26, lead=False, mono=False, w=628))
W("x-order", o, "주문 네 건 중 두 건이 잘못됐어요. 모카는 메뉴에 없고, 라떼 0잔은 수량이 틀렸어요. orderPrice는 메뉴에 없는 이름이면 4번 줄에서, 수량이 1보다 작으면 7번 줄에서 각각 다른 설명으로 오류를 던져요. 70에서 배운 in으로 메뉴에 있는지 묻고, 71에서 배운 구조 분해로 주문을 이름과 수량으로 나눠 담았어요. 반복 안의 try가 오류를 받아서 못 받은 까닭을 찍고 다음 주문으로 넘어가요. 그래서 맞는 두 건만 합계 23500원에 들어가요. 2파트에서 본 반복 안의 try, 3파트의 throw를 같이 쓴 모양이에요." + REAL + PRET)

# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("오류 한 번에 프로그램이 끝나요", "실패할 수 있는 줄이 try 밖에 있어요", "try { } catch (error) { }로 감싸요"),
      ("ReferenceError: cart is not defined", "try 안에서 만든 const를 밖에서 썼어요", "try 앞에 let으로 만들어 둬요"),
      ("catch가 엉뚱한 까닭만 찍어요", "오류 내용을 안 찍었어요", "error.message를 같이 찍어요"),
      ("주문 실패: undefined", "throw에 글자만 던졌어요", 'throw new Error("설명")'),
      ("SyntaxError: Unexpected token 'catch'", "try의 }를 안 닫았어요 (try가 못 잡아요)", "} catch (error) {로 고쳐요"),
      ("반복이 중간에 통째로 끝나요", "try가 반복 밖에 있어요", "try를 반복 안으로 옮겨요"),
      ("합계: 9999처럼 금액이 틀려요", "잘못된 값을 return -1로 알렸어요", "throw로 막고 catch로 받아요"),
      ("ENOENT: no such file or directory", "파일이 아직 없어요", "catch에서 빈 값으로 시작해요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:800px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1380px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii() and ":" in a
    rows_.append(f'<div style="height:86px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:704px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{23 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:580px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB};word-break:keep-all", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR};word-break:keep-all", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 오류 한 번에 프로그램이 끝나면 그 줄을 try로 감쌌는지 봐요. try 밖에서 cart is not defined가 나오면 try 앞에 let으로 만들어 둬요. catch가 엉뚱한 까닭을 찍으면 error.message를 같이 찍어서 진짜 오류를 봐요. message가 undefined면 throw에 new Error를 붙였는지 봐요. Unexpected token catch는 try의 중괄호를 안 닫은 문법 오류라 try가 잡지 못해요. 반복이 통째로 끝나면 try를 반복 안으로 옮겨요. ENOENT는 파일이 없다는 뜻이라 catch에서 빈 값으로 시작하면 돼요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("실패할 수 있는 줄을 해 볼 때", "try { … }", TRY),
      ("실패하면 다른 길로 갈 때", "catch (error) { … }", CAT),
      ("무슨 오류인지 볼 때", "error.name  error.message", CAT),
      ("성공해도 실패해도 꼭 할 마무리", "finally { … }", FIN),
      ("잘못된 값을 그 자리에서 막을 때", 'throw new Error("설명");', THR),
      ("미리 물어볼 수 있을 때", "if (조건) { … }", GRAY)]
rows_ = []
for k, (when, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:760px;font-size:30px;color:{INK}", e(when))
                 + p(f"flex:1;font-family:{MONO};font-size:30px;font-weight:700;color:{c};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "이어서")
         + p(f"font-size:28px;line-height:1.45;color:{INK};word-break:keep-all", "throw는 오류를 내는 쪽, try와 catch는 받는 쪽이에요. 78 동기와 비동기에서도 try와 catch를 그대로 써요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 실패할 수 있는 줄은 try로 감싸고, 실패하면 갈 길을 catch에 적어요. 무슨 오류인지는 error.name과 error.message로 봐요. 성공해도 실패해도 꼭 할 마무리는 finally에 적어요. 잘못된 값은 throw new Error로 그 자리에서 막아요. 미리 물어볼 수 있는 것은 if로 먼저 물어요. 78 동기와 비동기에서 기다리는 일이 실패할 때도 try와 catch를 그대로 써요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "예외 처리에서 자주 쓰는 모양")
CA = [("해 보기", "try {"), ("실패하면", "} catch (error) {"), ("마무리", "} finally {"), ("닫기", "}"),
      ("오류 이름", "error.name"), ("오류 설명", "error.message"), ("오류 만들기", 'new Error("설명")'), ("오류 던지기", 'throw new Error("설명");')]
CB = [("오류가 나면", "try 안의 아래 줄은 건너뛰어요"), ("오류가 없으면", "catch는 건너뛰어요"), ("finally", "return해도 꼭 실행돼요"), ("try 안의 const", "try 밖에서 안 보여요 (let은 앞에)"),
      ("catch 안", "error.message를 같이 찍어요"), ("throw 뒤", "늘 new Error(\"설명\")"), ("반복 안의 try", "실패한 칸만 건너뛰어요"), ("문법 오류", "try가 못 잡아요")]


def light(s):
    return (jsyn(s).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658")
            .replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99").replace("color:#4FC1FF", "color:#0070C1"))


def sheet(x, title, color, rows, code=True):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 84
        body = light(b) if code else e(b)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:84px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:240px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:{25 if code else 26}px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "모양", TRY, CA)
o += sheet(984, "기억할 것", RED, CB, code=False)
W("cheatsheet", o, "예외 처리에서 자주 쓰는 모양을 한 장에 모았어요. 왼쪽은 try, catch, finally와 throw new Error를 적는 모양이고, 오른쪽은 실행 순서와 자주 하는 실수예요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")

# ---------- order and toc ----------
PARTS = [("Warning", RED, "오류가 나면 멈춰요", "why", "smallest"), ("Tool", TRY, "try와 catch 하나씩", "flow", "loop"),
         ("PaperPlane", THR, "throw로 직접 오류 내기", "noerr", "vsif"), ("Wrench", RED, "오류와 함정", "e-scope", "e-syntax"), ("Star", GR, "실제 상황", "x-config", "x-order")]
want = ["cover", "toc", "setup", "why", "ifcheck", "big", "smallest",
        "flow", "errobj", "kinds", "finally", "finret", "loop",
        "noerr", "newerr", "throw", "catchthrow", "vsreturn", "vsif",
        "e-scope", "e-swallow", "e-throwstr", "e-syntax",
        "x-config", "x-cart", "x-order",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
SECTIONS["p5"] = {"description": "실제 상황", "start": "x-config"}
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
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 오류 한 번에 프로그램이 멈추는 장면과 try, catch의 큰 그림이에요. 2파트는 어느 줄이 실행되고 건너뛰는지, error에 든 이름과 설명, finally, 반복 안의 try를 하나씩 봐요. 3파트는 수량 0 같은 잘못된 값을 throw new Error로 직접 막고, return -1이나 if와 비교해요. 4파트는 try 안의 const, 오류를 숨기는 catch, 글자만 던지는 throw, try가 못 잡는 문법 오류예요. 5파트는 깨진 설정 파일, 없는 장바구니 파일, 잘못된 주문을 실제로 처리해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T05:00:00Z"}, "lists": "js", "title": "JS 11: 예외 처리 (try, catch, finally, throw)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
