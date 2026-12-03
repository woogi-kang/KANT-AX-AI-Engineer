"""Generates every slide of the JS functions deck (69) and slides/deck.json.

Story: chapter 66 set up ~/js-basics (one main.js, run with `node main.js` in the VS Code terminal); 67 and 68 added
conditions and loops. Today the same order code is copied three times, and one price rule change means three edits.
Part 1: the copy-paste problem, a function as an order machine (ingredients in, result out), the smallest function,
the four parts of a function. Part 2: the run jumping into the function and back, parameters and arguments,
too few or too many arguments (undefined, Python's TypeError), default values, return, console.log against return,
return ends the function. Part 3: the function expression, the arrow function, the declaration shortened to one line
step by step, calling before the line (declaration works, const does not), Python def and lambda side by side.
Part 4: a variable made in a function stays inside, let in a block, changing an outside variable (Python's
UnboundLocalError) and why return is better. Part 5: a function is a value (typeof, logged as [Function: name]), passing it to another
function, a callback, setTimeout. Part 6: errors and traps with the real Node.js text. Then three cafe examples
(order price, swappable discount, vibrating bell), trouble, recap, cheat sheet.

Every terminal line is real: tools/demo.js copies each tools/samples/*.js to /Users/haneul/js-basics/main.js, runs
`node main.js` (Node.js 22) with FORCE_COLOR=1 and keeps each line with its colors (tools/out/console.json). An uncaught
error keeps its lines up to the message; the stack and the "Node.js v22" line are cut (said in the notes).
The terminal window itself is drawn.
Python lines are real python3 output (tools/out/python.log). Code is Prettier-formatted (prettier --check).

Layout rules (Stageshow skill, github.com/benjitaylor/skills: SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the editor, or the drawing; the terminal is the smaller satellite (framing.md 1, 19)
2. terms are labelled on the code with leader tags in one color per role, not in cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption (craft.md, Restraint)
4. no empty bands: the editor and terminal run to the caption line (craft.md, Restraint)
5. values move instead of swapping: arguments fly into parameters, return values fly into variables
   (motion.md, Changing text and values; Things that appear, travel and leave)
6. a comparison changes one thing (teaching.md, Making a comparison): JS and Python with the same code
7. one color per role on every slide: function name blue, value/argument orange, return green, scope purple,
   Python teal (craft.md, Color and looks)
Highlights come from tools/HIGHLIGHT.md, many kinds. No typing effect.
Usage: python3 tools/gen.py slides
"""

import json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
CON = json.load(open(os.path.join(HERE, "out", "console.json")))
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG = "#A23B72"
BLBG, GRBG, ORBG, PURBG, REDBG, TEALBG = "#E5ECFA", "#E6F4EC", "#F7EEDD", "#ECE7F8", "#F8E6E6", "#E2F2F3"
JSC = "#A67C00"   # JS chapters' eyebrow color (66~70)
REAL = " 터미널 출력은 같은 코드를 실제 Node.js 22(node main.js)로 실행한 결과이고, 터미널 창은 그림으로 그렸어요."
ERRCUT = " 오류 아래에 이어지는 at으로 시작하는 줄과 마지막 Node.js 버전 줄은 장에서 줄였어요. 경로는 Mac 예시이고 Windows는 C:\\Users\\로 시작해요."
PYREAL = " 파이썬 쪽은 같은 코드를 실제 python3로 실행한 출력이에요."


def e(s):
    return html.escape(s, quote=False)


def p(style, text, attrs=""):
    return f'<p{attrs} style="{style}">{text}</p>'


ORDER, SECTIONS = [], {}


def W(sid, parts, notes):
    ORDER.append(sid)
    with open(os.path.join(OUT, sid + ".html"), "w") as f:
        f.write("\n".join(parts) + f"\n<aside>{e(notes)}</aside>\n</section>\n")


def sec(sid, transition="fade", bg="#F6F5F1"):
    return f'<section id="{sid}" data-transition="{transition}" style="background:{bg};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">'


