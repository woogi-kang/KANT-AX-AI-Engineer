"""Generates every slide of the JavaScript loops deck (68) and slides/deck.json.

Story: chapter 66 set up ~/js-basics (main.js only, run with `node main.js` in VS Code's terminal) and chapter 67 taught
operators, if and switch. Part 1: five console.log lines for five customers, the loop as four steps (start, condition,
body, update) with one color each, the shortest for, and the order the head runs in. Part 2: the three parts of the head,
Python's range beside each head, braces instead of indentation (Prettier shows what a missing brace does), a sum and a
count built in a loop. Part 3: while beside chapter 18's Python while, while when the number of turns is unknown, a while
that runs zero times against do...while (name only), the infinite loop that floods the terminal and Ctrl+C, for or while.
Part 4: break, continue, both on one loop, while (true) with break, a loop in a loop, the inner break, Python and JS in
one table. Part 5: commas in the head, const in the head, < against <=, counting the wrong way. Part 6: a booking
timetable, a price list by cups, a week of opening hours with switch. Then trouble and a cheat sheet.

Every terminal line is real: tools/run.js runs each tools/samples/*.js as main.js with `node main.js` in a pty (so node
colors numbers the way the VS Code terminal shows them) and keeps the output in tools/out/console.json. The infinite
loops run for three seconds, then Ctrl+C is pressed in that terminal; the lines are counted. Long runs of node-internal
`at` lines in errors are folded into one marked row. Python lines come from tools/py/compare.py (tools/out/python.txt).
Every sample is saved the way Prettier 3.8.1 writes it (the two broken ones are shown as typed). The terminal panel is
drawn; its text is node's.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review and teaching/*.tsx read for this deck):
1. one focal object per slide: the editor with main.js, the loop picture or the terminal; the rest small (framing.md 1)
2. one color per loop part on every slide: start blue, condition orange, body green, update purple (craft.md, Color)
3. terms are labelled on the code with leader tags in the part's color, not in cards (annotations.md)
4. say it once: the notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
5. values move instead of swapping: i, total and money change in place with text(), counts roll (motion.md)
6. a comparison changes one thing: the same loop with break and with continue, Python and JS of one task (teaching.md)
7. real chrome only where it helps: VS Code's dark editor (54's look) and its terminal panel
8. no empty bands: the editor or terminal runs to the caption line (craft.md, Restraint; framing.md 4)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""

import json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
CON = json.load(open(os.path.join(HERE, "out", "console.json")))["samples"]
NODEV = json.load(open(os.path.join(HERE, "out", "console.json")))["node"]
PYOUT = open(os.path.join(HERE, "out", "python.txt")).read().rstrip("\n").split("\n")
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG = "#A23B72"
JSC = "#A67C00"    # JS chapters' eyebrow color (66~70)
WEB = "#E8590C"
# the four parts of a loop, the same color on every slide
PC = {"start": BL, "cond": OR, "body": GR, "upd": PUR, "end": GRAY}
PBG = {"start": "#E5ECFA", "cond": "#F7EEDD", "body": "#E6F4EC", "upd": "#ECE7F8", "end": "#ECEDEF"}
PK = {"start": "시작", "cond": "조건", "body": "실행", "upd": "바꾸기"}
REAL = " 터미널 창은 그림이고, 글자는 VS Code 터미널처럼 node main.js를 실제로 실행한 결과예요. Node.js 22로 실행했어요."
PRET = " 코드는 저장할 때 Prettier가 맞춘 모양이에요."
PYREAL = " 파이썬 출력도 실제로 실행한 결과예요."


def e(s):
    return html.escape(s, quote=False)


def p(style, text, attrs=""):
    return f'<p{attrs} style="{style}">{text}</p>'


ORDER, SECTIONS = [], {}


def W(sid, parts, notes):
    ORDER.append(sid)
    with open(os.path.join(OUT, sid + ".html"), "w") as f:
        body = "\n".join(parts).replace("☕", '<span style="font-family:\'Noto Color Emoji\'">☕</span>')
        f.write(body + f"\n<aside>{e(notes)}</aside>\n</section>\n")


def sec(sid, transition="fade", bg="#F6F5F1"):
    return f'<section id="{sid}" data-transition="{transition}" style="background:{bg};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">'


def head(eyebrow, title, color=JSC):
    return [p(f"position:absolute;left:96px;top:48px;width:1728px;font-size:26px;font-weight:700;color:{color}", e(eyebrow), ' id="eyebrow"'),
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:52px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=962, order=None, left=96, w=1728):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:{left}px;top:{top}px;width:{w}px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, mono=False, attrs=""):
    """A leader label '← text' centred on y. No box."""
    at = (fade(order) if order else "") + attrs
    ws = f"width:{w}px;white-space:normal;word-break:keep-all;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.72:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def note(x, y, w, text, color=SUB, size=28, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


def chip(text, color, bg, fs=28, attrs="", mono=True):
    return p(f"display:inline-block;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.25;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:nowrap", e(text), attrs)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def tw(s, fs):
    """Rendered width of a code string: Hangul and the cup about one em, the rest 0.6 em (JetBrains Mono)."""
    return sum(fs * (1.0 if ('가' <= ch <= '힣' or ch == '☕') else 0.6) for ch in s)


def tint(order, x, y, w, h, color, alpha=0.22, attrs=""):
    alpha = min(alpha, 0.38)   # a tint is a highlight, not a box (boxcheck skips alpha < 0.4)
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = (fade(order) if order else "") + attrs
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},{alpha})"></div>'


def arrow_svg(order, d, color, width=5, head=True, dash=False):
    """A drawn path with an arrow head at its end (draws on at its step)."""
    mid = f'<marker id="ah{abs(hash(d)) % 99999}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>'
    mk = f' marker-end="url(#ah{abs(hash(d)) % 99999})"' if head else ""
    da = ' stroke-dasharray="10 10"' if dash else ""
    at = f' data-build-in="draw order {order}"' if order else ""
    return (f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">'
            f'<defs>{mid}</defs><path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{da}{mk}/></svg>')


LBL_, LOR_, LRED_, LGR_, LMAG_ = "#8FB8FF", "#F2C94C", "#FF8A80", "#7FD6A0", "#E79AC0"   # tags drawn on the dark editor
# ---------- syntax colors: VS Code Dark Modern ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
JS = {"ctl": "#C586C0", "kw": "#569CD6", "var": "#9CDCFE", "str": "#CE9178", "num": "#B5CEA8", "cls": "#4EC9B0", "fn": "#DCDCAA", "op": "#D4D4D4", "com": "#6A9955", "tp": "#569CD6"}
CTL = {"for", "while", "do", "if", "else", "break", "continue", "switch", "case", "default", "return", "in"}
KW = {"let", "const", "true", "false", "null", "undefined", "def", "True", "False", "None"}


def _span(c, s):
    return f'<span style="color:{c}">{e(s).replace(" ", "&#160;")}</span>'


def jsyn(line, py=False):
    out = []
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == " ":
            j = i
            while j < n and line[j] == " ":
                j += 1
            out.append("&#160;" * (j - i))
            i = j
        elif line.startswith("//", i) or (py and ch == "#"):
            out.append(_span(JS["com"], line[i:]))
            break
        elif ch == "`" and not py:
            j = i + 1
            buf = [_span(JS["str"], "`")]
            while j < n and line[j] != "`":
                if line.startswith("${", j):
                    k = line.index("}", j)
                    buf.append(_span(JS["tp"], "${") + jsyn(line[j + 2:k]) + _span(JS["tp"], "}"))
                    j = k + 1
                else:
                    k = j
                    while k < n and line[k] != "`" and not line.startswith("${", k):
                        k += 1
                    buf.append(_span(JS["str"], line[j:k]))
                    j = k
            buf.append(_span(JS["str"], "`"))
            out.append("".join(buf))
            i = j + 1
        elif py and ch == "f" and i + 1 < n and line[i + 1] == '"':
            j = line.index('"', i + 2)
            seg = line[i + 2:j]
            buf = [_span(JS["kw"], "f"), _span(JS["str"], '"')]
            for part in re.split(r"(\{[^}]*\})", seg):
                if part.startswith("{"):
                    buf.append(_span(JS["tp"], "{") + jsyn(part[1:-1], True) + _span(JS["tp"], "}"))
                elif part:
                    buf.append(_span(JS["str"], part))
            buf.append(_span(JS["str"], '"'))
            out.append("".join(buf))
            i = j + 1
        elif ch in "\"'":
            j = line.index(ch, i + 1)
            out.append(_span(JS["str"], line[i:j + 1]))
            i = j + 1
        elif ch.isdigit():
            j = i
            while j < n and (line[j].isdigit() or line[j] == "."):
                j += 1
            out.append(_span(JS["num"], line[i:j]))
            i = j
        elif ch.isalpha() or ch == "_":
            j = i
            while j < n and (line[j].isalnum() or line[j] == "_"):
                j += 1
            w = line[i:j]
            prev = line[:i].rstrip()
            if w in CTL:
                c = JS["ctl"]
            elif w in KW:
                c = JS["kw"]
            elif w == "console":
                c = JS["cls"]
            elif prev.endswith(".") or (j < n and line[j] == "("):
                c = JS["fn"]
            elif re.match(r"^[가-힣]", w):
                c = JS["op"]
            else:
                c = JS["var"]
            out.append(_span(c, w))
            i = j
        else:
            out.append(_span(JS["op"], ch))
            i += 1
    return "".join(out)


def pysyn(line):
    return jsyn(line, py=True)


ED_TABH, ED_PAD = 54, 18


class Ed:
    """An editor box; remembers its geometry so overlays can be placed on line i, column c."""
    def __init__(self, left, top, w, lines, fname="main.js", fs=30, start=1, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", syn=jsyn, line_attrs=None, mark=None, icon="JS", icolor="#E8C547", nums=None):
        self.left, self.top, self.w, self.lines, self.fs, self.start, self.lh = left, top, w, lines, fs, start, lh
        self.gut = int(fs * 0.6 * len(str(start + len(lines) - 1)) + 68)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder, self.syn = tid, attrs, fname, folder, syn
        self.line_attrs, self.mark = line_attrs or {}, mark or {}
        self.icon, self.icolor = icon, icolor
        self.nums = nums

    def ly(self, i):
        return self.top + ED_TABH + ED_PAD + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, col_text):
        return self.left + self.gut + tw(col_text, self.fs)

    def seg(self, i, before, s, pad=2):
        """(x, y, w, h) of text s that follows before on line i."""
        x = self.cx(i, before)
        return (x - pad, self.ly(i) + 2, tw(s, self.fs) + 2 * pad, self.fs * self.lh - 4)

    def band(self, i, n=1):
        return (self.left + self.gut - 8, self.ly(i), self.w - self.gut - 4, n * self.fs * self.lh)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lh = self.fs * self.lh
        rows = []
        for k, l in enumerate(self.lines):
            la = self.line_attrs.get(k, "")
            body = self.mark[k] if k in self.mark else (self.syn(l) if l else "&#160;")
            rows.append(f'<div{la} style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", self.nums[k] if self.nums else str(self.start + k))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{JS['op']}", body) + '</div>')
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:20px;font-weight:900;color:{self.icolor}", self.icon)
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


def sample(name):
    return CON[name]["code"].rstrip("\n").split("\n")


def PyEd(left, top, w, lines, **kw):
    kw.setdefault("fname", "basics.ipynb")
    kw.setdefault("folder", "파이썬 · 18")
    return Ed(left, top, w, lines, syn=pysyn, icon="Py", icolor="#5E9FD8", **kw)


def outbox(left, top, w, lines, fs=26, attrs="", label="출력", h=None):
    """A Python cell's output under its code (dark like the notebook's output area)."""
    lh = fs * 1.45
    hh = h or int(lh * len(lines) + 36 + 34)
    rows = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;color:#E6E6E6;white-space:pre", e(l)) for l in lines)
    return (f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{hh}px;background:#2A2A2A;border-radius:12px;padding:12px 24px;box-sizing:border-box">'
            + p(f"font-family:{SANS};font-size:18px;font-weight:700;color:#8B949E;line-height:28px", label) + rows + '</div>')


# ---------- VS Code terminal panel (dark, like the editor) ----------
# Students run main.js with `node main.js` in VS Code's terminal (Terminal > New Terminal).
TM_BG, TM_FG, TM_DIM, TM_YEL, TM_TAB = "#181818", "#CCCCCC", "#8A8A8A", "#E5E510", "#9D9D9D"
ANSI = {"33": TM_YEL, "90": TM_DIM, "32": "#0DBC79", "31": "#F14C4C", "36": "#11A8CD"}
CON_TABH = 50


def ansi_html(s):
    """Text with node's terminal colors (\x1b[33m numbers, \x1b[90m stack lines) as spans."""
    out, col = [], None
    for part in re.split(r"(\x1b\[[0-9;]*m)", s):
        m = re.fullmatch(r"\x1b\[([0-9;]*)m", part)
        if m:
            code = m.group(1)
            col = ANSI.get(code) if code not in ("0", "39", "") else None
            continue
        if part:
            t = e(part)
            out.append(f'<span style="color:{col}">{t}</span>' if col else t)
    return "".join(out)