def head(eyebrow, title):
    return [p(f"position:absolute;left:96px;top:48px;width:1728px;font-size:26px;font-weight:700;color:{JSC}", e(eyebrow), ' id="eyebrow"'),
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


def tw(s, fs):
    """Rendered width of a mono string: Hangul about one em, the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (0.92 if '가' <= ch <= '힣' else 0.6) for ch in s)


def sw(s, fs):
    """Rough width of a sans string (Noto Sans KR bold)."""
    return sum(fs * (1.0 if '가' <= ch <= '힣' else 0.58 if ch != " " else 0.3) for ch in s)


def label(x, y, text, color, size=28, attrs="", mono=False, w=None, weight=700):
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:{weight};line-height:1.35;color:{color}", text, attrs)


def tag(x, y, text, color, order=None, size=28, lead="← ", w=None, attrs=""):
    """A leader label centred on y. No box."""
    at = (fade(order) if order else "") + attrs
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.72:.0f}px;{ws}font-family:{SANS};font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", e(lead) + text, at)


def chip(x, y, text, color, bg, fs=28, attrs="", mono=True, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.3;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:nowrap", text, idt + attrs)


def rect(x, y, w, h, bg, attrs="", border=None, r=14, dash=False, extra=""):
    b = f"border:{border[0]}px {'dashed' if dash else 'solid'} {border[1]};" if border else ""
    return f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;background:{bg};{b}border-radius:{r}px;{extra}"></div>'


def tint(order, x, y, w, h, color, alpha=0.22, r=6):
    c = color.lstrip("#")
    rr, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = fade(order) if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{r}px;background:rgba({rr},{g},{b},{alpha})"></div>'


def arrow_h(x, y, w, color, attrs="", h=30):
    return f'<x-shape{attrs} kind="arrow-right" style="position:absolute;left:{x:.0f}px;top:{y - h / 2:.0f}px;width:{w:.0f}px;height:{h}px;background:{color}"></x-shape>'


def vline(x, y1, y2, color, attrs="", width=4, dash=False):
    st = "dashed" if dash else "solid"
    return f'<div{attrs} style="position:absolute;left:{x - width / 2:.0f}px;top:{y1:.0f}px;width:0;height:{y2 - y1:.0f}px;border-left:{width}px {st} {color}"></div>'


def hline(x1, x2, y, color, attrs="", width=4, dash=False):
    st = "dashed" if dash else "solid"
    return f'<div{attrs} style="position:absolute;left:{x1:.0f}px;top:{y - width / 2:.0f}px;width:{x2 - x1:.0f}px;height:0;border-top:{width}px {st} {color}"></div>'


# ---------- VS Code editor, JavaScript (Dark Modern colors) ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
SY = {"kw": "#569CD6", "ctl": "#C586C0", "fn": "#DCDCAA", "str": "#CE9178", "num": "#B5CEA8", "com": "#6A9955",
      "var": "#9CDCFE", "txt": "#CCCCCC", "const": "#4FC1FF", "bool": "#569CD6"}
KW = {"function", "const", "let", "typeof", "=>"}
CTL = {"return", "if", "else", "for", "while"}
ED_TABH, ED_PAD = 54, 18
TOKRE = re.compile(r'(//.*$|`(?:[^`\\]|\\.)*`|"(?:[^"\\]|\\.)*"|\d+(?:\.\d+)?|=>|[A-Za-z_$][\w$]*|\s+|.)')


def sp(color, s):
    return f'<span style="color:{color}">{e(s).replace(" ", "&#160;")}</span>'


def jsyn(line):
    """One JS line to colored spans (VS Code Dark Modern defaults)."""
    out, toks = [], TOKRE.findall(line)
    for k, t in enumerate(toks):
        nxt = next((u for u in toks[k + 1:] if not u.isspace()), "")
        if t.startswith("//"):
            out.append(sp(SY["com"], t))
        elif t.startswith("`"):
            body = t[1:-1]
            out.append(sp(SY["str"], "`"))
            for part in re.split(r"(\$\{[^}]*\})", body):
                if part.startswith("${"):
                    out.append(sp(SY["kw"], "${") + sp(SY["var"], part[2:-1]) + sp(SY["kw"], "}"))
                elif part:
                    out.append(sp(SY["str"], part))
            out.append(sp(SY["str"], "`"))
        elif t.startswith('"'):
            out.append(sp(SY["str"], t))
        elif re.match(r"\d", t):
            out.append(sp(SY["num"], t))
        elif t in KW:
            out.append(sp(SY["kw"], t))
        elif t in CTL:
            out.append(sp(SY["ctl"], t))
        elif t in ("true", "false", "undefined", "null"):
            out.append(sp(SY["bool"], t))
        elif t == "console":
            out.append(sp(SY["var"], t))
        elif re.match(r"[A-Za-z_$]", t):
            out.append(sp(SY["fn"] if nxt == "(" else SY["var"], t))
        else:
            out.append(sp(SY["txt"], t))
    return "".join(out)


def PYSYN(line):
    """One Python line, same palette (VS Code Dark Modern)."""
    out, toks = [], re.findall(r'(#.*$|f?"(?:[^"\\]|\\.)*"|\d+|[A-Za-z_][\w]*|\s+|.)', line)
    for k, t in enumerate(toks):
        nxt = next((u for u in toks[k + 1:] if not u.isspace()), "")
        if t.startswith("#"):
            out.append(sp(SY["com"], t))
        elif t.startswith('f"'):
            out.append(sp(SY["kw"], "f"))
            for part in re.split(r"(\{[^}]*\})", t[1:]):
                if part.startswith("{"):
                    out.append(sp(SY["kw"], "{") + sp(SY["var"], part[1:-1]) + sp(SY["kw"], "}"))
                elif part:
                    out.append(sp(SY["str"], part))
        elif t.startswith('"'):
            out.append(sp(SY["str"], t))
        elif re.match(r"\d", t):
            out.append(sp(SY["num"], t))
        elif t in ("def", "lambda", "global"):
            out.append(sp(SY["kw"], t))
        elif t in ("return", "for", "in", "if", "else"):
            out.append(sp(SY["ctl"], t))
        elif t == "None":
            out.append(sp(SY["kw"], t))
        elif re.match(r"[A-Za-z_]", t):
            out.append(sp(SY["fn"] if nxt == "(" else SY["var"], t))
        else:
            out.append(sp(SY["txt"], t))
    return "".join(out)


def sample(name):
    return open(os.path.join(HERE, "samples", name + ".js")).read().rstrip("\n").split("\n")


class Ed:
    """An editor box; remembers its geometry so overlays can be placed on line i, column c."""
    def __init__(self, left, top, w, lines, fname="main.js", fs=30, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", py=False, line_attrs=None, nums=None, raw=None):
        self.left, self.top, self.w, self.lines, self.fs, self.lh = left, top, w, lines, fs, lh
        self.nums = nums
        n = max(nums) if nums else len(lines)
        self.gut = int(fs * 0.6 * len(str(n)) + 44)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder, self.py = tid, attrs, fname, folder, py
        self.line_attrs = line_attrs or {}
        self.raw = raw or {}

    def ly(self, i):
        return self.top + ED_TABH + ED_PAD + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, prefix):
        """x where the text prefix (start of line i) ends."""
        return self.left + self.gut + tw(prefix, self.fs)

    def span(self, i, start, word):
        """(x, y, w, h) of word that begins after the text start on line i."""
        x = self.cx(i, start)
        return (x - 4, self.ly(i) + 4, tw(word, self.fs) + 8, self.fs * self.lh - 8)

    def band(self, i, n=1):
        return (self.left + self.gut - 8, self.ly(i), self.w - self.gut - 4, n * self.fs * self.lh)

    def box(self):
        return (self.left, self.top + ED_TABH, self.w, self.h - ED_TABH)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lh = self.fs * self.lh
        rows = []
        for k, l in enumerate(self.lines):
            if k in self.raw:
                c = self.raw[k]
            else:
                c = (PYSYN(l) if self.py else jsyn(l)) if l else "&#160;"
            rows.append(f'<div{self.line_attrs.get(k, "")} style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;box-sizing:border-box;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.nums[k] if self.nums else k + 1))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{SY['txt']}", c) + '</div>')
        icon = (p(f"font-family:{SANS};font-size:22px;font-weight:700;color:#3572A5", "py") if self.py
                else p(f"font-family:{SANS};font-size:22px;font-weight:900;color:#E8C53A", "JS"))
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + icon + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left:.0f}px;top:{self.top:.0f}px;width:{self.w:.0f}px;height:{self.h:.0f}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


def lsp(order, ed, i, n=1, bar=BL):
    """Line spotlight on editor lines i..i+n-1."""
    x, y, w, h = ed.box()
    return lspot(order, x, y, w, h, ed.ly(i), n * ed.fs * ed.lh, bg=ED_BG, bar=bar)


def runl(order, ed, i, n=1):
    x, y, w, h = ed.band(i, n)
    return run(order, x, y, w, h)


def hl(ed, i, kind, order=None, n=1, word=None):
    """Tints line i: run green, skip gray, err red, mark blue, note orange. word: a short tag at the right end."""
    col = {"run": "#2EA043", "skip": "#8B949E", "err": "#F85149", "mark": "#4C8DFF", "note": "#E3A008"}[kind]
    x, y, w, h = ed.band(i, n)
    out = [tint(order, x, y, w, h, col, 0.28)]
    if word:
        out.append(p(f"position:absolute;left:{x + w - 20 - sw(word, 22):.0f}px;top:{y + (h - 32) / 2:.0f}px;font-family:{SANS};font-size:22px;font-weight:700;line-height:32px;color:{col}", e(word), fade(order) if order else ""))
    return "".join(out)


# ---------- VS Code terminal (66's setup: `node main.js`, real Node.js output with its terminal colors) ----------
CN = {"bg": "#181818", "tab": "#181818", "line": "#2B2B2B", "blue": "#0078D4", "txt": "#CCCCCC", "num": "#E5C07B",
      "dim": "#7F848E", "fn": "#3FB6D6", "str": "#98C379", "red": "#F14C4C", "mag": "#C678DD", "err": "#F48771",
      "prompt": "#8B949E", "cmd": "#E6EDF3"}
CN_TABH = 48


def r_blank(t):
    return not t.strip()


def term_rows(lines):
    """Node lines -> rows: one row per stdout line, one row per uncaught error (stderr block).
    An error keeps the lines up to its message (file:line, code, ^, message); the stack ("    at ...") and the
    "Node.js v22" line are left out. For an error thrown inside Node itself, the stack line in main.js is kept."""
    rows, i = [], 0
    while i < len(lines):
        l = lines[i]
        if l["stream"] == "out":
            rows.append({"type": "log", "segs": l["segs"], "ms": l["ms"]})
            i += 1
            continue
        block = []
        while i < len(lines) and lines[i]["stream"] == "err":
            block.append(lines[i]["segs"])
            i += 1
        text = lambda s: "".join(t for t, _ in s)
        keep = []
        for s in block:
            if text(s).startswith("    at "):
                break
            keep.append(s)
        while keep and not text(keep[-1]).strip():
            keep.pop()
        if text(block[0]).startswith("node:internal"):
            keep += [s for s in block if "main.js" in text(s) and text(s).startswith("    at ")][:1]
        rows.append({"type": "error", "lines": keep})
    return rows


CON = {k: term_rows(v) for k, v in CON.items()}


class Con:
    """A VS Code terminal panel: `$ node main.js` and the rows of tools/out/console.json (real Node.js output)."""
    def __init__(self, left, top, w, h, rows, fs=28, tid="con", attrs="", src=True, gap=None):
        self.left, self.top, self.w, self.rows, self.fs, self.tid, self.attrs = left, top, w, rows, fs, tid, attrs
        self.lh = fs * 1.4
        self.compact = True
        self.cmdh = self.lh + 12
        self.avail = w - 48
        self.rowh = []
        for r in rows:
            n = sum(self.wraps(s) for s in self.lines(r))
            self.rowh.append(n * self.lh + (8 if r["type"] == "log" else 14))
        self.h = h or (CN_TABH + 10 + self.cmdh + sum(self.rowh) + 20)

    @staticmethod
    def lines(r):
        return [r["segs"]] if r["type"] == "log" else r["lines"]

    @staticmethod
    def text(r):
        return "\n".join("".join(t for t, _ in s) for s in Con.lines(r))

    def wraps(self, s):
        t = "".join(x for x, _ in s)
        if r_blank(t) and s is not None and self.compact:
            return 0.5
        return max(1, -(-int(tw(t, self.fs)) // int(self.avail)))

    def ry(self, k):
        return self.top + CN_TABH + 10 + self.cmdh + sum(self.rowh[:k])

    def rcy(self, k):
        return self.ry(k) + self.rowh[k] / 2

    def rbox(self, k):
        return (self.left + 8, self.ry(k), self.w - 16, self.rowh[k])

    def seg_html(self, s, err=False):
        t = "".join(x for x, _ in s)
        if err and re.match(r"^[A-Za-z]*Error\b", t):
            return f'<span style="color:{CN["err"]}">{e(t)}</span>'
        return "".join(f'<span style="color:{CN[k] if k in CN else CN["txt"]}">{e(x)}</span>' for x, k in s)

    def html(self, orders=None):
        """orders: list of build orders, one per row (None = shown at once)."""
        idt = f' id="{self.tid}"' if self.tid else ""
        names = ("PROBLEMS", "OUTPUT", "DEBUG CONSOLE", "TERMINAL", "PORTS") if self.w >= 900 else ("PROBLEMS", "OUTPUT", "TERMINAL") if self.w >= 560 else ("TERMINAL",)
        tabs = "".join(p(f"font-family:{SANS};font-size:16px;letter-spacing:0.5px;{'color:#E7E7E7;border-bottom:2px solid ' + CN['blue'] if t == 'TERMINAL' else 'color:#9D9D9D;border-bottom:2px solid transparent'};height:{CN_TABH - 12}px;line-height:{CN_TABH - 12}px;margin-top:6px", t)
                       for t in names)
        bar = f'<div style="position:absolute;left:0;top:0;width:{self.w}px;height:{CN_TABH}px;background:{CN["tab"]};border-bottom:1px solid {CN["line"]};display:flex;flex-direction:row;gap:26px;padding:0 24px;box-sizing:border-box">{tabs}</div>'
        cmd = p(f"position:absolute;left:24px;top:{CN_TABH + 10 + 6}px;font-family:{MONO};font-size:{self.fs}px;line-height:1.4;white-space:pre;color:{CN['cmd']}",
                f'<span style="color:{CN["prompt"]}">$</span> node main.js')
        rows = []
        for k, r in enumerate(self.rows):
            at = rise(orders[k]) if orders and orders[k] is not None else ""
            y = self.ry(k) - self.top
            h = self.rowh[k]
            err = r["type"] == "error"
            body = "".join(f'<span style="display:block;height:{self.lh / 2:.1f}px"></span>' if r_blank("".join(x for x, _ in s)) else f'<span style="display:block">{self.seg_html(s, err) or "&nbsp;"}</span>' for s in self.lines(r))
            wrap = f"width:{self.avail:.0f}px;white-space:pre-wrap;overflow-wrap:anywhere" if err else "white-space:pre"
            text = p(f"position:absolute;left:24px;top:{4 if not err else 7}px;{wrap};font-family:{MONO};font-size:{self.fs}px;line-height:1.4;color:{CN['txt']}", body)
            rid = f' id="{self.tid}-r{k}"'
            rows.append(f'<div{rid}{at} style="position:absolute;left:0;top:{y:.0f}px;width:{self.w}px;height:{h:.0f}px">{text}</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left:.0f}px;top:{self.top:.0f}px;width:{self.w:.0f}px;height:{self.h:.0f}px;background:{CN["bg"]};border-radius:14px;overflow:hidden;box-shadow:0 2px 0 #0D0D0D, 0 18px 40px rgba(29,35,48,0.18)">'
                + bar + cmd + "".join(rows) + '</div>')


def under(ed, gap=32):
    return ed.top + ed.h + gap


# ---------- Python panel (teal accent, real python3 output) ----------
def pypanel(left, top, w, code, out, fs=26, title="파이썬 (19, 20)", tid=None, attrs="", outc=None, h=None):
    """A light panel: the Python code on a dark strip and its real output below."""
    lh = fs * 1.5
    ed = Ed(left, top + 48, w, code, fname="main.py", fs=fs, py=True, folder="practice")
    oh = len(out) * fs * 1.4 + 28
    total = h or (48 + ed.h + 14 + oh)
    idt = f' id="{tid}"' if tid else ""
    o = [f'<div{idt}{attrs}>', label(left, top, e(title), TEAL, size=26)]
    o.append(ed.html())
    oy = top + 48 + ed.h + 14
    o.append(rect(left, oy, w, oh, "#FFFFFF", border=(2, "#CFE6E8"), r=12))
    for k, l in enumerate(out):
        c = outc[k] if outc else INK
        o.append(p(f"position:absolute;left:{left + 22}px;top:{oy + 14 + k * fs * 1.4:.0f}px;width:{w - 44}px;font-family:{MONO};font-size:{fs}px;line-height:1.4;color:{c};white-space:pre", e(l)))
    o.append('</div>')
    return "\n".join(o), ed, oy


# =====================================================================================
# cover
o = [sec("cover", bg="#1D2330").replace(f"color:{INK}", "color:#F6F5F1").replace("padding:96px;display:flex;flex-direction:column", "padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px"),
     p("font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px", "풀스택 AI/AX 엔지니어 · 69"),
     f'<h1 id="cov-h1" data-build-in="slam order 1" style="font-size:84px;font-weight:900;line-height:1.14;color:#F6F5F1">JS 함수로<br>한 번 쓰고 여러 번 부르기</h1>',
     p("font-size:38px;line-height:1.45;color:#BFC6D4", "function, 화살표 함수, return, 호이스팅<br>함수를 값처럼 넘기는 법까지 봐요")]
CV = ["const total = (price, qty) =>", "  price * qty;", "", "total(4500, 2);"]
cv = Ed(1150, 300, 660, CV, fs=30, tid="cov-ed")
o.append(cv.html())
o.append(chip(1150, 640, "9000", "#1D2330", "#F2C94C", fs=40, attrs=rise(2), tid="cov-out"))
o.append(p(f"position:absolute;left:1330px;top:654px;font-family:{SANS};font-size:28px;font-weight:700;color:#BFC6D4", "← 돌려받은 값", rise(2)))
o.append(shine(3, "cov-out"))
W("cover", o, "함수는 한 번 써 두고 이름으로 여러 번 부르는 코드 묶음이에요. 파이썬 19, 20에서 def로 함수를 만들었어요. 오늘은 같은 일을 자바스크립트로 해요. 쓰는 모양이 세 가지라서 하나씩 비교해요. 끝에서는 함수를 다른 함수에 값처럼 넘기는 법을 봐요. 70의 배열 메서드와 뒤에서 배울 버튼 클릭이 모두 이 방법을 써요.")

# =====================================================================================
# setup
o = [sec("setup")] + head("준비", "66에서 만든 js-basics 폴더의 main.js에 써요")
TREE = [("js-basics/", BL, 0), ("main.js", OR, 1)]
o.append(rect(96, 220, 700, 250, CARD, border=(2, LINE), r=18))
for k, (nm, c, ind) in enumerate(TREE):
    o.append(label(140 + ind * 60, 256 + k * 96, e(nm), c, size=40, mono=True, attrs=rise(1 + k)))
o.append(tag(440, 375, "오늘 고치는 파일", OR, order=2, size=28))
o.append(rect(96, 510, 700, 390, CARD, border=(2, LINE), r=18))
o.append(label(140, 546, "터미널 열기", INK, size=30))
o.append(label(140, 604, "메뉴 Terminal > New Terminal", SUB, size=26, weight=500))
o.append(label(140, 676, "Windows", SUB, size=24, weight=500))
o.append(keys(3, 300, 660, "Ctrl+`"))
o.append(label(140, 776, "Mac", SUB, size=24, weight=500))
o.append(keys(3, 300, 760, "control+`"))
# editor + terminal, the way VS Code shows them
ed = Ed(880, 220, 944, sample("min"), fs=26, tid="ed-setup")
o.append(ed.html())
con = Con(880, ed.top + ed.h + 24, 944, None, CON["min"], fs=26, tid="con-setup")
o.append(con.html([5, 5, 5, 5]))
o.append(box(4, con.left + 8, con.top + CN_TABH + 10, tw("$ node main.js", 26) + 32, con.cmdh, color="#F2C94C", width=4))
o.append(caption("저장한 뒤 터미널에서 node main.js를 쳐요. 위 화살표 키를 누르면 지난 명령이 다시 나와요."))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. 폴더 안에는 main.js 하나만 있어요. 오늘은 main.js 내용을 지우고 장마다 새 코드를 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽에 터미널을 열어요. 단축키는 Windows Ctrl+백틱, Mac control+백틱이에요. 저장하고 터미널에서 node main.js를 치면 결과가 바로 아래에 찍혀요. 코드를 고치면 저장하고 다시 쳐야 해요. 저장하면 Prettier가 모양을 맞춰요." + REAL)

# =====================================================================================
# why
o = [sec("why")] + head("왜 필요한가", "같은 계산을 세 번 붙여 넣으면 고칠 곳도 세 군데예요")
L = sample("why")
ed = Ed(96, 200, 1000, L, fs=34, tid="ed-why")
o.append(ed.html())
for k, i in enumerate((1, 5, 9)):
    x, y, w, h = ed.span(i, "const price1 = ", "4500 * 2")
    o.append(box(1 + k, x, y, w, h, color=OR, width=5))
con = Con(1150, 200, 674, None, CON["why"], fs=30, tid="con-why")
o.append(con.html())
o.append(rect(1150, 570, 674, 330, ORBG, r=18))
o.append(label(1190, 600, "새 규칙: 포장이면 500원 빼기", OR, size=32, attrs=rise(4)))
o.append(label(1190, 670, "세 줄을 모두 찾아서 고쳐야 해요.<br>한 곳이라도 빠뜨리면 그 주문만 값이 틀려요.", INK, size=28, w=600, attrs=rise(4), weight=500))
o.append(label(1190, 810, "메뉴가 30개라면?", RED, size=32, attrs=rise(5)))
o.append(caption("계산하는 방법을 한곳에 두고 이름으로 부르면 고칠 곳이 하나가 돼요.", order=6))
W("why", o, "주문마다 가격 곱하기 잔 수를 계산해서 찍는 코드예요. 세 주문이 모양이 똑같고 숫자만 달라요. 이제 포장이면 500원을 빼는 규칙이 생겼다고 해요. 세 군데를 다 찾아서 고쳐야 하고, 하나라도 빠뜨리면 그 주문만 금액이 틀려요. 메뉴가 늘면 고칠 곳도 같이 늘어요. 같은 일을 하는 코드는 한곳에 모아 이름을 붙이고, 필요할 때 이름으로 불러요. 그게 함수예요." + REAL)

# =====================================================================================
# big picture: order machine
o = [sec("big")] + head("큰 그림", "함수는 재료를 넣으면 결과를 돌려주는 주문 기계예요")
# inputs
o.append(chip(150, 420, "4500", OR, ORBG, fs=44, tid="in-a"))
o.append(chip(150, 540, "2", OR, ORBG, fs=44, tid="in-b"))
o.append(label(130, 330, "넣는 재료 (인자)", OR, size=30))
o.append(arrow_h(420, 520, 160, "#C9CED8", attrs=' data-build-in="wipe order 1"'))
# machine
o.append(rect(620, 300, 680, 440, BLBG, border=(4, BL), r=28))
o.append(label(660, 330, "function total(price, qty)", BL, size=34, mono=True))
o.append(chip(680, 420, "price", BL, "#FFFFFF", fs=36, tid="slot-a"))
o.append(chip(680, 520, "qty", BL, "#FFFFFF", fs=36, tid="slot-b"))
o.append(chip(902, 425, "4500", OR, ORBG, fs=32, attrs=fly(2, "in-a"), tid="m-a"))
o.append(chip(902, 525, "2", OR, ORBG, fs=32, attrs=fly(2, "in-b"), tid="m-b"))
o.append(label(680, 640, "return price * qty;", GR, size=34, mono=True, attrs=rise(3)))
o.append(arrow_h(1340, 520, 160, "#C9CED8", attrs=' data-build-in="wipe order 4"'))
o.append(chip(1540, 480, "9000", GR, GRBG, fs=56, attrs=rise(4), tid="out"))
o.append(label(1520, 330, "돌려받는 결과", GR, size=30))
# bottom strip: define once, call many
o.append(rect(96, 790, 1728, 130, CARD, border=(2, LINE), r=18))
o.append(label(140, 822, "한 번 만들기", BL, size=32))
o.append(label(370, 826, "function total(price, qty) { ... }", INK, size=30, mono=True))
o.append(label(1060, 822, "여러 번 부르기", OR, size=32, attrs=rise(5)))
o.append(label(1320, 826, "total(5000, 3)", INK, size=30, mono=True, attrs=rise(5)))
W("big", o, "함수를 주문 받는 기계로 생각해요. 위쪽 구멍에 재료를 넣으면 기계가 정해 둔 방법대로 만들어서 결과를 돌려줘요. 4500과 2를 넣으면 price와 qty 칸에 들어가고, 곱한 9000이 나와요. 기계는 한 번만 만들고, 재료만 바꿔서 몇 번이고 불러요. 넣는 재료를 인자, 받는 칸을 매개변수, 돌려주는 값을 return이라고 불러요. 파이썬 19에서 본 그림과 같아요.")

# =====================================================================================
# smallest
o = [sec("smallest")] + head("가장 작은 예제", "function으로 만들고, 이름 뒤에 ()를 붙여 불러요")
L = sample("min")
ed = Ed(96, 200, 1000, L, fs=36, tid="ed-min")
o.append(ed.html())
o.append(tint(None, *ed.band(0, 4), "#4C8DFF", 0.16))
o.append(tag(ed.left + ed.w + 24, ed.cy(1) + 24, "만들기 (정의)", BL, size=30))
o.append(tag(ed.left + 420, ed.cy(5) + 27, "부르기 (호출) 두 번", OR, order=1, size=30))
o.append(tint(1, *ed.band(5, 2), "#E3A008", 0.25))
con = Con(1150, 470, 674, None, CON["min"], fs=28, tid="con-min")
o.append(con.html([2, 2, 3, 3]))
o.append(lsp(2, ed, 5, bar=OR))
o.append(lsp(3, ed, 6, bar=OR))
o.append(lspot_off(4))
o.append(caption("정의만 하면 아무것도 안 나와요. 불러야 중괄호 안의 줄이 실행돼요.", order=4))
W("smallest", o, "function 다음에 이름, 괄호, 중괄호를 쓰면 함수를 만든 거예요. 이 단계에서는 아무것도 실행되지 않아요. 6번 줄에서 sayHello 뒤에 괄호를 붙여 부르면 그때 중괄호 안의 두 줄이 실행돼요. 두 번 불렀으니 두 줄이 두 번 찍혀요. 파이썬의 def sayHello(): 와 같은 일이에요. 파이썬은 들여쓰기로 범위를 정했고 자바스크립트는 중괄호로 정해요." + REAL)

# =====================================================================================
# anatomy
o = [sec("anatomy")] + head("함수의 생김새", "함수는 이름, 매개변수, 본문, return 네 부분이에요")
L = sample("anatomy")
ed = Ed(96, 260, 1100, L, fs=44, tid="ed-ana")
o.append(ed.html())
parts = [("function", "function ", BL, "만든다는 표시", 0, ""),
         ("total", "total", BL, "함수 이름", 0, "function "),
         ("(price, qty)", "(price, qty)", OR, "매개변수: 받는 칸", 0, "function total"),
         ("return", "return", GR, "결과를 돌려줘요", 1, "  ")]
for k, (_, word, c, txt, i, pre) in enumerate(parts):
    x, y, w, h = ed.span(i, pre, word.strip())
    o.append(f'<div data-build-in="fade order {k + 1}" data-group="ana" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:8px;outline:4px solid {c};outline-offset:-1px"></div>')
lab_y = [206, 206, 206, 720]
lab_x = [ed.cx(0, ""), ed.cx(0, "function "), ed.cx(0, "function total"), ed.cx(1, "  ")]
for k, (_, word, c, txt, i, pre) in enumerate(parts):
    if k < 3:
        o.append(label(lab_x[k] + (0 if k != 1 else 6), 210, e(txt), c, size=26, attrs=f' data-build-in="rise order {k + 1}"'))
o.append(label(lab_x[3], ed.top + ed.h + 20, "결과를 돌려줘요", GR, size=28, attrs=rise(4)))
x, y, w, h = ed.band(0, 3)
o.append(f'<div data-build-in="fade order 5" style="position:absolute;left:{ed.left + ed.w + 24}px;top:{ed.ly(0) + 20:.0f}px;width:18px;height:{ed.ly(2) - ed.ly(0) + 20:.0f}px;border:4px solid {PUR};border-left:none;border-radius:0 14px 14px 0"></div>')
o.append(label(ed.left + ed.w + 60, ed.cy(1) - 22, "본문 { }", PUR, size=32, attrs=rise(5)))
o.append(rect(96, 790, 1728, 120, CARD, border=(2, LINE), r=18, attrs=rise(6)))
o.append(label(136, 826, "부를 때", OR, size=30, attrs=rise(6)))
o.append(label(330, 820, 'total(<span style="color:#B26A00">4500</span>, <span style="color:#B26A00">2</span>)', INK, size=38, mono=True, attrs=rise(6)))
o.append(label(760, 830, "괄호 안에 넣는 값 4500, 2를 인자라고 해요", SUB, size=28, attrs=rise(6), weight=500))
W("anatomy", o, "함수 하나를 네 부분으로 나눠 봐요. function은 지금부터 함수를 만든다는 표시예요. 그다음이 함수 이름 total이에요. 괄호 안 price, qty는 매개변수라서 부를 때 넣은 값을 받는 칸이에요. 중괄호가 본문이고, return이 결과를 돌려줘요. 부를 때 괄호에 넣는 4500, 2는 인자라고 해요. 이름은 동사로 시작하는 낙타 모양(camelCase)으로 지어요. 예를 들어 makeCoffee, getTotal처럼요.")

# =====================================================================================
# flow (run bars)
o = [sec("flow")] + head("매개변수와 return", "부르면 함수 안으로 들어갔다가 끝나면 부른 자리로 돌아와요", ) if False else [sec("flow")] + head("실행 순서", "부르면 함수 안으로 들어갔다가 부른 자리로 돌아와요")
L = sample("flow")
ed = Ed(96, 200, 1060, L, fs=36, tid="ed-flow")
o.append(ed.html())
steps = [0, 6, 3, 7]
con = Con(1210, 200, 614, None, CON["flow"], fs=30, tid="con-flow")
o.append(con.html([1, None, 3, 4]))
# row 1 (index1) is "2. 커피를..." at step 3 ; fix ordering
o[-1] = con.html([1, 3, 4])
o.append(runl(1, ed, 0))
o.append(runl(2, ed, 6))
o.append(runl(3, ed, 3))
o.append(runl(4, ed, 7))
o.append(run_off(5))
# run-order badges on the right of the editor, jump arcs between them
BX = 1000
for k, i in enumerate((0, 6, 3, 7)):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{BX - 24}px;top:{ed.cy(i) - 24:.0f}px;width:48px;height:48px;border-radius:24px;background:{OR if k < 3 else GR};color:#fff;font-family:{SANS};font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center"><p style="margin:0">{k + 1}</p></div>')
o.append(f'<svg data-build-in="draw order 3" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible"><g fill="none" stroke="{OR}" stroke-width="5" stroke-linecap="round">'
         f'<path d="M{BX - 30},{ed.cy(6)} C{BX - 90},{ed.cy(6)} {BX - 90},{ed.cy(3) + 10} {BX - 30},{ed.cy(3) + 10}"/>'
         f'<path d="M{BX - 44},{ed.cy(3) + 2} L{BX - 30},{ed.cy(3) + 10} L{BX - 44},{ed.cy(3) + 22}"/></g></svg>')
o.append(f'<svg data-build-in="draw order 4" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible"><g fill="none" stroke="{GR}" stroke-width="5" stroke-linecap="round" stroke-dasharray="10 12">'
         f'<path d="M{BX + 30},{ed.cy(3)} C{BX + 100},{ed.cy(3)} {BX + 100},{ed.cy(7)} {BX + 30},{ed.cy(7)}"/></g></svg>')
ly = ed.top + ed.h + 36
o.append(label(96, ly, "주황 화살표: 7번 줄에서 불러서 함수 안 4번 줄로 들어가요", OR, size=26, attrs=fade(3)))
o.append(label(96, ly + 50, "초록 점선: 함수가 끝나면 부른 자리 다음인 8번 줄로 돌아와요", GR, size=26, attrs=fade(4)))
o.append(rect(1210, 640, 614, 260, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1250, 670, "실행 순서", INK, size=30, attrs=rise(5)))
o.append(label(1250, 730, "1번 줄, 7번 줄, 4번 줄, 8번 줄", OR, size=30, attrs=rise(5)))
o.append(label(1250, 790, "3~5번 줄의 정의는 건너뛰고<br>부를 때 실행해요.", SUB, size=26, w=540, attrs=rise(5), weight=500))
W("flow", o, "코드는 위에서 아래로 실행돼요. 1번 줄이 먼저 찍혀요. 3번부터 5번 줄은 함수를 만들기만 하고 지나가요. 7번 줄에서 makeCoffee를 부르면 실행이 함수 안의 4번 줄로 들어가요. 함수 끝인 중괄호를 만나면 부른 자리로 돌아와서 8번 줄을 실행해요. 그래서 출력 순서가 1, 2, 3이에요. 파이썬과 순서가 똑같아요." + REAL)

# =====================================================================================
# params (same-color pairs + fly)
o = [sec("params")] + head("매개변수와 인자", "부를 때 넣은 값이 순서대로 매개변수 칸에 들어가요")
L = sample("params")
ed = Ed(96, 200, 1100, L, fs=34, tid="ed-par")
o.append(ed.html())
# arguments on line 4 (index 4): order("아메리카노", 2);
ax, ay, aw, ah = ed.span(4, 'order(', '"아메리카노"')
bx, by, bw, bh = ed.span(4, 'order("아메리카노", ', '2')
o.append(f'<div id="arg1" style="position:absolute;left:{ax:.0f}px;top:{ay:.0f}px;width:{aw:.0f}px;height:{ah:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
o.append(f'<div id="arg2" style="position:absolute;left:{bx:.0f}px;top:{by:.0f}px;width:{bw:.0f}px;height:{bh:.0f}px;outline:4px solid {TEAL};outline-offset:-1px;border-radius:8px"></div>')
px_, py_, pw, ph = ed.span(0, 'function order(', 'menu')
qx, qy, qw, qh = ed.span(0, 'function order(menu, ', 'qty')
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{px_:.0f}px;top:{py_:.0f}px;width:{pw:.0f}px;height:{ph:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{qx:.0f}px;top:{qy:.0f}px;width:{qw:.0f}px;height:{qh:.0f}px;outline:4px solid {TEAL};outline-offset:-1px;border-radius:8px"></div>')
# slot boxes below editor
o.append(label(96, 640, "첫 번째 부르기에서 칸에 담긴 값", SUB, size=26))
o.append(rect(96, 690, 560, 120, CARD, border=(3, OR), r=16))
o.append(label(126, 724, "menu", OR, size=34, mono=True))
o.append(chip(296, 718, '"아메리카노"', OR, ORBG, fs=32, attrs=fly(2, "arg1")))
o.append(rect(696, 690, 400, 120, CARD, border=(3, TEAL), r=16))
o.append(label(726, 724, "qty", TEAL, size=34, mono=True))
o.append(chip(856, 718, "2", TEAL, TEALBG, fs=32, attrs=fly(2, "arg2")))
con = Con(1250, 200, 574, None, CON["params"], fs=30, tid="con-par")
o.append(con.html([3, 3]))
o.append(rect(1250, 520, 574, 380, CARD, border=(2, LINE), r=18, attrs=rise(4)))
o.append(label(1290, 550, "이름 정리", INK, size=30, attrs=rise(4)))
o.append(label(1290, 610, '<span style="color:#2459C9">매개변수</span>: 정의할 때 괄호 안 이름', INK, size=28, w=500, attrs=rise(4), weight=500))
o.append(label(1290, 700, '<span style="color:#B26A00">인자</span>: 부를 때 괄호 안 값', INK, size=28, w=500, attrs=rise(4), weight=500))
o.append(label(1290, 790, "짝은 이름이 아니라 순서로 맞춰요", SUB, size=26, w=500, attrs=rise(4), weight=500))
o.append(caption("문자열 안의 ${menu}는 66에서 배운 템플릿 문자열이에요.", order=5))
W("params", o, "order를 부를 때 넣은 두 값이 순서대로 menu와 qty에 들어가요. 첫 번째 값 아메리카노는 menu로, 두 번째 값 2는 qty로 가요. 이름이 아니라 순서로 짝이 정해져요. 두 번째 부르기에서는 라떼와 1이 같은 칸에 새로 들어가요. 정의할 때 괄호 안 이름을 매개변수, 부를 때 넣는 값을 인자라고 불러요. 출력의 문자열은 66에서 배운 템플릿 문자열이에요." + REAL)

# =====================================================================================
# count: too few / too many
o = [sec("count")] + head("인자 개수", "인자가 모자라면 오류 대신 undefined가 들어가요")
L = sample("count")
ed = Ed(96, 200, 960, L, fs=32, tid="ed-cnt")
o.append(ed.html())
con = Con(96, under(ed), 960, None, CON["count"], fs=30, tid="con-cnt")
o.append(con.html([1, 2]))
cx_ = con.left + 24 + tw("라떼 ", 30)
o.append(underline(1, cx_, cx_ + tw("undefined", 30), con.ry(0) + con.rowh[0] - 4, color="#F14C4C"))
o.append(tag(con.left + 20, con.top + con.h + 36, '두 번째 줄: 남는 인자 "포장"은 조용히 버려요', SUB, order=2, size=26, lead=""))
PYC = ["def order(menu, qty):", '    print(f"{menu} {qty}잔 주문")', "", 'order("라떼")']
pyh, _, _ = pypanel(1110, 200, 714, PYC, ["TypeError: order() missing 1 required", "positional argument: 'qty'"], fs=24, title="파이썬 19는 바로 오류", outc=[RED, RED], attrs=rise(3))
o.append(pyh)
o.append(caption("자바스크립트는 개수가 틀려도 멈추지 않아요. 결과가 이상하면 인자 개수부터 세어 봐요.", order=4))
W("count", o, "매개변수는 둘인데 인자를 하나만 넣었어요. 자바스크립트는 오류를 내지 않고 빈 칸에 undefined를 넣어요. 그래서 라떼 undefined잔이 찍혀요. 인자를 셋 넣으면 남는 포장은 조용히 버려요. 파이썬은 19에서 본 것처럼 인자가 모자라면 TypeError로 바로 멈췄어요. 자바스크립트는 멈추지 않으니 결과가 이상할 때 인자 개수를 먼저 확인해요." + REAL + PYREAL)

# =====================================================================================
# default
o = [sec("default")] + head("기본값", "매개변수에 = 값을 적으면 인자가 없을 때 그 값을 써요")
L = sample("default")
ed = Ed(96, 200, 1000, L, fs=34, tid="ed-def")
o.append(ed.html())
x, y, w, h = ed.span(0, "function order(menu, ", "qty = 1")
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;outline:4px solid {GR};outline-offset:-1px;border-radius:8px"></div>')
o.append(tag(ed.left + 486, ed.cy(3), "인자가 없으면 1", GR, order=1, size=26, lead="↑ "))
con = Con(96, under(ed), 1000, None, CON["default"], fs=30, tid="con-def")
o.append(con.html([2, 3]))
o.append(lsp(2, ed, 4, bar=GR))
o.append(lsp(3, ed, 5, bar=GR))
o.append(lspot_off(4))
o.append(rect(1150, 200, 674, 300, CARD, border=(2, LINE), r=18))
o.append(label(1190, 230, "qty 칸에 들어간 값", SUB, size=26))
o.append(p(f"position:absolute;left:1190px;top:300px;font-family:{MONO};font-size:72px;font-weight:700;color:{GR}", "3", ' id="qtyv" data-start="1"'))
o.append(text(3, "qtyv", "3"))
o.append(label(1300, 330, "order(\"라떼\") 이면 1<br>order(\"라떼\", 3) 이면 3", SUB, size=26, mono=False, weight=500))
PYC = ['def order(menu, qty=1):']
o.append(label(1150, 560, "파이썬 20과 같아요", TEAL, size=28, attrs=rise(4)))
o.append(Ed(1150, 610, 674, PYC, fname="main.py", fs=28, py=True, folder="practice", attrs=rise(4)).html())
o.append(label(1150, 760, "기본값이 있는 칸은 뒤에 둬요.<br>JS는 = 양옆을 띄어 써요(Prettier 모양).", SUB, size=26, w=674, attrs=rise(4), weight=500))
W("default", o, "매개변수 뒤에 등호와 값을 쓰면 기본값이 돼요. qty = 1은 인자가 없으면 1을 쓰라는 뜻이에요. 라떼만 넣으면 qty가 1이 되고, 3을 넣으면 넣은 3이 이겨요. 앞 장의 undefined가 이렇게 막혀요. 파이썬 20의 size=\"M\"과 같은 모양이에요. 기본값이 있는 매개변수는 뒤쪽에 둬요. 저장하면 Prettier가 등호 양옆을 띄어 써요." + REAL)

# =====================================================================================
# return
o = [sec("return")] + head("return", "return 뒤의 값이 부른 자리로 돌아와요")
L = sample("return")
ed = Ed(96, 200, 1060, L, fs=34, tid="ed-ret")
o.append(ed.html())
x, y, w, h = ed.span(1, "  return ", "price * qty")
o.append(f'<div id="retv" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;outline:4px solid {GR};outline-offset:-1px;border-radius:8px"></div>')
x1, y1, w1, h1 = ed.span(4, "const a = ", "total(4500, 2)")
x2, y2, w2, h2 = ed.span(5, "const b = ", "total(5000, 3)")
o.append(chip(x1 + w1 + 30, y1 - 2, "9000", GR, GRBG, fs=30, attrs=fly(1, "retv"), tid="va"))
o.append(chip(x2 + w2 + 30, y2 - 2, "15000", GR, GRBG, fs=30, attrs=fly(2, "retv"), tid="vb"))
o.append(tag(x1 + w1 + 170, y1 + h1 / 2, "a에 담겨요", GR, order=1, size=26))
o.append(tag(x2 + w2 + 190, y2 + h2 / 2, "b에 담겨요", GR, order=2, size=26))
con = Con(96, under(ed), 1060, None, CON["return"], fs=34, tid="con-ret")
o.append(con.html([3]))
o.append(p(f"position:absolute;left:1220px;top:240px;font-family:{SANS};font-size:28px;font-weight:700;color:{SUB}", "a + b"))
o.append(p(f"position:absolute;left:1220px;top:290px;font-family:{MONO};font-size:110px;font-weight:700;color:{GR}", "24000", COUNT(3)))
o.append(label(1220, 470, "돌려받은 값은 변수에 담아<br>더하고 비교하고 다시 넘겨요.", INK, size=30, w=600, weight=500, attrs=rise(4)))
o.append(caption("return이 없으면 결과를 밖에서 쓸 수 없어요. 다음 장에서 비교해요.", order=4, top=970))
W("return", o, "return은 값을 부른 자리로 돌려줘요. total(4500, 2)를 부르면 함수 안에서 계산한 9000이 그 자리로 돌아와서 a에 담겨요. 두 번째 부르기는 15000을 돌려줘서 b에 담겨요. 값이 돌아와야 a 더하기 b처럼 밖에서 계속 쓸 수 있어요. 파이썬 19의 return과 똑같아요." + REAL)

# =====================================================================================
# logret
o = [sec("logret")] + head("console.log와 return", "console.log는 화면에 찍기만 하고 값은 돌려주지 않아요")
L = sample("logret")
ed = Ed(96, 200, 1000, L, fs=30, tid="ed-lr")
o.append(ed.html())
o.append(hl(ed, 1, "note", order=None, word="찍기만"))
o.append(hl(ed, 5, "run", order=None, word="돌려줘요"))
con = Con(1150, 200, 674, None, CON["logret"], fs=30, tid="con-lr")
o.append(con.html([1, 2, 3]))
ux = con.left + 24 + tw("a: ", 30)
o.append(underline(2, ux, ux + tw("undefined", 30), con.ry(1) + con.rowh[1] - 4, color="#F14C4C"))
o.append(rect(1150, 540, 674, 360, CARD, border=(2, LINE), r=18, attrs=rise(4)))
o.append(label(1190, 570, "totalLog를 부른 자리", OR, size=28, attrs=rise(4)))
o.append(label(1190, 620, "9000은 화면에만 찍히고<br>a에는 undefined가 담겨요.", INK, size=28, w=600, weight=500, attrs=rise(4)))
o.append(label(1190, 740, "totalReturn을 부른 자리", GR, size=28, attrs=rise(4)))
o.append(label(1190, 790, "9000이 돌아와서 b에 담겨요.", INK, size=28, w=600, weight=500, attrs=rise(4)))
o.append(caption("계산한 값을 다시 쓸 거면 return, 확인만 할 거면 console.log예요.", order=5))
W("logret", o, "두 함수 모두 9000을 계산해요. totalLog는 console.log로 화면에 찍기만 해요. 그래서 a에는 아무것도 돌아오지 않고 undefined가 담겨요. totalReturn은 return으로 값을 돌려줘서 b에 9000이 담겨요. 터미널 첫 줄 9000은 totalLog 안에서 찍은 거예요. 파이썬 19에서 print와 return을 비교한 것과 같아요. 파이썬은 None, 자바스크립트는 undefined가 돌아와요." + REAL)

# =====================================================================================
# stop
o = [sec("stop")] + head("return에서 끝", "return을 만나면 아래 줄은 실행하지 않고 바로 돌아가요")
L = sample("stop")
ed = Ed(96, 200, 1100, L, fs=32, tid="ed-stop")
o.append(ed.html())
o.append(hl(ed, 2, "run", order=1, word="checkStock(0)"))
o.append(hl(ed, 4, "run", order=2, word="checkStock(5)"))
o.append(hl(ed, 5, "skip", order=3, word="안 와요"))
con = Con(1250, 200, 574, None, CON["stop"], fs=32, tid="con-stop")
o.append(con.html([1, 2]))
o.append(rect(1250, 470, 574, 430, CARD, border=(2, LINE), r=18, attrs=rise(4)))
o.append(label(1290, 500, "return이 하는 두 가지", INK, size=30, attrs=rise(4)))
o.append(label(1290, 570, "1. 값을 돌려줘요", GR, size=30, attrs=rise(4)))
o.append(label(1290, 630, "2. 함수를 그 자리에서 끝내요", GR, size=30, attrs=rise(4)))
o.append(label(1290, 720, "return이 없거나 return; 만 있으면<br>undefined가 돌아와요.", SUB, size=26, w=500, weight=500, attrs=rise(4)))
o.append(caption("=== 와 if는 67에서 배웠어요.", order=5))
W("stop", o, "return은 값을 돌려주는 동시에 함수를 끝내요. 재고가 0이면 3번 줄의 return이 품절을 돌려주고 그 자리에서 끝나요. 재고가 5면 if를 건너뛰고 5번 줄에서 주문 가능을 돌려줘요. 6번 줄은 어느 경우에도 실행되지 않아요. VS Code는 이런 줄을 흐리게 보여 줘요. return이 아예 없으면 undefined가 돌아와요. 파이썬 19에서 return을 만나면 바로 끝난다고 한 것과 같아요." + REAL)

# =====================================================================================
# expr
o = [sec("expr")] + head("함수 표현식", "함수를 만들어서 const 변수에 담을 수도 있어요")
L1 = sample("anatomy")[:3]
L2 = sample("expr")
e1 = Ed(96, 230, 860, L1, fs=32, tid="ed-ex1", fname="선언")
e2 = Ed(1000, 230, 824, L2[:3], fs=32, tid="ed-ex2", fname="표현식")
o.append(label(96, 190 - 10, "함수 선언 (지금까지)", BL, size=26))
o.append(label(1000, 190 - 10, "함수 표현식", OR, size=26))
o.append(e1.html())
o.append(e2.html())
x, y, w, h = e1.span(0, "function ", "total")
o.append(tint(1, x, y, w, h, BL, 0.35))
x, y, w, h = e2.span(0, "const ", "total")
o.append(tint(1, x, y, w, h, BL, 0.35))
x, y, w, h = e2.span(0, "const total = ", "function (price, qty)")
o.append(box(2, x, y, w, h, color=OR, width=4))
o.append(tag(1000, e2.top + e2.h + 40, "이름 없는 함수를 total에 담아요", OR, order=2, size=26, lead="↑ "))
x, y, w, h = e2.span(2, "", "};")
o.append(box(3, x, y, w, h, color=OR, width=4))
o.append(tag(x + w + 40, y + h / 2, "변수에 담는 문장이라 ; 이 붙어요", OR, order=3, size=26))
con = Con(96, 640, 1728, None, CON["expr"], fs=32, tid="con-ex")
o.append(label(96, 584, "부르는 법은 같아요: console.log(total(4500, 2));", SUB, size=26, attrs=rise(4)))
o.append(con.html([4]))
o.append(caption("저장하면 Prettier가 function 뒤에 한 칸을 띄어 function (price, qty)로 맞춰요.", order=5))
W("expr", o, "함수를 만드는 두 번째 방법이에요. function 뒤에 이름을 쓰지 않고 함수를 만들어서 const 변수에 담아요. 이걸 함수 표현식이라고 해요. 이름은 변수 이름 total이 대신해요. 변수에 값을 담는 문장이라서 끝에 세미콜론이 붙어요. 부르는 법은 total(4500, 2)로 똑같아요. 함수를 변수에 담을 수 있다는 건 함수도 숫자나 문자열처럼 값이라는 뜻이에요. 5파트에서 다시 봐요." + REAL)

# =====================================================================================
# arrow
o = [sec("arrow")] + head("화살표 함수", "function 대신 => 를 쓰면 화살표 함수예요")
L = sample("arrow")
ed = Ed(96, 200, 1100, L, fs=32, tid="ed-arr")
o.append(ed.html())
x, y, w, h = ed.span(0, "const total = (price, qty) ", "=>")
o.append(box(1, x, y, w, h, color=OR, width=4))
o.append(tag(ed.left + ed.w + 20, ed.cy(0), "=> 뒤에 본문", OR, order=1, size=28))
o.append(lsp(2, ed, 4, bar=GR))
x, y, w, h = ed.span(4, "const total2 = (price, qty) => ", "price * qty")
o.append(tint(3, x, y, w, h, GR, 0.35))
o.append(tag(ed.left + ed.w + 20, ed.cy(4), "한 줄이면 { }와 return 생략", GR, order=3, size=28, w=440))
o.append(lspot_off(4))
con = Con(96, under(ed), 1100, None, CON["arrow"], fs=30, tid="con-arr")
o.append(con.html([4, 4]))
o.append(rect(1250, 560, 574, 340, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1290, 590, "중괄호를 쓰면", INK, size=28, attrs=rise(5)))
o.append(label(1290, 640, "return을 꼭 적어요", RED, size=30, attrs=rise(5)))
o.append(label(1290, 730, "중괄호 없이 한 줄이면", INK, size=28, attrs=rise(5)))
o.append(label(1290, 780, "그 식의 값이 돌아와요", GR, size=30, attrs=rise(5)))
o.append(caption("매개변수가 하나면 괄호를 빼도 되지만, 저장하면 Prettier가 (n) => n * 2처럼 괄호를 붙여요.", order=6))
W("arrow", o, "세 번째 방법은 화살표 함수예요. function을 빼고 괄호와 중괄호 사이에 등호와 꺾쇠로 된 화살표를 써요. 1번 줄은 중괄호가 있어서 return을 직접 적었어요. 5번 줄처럼 본문이 식 하나면 중괄호와 return을 함께 빼요. 그러면 화살표 뒤의 식 값이 그대로 돌아와요. 두 줄 모두 9000이 나와요. 중괄호를 쓰면서 return을 빼먹는 실수는 오류 파트에서 다시 봐요. 매개변수가 하나면 괄호를 빼고 n => n * 2처럼 쓸 수도 있고 남의 코드에서 자주 보여요. 하지만 저장할 때 Prettier가 괄호를 다시 붙여서 수업 코드는 늘 (n) => n * 2로 적어요." + REAL)

# =====================================================================================
# shorten (morph through 4 stages)
o = [sec("shorten")] + head("화살표 함수", "같은 함수를 네 단계로 줄여 써요")
STAGES = [["function total(price, qty) {", "  return price * qty;", "}"],
          ["const total = function (price, qty) {", "  return price * qty;", "};"],
          ["const total = (price, qty) => {", "  return price * qty;", "};"],
          ["const total = (price, qty) => price * qty;"]]
TL = ["1  함수 선언", "2  함수 표현식", "3  화살표 함수", "4  한 줄 화살표 함수"]
for k, (st, t) in enumerate(zip(STAGES, TL)):
    y = 200 + k * 180
    attrs = "" if k == 0 else rise(k)
    o.append(label(96, y + (40 if k < 3 else 22), e(t), [BL, OR, MAG, GR][k], size=30, attrs=attrs))
    code = "<br>".join(jsyn(l) for l in st)
    o.append(f'<div{attrs} style="position:absolute;left:480px;top:{y}px;width:1100px;padding:18px 30px;box-sizing:border-box;background:{ED_BG};border-radius:14px"><p style="font-family:{MONO};font-size:{30 if k < 3 else 34}px;line-height:1.45;white-space:pre;color:#CCCCCC">{code}</p></div>')
o.append(tag(1600, 200 + 3 * 180 + 40, "가장 짧아요", GR, order=3, size=28))
o.append(caption("네 줄 모두 total(4500, 2)에 9000을 돌려줘요. 모양만 다르고 하는 일은 같아요.", order=4))
W("shorten", o, "같은 함수를 단계별로 줄여 봐요. 1단계는 함수 선언이에요. 2단계는 이름을 const 변수로 옮긴 함수 표현식이에요. 3단계는 function을 지우고 화살표를 넣은 화살표 함수예요. 4단계는 본문이 return 한 줄뿐이라서 중괄호와 return을 지운 한 줄 화살표 함수예요. 네 함수에 4500과 2를 넣으면 모두 9000이 돌아와요. 남이 쓴 코드에서 네 모양을 다 만나니 같은 함수로 읽을 수 있으면 돼요.")

# =====================================================================================
# hoist
o = [sec("hoist")] + head("호이스팅 1", "함수 선언은 위에서 불러도 되고, const 함수는 안 돼요")
L = sample("hoist")
ed = Ed(96, 200, 1060, L, fs=26, tid="ed-ho")
o.append(ed.html())
o.append(hl(ed, 0, "run", order=1, word="add1은 3"))
o.append(hl(ed, 1, "err", order=2, word="add2는 오류"))
o.append(tint(1, *ed.band(3, 3), "#4C8DFF", 0.16))
o.append(tint(2, *ed.band(7, 1), "#E3A008", 0.22))
con = Con(96, under(ed), 1060, None, CON["hoist"], fs=24, tid="con-ho")
o.append(con.html([1, 2]))
o.append(rect(1210, 200, 614, 700, CARD, border=(2, LINE), r=18, attrs=rise(3)))
o.append(label(1250, 230, "어느 모양을 쓸까", INK, size=32, attrs=rise(3)))
rows = [("함수 선언", "파일 어디서든 불러요", BL), ("함수 표현식", "담은 줄 아래에서만", OR), ("화살표 함수", "담은 줄 아래에서만", MAG)]
for k, (a, b, c) in enumerate(rows):
    o.append(label(1250, 310 + k * 110, e(a), c, size=30, attrs=rise(3)))
    o.append(label(1250, 356 + k * 110, e(b), SUB, size=26, attrs=rise(3), weight=500))
o.append(label(1250, 660, "수업에서는 이름 있는 큰 함수는 선언으로, 짧은 계산과 넘겨줄 함수는 화살표로 써요.", INK, size=26, w=540, weight=500, attrs=rise(4)))
W("hoist", o, "함수 선언으로 만든 add1은 정의가 아래에 있어도 1번 줄에서 불러져요. 자바스크립트가 실행 전에 선언을 먼저 훑어 두기 때문이에요. const에 담은 add2는 8번 줄에 와야 생겨서, 2번 줄에서 부르면 초기화 전에 쓸 수 없다는 ReferenceError가 나요. 오류가 나면 그 아래 줄은 실행되지 않아요. 다음 장에서 왜 이런 차이가 나는지 봐요. 수업에서는 이름 있는 큰 함수는 선언으로, 짧은 계산이나 다른 함수에 넘길 함수는 화살표로 써요." + REAL + ERRCUT)

# =====================================================================================
# hoist-how: names are written down before the run
o = [sec("hoist-how")] + head("호이스팅 2", "실행하기 전에 자바스크립트가 이름부터 훑어 둬요")
L = sample("hoist-how")
ed = Ed(96, 200, 900, L, fs=30, tid="ed-hh")
o.append(ed.html())
ax_, ay_, aw_, ah_ = ed.span(3, "function ", "menu")
bx_, by_, bw_, bh_ = ed.span(7, "var ", "a")
o.append(f'<div id="hh-menu" style="position:absolute;left:{ax_:.0f}px;top:{ay_:.0f}px;width:{aw_:.0f}px;height:{ah_:.0f}px"></div>')
o.append(f'<div id="hh-a" style="position:absolute;left:{bx_:.0f}px;top:{by_:.0f}px;width:{bw_:.0f}px;height:{bh_:.0f}px"></div>')
o.append(tint(1, *ed.band(3, 3), "#4C8DFF", 0.2))
o.append(tint(1, *ed.band(7, 1), "#E3A008", 0.25))
con = Con(96, under(ed), 900, None, CON["hoist-how"], fs=28, tid="con-hh")
o.append(con.html([4, 5]))
o.append(runl(4, ed, 0))
o.append(runl(5, ed, 1))
o.append(run_off(6))
# the notepad on the right
PX, PW = 1060, 764
o.append(label(PX, 200, "1단계  실행 전에 훑어서 적어 둬요", BL, size=32, attrs=rise(1)))
o.append(label(PX + 40, 276, "이름", SUB, size=24, attrs=rise(1), weight=500))
o.append(label(PX + 270, 276, "적혀 있는 것", SUB, size=24, attrs=rise(1), weight=500))
for k, (nm, val, c, bg, src) in enumerate([("menu", "function menu() { … }", BL, BLBG, "hh-menu"), ("a", "undefined", OR, ORBG, "hh-a")]):
    y = 320 + k * 136
    o.append(rect(PX, y, PW, 112, CARD, border=(2, LINE), r=16, attrs=rise(1)))
    o.append(chip(PX + 30, y + 32, nm, c, bg, fs=30, attrs=fly(2, src)))
    o.append(chip(PX + 250, y + 32, val, c, bg, fs=28, attrs=rise(3)))
o.append(label(PX, 626, "2단계  위에서부터 한 줄씩 실행해요", GR, size=32, attrs=rise(4)))
o.append(label(PX, 700, "1번 줄: 적어 둔 함수를 불러요", INK, size=28, attrs=rise(4), weight=500))
o.append(label(PX, 764, "2번 줄: 적어 둔 undefined를 읽어요", INK, size=28, attrs=rise(5), weight=500))
o.append(label(PX, 828, "값 1은 8번 줄에 실행이 와야 들어가요", SUB, size=26, attrs=rise(5), weight=500))
o.append(caption("이름이 미리 적혀 있어서 위로 끌어올린 것처럼 보여요. 그래서 호이스팅(hoisting)이라고 불러요.", order=3))
W("hoist-how", o, "자바스크립트는 코드를 실행하기 전에 한 번 훑으면서 이름을 먼저 적어 둬요. 4번 줄의 function menu는 함수 전체를 적어 두고, 8번 줄의 var a는 이름만 적고 값은 undefined로 둬요. 그래서 1번 줄에서 menu()를 부르면 아메리카노가 나오고, 2번 줄에서 a를 읽으면 오류 없이 undefined가 나와요. 값 1은 8번 줄에 실행이 와야 들어가요. 선언이 위로 끌어올려진 것처럼 보여서 호이스팅이라고 불러요. 코드가 실제로 옮겨지는 건 아니에요. var는 옛 코드에서 읽는 법만 봐요. 수업 코드는 let과 const만 써요." + REAL)

# =====================================================================================
# hoist-var: var gives undefined, let/const give an error
o = [sec("hoist-var")] + head("호이스팅 3", "var는 undefined가 나오고, let과 const는 오류가 나요")
EW = 828
edv = Ed(96, 236, EW, sample("hoist-var"), fs=34, tid="ed-hv")
edl = Ed(996, 236, EW, sample("hoist-let"), fs=34, tid="ed-hl")
o.append(label(96, 184, "var  옛 코드에서 읽는 법", OR, size=28))
o.append(label(996, 184, "let  (const도 같아요)", GR, size=28))
o.append(edv.html())
o.append(edl.html())
o.append(hl(edv, 0, "note", order=1, word="값은 아직 없어요"))
cv_ = Con(96, under(edv, 32), EW, None, CON["hoist-var"], fs=30, tid="con-hv")
o.append(cv_.html([1, 1]))
o.append(label(96, cv_.top + cv_.h + 36, "이름이 undefined로 적혀 있어서 오류가 나지 않아요", SUB, size=28, attrs=rise(1), weight=500, w=820))
o.append(hl(edl, 0, "err", order=2, word="쓸 수 없는 구간"))
cl_ = Con(996, under(edl, 32), EW, None, CON["hoist-let"], fs=30, tid="con-hl")
o.append(cl_.html([2]))
mx, my = cl_.left + 16, cl_.ry(0) + 7 + 3.5 * cl_.lh
o.append(box(2, mx, my - 4, cl_.w - 32, 2 * cl_.lh + 8, color="#F85149", width=4))
o.append(hl(edl, 1, "run", order=3, word="여기서 값이 정해져요"))
o.append(caption("let과 const는 값을 담는 줄 전에는 쓸 수 없어요. 이 구간을 임시 사각지대(TDZ)라고 불러요.", order=4))
W("hoist-var", o, "같은 코드로 var와 let을 비교해요. var는 이름이 undefined로 적혀 있어서 값을 담기 전에 읽어도 오류 없이 undefined가 나와요. let과 const도 이름은 적어 두지만, 값을 담는 줄이 올 때까지 쓰지 못하게 막아 둬요. 이 구간을 임시 사각지대(TDZ)라고 불러요. 이 구간에서 읽으면 Cannot access before initialization이라는 ReferenceError가 나요. 오류 없이 undefined가 나오는 var가 더 위험해요. 어느 줄이 틀렸는지 알려 주지 않기 때문이에요. 그래서 수업에서는 let과 const만 써요." + REAL + ERRCUT)

# =====================================================================================
# hoist-late: what matters is when the function is called
o = [sec("hoist-late")] + head("호이스팅 4", "함수 안의 코드는 부를 때 실행돼서, 부르는 시점이 중요해요")
eo = Ed(96, 236, EW, sample("hoist-late"), fs=30, tid="ed-lo")
ee = Ed(996, 236, EW, sample("hoist-late-err"), fs=30, tid="ed-le")
o.append(label(96, 184, "부르는 줄이 아래", GR, size=28))
o.append(label(996, 184, "부르는 줄이 위", RED, size=28))
o.append(eo.html())
o.append(ee.html())
o.append(hl(eo, 3, "run", order=1, word="먼저 만들어요"))
o.append(hl(eo, 4, "mark", order=1, word="그다음 불러요"))
co_ = Con(96, under(eo, 32), EW, None, CON["hoist-late"], fs=26, tid="con-lo")
o.append(co_.html([1]))
o.append(label(96, co_.top + co_.h + 36, "고치려면 showMenu();를 맨 아래로 내려요", GR, size=28, attrs=rise(3), weight=700, w=820))
o.append(hl(ee, 3, "err", order=2, word="먼저 불러요"))
o.append(hl(ee, 4, "skip", order=2, word="아직 안 만들었어요"))
ce_ = Con(996, under(ee, 32), EW, None, CON["hoist-late-err"], fs=26, tid="con-le")
o.append(ce_.html([2]))
o.append(caption("함수를 정의한 순서가 아니라, 부르는 순간에 const가 만들어져 있는지가 중요해요.", order=3))
W("hoist-late", o, "함수 안의 코드는 함수를 부를 때 실행돼요. 왼쪽 showMenu는 아래에 만든 getPrice를 쓰지만 문제없어요. showMenu()를 부르는 5번 줄에서는 getPrice가 이미 만들어져 있기 때문이에요. 오른쪽은 4번 줄에서 showMenu()를 먼저 불러서 getPrice가 아직 없고, 안쪽 2번 줄에서 오류가 나요. 오류가 난 곳은 부른 줄이 아니라 getPrice를 쓰는 안쪽 줄이에요. 정의한 순서보다 부르는 순서가 중요해요. 헷갈리면 함수는 모두 위에서 만들고, 부르는 줄을 맨 아래에 둬요." + REAL + ERRCUT)

# =====================================================================================
# py compare
o = [sec("pycomp")] + head("파이썬과 비교", "def는 function, lambda는 화살표 함수와 짝이에요")
JS = ["function total(price, qty) {", "  return price * qty;", "}", "", "const double = (n) => n * 2;"]
PY = ["def total(price, qty):", "    return price * qty", "", "", "double = lambda n: n * 2"]
ej = Ed(96, 230, 860, JS, fs=30, tid="ed-pj")
ep = Ed(1000, 230, 824, PY, fname="main.py", fs=30, py=True, folder="practice", tid="ed-pp")
o.append(label(96, 180, "자바스크립트", JSC, size=28))
o.append(label(1000, 180, "파이썬 19, 21", TEAL, size=28))
o.append(ej.html())
o.append(ep.html())
for (i, pj, wj, pp, wp, c, order) in [(0, "", "function", "", "def", BL, 1), (1, "  ", "return", "    ", "return", GR, 2), (4, "const double = ", "(n) =>", "double = ", "lambda n:", MAG, 3)]:
    o.append(tint(order, *ej.span(i, pj, wj), c, 0.4))
    o.append(tint(order, *ep.span(i, pp, wp), c, 0.4))
TB = [("", "자바스크립트", "파이썬"), ("범위", "중괄호 { }", "들여쓰기 4칸"), ("인자가 모자라면", "undefined", "TypeError"), ("return이 없으면", "undefined", "None"), ("한 줄 함수", "화살표, 여러 줄도 돼요", "lambda, 한 줄만")]
for k, row in enumerate(TB):
    y = 560 + k * 66
    o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:66px;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center">'
             + p(f"width:420px;padding-left:20px;font-size:28px;font-weight:700;color:{SUB if k else INK}", e(row[0]))
             + p(f"width:640px;font-family:{MONO if k else SANS};font-size:28px;font-weight:700;color:{JSC if k == 0 else INK}", e(row[1]))
             + p(f"width:640px;font-family:{MONO if k else SANS};font-size:28px;font-weight:700;color:{TEAL if k == 0 else INK}", e(row[2])) + '</div>')
W("pycomp", o, "파이썬과 나란히 놓으면 같은 자리에 같은 일을 하는 말이 있어요. def가 function, 들여쓰기가 중괄호예요. return은 이름도 같아요. 21에서 배운 lambda는 화살표 함수와 짝이에요. 다른 점도 있어요. 인자가 모자라면 파이썬은 TypeError, 자바스크립트는 undefined예요. return이 없으면 파이썬은 None, 자바스크립트는 undefined가 돌아와요. lambda는 한 줄만 되지만 화살표 함수는 중괄호를 쓰면 여러 줄도 돼요.")

# =====================================================================================
# scope: local
o = [sec("local")] + head("변수가 보이는 범위", "함수 안에서 만든 변수는 함수 밖에서 안 보여요")
L = sample("local")
ed = Ed(96, 200, 1000, L, fs=28, tid="ed-loc")
o.append(ed.html())
o.append(rect(ed.left + ed.gut - 14, ed.ly(0) - 4, 640, ed.ly(4) - ed.ly(0) + 8, "transparent", border=(4, PUR), r=12, attrs=fade(1)))
o.append(tag(ed.left + 64, ed.cy(4), "message는 이 상자 안에서만", PUR, order=1, size=26, lead="↑ "))
o.append(hl(ed, 6, "err", order=3))
con = Con(96, under(ed), 1000, None, CON["local"], fs=24, tid="con-loc")
o.append(con.html([2, 3]))
pyh, _, _ = pypanel(1150, 200, 674, ["def make_receipt():", '    message = "감사합니다"', "", "make_receipt()", "print(message)"],
                     ["NameError: name 'message'", "is not defined"], fs=24, title="파이썬 20도 같아요", outc=[RED, RED], attrs=rise(4))
o.append(pyh)
o.append(caption("함수 안 변수는 부를 때마다 새로 생기고, 함수가 끝나면 사라져요.", order=5, top=985))
W("local", o, "makeReceipt 안에서 만든 message는 함수 안에서만 쓰는 지역 변수예요. 함수 안에서는 잘 찍히지만, 함수 밖 7번 줄에서 찍으면 message가 정의되지 않았다는 ReferenceError가 나요. 함수를 부를 때마다 새로 생기고 함수가 끝나면 사라지기 때문이에요. 파이썬 20의 NameError와 같은 상황이에요. 함수 밖에서 그 값이 필요하면 return으로 돌려줘요." + REAL + PYREAL + ERRCUT)

# =====================================================================================
# scope: block
o = [sec("block")] + head("변수가 보이는 범위", "let과 const는 중괄호 { } 블록 안에서만 살아 있어요")
L = sample("block")
ed = Ed(96, 200, 960, L, fs=26, tid="ed-blk")
o.append(ed.html())
o.append(rect(ed.left + ed.gut - 14, ed.ly(2) - 4, 680, ed.ly(5) - ed.ly(2) + 8, "transparent", border=(4, PUR), r=12, attrs=fade(1)))
o.append(tag(ed.left + 64, ed.cy(5), "i는 이 상자 안에서만", PUR, order=1, size=22, lead="↑ "))
o.append(hl(ed, 0, "run", order=2, word="블록 밖"))
o.append(hl(ed, 7, "err", order=3))
con = Con(96, under(ed), 960, None, CON["block"], fs=22, tid="con-blk")
o.append(con.html([2, 3]))
o.append(shake(4, "con-blk-r1"))
pyh, _, _ = pypanel(1110, 200, 714, ["total = 0", "for i in range(1, 4):", "    total = total + i", "print(total)", "print(i)"], ["6", "3"], fs=24, title="파이썬은 반복이 끝나도 i가 남아요", attrs=rise(5))
o.append(pyh)
o.append(caption("if와 for의 { } 안에서 let으로 만든 변수도 함수 안 변수처럼 밖에서 안 보여요.", order=6, top=985))
W("block", o, "68에서 for 머리의 let i를 반복 안에서만 쓰는 이름이라고 했어요. 오늘 그 뜻을 확인해요. let과 const는 자기가 들어 있는 중괄호 블록 안에서만 살아 있어요. 반복 안에서 쌓은 total은 반복 앞에 만들었으니 밖에서도 6이 찍혀요. i는 for 블록 안에서 만들었으니 밖에서 찍으면 ReferenceError가 나요. if의 중괄호도 똑같아요. 파이썬은 for가 끝나도 i가 남아서 3이 찍혀요. 여기는 두 언어가 달라요." + REAL + PYREAL + ERRCUT)

# =====================================================================================
# scope: outer
o = [sec("outer")] + head("변수가 보이는 범위", "함수 안에서 바깥 변수를 바꿀 수 있지만 return이 더 안전해요")
L1 = sample("outer")
L2 = sample("outer2")
e1 = Ed(96, 230, 860, L1, fs=26, tid="ed-ou1", fname="바깥 변수를 바로 바꾸기")
e2 = Ed(1000, 230, 824, L2, fs=26, tid="ed-ou2", fname="return으로 돌려받기")
o.append(label(96, 180, "되긴 해요", OR, size=26))
o.append(label(1000, 180, "수업에서 권해요", GR, size=26))
o.append(e1.html())
o.append(e2.html())
o.append(hl(e1, 3, "note", order=1, word="바깥 stamps"))
o.append(hl(e2, 5, "run", order=2, word="담는 줄"))
o.append(hl(e2, 6, "run", order=2))
c1 = Con(96, under(e1, 24), 860, None, CON["outer"], fs=30, tid="con-ou1")
c2 = Con(1000, under(e1, 24), 824, None, CON["outer2"], fs=30, tid="con-ou2")
o.append(c1.html([1]))
o.append(c2.html([2]))
sy = max(c1.top + c1.h, c2.top + c2.h) + 20
o.append(rect(96, sy, 1728, 112, TEALBG, r=18, attrs=rise(3)))
o.append(label(130, sy + 12, "파이썬 20에서는 왼쪽과 같은 코드가 오류예요. global 없이는 못 바꿔요.", TEAL, size=26, attrs=rise(3)))
o.append(label(130, sy + 60, "UnboundLocalError: cannot access local variable 'stamps' where it is not associated with a value", RED, size=22, mono=True, attrs=rise(3)))
W("outer", o, "함수 안에서 바깥 변수를 읽고 바꿀 수 있어요. 왼쪽 addStamp는 바깥 stamps를 바로 1씩 올려요. 파이썬 20에서는 같은 코드가 UnboundLocalError였고 global을 써야 했어요. 자바스크립트는 그냥 바뀌어요. 편해 보이지만 어느 함수가 언제 값을 바꿨는지 찾기 어려워져요. 오른쪽처럼 값을 넘기고 return으로 돌려받아 담으면 바뀌는 자리가 눈에 보여요. 파이썬 20에서 x = f(x) 쪽을 권한 것과 같은 이유예요." + REAL + PYREAL)

# =====================================================================================
# value
o = [sec("value")] + head("함수를 값으로", "괄호를 빼면 함수를 부르지 않고 함수 자체를 가리켜요")
L = sample("value")
ed = Ed(96, 200, 900, L, fs=32, tid="ed-val")
o.append(ed.html())
con = Con(1040, 200, 784, None, CON["value"], fs=28, tid="con-val")
o.append(con.html([1, 2, 3, 4]))
o.append(link(1, ed.left + ed.w - 300, ed.cy(4), con.left + 6, con.rcy(0), color=GR))
o.append(link(2, ed.left + ed.w - 380, ed.cy(5), con.left + 6, con.rcy(1), color=OR))
o.append(link(3, ed.left + ed.w - 320, ed.cy(6), con.left + 6, con.rcy(2), color=BL))
o.append(link(4, ed.left + ed.w - 380, ed.cy(9), con.left + 6, con.rcy(3), color=PUR))
o.append(rect(1040, 700, 784, 200, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1080, 726, '<span style="font-family:JetBrains Mono, monospace">hello()</span>  부른 결과', GR, size=28, attrs=rise(5)))
o.append(label(1080, 786, '<span style="font-family:JetBrains Mono, monospace">hello</span>  함수 그 자체', OR, size=28, attrs=rise(5)))
o.append(label(1080, 846, "Node는 함수를 [Function: 이름]으로 보여 줘요.", SUB, size=24, attrs=rise(5), weight=500))
W("value", o, "괄호를 붙인 hello()는 함수를 불러서 받은 값이에요. 괄호를 뺀 hello는 함수 그 자체예요. console.log(hello)를 하면 Node는 [Function: hello]라고 찍어서 함수라고 알려 줘요. typeof로 물으면 function이에요. 숫자, 문자열처럼 함수도 값이라서 다른 변수 greet에 담을 수 있고, greet()로 불러도 같은 결과가 나와요. 함수 표현식이 const에 함수를 담은 것도 같은 원리예요." + REAL)

# =====================================================================================
# pass
o = [sec("pass")] + head("함수를 값으로", "함수를 다른 함수의 인자로 넘길 수 있어요")
L = sample("pass")
ed = Ed(96, 200, 1060, L, fs=30, tid="ed-pass")
o.append(ed.html())
x, y, w, h = ed.span(7, "console.log(calc(10, 4, ", "add")
o.append(f'<div id="p-add" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
x2, y2, w2, h2 = ed.span(3, "function calc(a, b, ", "op")
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{x2:.0f}px;top:{y2:.0f}px;width:{w2:.0f}px;height:{h2:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
x3, y3, w3, h3 = ed.span(4, "  return ", "op(a, b)")
o.append(tint(2, x3, y3, w3, h3, OR, 0.35))
o.append(tag(ed.left + 520, ed.cy(4), "add(10, 4)가 돼요", "#F2B45A", order=2, size=26))
con = Con(96, under(ed), 1060, None, CON["pass"], fs=30, tid="con-pass")
o.append(con.html([3, 4]))
o.append(rect(1210, 200, 614, 720, CARD, border=(2, LINE), r=18))
o.append(label(1250, 230, "op 칸에 들어간 것", SUB, size=26))
o.append(chip(1250, 290, "add", OR, ORBG, fs=40, attrs=fly(1, "p-add"), tid="opv"))
o.append(label(1250, 380, "(a, b) =&gt; a + b", INK, size=30, mono=True, attrs=rise(1)))
o.append(label(1250, 500, "괄호 없이 이름만 넘겨요.<br>calc가 알아서 부를 거예요.", INK, size=28, w=540, weight=500, attrs=rise(3)))
o.append(label(1250, 680, "파이썬 21에서 map(str, xs)에<br>str을 넘긴 것과 같아요", TEAL, size=26, w=540, attrs=rise(4)))
W("pass", o, "calc는 숫자 두 개와 함께 계산할 함수를 op 칸으로 받아요. 8번 줄에서 add를 괄호 없이 넘기면 op에 add 함수가 들어가요. 그래서 5번 줄의 op(a, b)가 add(10, 4)가 되고 14가 돌아와요. 9번 줄에서 sub를 넘기면 같은 calc가 빼기를 해서 6이 나와요. 계산 방법을 갈아 끼우는 거예요. 파이썬 21에서 map에 str을 괄호 없이 넘긴 것과 같아요." + REAL)

# =====================================================================================
# callback
o = [sec("callback")] + head("콜백", "나중에 불러 달라고 넘기는 함수를 콜백이라고 해요")
L = sample("callback")
ed = Ed(96, 200, 1250, L, fs=30, tid="ed-cb")
o.append(ed.html())
x, y, w, h = ed.span(6, "repeat(3, ", "(i) => console.log(`${i}번 손님 주문 받았어요`)")
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
o.append(tag(x, under(ed, 26), "그 자리에서 만든 화살표 함수가 action 칸으로 가요", OR, order=1, size=26, lead="↑ "))
o.append(runl(2, ed, 2))
o.append(runl(3, ed, 2))
o.append(runl(4, ed, 2))
o.append(run_off(5))
con = Con(96, under(ed, 70), 1250, None, CON["callback"], fs=28, tid="con-cb")
o.append(con.html([2, 3, 4]))
o.append(rect(1390, 200, 434, 700, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1430, 230, "콜백을 쓰는 곳", INK, size=30, attrs=rise(5)))
for k, (a, b) in enumerate([("setTimeout", "몇 초 뒤에 (다음 장)"), ("map, filter", "배열 칸마다 (70)"), ("버튼 클릭", "눌렀을 때 (뒤에서 배워요)")]):
    o.append(label(1430, 310 + k * 150, e(a), OR, size=30, mono=True, attrs=rise(5)))
    o.append(label(1430, 360 + k * 150, e(b), SUB, size=26, attrs=rise(5), weight=500))
W("callback", o, "repeat는 몇 번 반복할지와 반복마다 할 일을 받아요. 할 일은 7번 줄에서 그 자리에 만든 화살표 함수예요. repeat 안의 for가 돌 때마다 action(i)로 이 함수를 불러서 손님 번호가 하나씩 찍혀요. 이렇게 다른 함수에 넘겨서 그 함수가 나중에 부르게 하는 함수를 콜백이라고 해요. 70에서 배울 map과 filter, 뒤에서 배울 버튼 클릭이 모두 콜백을 받아요. for는 68에서 배웠어요." + REAL)

# =====================================================================================
# timeout
o = [sec("timeout")] + head("콜백", "setTimeout은 넘겨받은 함수를 정한 시간 뒤에 불러요")
L = sample("timeout")
ed = Ed(96, 200, 980, L, fs=30, tid="ed-to")
o.append(ed.html())
x, y, w, h = ed.span(4, "}, ", "2000")
o.append(box(1, x, y, w, h, color=OR, width=4))
o.append(tag(x + w + 40, y + h / 2, "2000밀리초 = 2초", OR, order=1, size=26))
con = Con(96, under(ed), 980, None, CON["timeout"], fs=30, tid="con-to")
o.append(con.html([2, 3, 5]))
o.append(tag(con.left + con.w - 340, con.rcy(2), "2초 뒤", "#F2C94C", order=5, size=26, lead=""))
# timeline
TX0, TX1, TY = 1160, 1780, 470
o.append(label(1130, 200, "시간 순서", INK, size=30))
o.append(hline(TX0, TX1, TY, "#C9CED8", width=6))
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path id="tl-path" d="M{TX0},{TY} L{TX1},{TY}" fill="none" stroke="none"/></svg>')
o.append(f'<div{PATH(4, "tl-path", 1600)} style="position:absolute;left:{TX1 - 14}px;top:{TY - 14}px;width:28px;height:28px;border-radius:50%;background:{OR}"></div>')
for k, (xx, t, c, order) in enumerate([(TX0, "0초", INK, 2), (TX0 + 80, "", INK, 3), (TX1, "2초", OR, 5)]):
    if t:
        o.append(label(xx - 20, TY + 30, t, c, size=26))
o.append(label(TX0 - 20, 270, "주문 받았어요", INK, size=26, attrs=rise(2)))
o.append(label(TX0 - 20, 320, "다음 손님 받을게요", INK, size=26, attrs=rise(3)))
o.append(vline(TX0, 360, TY - 16, INK, attrs=fade(2), width=3))
o.append(label(TX1 - 200, 400, "라떼 나왔어요", OR, size=26, attrs=rise(5)))
o.append(rect(1130, 600, 694, 300, CARD, border=(2, LINE), r=18, attrs=rise(6)))
o.append(label(1170, 630, "setTimeout(함수, 밀리초)", OR, size=30, mono=True, attrs=rise(6)))
o.append(label(1170, 700, "기다리는 동안 멈추지 않고 아래 줄로 가요. 시간이 되면 넘겨 둔 함수를 불러요.", INK, size=28, w=620, weight=500, attrs=rise(6)))
W("timeout", o, "setTimeout은 Node.js와 브라우저에 모두 들어 있는 함수예요. 첫 번째 칸에 할 일 함수, 두 번째 칸에 기다릴 시간을 밀리초로 넣어요. 1000밀리초가 1초라서 2000은 2초예요. 중요한 점은 기다리는 동안 멈추지 않는다는 거예요. 1번 줄을 찍고, setTimeout에 함수를 맡기고, 바로 7번 줄을 찍어요. 2초가 지나면 그때 맡겨 둔 함수가 불려서 라떼 나왔어요가 맨 마지막에 찍혀요. 카페 진동벨과 같아요." + REAL)

# =====================================================================================
# errors
def errslide(sid, title, sname, notes, fix_lines=None, marks=None, side=None, con_fs=28, ed_fs=32):
    o = [sec(sid)] + head("오류와 함정", title)
    L = sample(sname)
    ed = Ed(96, 200, 1000, L, fs=ed_fs, tid=f"ed-{sid}")
    o.append(ed.html())
    con = Con(96, ed.top + ed.h + 40, 1000, None, CON[sname], fs=con_fs, tid=f"con-{sid}")
    o.append(con.html([1] * len(CON[sname])))
    if marks:
        o.extend(marks(ed, con))
    if fix_lines:
        fx = Ed(1150, 260, 674, fix_lines, fs=28, tid=f"fix-{sid}", fname="고친 코드", attrs=rise(3))
        o.append(label(1150, 210, "이렇게 고쳐요", GR, size=28, attrs=rise(3)))
        o.append(fx.html())
        if side:
            o.extend(side(fx))
    W(sid, o, notes)


errslide("e-parens", "괄호를 빼면 값 대신 [Function: 이름]이 찍혀요", "e-parens",
         "오늘의 메뉴를 찍으려다 괄호를 빼먹었어요. todayMenu는 함수 그 자체라서 Node는 [Function: todayMenu]라고 찍어요. 함수라는 뜻이에요. 오류 메시지가 없어서 놓치기 쉬워요. 출력에 [Function:이 보이면 부르는 괄호가 빠졌는지 봐요. 6번 줄처럼 todayMenu()로 불러야 딸기라떼가 나와요." + REAL,
         marks=lambda ed, con: [underline(2, ed.cx(4, 'console.log("오늘의 메뉴:", '), ed.cx(4, 'console.log("오늘의 메뉴:", ') + tw("todayMenu", ed.fs), ed.ly(4) + ed.fs * 1.35, color=RED),
                                box(2, con.left + 14 + tw("오늘의 메뉴: ", 28), con.ry(0) + 2, tw("[Function: todayMenu]", 28) + 20, con.rowh[0] - 4, color="#F14C4C", width=4),
                                tag(con.left + con.w + 30, con.rcy(0), "[Function:이 보이면 괄호 확인", RED, order=2, size=28),
                                tag(con.left + con.w + 30, con.rcy(1), "불러야 값이 나와요", GR, order=3, size=28)])

errslide("e-braces", "화살표 함수에 { }를 쓰고 return을 빼면 undefined예요", "e-braces",
         "double1과 double2는 같아 보이지만 결과가 달라요. 중괄호가 없는 double1은 화살표 뒤 식의 값을 돌려줘서 20이에요. double2는 중괄호를 썼으니 본문이에요. 본문에서 n * 2를 계산만 하고 return이 없어서 undefined가 돌아와요. 중괄호를 쓰면 return을 꼭 적고, 한 줄이면 중괄호를 빼요." + REAL,
         fix_lines=["const double2 = (n) => {", "  return n * 2;", "};", "", "// 또는 한 줄로", "const double2 = (n) => n * 2;"],
         marks=lambda ed, con: [hl(ed, 2, "err", order=1, word="계산만 해요"), box(2, con.left + 14, con.ry(1) + 2, tw("undefined", 28) + 20, con.rowh[1] - 4, color="#F14C4C", width=4)],
         side=lambda fx: [tint(4, *fx.span(1, "  ", "return"), GR, 0.45)])

errslide("e-nan", "인자를 빼먹으면 계산 결과가 NaN이 돼요", "e-nan",
         "total에 가격만 넣고 잔 수를 빼먹었어요. qty가 undefined라서 4500 곱하기 undefined가 되고, 숫자가 아니라는 뜻의 NaN이 나와요. Not a Number의 줄임말이에요. 오류 메시지 없이 계산만 틀려요. 자주 빼먹는 인자는 기본값을 줘서 막아요." + REAL,
         fix_lines=["function total(price, qty = 1) {", "  return price * qty;", "}", "", "console.log(total(4500));", "// 4500"],
         marks=lambda ed, con: [box(1, con.left + 14, con.ry(0) + 2, tw("NaN", 28) + 20, con.rowh[0] - 4, color="#F14C4C", width=4),
                                tag(con.left + 130, con.rcy(0), "Not a Number: 4500 * undefined", "#F2C94C", order=2, size=26)],
         side=lambda fx: [tint(4, *fx.span(0, "function total(price, ", "qty = 1"), GR, 0.45)])

errslide("e-timeout", "setTimeout에 괄호를 붙이면 바로 불리고 오류가 나요", "e-timeout",
         "2초 뒤에 찍으려고 했는데 라떼 나왔어요가 바로 찍혔어요. sayDone()처럼 괄호를 붙이면 그 자리에서 함수를 불러 버려요. sayDone은 return이 없어서 undefined를 돌려주고, setTimeout에는 함수 대신 undefined가 넘어가요. 그래서 Node는 callback 칸에는 함수를 넣어야 하는데 undefined를 받았다는 TypeError를 내고 멈춰요. 다음 손님 받을게요는 찍히지 않아요. 함수를 넘길 때는 괄호 없이 이름만 써요." + REAL + ERRCUT,
         fix_lines=["setTimeout(sayDone, 2000);", "", "// 또는 화살표 함수로 감싸기", "setTimeout(() => sayDone(), 2000);"],
         marks=lambda ed, con: [box(1, *[v for v in ed.span(4, "setTimeout(", "sayDone()")[:2]], ed.span(4, "setTimeout(", "sayDone()")[2], ed.span(4, "setTimeout(", "sayDone()")[3], color=RED, width=4),
                                tag(con.left + con.w + 30, con.rcy(0), "2초를 안 기다리고 바로", RED, order=2, size=26),
                                tag(con.left + con.w + 30, con.rcy(1), "함수 대신 undefined를 받았어요", RED, order=3, size=26)],
         side=lambda fx: [tint(4, *fx.span(0, "setTimeout(", "sayDone"), GR, 0.45)], con_fs=22, ed_fs=28)

# names: two errors on one slide
o = [sec("e-names")] + head("오류와 함정", "함수 이름은 대소문자까지 같아야 하고, 변수와 겹치면 안 돼요")
for k, (sname, x, title, fixtxt) in enumerate([("e-case", 96, "대소문자가 다르면", "total(4500, 2)처럼 정의한 이름 그대로"),
                                               ("e-redeclare", 990, "결과를 같은 이름에 담으면", "const menuPrice = price(\"아메리카노\");")]):
    L = sample(sname)
    ed = Ed(x, 250, 834, L, fs=28, tid=f"ed-n{k}")
    o.append(label(x, 196, e(title), RED, size=28))
    o.append(ed.html())
    con = Con(x, ed.top + ed.h + 30, 834, None, CON[sname], fs=24, tid=f"con-n{k}")
    o.append(con.html([1 + 2 * k]))
    o.append(label(x, con.top + con.h + 30, "고치기: " + e(fixtxt), GR, size=24, attrs=rise(2 + 2 * k), w=834))
ed0 = Ed(96, 250, 834, sample("e-case"), fs=28)
x, y, w, h = ed0.span(4, "console.log(", "Total")
o.append(box(1, x, y, w, h, color=RED, width=4))
ed1 = Ed(990, 250, 834, sample("e-redeclare"), fs=28)
x, y, w, h = ed1.span(4, "let ", "price")
o.append(box(3, x, y, w, h, color=RED, width=4))
W("e-names", o, "왼쪽은 total로 만들고 Total로 불렀어요. 자바스크립트는 대문자와 소문자를 다른 글자로 봐서 Total이 정의되지 않았다는 ReferenceError가 나요. 오른쪽은 함수 이름 price와 결과를 담을 변수 이름 price가 겹쳤어요. 같은 이름을 두 번 만들 수 없어서 SyntaxError가 나요. 이 오류는 실행하기 전에 잡혀서 파일 전체가 실행되지 않아요. 경로 끝의 :5가 오류가 난 줄 번호예요. 결과 변수는 menuPrice처럼 다른 이름을 붙여요." + REAL + ERRCUT)

# =====================================================================================
# x-order
o = [sec("x-order")] + head("실제 상황 1", "메뉴, 잔 수, 크기로 주문 금액 계산하기")
L = sample("x-order")
ed = Ed(96, 190, 1160, L, fs=26, tid="ed-xo")
o.append(ed.html())
x, y, w, h = ed.span(0, "function orderPrice(menu, ", 'qty = 1, size = "M"')
o.append(tint(None, x, y, w, h, GR, 0.35))
o.append(hl(ed, 10, "run", order=None, word="결과를 돌려줘요"))
con = Con(1300, 190, 524, None, CON["x-order"], fs=32, tid="con-xo")
o.append(con.html([1, 2, 3, 4]))
for k in range(4):
    o.append(lsp(1 + k, ed, 13 + k, bar=OR))
o.append(lspot_off(5))
o.append(rect(1300, 620, 524, 280, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1340, 650, "쓴 것", INK, size=28, attrs=rise(5)))
o.append(label(1340, 700, "기본값 두 개 (qty, size)<br>if로 가격 고르기 (67)<br>return으로 돌려받아 더하기", SUB, size=26, w=460, weight=500, attrs=rise(5)))
W("x-order", o, "카페 주문 금액을 계산하는 함수예요. 메뉴, 잔 수, 크기를 받고, 잔 수와 크기에는 기본값을 줬어요. if로 메뉴 가격을 고르고 L이면 500원을 더한 뒤 잔 수를 곱해서 돌려줘요. 아메리카노만 넣으면 1잔 M이라 4500이에요. 라떼 2잔은 10000, L 크기면 11000이에요. 돌려받은 값끼리 더하면 15500이에요. 새 메뉴가 생기면 이 함수 한 곳만 고치면 돼요." + REAL)

# =====================================================================================
# x-discount
o = [sec("x-discount")] + head("실제 상황 2", "할인 방법을 함수로 넘겨서 갈아 끼우기")
L = sample("x-discount")
ed = Ed(96, 190, 1160, L, fs=24, tid="ed-xd")
o.append(ed.html())
for k, (i, c) in enumerate([(0, GRAY), (1, BL), (2, MAG)]):
    o.append(tint(None, *ed.band(i), c, 0.22))
x, y, w, h = ed.span(5, "  const pay = ", "discount(price)")
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;outline:4px solid {OR};outline-offset:-1px;border-radius:8px"></div>')
o.append(tag(ed.left + 640, ed.cy(5), "넘겨받은 할인 함수를 불러요", "#F2B45A", order=1, size=24))
con = Con(96, under(ed, 20), 1160, None, CON["x-discount"], fs=26, tid="con-xd")
o.append(con.html([2, 3, 4]))
for k, (c, t) in enumerate([("#B0B6C0", "할인 없음 (기본값)"), ("#6EA8FF", "회원 10%"), ("#E879B4", "쿠폰 2000원")]):
    o.append(tag(con.left + con.w - 20 - sw(t, 24) - 40, con.rcy(k), e(t), c, order=2 + k, size=24, lead=""))
o.append(rect(1300, 420, 524, 480, CARD, border=(2, LINE), r=18, attrs=rise(5)))
o.append(label(1340, 450, "새 할인이 생기면", INK, size=28, attrs=rise(5)))
o.append(label(1340, 510, "checkout은 그대로 두고<br>할인 함수만 하나 더 만들어요.", SUB, size=26, w=460, weight=500, attrs=rise(5)))
o.append(label(1340, 640, "const birthday =<br>&#160;&#160;(price) =&gt; price - 3000;", INK, size=24, mono=True, attrs=rise(5)))
W("x-discount", o, "할인 방법이 셋이에요. 할인 없음, 회원 10퍼센트, 쿠폰 2000원이에요. 각각을 화살표 함수로 만들어 두고 checkout에 넘겨요. checkout은 넘겨받은 함수로 결제 금액을 계산해요. 아무것도 안 넘기면 기본값 noDiscount가 쓰여요. 생일 할인이 새로 생겨도 checkout은 고치지 않고 함수만 하나 더 만들면 돼요. 함수를 값으로 넘기면 이렇게 바뀌는 부분만 갈아 끼울 수 있어요." + REAL)

# =====================================================================================
# x-bell
o = [sec("x-bell")] + head("실제 상황 3", "주문마다 진동벨이 다른 시간에 울리게 하기")
L = sample("x-bell")
ed = Ed(96, 190, 1100, L, fs=28, tid="ed-xb")
o.append(ed.html())
o.append(hl(ed, 6, "note", word="3초 뒤"))
o.append(hl(ed, 7, "note", word="1초 뒤"))
con = Con(96, under(ed), 1100, None, CON["x-bell"], fs=30, tid="con-xb")
o.append(con.html([1, 3, 5]))
TX0, TX1, TY = 1290, 1780, 380
o.append(label(1260, 190, "시간 순서", INK, size=30))
o.append(hline(TX0, TX1, TY, "#C9CED8", width=6))
for sec_, lab in [(0, "0초"), (1, "1초"), (3, "3초")]:
    xx = TX0 + (TX1 - TX0) * sec_ / 3
    o.append(vline(xx, TY - 14, TY + 14, "#8B949E", width=4))
    o.append(label(xx - 22, TY + 26, lab, SUB, size=24))
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path id="bell-p1" d="M{TX0},{TY} L{TX0 + (TX1 - TX0) / 3:.0f},{TY}" fill="none" stroke="none"/><path id="bell-p2" d="M{TX0 + (TX1 - TX0) / 3:.0f},{TY} L{TX1},{TY}" fill="none" stroke="none"/></svg>')
o.append(f'<div{PATH(2, "bell-p1", 900)} style="position:absolute;left:{TX0 + (TX1 - TX0) / 3 - 14:.0f}px;top:{TY - 14}px;width:28px;height:28px;border-radius:50%;background:{OR}"></div>')
o.append(f'<div{PATH(4, "bell-p2", 1400)} style="position:absolute;left:{TX1 - 14}px;top:{TY - 14}px;width:28px;height:28px;border-radius:50%;background:{OR}"></div>')
o.append(label(TX0 - 20, 260, "다 받았어요", INK, size=24, attrs=rise(1)))
o.append(label(TX0 + (TX1 - TX0) / 3 - 30, 450, "13번", OR, size=28, attrs=rise(3)))
o.append(label(TX1 - 50, 450, "12번", OR, size=28, attrs=rise(5)))
o.append(rect(1240, 560, 584, 340, CARD, border=(2, LINE), r=18, attrs=rise(6)))
o.append(label(1280, 590, "먼저 부른 12번보다", INK, size=28, attrs=rise(6)))
o.append(label(1280, 640, "1초 기다린 13번이 먼저 울려요.", OR, size=28, attrs=rise(6)))
o.append(label(1280, 720, "출력 순서는 코드 순서가 아니라 기다린 시간이 정해요.", SUB, size=26, w=500, weight=500, attrs=rise(6)))
W("x-bell", o, "callBell은 진동벨 번호와 기다릴 초를 받아서 setTimeout에 화살표 함수를 맡겨요. 12번은 3초, 13번은 1초로 불렀어요. 두 번 부르는 동안 기다리지 않으니 주문을 다 받았어요가 먼저 찍혀요. 1초 뒤 13번이 울리고, 3초 뒤 12번이 울려요. 먼저 부른 12번이 나중에 울리는 거예요. 화살표 함수 안에서 매개변수 number를 쓰는 것도 눈여겨봐요. 함수 안에 만든 함수는 바깥 함수의 매개변수를 쓸 수 있어요." + REAL)

# =====================================================================================
# trouble
o = [sec("trouble")] + head("막힐 때", "터미널에 이런 게 보이면 여기부터 봐요")
TR = [("[Function: 이름]", "부를 때 () 를 빼먹었어요", "이름 뒤에 () 붙이기"),
      ("undefined, NaN", "인자를 빼먹었거나 return이 없어요", "인자 개수 세기, 기본값, return 확인"),
      ("x is not defined", "함수나 블록 밖에서 썼거나 오타예요", "만든 블록 안에서 쓰기, 대소문자 맞추기"),
      ("Cannot access 'x' before initialization", "let, const, 함수 표현식을 만들기 전에 썼어요", "만드는 줄을 쓰는 줄보다 위로 옮기기"),
      ("Identifier 'x' has already been declared", "같은 이름을 두 번 만들었어요", "결과 변수에 다른 이름 붙이기"),
      ("must be of type function", "setTimeout에 () 를 붙여 넘겼어요", "이름만 넘기거나 () => 로 감싸기")]
for k, row in enumerate([("터미널에 보이는 것", "원인", "고치기")] + TR):
    y = 200 + k * 100
    hdr = k == 0
    o.append(f'<div{"" if hdr else STAGGER(1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:100px;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:24px">'
             + p(f"width:660px;padding-left:16px;font-family:{SANS if hdr else MONO};font-size:{26 if hdr else 25}px;font-weight:700;color:{INK if hdr else RED};word-break:keep-all", e(row[0]))
             + p(f"width:520px;font-size:26px;font-weight:{700 if hdr else 500};color:{INK}", e(row[1]))
             + p(f"width:500px;font-size:26px;font-weight:{700 if hdr else 500};color:{INK if hdr else GR}", e(row[2])) + '</div>')
W("trouble", o, "막히면 이 표를 봐요. 터미널에 [Function: 이름]이 찍히면 부르는 괄호가 빠진 거예요. undefined나 NaN이면 인자 개수와 return을 확인해요. is not defined는 블록 밖에서 썼거나 이름이 틀린 경우예요. before initialization은 let이나 const, const에 담은 함수를 만들기 전에 쓴 거예요. 호이스팅 장에서 본 임시 사각지대예요. var는 같은 실수가 오류 없이 undefined로 나와요. already been declared는 같은 이름을 두 번 만든 거예요. must be of type function이 나오면 setTimeout에 함수를 넘길 때 괄호를 붙였는지 봐요. 오류 줄 위의 경로 끝 숫자가 오류가 난 줄 번호예요.")

# =====================================================================================
# recap
o = [sec("recap")] + head("정리", "오늘 만든 함수를 언제 쓰는지 한 장으로 봐요")
RC = [("같은 계산이 두 번 넘게 나오면", "함수로 묶기", "function total(price, qty) { ... }", BL),
      ("인자를 자주 빼먹으면", "기본값", "function order(menu, qty = 1)", GR),
      ("계산한 값을 밖에서 또 쓰면", "return", "return price * qty;", GR),
      ("짧은 계산, 넘겨줄 함수", "화살표 함수", "const double = (n) => n * 2;", MAG),
      ("함수 밖에서 값이 필요하면", "return으로 돌려받기", "stamps = addStamp(stamps);", PUR),
      ("할 일을 나중에 맡기려면", "콜백 넘기기", "setTimeout(sayDone, 2000);", OR),
      ("정의를 아래로 내리고 싶으면", "함수 선언", "main(); function main() { ... }", BL)]
for k, (a, b, c, col) in enumerate(RC):
    y = 200 + k * 96
    o.append(f'<div{rise(1 + k) if False else STAGGER(1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:96px;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:24px">'
             + p(f"width:560px;padding-left:16px;font-size:28px;font-weight:500;color:{SUB}", e(a))
             + p(f"width:340px;font-size:30px;font-weight:700;color:{col}", e(b))
             + p(f"width:780px;font-family:{MONO};font-size:27px;color:{INK};white-space:nowrap", e(c)) + '</div>')
o.append(caption("다음 70에서는 배열과 객체를 배우고, 오늘 넘긴 콜백을 map과 filter에 넘겨요.", order=2))
W("recap", o, "같은 계산이 두 번 넘게 나오면 함수로 묶어요. 자주 빼먹는 인자는 기본값으로 막고, 계산한 값을 또 쓰면 return으로 돌려받아요. 짧은 계산과 다른 함수에 넘길 함수는 화살표 함수로 써요. 함수 밖에서 값이 필요하면 바깥 변수를 바꾸지 말고 return으로 돌려받아 담아요. 할 일을 나중에 맡기려면 콜백으로 넘겨요. 함수 선언은 부르는 줄보다 아래에 정의해도 되고, const 함수는 위에 만들어야 해요. 다음 70에서 배열의 map과 filter에 콜백을 넘겨 봐요.")

# =====================================================================================
# cheatsheet
o = [sec("cheatsheet")] + head("한 장 요약", "복사해서 바로 쓰는 함수 모양")
SHEET = ["// 함수 선언: 위에서 불러도 돼요", "function total(price, qty = 1) {", "  return price * qty;", "}", "",
         "// 화살표 함수: 담은 줄 아래에서", "const double = (n) => n * 2;", "const hello = () => \"어서 오세요\";", "",
         "// 함수를 값으로 넘기기 (콜백)", "setTimeout(() => {", "  console.log(\"라떼 나왔어요\");", "}, 2000);"]
ed = Ed(96, 190, 1100, SHEET, fs=28, tid="ed-sheet", h=720)
o.append(ed.html())
o.append(rect(1250, 190, 574, 720, CARD, border=(2, LINE), r=18))
o.append(label(1290, 220, "기억할 다섯 가지", INK, size=32))
for k, (a, b) in enumerate([("부르기", "이름 뒤에 ()"), ("넘기기", "() 없이 이름만"), ("{ } 를 쓰면", "return을 꼭 적어요"), ("let, const", "만든 { } 안에서만"), ("const 함수", "만든 줄 아래에서 불러요")]):
    o.append(label(1290, 290 + k * 120, e(a), [OR, OR, RED, PUR, MAG][k], size=30, attrs=STAGGER(1) if False else rise(1)))
    o.append(label(1290, 340 + k * 120, e(b), INK, size=28, weight=500, attrs=rise(1)))
W("cheatsheet", o, "오늘 쓴 모양을 한 장에 모았어요. 이름 있는 함수는 함수 선언으로, 짧은 계산은 화살표 함수로 써요. 함수를 넘길 때는 괄호 없이 이름만 쓰거나 그 자리에서 화살표 함수를 만들어 넘겨요. 중괄호를 쓴 화살표 함수에는 return을 꼭 적어요. let과 const는 만든 중괄호 안에서만 쓸 수 있어요. const에 담은 함수는 만든 줄 아래에서 불러요. 다음 70에서는 배열과 객체를 배워요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup",
        "why", "big", "smallest", "anatomy",
        "flow", "params", "count", "default", "return", "logret", "stop",
        "expr", "arrow", "shorten", "pycomp", "hoist", "hoist-how", "hoist-var", "hoist-late",
        "local", "block", "outer",
        "value", "pass", "callback", "timeout",
        "e-parens", "e-braces", "e-nan", "e-timeout", "e-names",
        "x-order", "x-discount", "x-bell", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER + ["toc"]), (set(want) ^ set(ORDER + ["toc"]))
ORDER[:] = want
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"},
                 "p1": {"description": "왜 필요한가와 첫 함수", "start": "why"},
                 "p2": {"description": "매개변수와 return", "start": "flow"},
                 "p3": {"description": "함수를 만드는 모양과 호이스팅", "start": "expr"},
                 "p4": {"description": "변수가 보이는 범위", "start": "local"},
                 "p5": {"description": "함수를 값으로 넘기기", "start": "value"},
                 "p6": {"description": "오류와 함정", "start": "e-parens"},
                 "end": {"description": "실제 상황과 정리", "start": "x-order"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", BL, "왜 필요한가와 첫 함수", "why", "anatomy"), ("Archive", GR, "매개변수와 return", "flow", "stop"), ("Code", MAG, "함수를 만드는 모양과 호이스팅", "expr", "hoist-late"),
          ("Lock", PUR, "변수가 보이는 범위", "local", "outer"), ("PaperPlane", OR, "함수를 값으로 넘기기", "value", "timeout"), ("Warning", RED, "오류와 함정", "e-parens", "e-names")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:38px;font-weight:700;color:{INK};word-break:keep-all">{e(h)}</p><p style="font-size:28px;color:{GRAY};white-space:nowrap">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 준비, {page["x-order"]}–{page["x-bell"]}쪽은 카페 예제 셋, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리예요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 함수가 왜 필요한지와 가장 작은 함수를 보고, 2파트에서 매개변수, 기본값, return을 다뤄요. 3파트는 함수 표현식과 화살표 함수, 그리고 호이스팅이에요. 4파트는 변수가 보이는 범위예요. 5파트에서 함수를 다른 함수에 값으로 넘기고, 6파트에서 자주 나는 오류를 봐요. 끝에서 카페 예제 세 개로 정리해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-02T09:00:00Z"}, "lists": "js", "title": "JS 4: 함수", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