def plain(s):
    return re.sub(r"\x1b\[[0-9;]*m", "", s)


class Con:
    """The VS Code terminal after `$ node main.js`. Row k sits at ry(k); the command line is above row 0."""

    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", rh=None, cmd="node main.js", prompt_after=False, cmd_order=None):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.rh = rh or round(fs * 1.6)
        self.cmd, self.prompt_after, self.cmd_order = cmd, prompt_after, cmd_order
        n = len(rows) + 1 + (1 if prompt_after else 0)
        self.h = h or (CON_TABH + 10 + self.rh * n + 14)
        self.tid, self.attrs = tid, attrs

    def ry(self, k):
        return self.top + CON_TABH + 10 + (k + 1) * self.rh

    def rcy(self, k):
        return self.ry(k) + self.rh / 2

    def _row(self, y, body, at="", bg="transparent", color=TM_FG, font=None):
        fs = self.fs
        return (f'<div{at} style="position:absolute;left:0;top:{y}px;width:{self.w}px;height:{self.rh}px;box-sizing:border-box;padding:0 24px;display:flex;flex-direction:row;align-items:center;background:{bg}">'
                + p(f"font-family:{font or MONO};font-size:{fs}px;line-height:1.2;color:{color};white-space:pre", body) + '</div>')

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        tabs = "".join(f'<span style="font-family:{SANS};font-size:17px;letter-spacing:0.5px;line-height:{CON_TABH - 6}px;padding:0 14px;'
                       + (f'color:#E7E7E7;border-bottom:2px solid #0078D4' if t == "TERMINAL" else f'color:{TM_TAB};border-bottom:2px solid transparent') + f'">{t}</span>'
                       for t in ("PROBLEMS", "OUTPUT", "TERMINAL"))
        out = [f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{TM_BG};border:1px solid #2B2B2B;border-radius:14px;overflow:hidden">',
               f'<div style="height:{CON_TABH}px;border-bottom:1px solid #2B2B2B;display:flex;flex-direction:row;align-items:flex-end;padding-left:10px">{tabs}</div>']
        top0 = CON_TABH + 10
        cat = rise(self.cmd_order) if self.cmd_order else ""
        out.append(self._row(top0, f'<span style="color:#0DBC79">$</span> {e(self.cmd)}', cat))
        for k, r in enumerate(self.rows):
            y = top0 + (k + 1) * self.rh
            at = (rise(r["order"]) if r.get("order") else "") + r.get("attrs", "")
            kind = r.get("kind", "log")
            if kind == "more":
                body, color, font = e(r["text"]), "#D7A64A", SANS   # our note inside the terminal, not node's output
            elif r.get("html"):
                body, color, font = r["html"], TM_FG, None
            else:
                body, color, font = ansi_html(r["text"]), TM_FG, None
            if r.get("dim"):
                color = TM_DIM
            out.append(self._row(y, body, at, r.get("bg", "transparent"), color, font))
        if self.prompt_after:
            k = len(self.rows)
            at = rise(self.rows[-1]["order"]) if self.rows and self.rows[-1].get("order") else ""
            out.append(self._row(top0 + (k + 1) * self.rh, f'<span style="color:#0DBC79">$</span> <span style="background:{TM_FG};color:{TM_BG}">&#160;</span>', at))
        out.append('</div>')
        return "".join(out)


def tlines(name):
    """Terminal lines of a real run. An error's long list of node-internal `at` lines is folded into one marked row."""
    out = list(CON[name]["lines"])
    # fold: keep the first `at` line, replace the rest of the run of `at` lines
    res, i = [], 0
    while i < len(out):
        t = plain(out[i])
        if t.startswith("    at "):
            j = i
            while j < len(out) and plain(out[j]).startswith("    at "):
                j += 1
            res.append(out[i])
            if j - i > 1:
                res.append({"kind": "more", "text": f"    … node 안쪽 at 줄 {j - i - 1}개는 줄였어요"})
            i = j
        else:
            res.append(out[i])
            i += 1
    return res


def crows(name, orders=None, limit=None, step=None):
    """Terminal rows of a real run. orders: one build order per row (or one for all); step: order of the first row, +1 each."""
    rs = [dict(r) if isinstance(r, dict) else {"kind": "log", "text": r} for r in tlines(name)][:limit]
    for k, r in enumerate(rs):
        if isinstance(orders, list):
            r["order"] = orders[k]
        elif orders:
            r["order"] = orders
        elif step:
            r["order"] = step + k
    return rs


def colored(text, color, bg, order=None, extra=""):
    """A span already in its final tint; MARK() makes the tint fade in on its step."""
    at = MARK(order) if order else ""
    return f'<span{at} style="color:{color};background:{bg};border-radius:6px;padding:0 4px;{extra}">{text}</span>'


def headline(spans, fs):
    """A for head drawn big: spans = [(text, part or None, order)]."""
    out = []
    for t, part, o in spans:
        if part == "semi":
            out.append(colored(e(t), RED, "#F8E1E1", o))
        elif part:
            out.append(colored(e(t).replace(" ", "&#160;"), PC[part], PBG[part], o))
        else:
            out.append(f'<span style="color:{INK}">{e(t).replace(" ", "&#160;")}</span>')
    return "".join(out)


# ======================================================================
# cover
# ======================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 68</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;padding-bottom:14px;color:#F6F5F1">반복문으로<br>같은 일 여러 번 하기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">for, while, break, continue<br>파이썬에서 배운 반복을 JS로 옮겨요</p>']
# a loop drawn as four stations on a ring
CX, CY, R = 1490, 540, 230
pts = {"start": (CX - R, CY), "cond": (CX, CY - R), "body": (CX + R, CY), "upd": (CX, CY + R)}
cov.append(f'<div style="position:absolute;left:{CX - R}px;top:{CY - R}px;width:{2 * R}px;height:{2 * R}px;border-radius:50%;border:6px dashed #4A5262"></div>')
for k, part in enumerate(["start", "cond", "body", "upd"]):
    x, y = pts[part]
    cov.append(f'<div{rise(2 + k)} style="position:absolute;left:{x - 95}px;top:{y - 46}px;width:190px;height:92px;border-radius:46px;background:{PC[part]};display:flex;align-items:center;justify-content:center">'
               + p(f"font-size:34px;font-weight:900;color:#FFFFFF;background:{PC[part]}", PK[part]) + '</div>')
cov.append(p(f"position:absolute;left:{CX - 140}px;top:{CY - 30}px;width:280px;text-align:center;font-family:{MONO};font-size:44px;font-weight:700;color:#F2C94C", "i++", rise(6)))
cov.append(shine(7, "cov-h1"))
W("cover", cov, "반복문은 같은 일을 정한 횟수만큼, 또는 조건이 맞는 동안 되풀이해요. 18에서 파이썬의 for, range, while, break, continue를 배웠어요. 오늘은 같은 반복을 자바스크립트로 옮겨요. 반복은 시작, 조건, 실행, 바꾸기 네 단계가 도는 고리예요. 오늘 모든 장에서 이 네 단계를 같은 색으로 칠해요.")
ORDER.append("toc")

# ======================================================================
# setup
# ======================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "오늘 고칠 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 250 + i * 90
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:36px;font-weight:700;line-height:72px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 36) + 30, y + 36, t_, c_, 1, 28))
tv = Con(96, 470, 800, [dict(kind="log", text=NODEV, order=1)], fs=32, rh=58, cmd="node -v", tid="con-v")
o.append(tv.html())
o.append(tag(96, int(tv.top + tv.h + 46), "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 28, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal (Windows Ctrl+`, Mac control+`)"), ("node main.js 치기", "결과가 그 아래에 바로 찍혀요"), ("main.js를 고치면 저장하고 다시 실행", "↑ 키로 방금 친 명령을 다시 불러요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1000px;top:{y}px;width:824px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(t_)) + p(f"font-family:{SANS if re.search('[가-힣]', s2) else MONO};font-size:{24 if re.search('[가-힣]', s2) else 22}px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("출력은 모두 VS Code 터미널에서 봐요. 저장만 해서는 다시 실행되지 않아요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더의 main.js 하나로 실습해요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 열어요. 단축키는 Windows Ctrl+백틱, Mac control+백틱이에요. node -v를 쳐서 버전이 나오면 준비가 끝났어요. 오늘은 예제마다 main.js의 내용을 바꿔 쓰고 저장한 뒤 node main.js를 쳐요. 저장만 해서는 다시 실행되지 않으니 꼭 다시 쳐요. 위쪽 화살표 키를 누르면 방금 친 명령이 다시 나와요. console.log가 찍은 값은 그 터미널에 나와요. 버전 출력은 이 자료를 만든 Node.js 22의 실제 결과예요.")

# ======================================================================
# part 1: why, big picture, smallest, order
# ======================================================================
EB1 = "1 · 왜 필요한가와 큰 그림"
o = [sec("why")] + head(EB1, "손님 다섯 명을 부르려고 같은 줄을 다섯 번 썼어요")
ed = Ed(96, 200, 860, sample("why"), fs=44, tid="ed-why")
o.append(ed.html())
con = Con(1010, 200, 814, crows("why"), fs=30, rh=60, tid="con-why")
o.append(con.html())
o.append(box(1, round(ed.cx(0, 'console.log("')) - 3, round(ed.ly(0)) + 4, round(tw("1", 44)) + 6, round(5 * 44 * 1.5) - 8, OR, 5, 10))
o.append(tag(96, int(ed.top + ed.h + 64), "숫자만 다르고 나머지는 같아요", OR, 1, 34, lead=False))
o.append(tag(96, int(ed.top + ed.h + 140), "손님이 100명이면 100줄을 써야 해요", RED, 2, 34, lead=False))
pe_ = PyEd(1010, int(con.top + con.h + 46), 814, ["for i in range(1, 6):", '    print(f"{i}번 손님")'], fs=30, attrs=rise(3))
o.append(pe_.html())
o.append(tag(1010, int(pe_.top + pe_.h + 44), "18에서는 for와 range로 두 줄에 썼어요", BL, 3, 28, lead=False))
o.append(caption("같은 일을 되풀이하는 문법이 반복문이에요. JS에서는 어떻게 쓰는지 봐요.", 940, 4))
W("why", o, "같은 줄을 손으로 여러 번 쓰는 대신 반복문으로 되풀이해요. 왼쪽 main.js는 손님 번호를 다섯 줄로 찍어요. 숫자만 다르고 나머지는 똑같아요. 손님이 100명이면 100줄을 쓰고, 문구를 바꾸려면 100줄을 다 고쳐야 해요. 18에서는 파이썬의 for와 range로 두 줄에 썼어요. 오늘은 같은 일을 자바스크립트의 for로 써요." + REAL)

# big picture
o = [sec("big")] + head(EB1, "반복은 시작, 조건, 실행, 바꾸기 네 단계가 도는 고리예요")
# flow: start -> cond (diamond) -> body -> upd -> back to cond; cond false -> end
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:420px;width:250px;height:110px;border-radius:20px;background:{PBG["start"]};border:4px solid {BL};display:flex;align-items:center;justify-content:center">' + p(f"font-size:36px;font-weight:900;color:{BL}", "① 시작") + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:480px;top:360px;width:230px;height:230px;transform:rotate(45deg);border-radius:18px;background:{PBG["cond"]};border:4px solid {OR}"></div>')
o.append(p(f"position:absolute;left:470px;top:440px;width:250px;text-align:center;font-size:36px;font-weight:900;color:{OR}", "② 조건", rise(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:880px;top:420px;width:250px;height:110px;border-radius:20px;background:{PBG["body"]};border:4px solid {GR};display:flex;align-items:center;justify-content:center">' + p(f"font-size:36px;font-weight:900;color:{GR}", "③ 실행") + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:880px;top:700px;width:250px;height:110px;border-radius:20px;background:{PBG["upd"]};border:4px solid {PUR};display:flex;align-items:center;justify-content:center">' + p(f"font-size:36px;font-weight:900;color:{PUR}", "④ 바꾸기") + '</div>')
o.append(f'<div{rise(5)} style="position:absolute;left:470px;top:760px;width:250px;height:100px;border-radius:20px;background:#ECEDEF;border:4px dashed {GRAY};display:flex;align-items:center;justify-content:center">' + p(f"font-size:32px;font-weight:700;color:{GRAY}", "반복 끝") + '</div>')
o.append(arrow_svg(1, "M346,475 L420,475", BL))
o.append(arrow_svg(3, "M766,475 L862,475", GR))
o.append(p(f"position:absolute;left:782px;top:420px;font-size:26px;font-weight:700;color:{GR}", "true", fade(3)))
o.append(arrow_svg(4, "M1005,530 L1005,682", PUR))
o.append(arrow_svg(4, "M880,755 C770,755 712,640 690,572", PUR, dash=True))
o.append(arrow_svg(5, "M595,648 L595,742", GRAY))
o.append(p(f"position:absolute;left:500px;top:670px;font-size:26px;font-weight:700;color:{GRAY}", "false", fade(5)))
# the for head with the same colors
o.append(p(f"position:absolute;left:1220px;top:250px;font-size:28px;font-weight:700;color:{GRAY}", "for 머리 한 줄에 셋이 들어가요", fade(6)))
HL = [("for (", None, None), ("let i = 1", "start", 6), ("; ", None, None), ("i <= 5", "cond", 6), ("; ", None, None), ("i++", "upd", 6), (") {", None, None)]
o.append(p(f"position:absolute;left:1220px;top:310px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.7;white-space:nowrap", headline(HL, 30), fade(6)))
o.append(p(f"position:absolute;left:1220px;top:370px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.7;white-space:nowrap", "&#160;&#160;" + colored(e("console.log(i);"), GR, PBG["body"], 6), fade(6)))
o.append(p(f"position:absolute;left:1220px;top:430px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.7;color:{INK}", "}", fade(6)))
o.append(caption("조건이 true면 실행하고 바꾼 뒤 다시 물어요. false가 되는 순간 반복이 끝나요.", 940, 7))
W("big", o, "반복은 시작, 조건, 실행, 바꾸기 네 단계가 도는 고리예요. 시작은 처음 한 번만 해요. 조건을 물어서 true면 중괄호 안을 실행하고, 값을 바꾼 뒤 다시 조건으로 돌아가요. 조건이 false가 되면 반복을 끝내고 다음 줄로 가요. 자바스크립트의 for는 시작, 조건, 바꾸기 셋을 머리 한 줄에 세미콜론으로 나눠 적어요. 오늘 모든 장에서 시작은 파랑, 조건은 주황, 실행은 초록, 바꾸기는 보라로 칠해요.")

# smallest
o = [sec("smallest")] + head(EB1, "다섯 줄이 세 줄이 됐어요")
L = sample("smallest")
ed = Ed(96, 200, 900, L, fs=42, tid="ed-small")
o.append(ed.html())
con = Con(1060, 200, 764, crows("smallest", 2), fs=34, rh=80, tid="con-small")
o.append(con.html())
o.append(tag(1060, int(con.top + con.h + 46), "2번 줄 하나가 다섯 번 실행됐어요", GRAY, 2, 28, lead=False))
o.append(lspot(1, 96, 200, 900, ed.h, ed.ly(0), 42 * 1.5, ED_BG, JSC))
o.append(tag(96, int(ed.top + ed.h + 70), "for 머리: 1부터 5까지 1씩 늘려요", JSC, 1, 32, lead=False))
o.append(lspot(2, 96, 200, 900, ed.h, ed.ly(1), 42 * 1.5, ED_BG, GR))
o.append(tag(96, int(ed.top + ed.h + 150), "중괄호 안: 한 바퀴마다 실행해요", GR, 2, 32, lead=False))
o.append(lspot_off(3))
o.append(tag(96, int(ed.top + ed.h + 230), "100명이면 5를 100으로만 바꿔요", BL, 3, 32, lead=False))
o.append(caption("for 머리가 몇 번 돌지 정하고, 중괄호 안이 그만큼 실행돼요.", 940, 3))
W("smallest", o, "for 머리가 몇 번 돌지 정하고, 중괄호 안이 그만큼 실행돼요. 첫 줄은 i를 1에서 시작해 5 이하인 동안 1씩 늘리라는 뜻이에요. 중괄호 안의 console.log가 한 바퀴마다 실행돼서 1번 손님부터 5번 손님까지 다섯 줄이 찍혀요. 백틱 안의 i 자리에는 그때의 i 값이 들어가요. 템플릿 문자열은 66에서 배웠어요. 손님이 100명이면 5를 100으로만 바꾸면 돼요." + REAL + PRET)

# order of the head
o = [sec("order")] + head(EB1, "for는 시작을 한 번 하고, 조건, 실행, 바꾸기를 돌아요")
L = sample("trace")
ed = Ed(96, 200, 900, L, fs=40, tid="ed-order")
o.append(ed.html())
fs = 40
segs = {"start": ed.seg(0, "for (", "let i = 0"), "cond": ed.seg(0, "for (let i = 0; ", "i < 3"), "upd": ed.seg(0, "for (let i = 0; i < 3; ", "i++")}
# value boxes
o.append(p(f"position:absolute;left:1060px;top:210px;font-size:28px;font-weight:700;color:{GRAY}", "i의 값"))
o.append(p(f"position:absolute;left:1060px;top:250px;width:150px;height:110px;border-radius:16px;background:{PBG['start']};font-family:{MONO};font-size:60px;font-weight:700;line-height:110px;text-align:center;color:{BL}", "3", ' id="v-i" data-start="?"'))
o.append(p(f"position:absolute;left:1260px;top:210px;font-size:28px;font-weight:700;color:{GRAY}", "i &lt; 3"))
o.append(p(f"position:absolute;left:1260px;top:250px;width:220px;height:110px;border-radius:16px;background:{PBG['cond']};font-family:{MONO};font-size:52px;font-weight:700;line-height:110px;text-align:center;color:{OR}", "false", ' id="v-c" data-start="?"'))
con = Con(1060, 420, 764, [dict(r, order=k + 2) for k, r in enumerate(crows("trace"))], fs=30, tid="con-order")
o.append(con.html())
# step 1 start
o.append(box(1, *[round(v) for v in segs["start"]], BL, 5, 8))
o.append(text(1, "v-i", "0"))
o.append(text(1, "v-c", "true"))
o.append(run(2, *[round(v) for v in ed.band(1)]))
o.append(box(3, *[round(v) for v in segs["upd"]], PUR, 5, 8))
o.append(text(3, "v-i", "1"))
o.append(text(4, "v-i", "2"))
o.append(text(5, "v-i", "3"))
o.append(text(5, "v-c", "false"))
o.append(run(5, *[round(v) for v in ed.band(3)]))
o.append(run_off(6))
STEPS = [("1", "let i = 0 → 0 < 3 true → 0 찍기"), ("2", "i++ → 1 < 3 true → 1 찍기"), ("3", "i++ → 2 < 3 true → 2 찍기"), ("4", "i++ → 3 < 3 false → 끝")]
for k, (n_, t_) in enumerate(STEPS):
    o.append(p(f"position:absolute;left:96px;top:{int(ed.top + ed.h + 50) + k * 70}px;font-family:{MONO};font-size:28px;font-weight:700;line-height:1.5;color:{SUB};white-space:nowrap",
               f'<span style="color:{JSC}">{n_}바퀴</span>&#160;&#160;' + e(t_).replace("true", f'<span style="color:{GR}">true</span>').replace("false", f'<span style="color:{RED}">false</span>'), rise([2, 3, 4, 5][k])))
o.append(caption("조건은 실행보다 먼저 물어요. i가 3이 되면 실행하지 않고 끝나요.", 962, 6))
W("order", o, "for는 시작을 처음 한 번만 하고, 그다음부터는 조건, 실행, 바꾸기를 돌아요. i를 0으로 만들고 0 < 3을 물어요. true라서 0을 찍어요. 한 바퀴가 끝나면 i++로 1이 되고 다시 조건을 물어요. 이렇게 0, 1, 2를 찍어요. i가 3이 되면 3 < 3이 false라서 중괄호 안을 실행하지 않고 반복 밖의 끝을 찍어요. i++는 67에서 배운 1 더하기예요. 중괄호 안은 세 번, 조건은 네 번 물었어요." + REAL)

# ======================================================================
# part 2: for in detail
# ======================================================================
EB2 = "2 · for 자세히"
o = [sec("head3")] + head(EB2, "for 머리는 세미콜론 두 개로 세 칸을 나눠요")
fs = 72
HL = [("for (", None, None), ("let i = 0", "start", 1), (";", "semi", 5), (" ", None, None), ("i < 5", "cond", 2), (";", "semi", 5), (" ", None, None), ("i++", "upd", 3), (") {", None, None)]
X0, Y0 = 150, 470
LH3 = fs * 1.5
o.append(p(f"position:absolute;left:{X0}px;top:{Y0}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.5;white-space:nowrap", headline(HL, fs)))
o.append(p(f"position:absolute;left:{X0}px;top:{Y0 + LH3:.0f}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.5;white-space:nowrap", "&#160;&#160;" + colored(e("console.log(i);").replace(" ", "&#160;"), GR, PBG["body"], 4)))
o.append(p(f"position:absolute;left:{X0}px;top:{Y0 + 2 * LH3:.0f}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.5;color:{INK}", "}"))
# x of each part: every colored span has 4px padding on each side
xs = X0 + tw("for (", fs) + 4
xc = X0 + tw("for (let i = 0; ", fs) + 8 + 8 + 4
xu = X0 + tw("for (let i = 0; i < 5; ", fs) + 8 * 4 + 4
LBL = [("start", xs, tw("let i = 0", fs), "시작", "처음 한 번만 해요", 1), ("cond", xc, tw("i < 5", fs), "조건", "true인 동안 돌아요", 2), ("upd", xu, tw("i++", fs), "바꾸기", "한 바퀴가 끝날 때마다", 3)]
for part, x, w_, k_, d_, od in LBL:
    cx = x + w_ / 2
    o.append(f'<div{fade(od)} style="position:absolute;left:{cx - 2:.0f}px;top:{Y0 - 74}px;width:4px;height:64px;background:{PC[part]}"></div>')
    o.append(p(f"position:absolute;left:{cx - 200:.0f}px;top:{Y0 - 180}px;width:400px;text-align:center;font-size:36px;font-weight:900;color:{PC[part]}", k_ + f'<br><span style="font-size:28px;font-weight:700;color:{SUB}">{e(d_)}</span>', fade(od)))
o.append(tag(X0 + tw("  console.log(i);", fs) + 60, Y0 + LH3 * 1.5, "중괄호 안이 반복할 부분이에요", GR, 4, 32, lead=True))
o.append(tag(X0 + tw("}", fs) + 80, Y0 + LH3 * 2.5, "칸 사이는 세미콜론이에요", RED, 5, 32, lead=False))
o.append(caption("let i는 for 안에서만 쓰는 이름이에요. 반복 밖에서 쓰면 어떻게 되는지는 69에서 봐요.", 940, 6))
W("head3", o, "for 머리는 세미콜론 두 개로 시작, 조건, 바꾸기 세 칸을 나눠요. 첫 칸 let i = 0은 처음 한 번만 실행해요. 둘째 칸 i < 5는 한 바퀴를 돌기 전마다 물어요. 셋째 칸 i++는 중괄호 안을 다 실행한 뒤마다 실행해요. 칸 사이는 세미콜론이에요. 파이썬 range처럼 쉼표를 쓰면 오류가 나요. 그 오류는 5파트에서 봐요. 머리에서 만든 i는 반복 안에서 쓰는 이름이에요. 반복 밖에서 i를 쓰면 어떻게 되는지는 69 함수 챕터에서 다뤄요.")

# range table
o = [sec("range")] + head(EB2, "18의 range를 for 머리로 바꿔 적어요")
RG = [("range(5)", ("let i = 0", "i < 5", "i++"), "range1", PYOUT[0], "0부터, 5는 빠져요"), ("range(1, 6)", ("let i = 1", "i <= 5", "i++"), "range2", PYOUT[1], "끝까지 넣으려면 <="),
      ("range(0, 10, 2)", ("let i = 0", "i < 10", "i += 2"), "range3", PYOUT[2], "2씩 뛰기"), ("range(5, 0, -1)", ("let i = 5", "i > 0", "i--"), "range4", PYOUT[3], "거꾸로 세기")]
for j, h_ in enumerate(["파이썬 · 18", "자바스크립트 for 머리", "터미널에 찍힌 값"]):
    o.append(p(f"position:absolute;left:{[96, 560, 1390][j]}px;top:212px;font-size:28px;font-weight:700;color:{GRAY}", h_))
for k, (py, (a, b, c), nm, pyo, why_) in enumerate(RG):
    y = 270 + k * 168
    at = rise(k + 1)
    vals = " ".join(plain(r) for r in CON[nm]["lines"])
    o.append(f'<div{at} style="position:absolute;left:96px;top:{y}px;width:1728px;height:150px;border-top:2px solid {LINE}"></div>')
    o.append(p(f"position:absolute;left:96px;top:{y + 26}px;font-family:{MONO};font-size:32px;font-weight:700;color:{INK};white-space:nowrap", e(py), at))
    o.append(p(f"position:absolute;left:96px;top:{y + 82}px;font-family:{MONO};font-size:22px;color:{GRAY};white-space:nowrap", e(pyo), at))
    hl = [("for (", None, None), (a, "start", None), ("; ", None, None), (b, "cond", None), ("; ", None, None), (c, "upd", None), (")", None, None)]
    o.append(p(f"position:absolute;left:560px;top:{y + 30}px;font-family:{MONO};font-size:32px;font-weight:700;line-height:1.5;white-space:nowrap", headline(hl, 32), at))
    o.append(p(f"position:absolute;left:1390px;top:{y + 26}px;font-family:{MONO};font-size:34px;font-weight:700;color:{INK};white-space:pre", e(vals.replace(" ", "  ")), at))
    o.append(p(f"position:absolute;left:1390px;top:{y + 84}px;font-size:24px;font-weight:700;color:{OR}", e(why_), at))
o.append(underline(5, 560 + round(tw("for (let i = 1; i ", 32)) + 16, 560 + round(tw("for (let i = 1; i <=", 32)) + 16, 270 + 168 + 86, RED, 5))
o.append(caption("range는 끝 숫자가 빠지지만, for는 조건에 적은 대로 돌아요.", 962, 5))
W("range", o, "18의 range를 for 머리로 바꿔 적으면 시작, 조건, 바꾸기가 보여요. range(5)는 0부터 4까지라서 i < 5예요. range(1, 6)은 1부터 5까지예요. 끝 숫자 6이 빠지는 대신, for에서는 i <= 5처럼 끝까지 넣는다고 적을 수 있어요. 2씩 뛰려면 바꾸기 칸에 i += 2를, 거꾸로 세려면 시작을 크게 두고 i--를 적어요. 터미널에는 한 줄에 하나씩 찍힌 값을 옆으로 모아 적었어요." + REAL + PYREAL)

# braces
o = [sec("braces")] + head(EB2, "반복할 범위는 들여쓰기가 아니라 중괄호가 정해요")
L1 = sample("nobrace")
P1 = ["for (let i = 1; i <= 3; i++) console.log(`${i}번 손님`);", 'console.log("주문 받기");']
o.append(p(f"position:absolute;left:96px;top:200px;font-size:28px;font-weight:700;color:{RED}", "중괄호 없이 썼어요"))
ed1 = Ed(96, 250, 900, L1, fs=24, tid="ed-nb1")
o.append(ed1.html())
o.append(p(f"position:absolute;left:96px;top:{ed1.top + ed1.h + 18}px;font-size:28px;font-weight:700;color:{RED}", "저장하면 Prettier가 이렇게 바꿔요", fade(1)))
ed2 = Ed(96, ed1.top + ed1.h + 66, 900, P1, fs=20, tid="ed-nb2", attrs=rise(1))
o.append(ed2.html())
con1 = Con(96, ed2.top + ed2.h + 24, 900, crows("nobrace", 2), fs=22, rh=33, tid="con-nb")
o.append(con1.html())
o.append(box(3, 96 + 6, round(con1.ry(3)) + 2, 888, 34, RED, 4, 6))
o.append(p(f"position:absolute;left:1060px;top:200px;font-size:28px;font-weight:700;color:{GR}", "중괄호로 감쌌어요", fade(4)))
ed3 = Ed(1060, 250, 764, sample("brace"), fs=24, tid="ed-br", attrs=rise(4))
o.append(ed3.html())
con2 = Con(1060, ed3.top + ed3.h + 24, 764, crows("brace", 5), fs=22, rh=33, tid="con-br")
o.append(con2.html())
o.append(tag(1060, con2.top + con2.h + 48, "파이썬은 들여쓰기 4칸, JS는 { }", BL, 6, 28, lead=False))
o.append(caption("한 줄이라도 { }로 감싸요. Prettier가 들여쓰기를 맞추니 줄이 어디에 붙었는지 바로 보여요.", 940, 6))
W("braces", o, "자바스크립트에서 반복할 범위는 들여쓰기가 아니라 중괄호가 정해요. 왼쪽 위처럼 중괄호 없이 두 줄을 들여 쓰면 첫 줄만 반복돼요. 저장하면 Prettier가 첫 줄을 for 머리 옆에 붙이고 둘째 줄을 맨 앞으로 빼서 보여 줘요. 실제로 주문 받기는 한 번만 찍혀요. 오른쪽처럼 중괄호로 감싸면 두 줄이 같이 세 번 돌아요. 파이썬은 들여쓰기 4칸이 범위를 정했지만, 자바스크립트는 들여쓰기를 무시해요. 한 줄이라도 늘 중괄호로 감싸요." + REAL + " 왼쪽 위 코드만 손으로 친 모양이고, 나머지는 Prettier가 맞춘 모양이에요.")

# sum
o = [sec("sum")] + head(EB2, "합계는 반복 앞에서 0으로 만들고 안에서 더해요")
L = sample("sum")
ed = Ed(96, 200, 940, L, fs=32, tid="ed-sum")
o.append(ed.html())
o.append(lspot(1, 96, 200, 940, ed.h, ed.ly(0), 32 * 1.5, ED_BG, BL))
o.append(tag(96, int(ed.top + ed.h + 50), "let total = 0은 반복 밖, 맨 앞에", BL, 1, 30, lead=False))
o.append(lspot(2, 96, 200, 940, ed.h, ed.ly(2), 32 * 1.5, ED_BG, GR))
o.append(tag(96, int(ed.top + ed.h + 114), "total += i: 한 바퀴마다 i를 더해요 (67)", GR, 2, 30, lead=False))
o.append(lspot_off(3))
TT = [(i, i * (i + 1) // 2) for i in range(1, 11)]
o.append(p(f"position:absolute;left:1060px;top:206px;font-size:28px;font-weight:700;color:{GRAY}", "i"))
o.append(p(f"position:absolute;left:1280px;top:206px;font-size:28px;font-weight:700;color:{GRAY}", "더한 뒤 total"))
o.append(f'<div{STAGGER(2, 90)} style="position:absolute;left:1060px;top:250px;width:764px;display:flex;flex-direction:column">'
         + "".join(f'<div style="height:52px;display:flex;flex-direction:row;align-items:center;border-bottom:1px solid {LINE}">'
                   + p(f"width:220px;font-family:{MONO};font-size:30px;font-weight:700;color:{PUR}", str(i))
                   + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{GR}", str(t)) + '</div>' for i, t in TT) + '</div>')
con = Con(96, 760, 900, [dict(r, order=3, html=f'1부터 10까지 더하면 <span{COUNT(3, 1200)}>55</span>') for r in crows("sum")], fs=30, tid="con-sum")
o.append(con.html())
o.append(caption("밖에서 만든 total에 반복 안에서 쌓아요. 18의 파이썬과 같은 모양이에요.", 962, 4))
W("sum", o, "합계는 반복 앞에서 total을 0으로 만들고, 반복 안에서 한 바퀴마다 더해요. let total = 0은 for보다 위에 있어서 반복이 끝난 뒤에도 쓸 수 있어요. 오른쪽 표처럼 1, 3, 6, 10으로 늘다가 i가 10일 때 55가 돼요. 마지막 줄은 반복이 다 끝난 뒤 한 번만 실행돼서 55를 찍어요. 18에서 파이썬으로 합계를 쌓은 모양과 같아요. total += i는 67에서 배운 복합 대입이에요." + REAL)

# count with if
o = [sec("count")] + head(EB2, "반복 안에 if를 넣으면 맞는 것만 셀 수 있어요")
L = sample("count")
ed = Ed(96, 200, 860, L, fs=34, tid="ed-count")
o.append(ed.html())
o.append(box(1, *[round(v) for v in ed.seg(2, "  if (", "n % 3 === 0")], OR, 5, 8))
o.append(tag(96, int(ed.top + ed.h + 60), "n % 3 === 0: 3으로 나눈 나머지가 0 (67)", OR, 1, 30, lead=False))
o.append(tag(96, int(ed.top + ed.h + 130), "맞을 때만 count++가 실행돼요", GR, 2, 30, lead=False))
G0x, G0y, cw_, ch_ = 1060, 210, 124, 100
cells = []
for n in range(1, 31):
    r_, c_ = (n - 1) // 6, (n - 1) % 6
    hit = n % 3 == 0
    st = f"position:absolute;left:{c_ * cw_}px;top:{r_ * ch_}px;width:{cw_ - 14}px;height:{ch_ - 14}px;border-radius:14px;font-family:{MONO};font-size:34px;font-weight:700;line-height:{ch_ - 14}px;text-align:center;"
    if hit:
        cells.append(f'<div{rise(2)}{DELAY(n * 25)} style="{st}background:{GR};color:#FFFFFF">{n}</div>')
    else:
        cells.append(f'<div style="{st}background:#ECEDEF;color:#9AA0A6">{n}</div>')
o.append(f'<div style="position:absolute;left:{G0x}px;top:{G0y}px;width:{6 * cw_}px;height:{5 * ch_}px">' + "".join(cells) + '</div>')
con = Con(1060, 740, 730, [dict(r, order=3, html=f'3의 배수는 <span{COUNT(3, 1000)}>10</span>개') for r in crows("count")], fs=30, tid="con-count")
o.append(con.html())
o.append(caption("for는 1부터 30까지 다 돌고, if가 그중에서 고른 것만 세요.", 962, 4))
W("count", o, "반복 안에 if를 넣으면 조건에 맞는 것만 골라서 셀 수 있어요. for는 n을 1부터 30까지 30번 돌아요. 한 바퀴마다 if가 n을 3으로 나눈 나머지가 0인지 물어요. 맞을 때만 count++가 실행돼요. 오른쪽 그림에서 초록 칸이 count가 1씩 늘어난 자리예요. 다 돌고 나면 count는 10이에요. 나머지 연산자 %와 ===는 67에서 배웠어요." + REAL)

# ======================================================================
# part 3: while
# ======================================================================
EB3 = "3 · while과 무한 반복"
o = [sec("while")] + head(EB3, "while은 18의 파이썬 while과 거의 같아요")
PY = ["count = 1", "while count <= 3:", '    print(f"{count}번째")', "    count += 1", 'print("끝, count는", count)']
JL = sample("while-basic")
je = Ed(1000, 200, 824, JL, fs=30, tid="ed-wh")
pe = PyEd(96, 200, 820, PY, fs=30, h=je.h)
o.append(pe.html())
o.append(outbox(96, je.top + je.h + 30, 820, PYOUT[4:8], fs=26, h=266))
o.append(je.html())
con = Con(1000, je.top + je.h + 30, 824, crows("while-basic"), fs=26, rh=48, tid="con-wh")
o.append(con.html())
# same parts, same colors on both sides
MAPS = [(pe, 0, "", "count = 1", "start"), (pe, 1, "while ", "count <= 3", "cond"), (pe, 3, "    ", "count += 1", "upd"),
        (je, 0, "let ", "count = 1", "start"), (je, 1, "while (", "count <= 3", "cond"), (je, 3, "  ", "count++", "upd")]
for k, (ed_, i_, pre, s_, part) in enumerate(MAPS):
    order = {"start": 1, "cond": 2, "upd": 3}[part]
    o.append(tint(order, *ed_.seg(i_, pre, s_), PC[part], 0.45))
o.append(tint(2, *pe.band(2), GR, 0.25))
o.append(tint(2, *je.band(2), GR, 0.25))
o.append(tag(round(je.cx(1, "while (count <= 3) {") + 20), je.cy(1), "괄호 ( )와 중괄호 { }", LOR_, 4, 26))
o.append(tag(round(pe.cx(1, "while count <= 3:") + 20), pe.cy(1), "콜론과 들여쓰기", LBL_, 4, 26))
o.append(caption("시작, 조건, 바꾸기가 둘 다 있어요. 조건은 괄호로 감싸고 범위는 { }로 정해요.", 962, 4))
W("while", o, "while은 18에서 배운 파이썬 while과 거의 같아요. 왼쪽 파이썬과 오른쪽 자바스크립트는 같은 일을 해요. 시작 count = 1, 조건 count <= 3, 바꾸기 count에 1 더하기가 둘 다 있어요. 다른 점은 두 가지예요. 조건을 소괄호로 감싸고, 반복할 범위를 콜론과 들여쓰기 대신 중괄호로 정해요. 1 더하기는 67에서 배운 count++로 써요. for는 셋을 머리 한 줄에 모았고, while은 셋을 따로 적어요." + REAL + PYREAL)

# money: unknown number of turns
o = [sec("money")] + head(EB3, "몇 번 돌지 모를 때 while을 써요")
L = sample("while-money")
ed = Ed(96, 200, 900, L, fs=30, tid="ed-money", lh=1.7)
o.append(ed.html())
o.append(tint(None, *ed.seg(2, "while (", "money >= 4500"), OR, 0.45))
for j, h_ in enumerate(["money", "money >= 4500", "cups"]):
    o.append(p(f"position:absolute;left:{[1076, 1316, 1656][j]}px;top:206px;font-family:{MONO};font-size:26px;font-weight:700;color:{GRAY}", e(h_)))
MR = [("10000", "true", "0 → 1", 1), ("5500", "true", "1 → 2", 2), ("1000", "false", "2", 3)]
for k, (m, c, cu, od) in enumerate(MR):
    y = 256 + k * 110
    o.append(f'<div{rise(od)} style="position:absolute;left:1060px;top:{y}px;width:764px;height:96px;box-sizing:border-box;padding-left:16px;border-top:2px solid {LINE};display:flex;flex-direction:row;align-items:center">'
             + p(f"width:240px;font-family:{MONO};font-size:36px;font-weight:700;color:{BL}", m)
             + p(f"width:340px;font-family:{MONO};font-size:36px;font-weight:700;color:{GR if c == 'true' else RED}", c)
             + p(f"font-family:{MONO};font-size:36px;font-weight:700;color:{PUR}", e(cu)) + '</div>')
con = Con(1060, 640, 764, [dict(r, order=4) for r in crows("while-money")], fs=34, rh=80, tid="con-money")
o.append(con.html())
o.append(note(96, int(ed.top + ed.h + 40), 900, "1만 원으로 4500원짜리를 몇 잔 살 수 있는지 미리 알 수 없어요. \"4500원 이상 남아 있는 동안\"은 적을 수 있어요.", SUB, 28, fade(1)))
o.append(caption("횟수가 정해져 있으면 for, \"~인 동안\"만 알면 while이에요.", 962, 5))
W("money", o, "몇 번 돌지 미리 모를 때는 while을 써요. 1만 원으로 4500원짜리 커피를 몇 잔 살 수 있는지 처음에는 몰라요. 대신 4500원 이상 남아 있는 동안 산다는 조건은 적을 수 있어요. 오른쪽 표처럼 10000일 때와 5500일 때는 true라서 사고, 1000이 되면 false라서 멈춰요. 그래서 두 잔, 남은 돈 1000원이에요. 18에서 파이썬으로 푼 문제를 그대로 옮겼어요." + REAL)

# zero turns and do...while
o = [sec("dowhile")] + head(EB3, "while은 먼저 묻고, do...while은 먼저 한 번 해요")
L = sample("while-zero")
ed = Ed(96, 200, 1000, L, fs=30, tid="ed-dw")
o.append(ed.html())
o.append(tint(1, *ed.band(1, 3), GRAY, 0.35))
o.append(tag(round(ed.left + ed.w + 24), ed.cy(2), "3000 >= 4500이 false: 한 번도 안 돌아요", GRAY, 1, 28))
o.append(tint(2, *ed.band(5, 3), GR, 0.3))
o.append(tag(round(ed.left + ed.w + 24), ed.cy(6), "먼저 한 번 실행하고 나서 물어요", GR, 2, 28))
o.append(tint(2, *ed.seg(8, "} while (", "money >= 4500"), OR, 0.45))
con = Con(96, int(ed.top + ed.h + 30), 1000, [dict(r, order=3) for r in crows("while-zero")], fs=28, tid="con-dw")
o.append(con.html())
o.append(note(1180, 700, 640, "do...while은 이런 모양이 있다는 것만 알아 두면 돼요. 수업 예제는 while로 써요.", SUB, 28, fade(4)))
o.append(caption("조건이 처음부터 false면 while은 0번, do...while은 1번 돌아요.", 962, 4))
W("dowhile", o, "while은 실행하기 전에 먼저 조건을 물어요. 돈이 3000원이라 3000 >= 4500이 false예요. 그래서 위쪽 while은 한 번도 돌지 않아요. 아래쪽 do...while은 중괄호 안을 먼저 한 번 실행하고, 끝에서 조건을 물어요. 그래서 조건이 false인데도 한 줄이 찍혀요. do...while은 이름과 모양만 알아 두면 돼요. 파이썬에는 이 문법이 없고, 수업 예제는 while로 써요." + REAL)

# infinite loop
o = [sec("infinite")] + head(EB3, "바꾸기를 빼먹으면 반복이 끝나지 않아요")
L = sample("infinite")
ed = Ed(96, 200, 800, L[:3] + [""] + L[3:], fs=38, tid="ed-inf", nums=["1", "2", "3", "", "4"], lh=1.7)
o.append(ed.html())
o.append(f'<div{fade(1)} style="position:absolute;left:{ed.left + ed.gut - 10 + tw("  ", 38):.0f}px;top:{ed.ly(3) + 6:.0f}px;width:{tw("count++;", 38) + 20:.0f}px;height:{38 * 1.7 - 12:.0f}px;border:3px dashed {LRED_};border-radius:8px;box-sizing:border-box"></div>')
o.append(p(f"position:absolute;left:{ed.left + ed.gut:.0f}px;top:{ed.ly(3):.0f}px;font-family:{MONO};font-size:38px;line-height:{38 * 1.7:.1f}px;color:{LRED_};white-space:pre", "  count++;", fade(1)))
o.append(tag(ed.left + ed.gut + tw("  count++;", 38) + 30, ed.cy(3), "이 줄이 빠졌어요", LRED_, 1, 28))
o.append(tag(96, int(ed.top + ed.h + 60), "count가 계속 1이라 조건이 늘 true예요", RED, 1, 30, lead=False))
inf = CON["infinite"]
n_inf = inf["total"] - 1          # the last line is the ^C the terminal echoes
o.append(tag(96, int(ed.top + ed.h + 130), f"3초 만에 같은 줄이 {n_inf:,}번 찍혔어요", OR, 2, 30, lead=False))
rows = [dict(kind="log", text=l, order=2, attrs=DELAY(k * 70)) for k, l in enumerate(inf["lines"][:7])]
rows += [dict(kind="more", text=f"… 같은 줄이 {n_inf - 8:,}번 더", order=2, attrs=DELAY(560))]
rows += [dict(kind="log", text=inf["tail"][-2], order=2, attrs=DELAY(630)), dict(kind="log", text=inf["tail"][-1], order=3)]
con = Con(960, 200, 864, rows, fs=30, rh=52, tid="con-inf", prompt_after=True)
o.append(con.html())
# Ctrl+C keycaps under the terminal
ky = int(ed.top + ed.h + 210)
def keycap(x, y, t, w):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:76px;border-radius:12px;background:#FFFFFF;border:2px solid #C9CED8;box-shadow:0 5px 0 #C9CED8;display:flex;align-items:center;justify-content:center">'
            + p(f"font-family:{SANS};font-size:32px;font-weight:700;color:{INK}", e(t)) + '</div>')
o.append(f'<div id="keys" {SLIDE(3, 0, 30)} style="position:absolute;left:96px;top:{ky}px;width:800px;height:82px">' + keycap(0, 0, "Ctrl", 140) + p(f"position:absolute;left:158px;top:14px;font-size:36px;font-weight:700;color:{GRAY}", "+") + keycap(200, 0, "C", 90)
         + p(f"position:absolute;left:330px;top:2px;width:470px;font-size:28px;font-weight:700;line-height:1.4;color:{RED};word-break:keep-all", "터미널을 누르고 Ctrl+C<br>Mac도 control+C예요") + '</div>')
o.append(caption("그냥 두면 줄이 끝없이 쌓여요. 터미널에서 Ctrl+C로 멈춰요.", 962, 4))
W("infinite", o, "반복 안에서 조건의 값을 바꾸지 않으면 반복이 끝나지 않아요. 앞에서 본 while에서 count++ 줄을 빼먹었어요. count가 계속 1이라 1 <= 3이 늘 true예요. 이걸 무한 반복이라고 해요. 터미널에 1번째가 끝없이 찍혀요. 실제로 3초 동안 " + f"{n_inf:,}" + "줄이 찍혔어요. 멈추려면 터미널을 한 번 누르고 Ctrl+C를 눌러요. Mac도 Command가 아니라 control+C예요. 터미널에 ^C가 찍히고 프롬프트 $가 다시 나오면 멈춘 거예요. 18에서 노트북의 반복을 Ctrl+C로 멈춘 것과 같아요. 가운데 줄은 줄여서 보여 줬어요." + REAL)

# how to stop
o = [sec("stop")] + head(EB3, "Ctrl+C로 멈추고, 고쳐서 저장한 뒤 다시 실행해요")
ST = [("터미널을 누르고 Ctrl+C", "Mac도 control+C (Command가 아니에요)", RED), ("main.js에 바꾸기 줄을 넣고 저장해요", "count++;", PUR), ("다시 실행해요", "node main.js", GR)]
for i, (t_, s_, c_) in enumerate(ST):
    y = 240 + i * 215
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:96px;top:{y}px;width:1000px;display:flex;flex-direction:row;align-items:center;gap:30px">'
             + num(i + 1, c_, 52) + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:38px;font-weight:700;color:{INK};word-break:keep-all", e(t_))
             + p(f"font-family:{MONO};font-size:28px;color:{c_}", e(s_)) + '</div></div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1180px;top:230px;width:644px;border-radius:20px;background:#FFFFFF;border:2px solid {LINE};padding:36px 40px;box-sizing:border-box">'
         + p(f"font-size:30px;font-weight:700;color:{GRAY}", "18의 파이썬과 같아요")
         + f'<div style="margin-top:30px;display:flex;flex-direction:row;align-items:center;gap:20px">' + p(f"width:64px;height:64px;flex:none;border-radius:12px;background:#ECEDEF;font-size:34px;line-height:64px;text-align:center;color:{INK}", "■") + p(f"font-size:30px;line-height:1.4;color:{INK};word-break:keep-all", "18: ■ 버튼이나 Ctrl+C로 멈췄어요") + '</div>'
         + f'<div style="margin-top:30px;display:flex;flex-direction:row;align-items:center;gap:20px">' + p(f"width:64px;height:64px;flex:none;border-radius:12px;background:{TM_BG};font-family:{MONO};font-size:28px;line-height:64px;text-align:center;color:{TM_FG}", "^C") + p(f"font-size:30px;line-height:1.4;color:{INK};word-break:keep-all", "터미널에 ^C가 찍히고 $가 다시 나오면 멈춘 거예요") + '</div>'
         + p(f"margin-top:36px;font-size:28px;line-height:1.5;color:{RED};font-weight:700;word-break:keep-all", "고치기 전에 다시 실행하면 또 끝나지 않아요.") + '</div>')
o.append(caption("while을 쓰면 실행하기 전에 \"조건을 바꾸는 줄이 안에 있나?\"부터 봐요.", 940, 5))
W("stop", o, "무한 반복에 빠지면 Ctrl+C로 멈추고, 고쳐서 저장한 뒤 다시 실행해요. 줄이 쌓이는 터미널을 한 번 누르고 Ctrl+C를 눌러요. Mac에서도 Command가 아니라 control 키예요. ^C가 찍히고 $가 다시 나오면 반복이 멈춘 거예요. 그다음 main.js에 빠진 count++ 줄을 넣고 저장한 뒤 node main.js를 다시 쳐요. 18의 노트북에서 네모 정지 버튼이나 Ctrl+C로 멈춘 것과 같아요. 고치기 전에 다시 실행하면 같은 코드가 또 돌아서 또 끝나지 않아요.")

# for or while
o = [sec("forwhile")] + head(EB3, "같은 네 단계를 for는 한 줄에, while은 따로 적어요")
FL = ["for (let i = 1; i <= 3; i++) {", "  console.log(i);", "}"]
WL = ["let i = 1;", "while (i <= 3) {", "  console.log(i);", "  i++;", "}"]
fe = Ed(96, 200, 820, FL, fs=32, tid="ed-fw1")
we = Ed(1004, 200, 820, WL, fs=32, tid="ed-fw2")
o.append(fe.html())
o.append(we.html())
for ed_, i_, pre, s_, part, od in [(fe, 0, "for (", "let i = 1", "start", 1), (fe, 0, "for (let i = 1; ", "i <= 3", "cond", 1), (fe, 0, "for (let i = 1; i <= 3; ", "i++", "upd", 1), (fe, 1, "  ", "console.log(i);", "body", 1),
                                   (we, 0, "", "let i = 1;", "start", 2), (we, 1, "while (", "i <= 3", "cond", 2), (we, 2, "  ", "console.log(i);", "body", 2), (we, 3, "  ", "i++;", "upd", 2)]:
    o.append(tint(od, *ed_.seg(i_, pre, s_), PC[part], 0.45))
for ed_ in (fe, we):
    o.append(p(f"position:absolute;left:{ed_.left}px;top:{ed_.top + ed_.h + 18}px;font-family:{MONO};font-size:28px;color:{INK};white-space:pre", f'<span style="font-family:{SANS};font-size:24px;font-weight:700;color:{GRAY}">출력</span>   1   2   3'))
TB = [("", "for", "while"), ("언제", "횟수를 알 때", "\"~인 동안\"만 알 때"), ("예", "1번부터 5번 손님까지", "돈이 남아 있는 동안"), ("바꾸기", "머리에 있어서 덜 빼먹어요", "직접 적어야 해요")]
for k, (a, b, c) in enumerate(TB):
    y = 650 + k * 70
    col = GRAY if k == 0 else INK
    o.append(f'<div{rise(3)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:62px;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center">'
             + p(f"width:240px;font-size:28px;font-weight:700;color:{GRAY}", e(a)) + p(f"width:744px;font-size:30px;font-weight:700;color:{BL if k == 0 else col};word-break:keep-all", e(b))
             + p(f"font-size:30px;font-weight:700;color:{OR if k == 0 else col};word-break:keep-all", e(c)) + '</div>')
W("forwhile", o, "for와 while은 같은 네 단계를 다른 자리에 적어요. 왼쪽 for는 시작, 조건, 바꾸기를 머리 한 줄에 모았어요. 오른쪽 while은 시작을 위에, 조건을 머리에, 바꾸기를 중괄호 안 맨 끝에 따로 적어요. 둘 다 1, 2, 3을 찍어요. 손님 번호처럼 횟수를 알면 for, 돈이 남아 있는 동안처럼 조건만 알면 while을 써요. for는 바꾸기가 머리에 있어서 빼먹을 일이 적어요." + REAL)

# ======================================================================
# part 4: break, continue, nested
# ======================================================================
EB4 = "4 · 멈추기, 건너뛰기, 겹치기"
o = [sec("break")] + head(EB4, "break는 반복을 그 자리에서 끝내요")
L = sample("break")
ed = Ed(96, 200, 1030, L, fs=34, tid="ed-break", lh=1.7)
o.append(ed.html())
o.append(tint(1, *ed.band(1), OR, 0.25))
o.append(tint(2, *ed.seg(3, "    ", "break;"), RED, 0.5))
o.append(tag(ed.cx(3, "    break;") + 30, ed.cy(3), "여기서 for 밖으로 나가요", LRED_, 2, 28))
con = Con(1170, 200, 654, crows("break", step=None, orders=[1, 1, 1, 1, 2]), fs=28, rh=58, tid="con-break")
o.append(con.html())
o.append(tag(1170, int(con.top + con.h + 46), "6잔부터 10잔은 돌지 않아요", GRAY, 3, 28, lead=False))
o.append(note(96, int(ed.top + ed.h + 40), 1030, "for 머리는 10잔까지 돌라고 했지만, 5잔에서 2만 원을 넘어서 멈췄어요.", SUB, 28, fade(3)))
o.append(caption("break는 if 안에 둬요. 찾았으면 더 볼 필요가 없을 때 써요.", 962, 4))
W("break", o, "break를 만나면 반복을 그 자리에서 끝내고 반복 밖으로 나가요. for 머리는 1잔부터 10잔까지 돌라고 했어요. 한 잔에 4500원이라 4잔까지는 2만 원 안이에요. 5잔은 22500원이라 if가 true가 되고, 문구를 찍은 뒤 break로 나가요. 그래서 6잔부터 10잔은 돌지 않아요. break 아래 console.log도 그 바퀴에서는 실행되지 않아요. 18에서 배운 파이썬 break와 같고, 줄 끝에 세미콜론만 붙어요." + REAL)

o = [sec("continue")] + head(EB4, "continue는 이번 바퀴만 건너뛰고 다음 바퀴로 가요")
L = sample("continue")
ed = Ed(96, 200, 1000, L, fs=34, tid="ed-cont", lh=1.7)
o.append(ed.html())
o.append(tint(1, *ed.seg(2, "    ", "continue;"), BL, 0.5))
ax = ed.cx(2, "    continue;") + 16
hx_ = ed.cx(0, "for (let table = 1; table <= 6; ") + tw("table++", 34) / 2
o.append(arrow_svg(1, f"M{ax:.0f},{ed.cy(2):.0f} C{hx_ + 40:.0f},{ed.cy(2):.0f} {hx_:.0f},{ed.cy(1):.0f} {hx_:.0f},{ed.ly(0) + 50:.0f}", "#5B8DEF"))
o.append(tag(ax + 20, ed.cy(3), "바꾸기 table++로 가요", LBL_, 1, 28, lead=False))
o.append(tint(2, *ed.band(4), GRAY, 0.35))
o.append(tag(96, int(ed.top + ed.h + 50), "회색 줄은 4번일 때만 건너뛰어요", GRAY, 2, 28, lead=False))
rows = crows("continue")
rows = rows[:3] + [dict(kind="more", text="4번은 안 찍혔어요", order=2)] + rows[3:]
con = Con(1160, 200, 664, rows, fs=28, rh=56, tid="con-cont")
o.append(con.html())
o.append(note(1160, int(con.top + con.h + 36), 664, "while에서 continue는 조건으로 바로 가요. 바꾸기 줄이 continue보다 위에 있어야 해요.", SUB, 28, fade(3)))
o.append(caption("빼고 싶은 경우가 하나뿐일 때 continue가 편해요.", 962, 4))
W("continue", o, "continue를 만나면 이번 바퀴의 남은 줄을 건너뛰고 다음 바퀴로 가요. 4번 테이블은 고장이라 안내하지 않아요. table이 4일 때 if가 true가 되고 continue로 가서 아래 console.log를 건너뛰어요. for에서는 바꾸기 칸 table++로 가서 5번부터 이어서 돌아요. while에서 continue를 쓰면 바꾸기를 거치지 않고 조건으로 바로 가요. 그래서 바꾸기 줄이 continue 아래에 있으면 무한 반복이 돼요." + REAL)

# break vs continue side by side
o = [sec("jump")] + head(EB4, "같은 반복에서 break는 끝내고, continue는 한 칸 넘어가요")
A, B = sample("cmp-break"), sample("cmp-continue")
ea = Ed(96, 200, 840, A, fs=30, tid="ed-ja")
eb = Ed(984, 200, 840, B, fs=30, tid="ed-jb")
o.append(ea.html())
o.append(eb.html())
o.append(tint(1, *ea.seg(2, "    ", "break;"), RED, 0.5))
o.append(tint(2, *eb.seg(2, "    ", "continue;"), BL, 0.5))
def numline(x0, y0, kept, stop, order, color, kind):
    out = []
    for n in range(1, 6):
        x = x0 + (n - 1) * 150
        on = n in kept
        st = f"position:absolute;left:{x}px;top:{y0}px;width:110px;height:110px;border-radius:50%;font-family:{MONO};font-size:48px;font-weight:700;line-height:110px;text-align:center;"
        if on:
            out.append(f'<div{rise(order)}{DELAY(n * 60)} style="{st}background:{GR};color:#FFFFFF">{n}</div>')
        else:
            out.append(f'<div style="{st}background:#ECEDEF;color:#B5BAC3">{n}</div>')
    if kind == "break":
        out.append(arrow_svg(order, f"M{x0 + 150 + 110:.0f},{y0 + 55} C{x0 + 330:.0f},{y0 + 55} {x0 + 330:.0f},{y0 + 200} {x0 + 380:.0f},{y0 + 200} L{x0 + 700:.0f},{y0 + 200}", color))
        out.append(p(f"position:absolute;left:{x0 + 400}px;top:{y0 + 214}px;font-size:28px;font-weight:700;color:{color}", "3에서 반복 밖으로", fade(order)))
    else:
        out.append(arrow_svg(order, f"M{x0 + 150 + 55:.0f},{y0 + 116} C{x0 + 260:.0f},{y0 + 200} {x0 + 450:.0f},{y0 + 200} {x0 + 450 + 55:.0f},{y0 + 122}", color))
        out.append(p(f"position:absolute;left:{x0 + 170}px;top:{y0 + 214}px;font-size:28px;font-weight:700;color:{color}", "3만 건너뛰고 4, 5", fade(order)))
    return "".join(out)
o.append(numline(110, 660, [1, 2], 3, 1, RED, "break"))
o.append(numline(998, 660, [1, 2, 4, 5], 3, 2, BL, "continue"))
o.append(p(f"position:absolute;left:96px;top:596px;font-family:{MONO};font-size:26px;font-weight:700;color:{RED}", "break → 1, 2", fade(1)))
o.append(p(f"position:absolute;left:984px;top:596px;font-family:{MONO};font-size:26px;font-weight:700;color:{BL}", "continue → 1, 2, 4, 5", fade(2)))
o.append(caption("두 코드는 break와 continue 한 단어만 달라요.", 962, 3))
W("jump", o, "두 코드는 한 단어만 달라요. i가 3일 때 왼쪽은 break, 오른쪽은 continue를 만나요. break는 반복을 끝내서 1과 2만 찍혀요. continue는 3만 건너뛰고 4와 5를 이어서 찍어요. 둘 다 i가 3인 바퀴에서는 console.log까지 가지 않아요. 다른 점은 그다음에 반복을 계속하느냐예요. 18의 파이썬 비교와 같은 숫자로 맞췄어요." + REAL)

# while (true) + break
o = [sec("whiletrue")] + head(EB4, "while (true)는 break가 유일한 출구예요")
L = sample("while-true")
ed = Ed(96, 200, 940, L, fs=32, tid="ed-wt")
o.append(ed.html())
o.append(tint(1, *ed.seg(2, "while (", "true"), OR, 0.5))
o.append(tag(round(ed.cx(2, "while (true) {") + 24), ed.cy(2), "조건이 늘 true", LOR_, 1, 26))
o.append(tint(2, *ed.seg(6, "    ", "break;"), RED, 0.5))
o.append(tag(round(ed.cx(6, "    break;") + 24), ed.cy(6), "10번 줄로 나가요", LRED_, 3, 26))
for j, h_ in enumerate(["day", "stamps", ">= 10"]):
    o.append(p(f"position:absolute;left:{[1076, 1316, 1576][j]}px;top:206px;font-family:{MONO};font-size:26px;font-weight:700;color:{GRAY}", e(h_)))
for k in range(4):
    d, s = k + 1, 3 * (k + 1)
    y = 252 + k * 96
    hit = s >= 10
    o.append(f'<div{rise(2 if not hit else 3)}{DELAY(k * 120 if not hit else 0)} style="position:absolute;left:1060px;top:{y}px;width:764px;height:84px;box-sizing:border-box;padding-left:16px;border-top:2px solid {LINE};display:flex;flex-direction:row;align-items:center">'
             + p(f"width:224px;font-family:{MONO};font-size:34px;font-weight:700;color:{PUR}", str(d)) + p(f"width:240px;font-family:{MONO};font-size:34px;font-weight:700;color:{PUR}", str(s))
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{RED if hit else GRAY}", "true → break" if hit else "false") + '</div>')
con = Con(1060, 680, 764, [dict(r, order=3) for r in crows("while-true")], fs=30, tid="con-wt")
o.append(con.html())
o.append(caption("끝나는 조건을 반복 중간에 확인하고 싶을 때 이 모양을 써요.", 962, 4))
W("whiletrue", o, "while (true)는 조건이 늘 true라서 안쪽의 break가 유일한 출구예요. 하루에 도장을 3개씩 받고, 10개 이상이 되면 break로 나가요. 오른쪽 표처럼 3, 6, 9일 때는 계속 돌고, 넷째 날 12개가 되면 나가요. 반복이 끝난 뒤 마지막 줄이 4일째에 도장 12개를 찍어요. break를 빼먹으면 3파트의 무한 반복이 돼서 Ctrl+C로 멈춰야 해요. 18의 while True와 break를 그대로 옮긴 모양이에요." + REAL)

# nested
o = [sec("nested")] + head(EB4, "안쪽 반복이 한 바퀴를 다 돌아야 바깥이 한 칸 가요")
L = sample("nested")
ed = Ed(96, 200, 1000, L, fs=30, tid="ed-nest")
o.append(ed.html())
o.append(tint(1, *ed.band(0), BL, 0.25))
o.append(tint(2, *ed.band(1, 3), GR, 0.18))
o.append(tag(round(ed.left + ed.w + 20), ed.cy(0), "바깥: dan 2, 3", BL, 1, 26))
o.append(tag(round(ed.left + ed.w + 20), ed.cy(1), "안쪽: i 1, 2, 3", GR, 2, 26))
con = Con(96, int(ed.top + ed.h + 36), 1000, crows("nested", [3, 3, 3, 4, 4, 4]), fs=26, rh=46, tid="con-nest")
o.append(con.html())
GX, GY = 1270, 460
for i in (1, 2, 3):
    o.append(p(f"position:absolute;left:{GX + (i - 1) * 190}px;top:{GY - 56}px;width:170px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:{GR}", f"i = {i}", fade(2)))
for d in (2, 3):
    o.append(p(f"position:absolute;left:{GX - 148}px;top:{GY + (d - 2) * 150 + 40}px;font-family:{MONO};font-size:26px;font-weight:700;color:{BL}", f"dan {d}", fade(3 if d == 2 else 4)))
    for i in (1, 2, 3):
        o.append(f'<div{rise(3 if d == 2 else 4)}{DELAY(i * 120)} style="position:absolute;left:{GX + (i - 1) * 190}px;top:{GY + (d - 2) * 150}px;width:170px;height:130px;border-radius:16px;background:{PBG["body"]};border:3px solid {GR};display:flex;flex-direction:column;align-items:center;justify-content:center">'
                 + p(f"font-family:{MONO};font-size:24px;color:{SUB}", f"{d} x {i}") + p(f"font-family:{MONO};font-size:44px;font-weight:700;color:{GR}", str(d * i)) + '</div>')
o.append(caption("바깥 2바퀴 × 안쪽 3바퀴라서 모두 6줄이 찍혀요.", 962, 5))
W("nested", o, "반복 안에 반복을 넣으면 안쪽 반복이 한 바퀴를 다 돌아야 바깥이 한 칸 가요. 바깥 for는 dan을 2와 3으로 돌아요. dan이 2일 때 안쪽 for가 i를 1, 2, 3으로 다 돌아서 2단 세 줄을 찍어요. 그다음 바깥이 dan을 3으로 바꾸고, 안쪽이 다시 1부터 돌아요. 바깥 2바퀴 곱하기 안쪽 3바퀴라서 6줄이에요. 안쪽 반복은 바깥과 다른 이름을 써야 해요. 18에서 파이썬으로 만든 구구단과 같은 모양이에요." + REAL)

# inner break
o = [sec("innerbreak")] + head(EB4, "안쪽 반복의 break는 안쪽 반복만 멈춰요")
L = sample("nested-break")
ed = Ed(96, 200, 1000, L, fs=30, tid="ed-ib", lh=1.7)
o.append(ed.html())
o.append(tint(1, *ed.seg(4, "      ", "break;"), RED, 0.5))
ax = ed.cx(4, "      break;") + 16
ex = ed.cx(8, "  console.log(`${row}줄: ${line}`);") + 24
o.append(arrow_svg(1, f"M{ax:.0f},{ed.cy(4):.0f} C{ex + 60:.0f},{ed.cy(4):.0f} {ex + 60:.0f},{ed.cy(8):.0f} {ex:.0f},{ed.cy(8):.0f}", LRED_))
o.append(tag(ex + 50, ed.cy(8), "9번 줄로 가요", LRED_, 1, 26))
o.append(tint(2, *ed.band(1), BL, 0.25))
o.append(tag(round(ed.left + ed.w + 20), ed.cy(1), "바깥 바퀴마다 빈 글자로", BL, 2, 26))
con = Con(1160, 420, 664, crows("nested-break", 3), fs=28, rh=56, tid="con-ib")
o.append(con.html())
o.append(note(1160, int(con.top + con.h + 36), 664, "바깥 반복은 row 4까지 다 돌았어요. 바깥까지 한 번에 멈추는 법은 수업에서 다루지 않아요.", SUB, 28, fade(4)))
o.append(caption("break는 자기를 감싼 가장 가까운 반복 하나만 끝내요.", 962, 4))
W("innerbreak", o, "break는 자기를 감싼 가장 가까운 반복 하나만 끝내요. 바깥 for가 한 바퀴 돌 때마다 line을 빈 글자로 만들어요. 안쪽 for는 i가 row보다 커지면 break해요. 그러면 안쪽 반복만 끝나고, 바깥 반복 안의 다음 줄인 console.log로 가서 그 줄을 찍어요. 바깥 반복은 계속 돌아서 1줄부터 4줄까지 컵이 하나씩 늘어요. line += 은 66에서 배운 글자 잇기와 67의 복합 대입을 같이 쓴 거예요. 18의 파이썬에서도 안쪽 break는 안쪽만 멈췄어요." + REAL)

# python vs js table
o = [sec("pyjs")] + head(EB4, "파이썬 반복과 JS 반복을 한 표에 모았어요")
PJ = [("정한 횟수", "for i in range(1, 6):", "for (let i = 1; i <= 5; i++) {"), ("조건이 맞는 동안", "while money >= 4500:", "while (money >= 4500) {"), ("반복할 범위", "콜론과 들여쓰기 4칸", "{ }  (들여쓰기는 Prettier가 2칸)"),
      ("1 더하기", "i += 1", "i++;  또는  i += 1;"), ("멈추기, 건너뛰기", "break / continue", "break; / continue;"), ("먼저 한 번 실행", "없어요", "do { } while (조건);"), ("무한 반복 멈추기", "■ 버튼, Ctrl+C", "터미널에서 Ctrl+C")]
for j, h_ in enumerate(["", "파이썬 · 18", "자바스크립트 · 68"]):
    o.append(p(f"position:absolute;left:{[96, 480, 1100][j]}px;top:200px;font-size:28px;font-weight:700;color:{[GRAY, BL, JSC][j]}", h_))
for k, (a, b, c) in enumerate(PJ):
    y = 250 + k * 96
    o.append(f'<div{rise(1)}{DELAY(k * 70)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:88px;box-sizing:border-box;padding-left:16px;border-top:2px solid {LINE};display:flex;flex-direction:row;align-items:center">'
             + p(f"width:368px;font-size:30px;font-weight:700;color:{INK};word-break:keep-all", e(a))
             + p(f"width:620px;font-family:{MONO if k not in (2, 5) else SANS};font-size:28px;font-weight:700;color:{BL};white-space:nowrap", e(b))
             + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{JSC};white-space:nowrap", e(c)) + '</div>')
o.append(caption("반복의 생각은 같고, 적는 모양만 달라요. 18에서 쓴 문제를 그대로 JS로 옮길 수 있어요.", 962, 2))
W("pyjs", o, "파이썬 반복과 자바스크립트 반복을 한 표에 모았어요. 정한 횟수는 파이썬이 range, 자바스크립트가 for 머리 세 칸으로 적어요. 조건 반복은 둘 다 while이고, 자바스크립트는 조건을 괄호로 감싸요. 범위는 들여쓰기 대신 중괄호가 정하고, 들여쓰기는 Prettier가 2칸으로 맞춰요. break와 continue는 이름이 같고 세미콜론만 붙어요. do...while은 자바스크립트에만 있어요. 무한 반복은 둘 다 Ctrl+C로 멈춰요. 실행도 node main.js처럼 터미널에서 해요.")

# ======================================================================
# part 5: errors and traps
# ======================================================================
EB5 = "5 · 오류와 함정"
def errslide(sid, title, name, lines_note, notes, extra=None, fs=34, con_rows=None, fix=None, fixnote=None, con_w=1728):
    """Wrong code on the left, the fix on the right at the same size, the terminal below (narrower when tags sit beside it)."""
    o = [sec(sid)] + head(EB5, title)
    L = sample(name)
    ed = Ed(96, 200, 840, L, fs=fs, tid="ed-" + sid)
    o.append(ed.html())
    o.extend(extra(ed) if extra else [])
    bottom = ed.top + ed.h
    if fix:
        fe_ = Ed(984, 200, 840, fix, fs=fs, tid="fix-" + sid, attrs=rise(3))
        o.append(fe_.html())
        o.append(p(f"position:absolute;left:984px;top:{int(fe_.top + fe_.h + 16)}px;width:840px;font-size:28px;font-weight:700;line-height:1.45;color:{GR};word-break:keep-all", fixnote or "", rise(3)))
        bottom = fe_.top + fe_.h + 16 + (84 if len(fixnote or "") > 26 else 42)
    rows = con_rows if con_rows is not None else crows(name, 2)
    for r in rows:
        if re.match(r"(SyntaxError|TypeError)", plain(r.get("text", ""))):
            r["bg"] = "#4A2626"
    n = len(rows)
    fs_, rh_ = (32, 64) if n <= 3 else (28, 50) if n <= 5 else (22, 33) if n <= 9 else (21, 30)
    con = Con(96, int(bottom + 36), con_w, rows, fs=fs_, rh=rh_, tid="con-" + sid)
    o.append(con.html())
    return o, ed, con


o, ed, con = errslide("e-comma", "for 머리에 쉼표를 쓰면 엉뚱한 SyntaxError가 나요", "e-comma", None, "", fs=30,
                      extra=lambda ed: [box(1, round(ed.cx(0, "for (let i = 0")) - 1, round(ed.ly(0)) + 4, round(tw(",", 30)) + 6, 38, LRED_, 4, 6), box(1, round(ed.cx(0, "for (let i = 0, i < 3")) - 1, round(ed.ly(0)) + 4, round(tw(",", 30)) + 6, 38, LRED_, 4, 6)],
                      fix=["for (let i = 0; i < 3; i++) {", "  console.log(i);", "}"], fixnote="쉼표 두 개를 세미콜론으로 바꿔요", con_w=1100)
TX = con.left + con.w + 30
o.append(tag(TX, con.rcy(2), "^가 걸린 자리를 가리켜요", OR, 2, 28))
o.append(tag(TX, con.rcy(4), "let으로 i를 또 만든다고 읽었어요", RED, 2, 28))
o.append(note(TX, int(con.top + con.h - 90), 1824 - TX, "Prettier도 저장할 때 SyntaxError: Unexpected token (1:21)을 띄워요", GRAY, 24, fade(2)))
o.append(caption("메시지가 이상해 보여도 main.js:1부터 봐요. 머리의 칸 구분이 세미콜론인지 확인해요.", 962, 4))
W("e-comma", o, "for 머리에 쉼표를 쓰면 SyntaxError가 나요. 파이썬 range(0, 3)처럼 쉼표로 칸을 나눴어요. 그런데 메시지는 i가 이미 선언됐다고 해요. let i = 0 뒤의 쉼표를 보고 let으로 이름을 하나 더 만드는 줄로 읽었기 때문이에요. 이렇게 메시지가 엉뚱해 보여도 첫 줄의 main.js:1을 보고 그 줄로 가요. 둘째 줄은 그 줄의 코드이고, 셋째 줄의 ^가 걸린 자리를 가리켜요. 문법 오류는 한 줄도 실행되지 않아서 출력 없이 오류만 나와요. 아래 회색 at 줄은 node 안쪽 이야기라 지금은 읽지 않아도 돼요. 마지막 줄은 Node.js 버전이에요. 저장할 때 Prettier도 1번째 줄 21번째 칸에서 SyntaxError를 알려 줘요. 쉼표 두 개를 세미콜론으로 바꾸면 돼요." + REAL + " 이 장의 왼쪽 코드는 손으로 친 모양이고, at 줄 가운데 node 안쪽 줄은 줄여서 보여 줬어요.")

o, ed, con = errslide("e-const", "for 머리에 const를 쓰면 한 번 돌고 TypeError가 나요", "e-const", None, "", fs=28,
                      extra=lambda ed: [tint(1, *ed.seg(0, "for (", "const"), RED, 0.5)],
                      fix=["for (let i = 0; i < 3; i++) {", "  console.log(i);", "}"], fixnote="i는 바뀌는 값이라 let으로 만들어요", con_w=1100)
TX = con.left + con.w + 30
o.append(tag(TX, con.rcy(0), "첫 바퀴는 0을 찍었어요", INK, 2, 28))
o.append(tag(TX, con.rcy(5), "i++에서 const를 바꾸려다 멈췄어요 (66)", RED, 2, 28))
o.append(caption("반복에서 바뀌는 이름은 let이에요. const는 한 번 넣으면 못 바꿔요.", 962, 4))
W("e-const", o, "for 머리에 const를 쓰면 0을 한 번 찍고 TypeError가 나요. 첫 바퀴는 i를 0으로 만들고 0을 찍을 때까지 문제가 없어요. 한 바퀴가 끝나고 i++로 i를 바꾸려는 순간 오류가 나요. 66에서 본 const 다시 넣기 오류와 같은 메시지예요. ^는 i++의 자리를 가리키고, at 줄의 main.js:1:27은 1번 줄 27번째 칸이라는 뜻이에요. 반복에서 바뀌는 이름은 let으로 만들어요." + REAL + " at 줄 가운데 node 안쪽 줄은 줄여서 보여 줬어요.")

o, ed, con = errslide("e-off", "< 와 <= 하나 차이로 한 번 덜 돌아요", "e-off", None, "", fs=34,
                      extra=lambda ed: [box(1, round(ed.cx(0, "for (let i = 1; i ")) - 4, round(ed.ly(0)) + 4, round(tw("<", 34)) + 8, 43, LRED_, 4, 6)],
                      con_rows=crows("e-off", 2) + [dict(kind="more", text="5번 손님이 없어요", order=2)],
                      fix=["for (let i = 1; i <= 5; i++) {", "  console.log(`${i}번 손님`);", "}"], fixnote="끝 숫자까지 넣으려면 <= 예요")
o.append(caption("오류 메시지가 없어요. 첫 값과 마지막 값을 손으로 넣어 조건을 물어봐요.", 962, 4))
W("e-off", o, "조건의 < 와 <= 하나 차이로 반복 횟수가 하나 달라져요. 1번부터 5번 손님까지 부르려고 했는데 i < 5라서 4번에서 멈췄어요. i가 5일 때 5 < 5가 false이기 때문이에요. 오류 메시지가 없어서 결과를 보고 알아채야 해요. 반복을 쓰면 첫 값과 마지막 값을 조건에 직접 넣어 봐요. 5 <= 5는 true라서 5번 손님까지 나와요. 18의 range(1, 5)가 4에서 멈춘 것과 같은 실수예요." + REAL)

def wrong_extra(ed):
    return [tint(1, *ed.seg(0, "for (let i = 5; i > 0; ", "i++"), RED, 0.5)]
ew = CON["e-wrong"]
n_ew = ew["total"] - 1
rows = crows("e-wrong", 2, limit=4) + [dict(kind="more", text=f"… 3초 동안 {n_ew - 5:,}줄 더", order=2), dict(kind="log", text=ew["tail"][-2], order=2), dict(kind="log", text=ew["tail"][-1], order=3)]
o, ed, con = errslide("e-wrong", "거꾸로 세면서 i++를 쓰면 조건이 늘 true예요", "e-wrong", None, "", fs=34, extra=wrong_extra, con_rows=rows,
                      fix=["for (let i = 5; i > 0; i--) {", "  console.log(i);", "}"], fixnote="거꾸로 세면 i-- 예요. 시작, 조건, 바꾸기의 방향을 맞춰요")
o.append(caption("조건 i > 0을 false로 만들려면 i가 작아져야 해요. 바꾸기가 그 방향인지 봐요.", 962, 4))
W("e-wrong", o, "5에서 거꾸로 세면서 i++를 쓰면 i가 커지기만 해서 i > 0이 늘 true예요. 5, 6, 7로 끝없이 늘어나요. 실제로 3초 동안 " + f"{n_ew:,}" + "줄이 찍혀서 " + plain(ew["tail"][-2]) + "까지 갔어요. 3파트처럼 Ctrl+C로 멈추고 고친 뒤 다시 실행해요. 조건을 false로 만들려면 i가 작아져야 하니 바꾸기는 i--예요. 시작, 조건, 바꾸기가 같은 방향을 보는지 확인해요." + REAL)

# ======================================================================
# part 6: real situations
# ======================================================================
EB6 = "6 · 실제 상황"
o = [sec("x-hours")] + head(EB6, "예약 시간표: 점심시간은 건너뛰고, 붐비는 시간은 마감으로")
L = sample("x-hours")
ed = Ed(96, 200, 1000, L, fs=30, tid="ed-xh", lh=1.7)
o.append(ed.html())
o.append(tint(1, *ed.band(1, 4), BL, 0.18))
o.append(tag(round(ed.cx(3, "    continue;") + 30), ed.cy(3), "12시는 찍고 넘어가요", LBL_, 1, 26))
o.append(tint(2, *ed.seg(5, "  if (", "hour >= 14 && hour < 16"), OR, 0.45))
o.append(tag(round(ed.cx(5, "  if (hour >= 14 && hour < 16) {") + 30), ed.cy(5), "14, 15시 마감", LOR_, 2, 26))
rows = crows("x-hours", 3)
for r in rows:
    if "점심" in r["text"]:
        r["order"] = 1
    if "마감" in r["text"]:
        r["order"] = 2
con = Con(1150, 200, 674, rows, fs=28, rh=56, tid="con-xh")
o.append(con.html())
o.append(caption("for로 시간을 돌고, continue와 if로 시간마다 다른 안내를 찍어요.", 962, 4))
W("x-hours", o, "카페 예약 시간표를 9시부터 17시까지 한 시간씩 찍어요. for의 hour는 9에서 시작해 18보다 작은 동안 1씩 늘어요. 12시는 점심시간이라 그 문구만 찍고 continue로 다음 시간으로 가요. 14시와 15시는 붐비는 시간이라 예약 마감을 찍어요. 조건은 67에서 배운 &&로 두 개를 같이 물었어요. 나머지 시간은 예약 가능이에요. 영업 시간이 바뀌면 for 머리의 숫자만 고치면 돼요." + REAL)

o = [sec("x-price")] + head(EB6, "잔 수별 가격표: 4잔부터는 10% 할인해요")
L = sample("x-price")
ed = Ed(96, 200, 1000, L, fs=32, tid="ed-xp", lh=1.7)
o.append(ed.html())
o.append(tint(1, *ed.band(3, 3), OR, 0.22))
o.append(tag(round(ed.cx(4, "    total = total * 0.9;") + 30), ed.cy(4), "4잔부터 0.9 곱하기", LOR_, 1, 26))
rows = crows("x-price", [2, 2, 2, 3, 3, 3])
con = Con(1150, 200, 674, rows, fs=32, rh=64, tid="con-xp")
o.append(con.html())
o.append(tint(3, 1152, con.ry(3), 670, con.rh * 3, OR, 0.18))
o.append(tag(1150, int(con.top + con.h + 50), "할인된 줄", OR, 3, 28, lead=False))
o.append(note(96, int(ed.top + ed.h + 40), 1000, "let total은 바퀴마다 새로 만들어서 앞 바퀴의 할인이 다음 바퀴로 넘어가지 않아요.", SUB, 28, fade(4)))
o.append(caption("반복 안에서 계산하고, if로 조건에 맞는 바퀴만 값을 바꿔요.", 962, 4))
W("x-price", o, "아메리카노를 1잔부터 6잔까지 살 때의 가격표를 만들어요. 한 바퀴마다 price에 cups를 곱해 total을 구해요. 4잔부터는 if가 true라서 total에 0.9를 곱해 10% 할인해요. 그래서 4잔은 18000원이 아니라 16200원이에요. let total은 중괄호 안에서 바퀴마다 새로 만들어서, 앞 바퀴에서 할인한 값이 다음 바퀴로 넘어가지 않아요. 할인 기준을 바꾸려면 4만 바꾸면 돼요." + REAL)

o = [sec("x-week")] + head(EB6, "일주일 영업 안내: switch 안의 break는 switch만 나가요")
L = sample("x-week")
ed = Ed(96, 200, 1000, L, fs=27, tid="ed-xw")
o.append(ed.html())
o.append(tint(1, *ed.seg(1, "  ", "switch (day) {"), MAG, 0.45))
o.append(tag(round(ed.cx(1, "  switch (day) {") + 30), ed.cy(1), "67의 switch", LMAG_, 1, 24))
for i_ in (4, 8):
    o.append(tint(2, *ed.seg(i_, "      ", "break;"), RED, 0.5))
o.append(tag(round(ed.cx(4, "      break;") + 30), ed.cy(4), "switch만 나가요", LRED_, 2, 24))
o.append(tint(3, *ed.seg(13, "", 'console.log("이번 주 안내 끝");'), GR, 0.35))
rows = crows("x-week", 3)
rows[-1]["order"] = 4
con = Con(1150, 200, 674, rows, fs=24, rh=50, tid="con-xw")
o.append(con.html())
o.append(note(1150, int(con.top + con.h + 30), 674, "break가 for까지 끝냈다면 1일 한 줄만 나왔을 거예요. 7일까지 다 찍혔어요.", SUB, 26, fade(4)))
o.append(caption("반복 안의 switch에서 break는 그 case만 끝내고, for는 다음 날로 계속 가요.", 962, 5))
W("x-week", o, "1일이 월요일인 주의 영업 안내를 찍어요. for가 day를 1부터 7까지 돌고, 안쪽 switch가 요일마다 다른 문구를 골라요. 1은 월요일 휴무, 6과 7은 주말이에요. case 6과 case 7을 붙여 쓰면 둘이 같은 줄을 실행해요. 나머지는 default의 평일 안내예요. 여기서 break는 switch만 끝내요. for는 멈추지 않고 다음 날로 가서 7일까지 다 찍어요. 67의 switch와 오늘의 for를 같이 쓴 예제예요." + REAL)

# ======================================================================
# closing
# ======================================================================
o = [sec("trouble")] + head("정리", "막히면 이 표를 봐요")
TR = [("같은 줄이 끝없이 찍혀요", "조건이 늘 true예요", "Ctrl+C, 바꾸기 줄 확인"), ("SyntaxError: Identifier 'i' has already been declared", "머리를 쉼표로 나눴어요", "세미콜론 두 개"),
      ("TypeError: Assignment to constant variable.", "for 머리에 const를 썼어요", "let i"), ("한 번 덜 돌거나 더 돌아요", "< 와 <= 를 헷갈렸어요", "끝 값을 조건에 넣어 보기"),
      ("한 줄만 반복돼요", "중괄호를 뺐어요", "{ }로 감싸기"), ("break 뒤에도 반복이 계속돼요", "switch나 안쪽 반복의 break예요", "어느 반복 안에 있는지 보기")]
for j, h_ in enumerate(["이렇게 보이면", "이래서예요", "이렇게 고쳐요"]):
    o.append(p(f"position:absolute;left:{[96, 900, 1400][j]}px;top:200px;font-size:28px;font-weight:700;color:{GRAY}", h_))
for i, (a, b, c) in enumerate(TR):
    y = 260 + i * 118
    o.append(f'<div{rise(1)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:100px;border-top:2px solid {LINE}"></div>')
    o.append(p(f"position:absolute;left:96px;top:{y + 24}px;width:780px;font-family:{MONO if 'Error' in a else SANS};font-size:{24 if 'Error' in a else 30}px;font-weight:700;color:{RED};word-break:keep-all", e(a), rise(1) + DELAY(i * 80)))
    o.append(p(f"position:absolute;left:900px;top:{y + 24}px;width:480px;font-size:28px;color:{INK};word-break:keep-all", e(b), rise(1) + DELAY(i * 80)))
    o.append(p(f"position:absolute;left:1400px;top:{y + 24}px;width:424px;font-size:28px;font-weight:700;color:{GR};word-break:keep-all", e(c), rise(1) + DELAY(i * 80)))
W("trouble", o, "막히면 이 표를 봐요. 같은 줄이 끝없이 찍히면 조건이 늘 true인 무한 반복이에요. Ctrl+C로 멈추고 바꾸기 줄을 확인해요. i가 이미 선언됐다는 SyntaxError는 머리를 쉼표로 나눠서 나요. const 다시 넣기 TypeError는 머리에 const를 써서 나요. 횟수가 하나 다르면 < 와 <= 를 봐요. 한 줄만 반복되면 중괄호가 빠졌어요. break를 썼는데 반복이 계속되면 그 break가 switch나 안쪽 반복을 끝낸 거예요.")

o = [sec("cheatsheet")] + head("한 장 요약", "반복문 한눈에 보기")
SHEET = ["// 횟수를 알 때", "for (let i = 1; i <= 5; i++) {", "  console.log(i);", "}", "", "// \"~인 동안\"만 알 때", "let money = 10000;", "while (money >= 4500) {", "  money -= 4500;", "}",
         "", "// 멈추기와 건너뛰기", "for (let i = 1; i <= 5; i++) {", "  if (i === 3) {", "    continue; // 또는 break;", "  }", "  console.log(i);", "}"]
ed = Ed(96, 190, 900, SHEET, fs=25, tid="ed-sheet")
o.append(ed.html())
CH = [("start", "시작", "처음 한 번"), ("cond", "조건", "true인 동안 돌아요"), ("body", "실행", "{ } 안"), ("upd", "바꾸기", "조건이 언젠가 false가 되게")]
for k, (part, a, b) in enumerate(CH):
    y = 200 + k * 96
    o.append(f'<div style="position:absolute;left:1060px;top:{y}px;width:764px;display:flex;flex-direction:row;align-items:center;gap:22px">'
             + p(f"width:150px;font-size:32px;font-weight:900;color:#FFFFFF;background:{PC[part]};border-radius:14px;padding:8px 0;text-align:center", a)
             + p(f"font-size:30px;font-weight:700;color:{INK}", e(b)) + '</div>')
o.append(p(f"position:absolute;left:1060px;top:600px;width:764px;font-size:34px;font-weight:700;line-height:1.5;color:{INK};word-break:keep-all", "횟수를 알면 for, \"~인 동안\"만 알면 while이에요."))
o.append(p(f"position:absolute;left:1060px;top:720px;width:764px;font-size:30px;line-height:1.5;color:{SUB};word-break:keep-all", "다음 69에서는 반복과 계산을 함수로 묶어 이름을 붙여요."))
W("cheatsheet", o, "오늘 쓴 반복 모양을 한 장에 모았어요. 반복은 시작, 조건, 실행, 바꾸기 네 단계예요. 횟수를 알면 for, 조건만 알면 while이에요. break는 반복을 끝내고 continue는 이번 바퀴만 넘겨요. while을 쓸 때는 바꾸기 줄이 있는지 먼저 봐요. 다음 69에서는 오늘 만든 반복과 계산을 함수로 묶어 이름을 붙이고 여러 번 불러 써요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "big", "smallest", "order",
        "head3", "range", "braces", "sum", "count",
        "while", "money", "dowhile", "infinite", "stop", "forwhile",
        "break", "continue", "jump", "whiletrue", "nested", "innerbreak", "pyjs",
        "e-comma", "e-const", "e-off", "e-wrong",
        "x-hours", "x-price", "x-week", "trouble", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"}, "p1": {"description": "왜 필요한가와 큰 그림", "start": "why"}, "p2": {"description": "for 자세히", "start": "head3"},
                 "p3": {"description": "while과 무한 반복", "start": "while"}, "p4": {"description": "멈추기, 건너뛰기, 겹치기", "start": "break"}, "p5": {"description": "오류와 함정", "start": "e-comma"},
                 "p6": {"description": "실제 상황", "start": "x-hours"}, "end": {"description": "정리", "start": "trouble"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", BL, "왜 필요한가와 큰 그림", "why", "order"), ("Code", OR, "for 자세히", "head3", "count"), ("Clock", GR, "while과 무한 반복", "while", "forwhile"),
          ("Activity", PUR, "멈추기, 건너뛰기, 겹치기", "break", "pyjs"), ("Warning", RED, "오류와 함정", "e-comma", "e-wrong"), ("Star", TEAL, "실제 상황", "x-hours", "x-week")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.3;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 반복이 왜 필요한지와 네 단계 고리를 보고, 2파트에서 for 머리와 range 비교, 합계와 세기를 해요. 3파트는 while과 무한 반복, 4파트는 break와 continue, 반복 안의 반복이에요. 5파트는 자주 나는 오류 네 가지, 6파트는 카페 예약표와 가격표, 일주일 안내예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-02T09:00:00Z"}, "lists": "js", "title": "JS 3: 반복문 (for, while, break, continue)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
