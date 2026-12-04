"""Generates every slide of the async deck (78) and slides/deck.json.

Story: up to now every line finished at once. A cafe with one barista shows what goes wrong when a line has to wait:
waiting in place (a while loop) stops every order, 69's setTimeout stops nothing but the pickup line runs before the
coffee exists, and passing "next" callbacks puts the steps in order but digs a staircase. Part 2 reads async order
(A, C, B even for 0 ms; timers come back in the order they finish; a return inside setTimeout reaches nobody).
Part 3 is the Promise as a buzzer: new Promise and resolve, then, reject and catch, finally, a then chain that flattens
the staircase. Part 4 is async/await: waiting only inside the function, an async function returns a Promise, the
three steps written top to bottom, callback vs then vs await, try/catch (76) around await, Promise.all.
Part 5: a missing await ([object Promise]), await in a function without async (SyntaxError), a rejection nobody
catches (the program stops), try without await. Part 6: two customers served at once with each one's steps in order,
orders made one by one where a failure doesn't stop the loop, a group order with Promise.all.

Every code box is the file after Prettier 3.8.1, and every terminal line is what `node main.js` (Node.js v22.23.5)
printed in ~/js-basics: tools/demo.js formats each snippet, copies it into the folder and runs it, recording when
each line appeared (capture.cjs). The green seconds beside each line are those times; Node's own `at` lines are
folded into one.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: main.js and its terminal as one pair; a seconds axis under it is the one satellite,
   because in this chapter "when" is the story (framing.md 1, 17)
2. terms are labelled on the code with leader tags and pen marks, not in cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption or one "왜 이렇게 쓰나요?" line (craft.md, Restraint)
4. the same thing keeps its look: waiting time is always an orange bar, a Promise always purple, then/resolve green,
   catch/reject red, finally blue, await teal (craft.md, Color and looks)
5. things connect: resolve's value is linked to then's parameter, output rows light up in step with the code line
   that printed them (motion.md, Story: things connect)
6. a comparison changes one thing (teaching.md, Making a comparison): the same three steps as callback, then and
   await with the same output; one cup at a time vs Promise.all with the same two cups
7. real chrome only where it helps: VS Code editor and terminal (craft.md, Chrome and devices)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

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
OBJ, TXT = BL, OR   # an object in memory (blue), JSON text (orange): the same two colors on every slide
REAL = " 터미널 줄은 ~/js-basics에서 node main.js(Node.js v22.23.5)로 이 main.js를 실제로 실행한 출력 그대로이고, 터미널 창은 그 출력으로 그린 그림이에요."
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
FOLDED = " 앞 장에서 본 함수는 VS Code에서 접어 둔 모양으로 보여 줘요. 줄 번호 옆의 꺾쇠를 누르면 접히고 펴져요."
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
KW = {"const", "let", "var", "true", "false", "null", "undefined", "new", "typeof", "delete", "in", "of", "function", "this", "NaN", "async"}
CTL = {"for", "if", "else", "return", "while", "break", "continue", "await", "try", "catch", "finally", "throw"}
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
        elif t in ("console", "Object", "JSON", "Date") and nxt == ".":
            c = JS["cls"] if t in ("Object", "JSON", "Date") else JS["var"]
        elif t in ("Promise", "Error"):
            c = JS["cls"]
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
    def __init__(self, left, top, w, lines, fname="main.js", fs=30, start=1, tid=None, attrs="", lh=1.5, h=None, folder="js-basics", unsaved=False, raw_html=None, nums=None):
        self.left, self.top, self.w, self.lines, self.fs, self.start, self.lh = left, top, w, lines, fs, start, lh
        self.nums = nums or [start + k for k in range(len(lines))]
        self.off = 0
        self.gut = int(fs * 0.6 * len(str(max(self.nums))) + 44)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.folder, self.unsaved = tid, attrs, fname, folder, unsaved
        self.raw_html = raw_html or {}

    def r(self, i):
        """Display row of original line index i (after a folded function at the top)."""
        return i - self.off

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
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;box-sizing:border-box;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.nums[k]))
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


def term_rows(name, only=None):
    """One row per console call (its lines), and one row for an uncaught error (blank lines and the version kept)."""
    r = NS[name]
    rows = []
    for k, c in enumerate(r["logs"]):
        if only is None or k in only:
            rows.append(("out", c["s"].rstrip("\n").split("\n")))
    if r["stderr"] and (only is None or "err" in only):
        rows.append(("err", fold(r["stderr"].rstrip("\n").split("\n"))))
    return rows


def term_times(name, only=None):
    """Seconds after `node main.js` started when each row appeared (an uncaught error: when the program ended)."""
    r = NS[name]
    ts = [c["t"] for k, c in enumerate(r["logs"]) if only is None or k in only]
    if r["stderr"] and (only is None or "err" in only):
        ts.append(r["total"])
    return ts


def wrap_ansi(line, avail, fs, first=None):
    """Wrap one terminal line at the panel width, keeping its colors. Breaks at the last space when there is one,
    so a Hangul word is not cut in half."""
    toks = re.findall(r"\x1b\[[0-9;]*m|.", line)
    out, cur, color = [], [], ""

    def width(ts):
        return sum(fs * (1.05 if '가' <= t <= '힣' else 0.6) for t in ts if not t.startswith("\x1b"))

    for t in toks:
        if t.startswith("\x1b"):
            cur.append(t)
            color = "" if t in ("\x1b[39m", "\x1b[0m", "\x1b[22m") else t
            continue
        lim = first if (first and not out) else avail
        if width(cur + [t]) > lim and "".join(x for x in cur if not x.startswith("\x1b")).strip():
            sp = max((i for i, x in enumerate(cur) if x == " "), default=-1)
            if sp > 0 and width(cur[:sp]) > lim * 0.5:
                head, rest = cur[:sp], cur[sp + 1:]
            else:
                head, rest = cur, []
            out.append("".join(head) + ("\x1b[39m" if color else ""))
            cur = ([color] if color else []) + rest
            if t == " " and not rest:
                continue
        cur.append(t)
    out.append("".join(cur))
    return out


class Term:
    """A drawn VS Code terminal panel: the prompt and `node main.js`, then each output row, then the prompt again.
    Same handles as the old Console drawing: ys, cy(i), ry(i), h, html(); lx(i, j, prefix) for a spot inside line j of row i."""
    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", row_attrs=None, prompt=True, row_h=None, first=None, cmd="node main.js", lh=1.5, cmd_h=None, times=None, time_attrs=None):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.lh = fs * lh
        self.tid, self.attrs, self.row_attrs, self.prompt, self.force, self.cmd = tid, attrs, row_attrs or {}, prompt, row_h, cmd
        self.pad = 6
        self.times, self.time_attrs = times, time_attrs or {}
        avail = w - 48
        self.rows = rows = [(k_, [wl for j, l in enumerate(ls) for wl in wrap_ansi(l, avail, fs, avail - 110 if (times and j == 0) else None)]) for k_, ls in rows]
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
        if self.times:
            for i, t in enumerate(self.times):
                ta = self.time_attrs.get(i, self.row_attrs.get(i, ""))
                body.append(p(f"position:absolute;right:18px;top:{self.ly(i) - self.top + (self.lh - 34) / 2:.0f}px;height:34px;padding:0 12px;border-radius:17px;background:#2E3A2E;font-family:{MONO};font-size:20px;font-weight:700;line-height:34px;color:#8FD18F;white-space:nowrap", f"{t:.1f}초", ta))
        if self.prompt:
            body.append(f'<div style="position:absolute;left:24px;top:{self.end_y - self.top + 4:.0f}px">' + self.prompt_html(None) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{T_BG};border-radius:14px;overflow:hidden;box-shadow:0 18px 40px rgba(29,35,48,0.12)">'
                + bar + "".join(body) + '</div>')



def eds(name, left, top, w, fs=30, **kw):
    return Ed(left, top, w, code_lines(name), fs=fs, **kw)


def edf(name, left, top, w, fs=30, **kw):
    """Like eds, but the first function (already shown on an earlier slide) is folded the way VS Code folds it:
    `function makeCoffee(menu) { ⋯ }` on line 1, then the next line number jumps. Use ed.r(i) for original line i."""
    L = code_lines(name)
    end = next(i for i, l in enumerate(L) if l == "}")
    lines = [L[0] + " ... }"] + L[end + 1:]
    nums = [1] + list(range(end + 2, len(L) + 1))
    dots = f'<span style="display:inline-block;padding:0 0.3em;margin:0 0.2em;border-radius:4px;background:#3A3D41;color:#9DA5B4;line-height:1.2">⋯</span>'
    raw = {0: jsyn(L[0]) + dots + jsyn("}")}
    ed = Ed(left, top, w, lines, fs=fs, nums=nums, raw_html=raw, **kw)
    ed.off = end
    return ed


def pair(name, ed_w=1000, fs=30, con_fs=26, top=200, con_left=None, only=None, ed_kw=None, con_kw=None, gap=40, times=True):
    """The usual pair: main.js on the left, the terminal that ran it on the right, each row with the second it appeared."""
    ed = eds(name, 96, top, ed_w, fs, **(ed_kw or {}))
    cl = con_left or 96 + ed_w + gap
    con = Term(cl, top, 1824 - cl, term_rows(name, only), con_fs, times=term_times(name, only) if times else None, **(con_kw or {}))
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




# ---------- this deck's own drawings ----------
WAIT = OR      # waiting time (a timer running, a barista busy): orange on every slide
PRM = PUR      # a Promise, the buzzer: purple
OK_, NG = GR, RED   # resolve / then (green), reject / catch (red)
AWT = TEAL     # async / await: teal
FIN = BL       # finally: blue


def whybox(text, order=None):
    """The "왜 이렇게 쓰나요?" line: bottom left on every deck, one sentence on what goes wrong without it."""
    at = rise(order) if order else ' data-build-in="rise"'
    return (f'<div id="why"{at} style="position:absolute;left:96px;top:978px;max-width:1440px;height:60px;box-sizing:border-box;border-radius:12px;background:#FFFFFF;border:2px solid {JSC};display:flex;flex-direction:row;align-items:center;gap:18px;padding:0 24px">'
            + p(f"font-size:24px;font-weight:900;color:{JSC};white-space:nowrap", "왜 이렇게 쓰나요?")
            + p(f"font-size:24px;line-height:1.3;color:{INK};white-space:nowrap", text) + '</div>')


class TL:
    """A seconds axis: sx(t) gives x for second t. Bars are a span of time (waiting), dots are a moment (a printed line)."""
    def __init__(self, x, y, w, maxs):
        self.x, self.y, self.w, self.maxs = x, y, w, maxs

    def sx(self, t):
        return self.x + t / self.maxs * self.w

    def axis(self, order=None, unit="초"):
        at = rise(order) if order else ""
        out = [f'<div{at} style="position:absolute;left:{self.x}px;top:{self.y}px;width:{self.w}px;height:3px;background:{GRAY}"></div>']
        for s in range(self.maxs + 1):
            x = self.sx(s)
            out.append(f'<div{at} style="position:absolute;left:{x - 1.5:.0f}px;top:{self.y - 8}px;width:3px;height:19px;background:{GRAY}"></div>')
            out.append(p(f"position:absolute;left:{x - 50:.0f}px;top:{self.y + 18}px;width:100px;text-align:center;font-family:{MONO};font-size:22px;font-weight:700;color:{GRAY}", f"{s}{unit}", at))
        return "".join(out)

    def bar(self, ly, t0, t1, color, text="", order=None, h=48, tid=None, fs=22, solid=True, attrs=""):
        at = (rise(order) if order else "") + attrs
        idt = f' id="{tid}"' if tid else ""
        x0, x1 = self.sx(t0), self.sx(t1)
        bg = color if solid else "#FFFFFF"
        fg = "#FFFFFF" if solid else color
        return (f'<div{idt}{at} style="position:absolute;left:{x0:.0f}px;top:{ly}px;width:{x1 - x0 - 4:.0f}px;height:{h}px;box-sizing:border-box;border-radius:10px;background:{bg};border:3px solid {color};display:flex;align-items:center;padding:0 14px;overflow:hidden">'
                + p(f"font-size:{fs}px;font-weight:700;color:{fg};white-space:nowrap", text) + '</div>')

    def dot(self, ly, t, color, text="", order=None, side="right", fs=22, tid=None, attrs="", r=11):
        at = (rise(order) if order else "") + attrs
        idt = f' id="{tid}"' if tid else ""
        x = self.sx(t)
        out = f'<div{idt}{at} style="position:absolute;left:{x - r:.0f}px;top:{ly - r:.0f}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{color}"></div>'
        if text:
            if side == "right":
                out += p(f"position:absolute;left:{x + r + 10:.0f}px;top:{ly - fs * 0.72:.0f}px;font-size:{fs}px;font-weight:700;line-height:1.45;color:{color};white-space:nowrap", text, at)
            elif side == "left":
                out += p(f"position:absolute;right:{1920 - x + r + 10:.0f}px;top:{ly - fs * 0.72:.0f}px;font-size:{fs}px;font-weight:700;line-height:1.45;color:{color};white-space:nowrap", text, at)
            else:  # above
                out += p(f"position:absolute;left:{x - 200:.0f}px;top:{ly - r - fs * 1.6:.0f}px;width:400px;text-align:center;font-size:{fs}px;font-weight:700;line-height:1.45;color:{color};white-space:nowrap", text, at)
        return out


def lane(y, text, color=INK, order=None, w=240, x=96, fs=26):
    at = rise(order) if order else ""
    return p(f"position:absolute;left:{x}px;top:{y - 18}px;width:{w}px;font-size:{fs}px;font-weight:700;line-height:36px;color:{color};white-space:nowrap", text, at)


def tm(name, left, top, w, fs=24, only=None, **kw):
    return Term(left, top, w, term_rows(name, only), fs, times=term_times(name, only), **kw)


def pill(x, y, text, color, fs=24, attrs="", mono=True, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return p(f"position:absolute;left:{x}px;top:{y}px;height:{fs * 1.7:.0f}px;padding:0 16px;border-radius:{fs:.0f}px;border:3px solid {color};background:#FFFFFF;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:{fs * 1.7 - 6:.0f}px;color:{color};white-space:nowrap", text, idt + attrs)


TIMED = " 오른쪽 초록 칸의 초는 node main.js를 친 뒤 그 줄이 나온 때를 잰 값이에요. 터미널에는 나오지 않아요."

# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 78</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">동기와 비동기<br>기다리는 일을<br>순서대로</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">커피가 나오는 동안 멈추지 않고<br>다 되면 이어서 하는 코드를 써요</p>']
CL = 1060
cov.append(p(f"position:absolute;left:{CL}px;top:250px;font-size:26px;font-weight:700;color:#BFC6D4", "바리스타의 4초", rise(2)))
for k, (t0, t1, txt, col) in enumerate([(0, 1, "주문 접수", "#8FB4F5"), (1, 3, "커피 내리는 중", "#E0A24A"), (3, 4, "진동벨", "#B9A2F0")]):
    x0 = CL + t0 * 190
    cov.append(f'<div{rise(2)}{DELAY(k * 120)} style="position:absolute;left:{x0}px;top:310px;width:{(t1 - t0) * 190 - 8}px;height:86px;box-sizing:border-box;border-radius:14px;background:#2B3242;border:3px solid {col};display:flex;align-items:center;justify-content:center">'
               + p(f"font-size:26px;font-weight:700;color:{col};white-space:nowrap", txt) + '</div>')
for s in range(5):
    cov.append(p(f"position:absolute;left:{CL + s * 190 - 40}px;top:410px;width:80px;text-align:center;font-family:{MONO};font-size:22px;color:#8B93A5", f"{s}초", rise(2)))
cov.append(p(f"position:absolute;left:{CL}px;top:520px;font-size:26px;font-weight:700;color:#BFC6D4", "그동안 다음 손님도 받아요", rise(3)))
cov.append(f'<div{rise(3)} style="position:absolute;left:{CL + 190}px;top:580px;width:372px;height:86px;box-sizing:border-box;border-radius:14px;background:#2B3242;border:3px solid #8FB4F5;display:flex;align-items:center;justify-content:center">'
           + p("font-size:26px;font-weight:700;color:#8FB4F5;white-space:nowrap", "2번 손님 주문 접수") + '</div>')
cov.append(p(f"position:absolute;left:{CL}px;top:720px;font-family:{MONO};font-size:30px;font-weight:700;color:#7FD4C9", "await makeCoffee(\"라떼\");", rise(4)))
cov.append(shine(5, "cov-h1"))
W("cover", cov, "기다리는 일을 순서대로 처리하는 법을 배워요. 지금까지 쓴 코드는 위에서 아래로 한 줄씩 바로 끝났어요. 커피를 내리는 3초처럼 기다려야 하는 일이 끼면 이야기가 달라져요. 기다리는 동안 전부 멈추거나, 안 멈추게 했더니 순서가 뒤엉켜요. 오늘은 69에서 배운 setTimeout과 콜백에서 출발해서 Promise, then과 catch, async와 await까지 가요. 마지막에는 76에서 배운 try catch로 제조 실패를 처리해요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "예제마다 바꿔 저장할 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 76
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, c_, 1, 26))
st = Term(96, 420, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치고 기다리기", "오늘 예제는 몇 초 뒤에 줄이 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("오늘은 터미널 줄 옆에 그 줄이 나온 시각(초)을 초록 칸으로 붙여 둬요. 실제 터미널에는 나오지 않아요.", 920, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. node -v를 쳐서 버전이 나오면 준비가 끝났어요. 오늘 예제는 node main.js를 치고 나서 몇 초 뒤에 줄이 나와요. 바로 끝나지 않는다고 놀라지 말고 기다려요. 슬라이드의 터미널에는 줄마다 몇 초에 나왔는지 초록 칸으로 붙여 뒀어요. 실제 터미널에는 이 칸이 없어요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: why
# =====================================================================================================================
P1 = "1. 기다리는 일이 끼면"
o = [sec("why-block")] + head(P1, "커피를 기다리는 동안 다음 손님 주문도 못 받아요")
ed = eds("block", 96, 196, 1010, 27)
con = tm("block", 1146, 196, 678, 24)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 2, bar=RED))
o.append(tag(con.left, con.top + con.h + 44, "Date.now()는 지금 시각(밀리초)이에요. 오늘은 기다리는 흉내에만 써요.", GRAY, 1, 22, lead=False, w=con.w))
o.append(lspot_off(2))
T = TL(380, 940, 1380, 5)
o.append(T.axis(2))
o.append(lane(830, "바리스타", INK, 2))
o.append(T.bar(806, 0, 3, WAIT, "라떼 내리는 중 · 다른 일 못 함", 2))
o.append(T.bar(806, 3, 5, WAIT, "아메리카노 내리는 중", 2))
o.append(lane(890, "손님 주문", BL, 3))
o.append(T.dot(890, 0, BL, "1번", 3))
o.append(T.dot(890, 3, RED, "2번", 3, side="left"))
o.append(T.dot(890, 5, BL, "3번", 3, side="left"))
o.append(box(4, con.left + 10, con.ry(2) + 2, con.w - 20, con.ys[2][1] - 4, RED, 4, 8))
o.append(underline(4, T.sx(0), T.sx(3), 922, RED, 5))
W("why-block", o, "바리스타가 한 명인 카페를 코드로 흉내 냈어요. brew 함수는 커피가 나올 때까지 while 반복으로 그 자리에서 기다려요. 실행해 보면 1번 손님 라떼가 나올 때까지 3초 동안 터미널이 아무것도 안 해요. 2번 손님은 주문만 하려고 3초를 서서 기다렸어요. 코드는 위에서 아래로 한 줄씩, 앞 줄이 끝나야 다음 줄로 가요. 이렇게 앞 일이 끝나야 다음 일을 하는 것을 동기라고 불러요. 바로 끝나는 줄만 있을 때는 문제가 없지만, 기다리는 일이 끼면 그동안 전부 멈춰요. Date.now는 지금 시각을 밀리초로 알려 주는 함수예요. 오늘은 3초를 기다리는 흉내에만 썼고 따로 배우지 않아요." + REAL + PRET + TIMED, ("p1", "기다리는 일이 끼면"))

# tangle
o = [sec("why-tangle")] + head(P1, "69의 setTimeout으로 안 멈추게 했더니 순서가 뒤엉켜요")
ed = eds("tangle", 96, 196, 1010, 29)
con = tm("tangle", 1146, 196, 678, 24)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 3, bar=WAIT))
o.append(ed.lsp(2, 8, bar=RED))
o.append(lspot_off(3))
o.append(box(3, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] - 4, RED, 4, 8))
o.append(box(3, con.left + 10, con.ry(3) + 2, con.w - 20, con.ys[3][1] - 4, RED, 4, 8))
T = TL(380, 940, 1380, 3)
o.append(T.axis(4))
o.append(lane(840, "터미널", INK, 4))
o.append(T.dot(840, 0, RED, "라떼 받아 가세요", 4, side="above"))
o.append(T.dot(840, 3, GR, "라떼 나왔어요", 4, side="above"))
o.append(T.bar(866, 0, 3, WAIT, "타이머 3초", 4, h=40, fs=20, solid=False))
o.append(caption("커피가 나오기 3초 전에 받아 가라고 했어요. 기다렸다가 다음 줄을 하게 할 방법이 필요해요.", 690, 5, left=1146, w=678))
W("why-tangle", o, "69에서 배운 setTimeout을 쓰면 기다리는 동안 멈추지 않아요. setTimeout은 3초 뒤에 할 일을 맡겨 두고 바로 다음 줄로 가요. 그래서 2번 손님 주문도 바로 받았어요. 그런데 받아 가세요 줄도 바로 찍혔어요. 라떼는 3초 뒤에 나왔는데 손님은 이미 빈손으로 받으러 왔어요. 멈추지 않으니까 순서가 뒤엉켰어요. 다 되면 그다음 일을 하게 만드는 방법이 필요해요." + REAL + PRET + TIMED)

# pyramid
o = [sec("why-pyramid")] + head(P1, "다 되면 다음 일을 콜백으로 넘기면, 단계마다 안쪽으로 파고들어요")
ed = eds("pyramid", 96, 196, 1010, 29)
o.append(ed.html())
for k, (li, n_, col) in enumerate([(7, 7, "#2459C9"), (8, 5, "#1F8A4C"), (9, 3, "#5A3BB8")]):
    x0 = ed.cx(li, "  " * k)
    o.append(tint(k + 1, x0 - 4, ed.ly(li), ed.left + ed.w - x0 - 16, (n_) * ed.fs * ed.lh, col, 0.12))
con = tm("pyramid", 1146, 196, 678, 24)
o.append(con.html())
o.append(note(1146, 560, 678, "단계가 하나 늘 때마다 한 칸씩 더 안으로 들어가요. 여기에 실패 처리까지 단계마다 붙이면 읽기 어려워져요. 이런 모양을 콜백 지옥이라고 불러요.", INK, 28, rise(5)))
W("why-pyramid", o, "다 되면 할 일을 함수로 넘기면 순서는 맞출 수 있어요. 69에서 배운 콜백이에요. step 함수는 시간이 지나면 글자를 찍고 넘겨받은 next를 불러요. 접수가 끝나면 제조, 제조가 끝나면 진동벨, 진동벨 다음 픽업이에요. 터미널을 보면 1초, 3초, 4초에 순서대로 나와요. 그런데 코드는 단계마다 한 칸씩 안으로 파고들어 계단이 생겼어요. 단계가 열 개면 열 칸이에요. 단계마다 실패 처리까지 붙이면 어디가 어디인지 찾기 어려워요. 이런 모양을 콜백 지옥이라고 불러요. 오늘은 이 계단을 한 줄씩 아래로 펴는 방법을 배워요." + REAL + PRET + TIMED)

# big picture
o = [sec("big")] + head(P1, "동기는 끝날 때까지 기다리고, 비동기는 맡겨 두고 다음 줄로 가요")
T = TL(420, 0, 1300, 5)
for k, (yy, title, col, bars, sub) in enumerate([
        (300, "동기", INK, [(0, 3, "라떼 내리며 기다림", WAIT), (3, 5, "아메리카노 기다림", WAIT)], "앞 줄이 끝나야 다음 줄. 기다리는 동안 전부 멈춰요."),
        (620, "비동기", AWT, [(0, 0.5, "", BL), (0.5, 1, "", BL)], "기계에 맡기고 바로 다음 줄. 다 되면 진동벨이 울려요.")]):
    o.append(p(f"position:absolute;left:96px;top:{yy - 30}px;font-size:44px;font-weight:900;color:{col}", title, rise(1 + 2 * k)))
    o.append(p(f"position:absolute;left:96px;top:{yy + 150}px;width:1700px;font-size:28px;color:{SUB}", sub, rise(1 + 2 * k)))
o.append(T.bar(280, 0, 3, WAIT, "라떼 내리며 서서 기다림", 1))
o.append(T.bar(280, 3, 5, WAIT, "아메리카노 기다림", 1))
o.append(T.dot(380, 0, BL, "1번 주문", 2))
o.append(T.dot(380, 3, RED, "2번 주문", 2))
o.append(T.dot(380, 5, BL, "3번 주문", 2, side="left"))
o.append(T.bar(560, 0, 3, WAIT, "기계: 라떼 3초", 3, solid=False))
o.append(T.bar(616, 0.4, 2.4, WAIT, "기계: 아메리카노 2초", 4, solid=False))
o.append(T.dot(700, 0, BL, "1번", 3, side="above"))
o.append(T.dot(700, 0.4, BL, "2번", 4, side="right"))
o.append(T.dot(700, 1.2, BL, "3번 주문", 4))
o.append(T.dot(560 + 24, 3, PRM, "진동벨 1번", 5, attrs="", side="right", r=13))
o.append(T.dot(616 + 24, 2.4, PRM, "진동벨 2번", 5, side="right", r=13))
T.y = 860
o.append(T.axis(1))
o.append(f'<div{rise(6)} style="position:absolute;left:96px;top:930px;width:1728px;display:flex;flex-direction:row;gap:60px">'
         + p(f"font-size:28px;line-height:1.45;color:{INK}", f'<b style="color:{PRM}">Promise</b> 진동벨. 지금은 비어 있지만 다 되면 결과를 줘요')
         + p(f"font-size:28px;line-height:1.45;color:{INK}", f'<b style="color:{AWT}">await</b> 진동벨이 울릴 때까지 그 자리에서만 기다려요') + '</div>')
W("big", o, "오늘 배우는 것을 그림 한 장으로 봐요. 위는 동기예요. 바리스타가 커피가 나올 때까지 기계 앞에 서 있어서 2번 손님은 3초 뒤에야 주문해요. 아래는 비동기예요. 커피는 기계에 맡기고 바로 다음 손님 주문을 받아요. 다 된 커피는 진동벨로 알려 줘요. 자바스크립트에서 이 진동벨이 Promise예요. 지금은 비어 있지만 다 되면 결과를 줘요. await는 진동벨이 울릴 때까지 그 자리에서 기다리는 말이에요. 프로그램 전체가 멈추는 게 아니라 await를 쓴 함수만 기다려요. 파일 읽기, 서버에서 데이터 받기, 데이터베이스 묻기도 모두 기다리는 일이라서 같은 방법을 써요.")

# =====================================================================================================================
# Part 2: reading async order
# =====================================================================================================================
P2 = "2. 비동기 순서 읽기"
o = [sec("order")] + head(P2, "맡겨 둔 일은 main.js를 끝까지 다 실행한 뒤에 해요. 0초여도요")
ed = eds("order", 96, 196, 900, 36)
o.append(ed.html())
o.append(run(1, *[round(v) for v in ed.band(0)]))
o.append(run(2, *[round(v) for v in ed.band(2, 3)]))
o.append(run(3, *[round(v) for v in ed.band(6)]))
o.append(run_off(4))
BX, BY = 1060, 196
o.append(p(f"position:absolute;left:{BX}px;top:{BY}px;font-size:28px;font-weight:700;color:{WAIT}", "맡겨 둔 일 칸", rise(1)))
o.append(f'<div{rise(1)} style="position:absolute;left:{BX}px;top:{BY + 50}px;width:764px;height:120px;box-sizing:border-box;border-radius:14px;border:3px dashed {WAIT};background:#FFFFFF"></div>')
o.append(pill(BX + 30, BY + 82, "B 진동벨 울리기", WAIT, 26, fade(2), tid="ord-b", mono=False))
con = tm("order", BX, 470, 764, 28)
o.append(con.html())
o.append(tag(BX, con.top + con.h + 40, "B는 0초짜리인데도 C보다 늦게 나와요", WAIT, 4, 28, lead=False))
o.append(note(96, ed.top + ed.h + 40, 900, "setTimeout은 할 일을 맡겨 두기만 해요. 맨 아래 줄까지 다 실행하고 나서야 맡겨 둔 일을 꺼내요.", INK, 28, rise(5)))
W("order", o, "가장 짧은 비동기 예제로 순서 읽는 법을 봐요. A를 찍고, setTimeout으로 B를 0초 뒤에 하라고 맡기고, C를 찍어요. 0초니까 A, B, C 순서일 것 같지만 실제로는 A, C, B예요. setTimeout은 할 일을 맡겨 둔 일 칸에 넣기만 하고 바로 다음 줄로 가요. main.js를 맨 아래 줄까지 다 실행한 다음에야 맡겨 둔 일을 꺼내서 해요. 그래서 0초여도 C가 먼저예요. 비동기 코드를 읽을 때는 지금 바로 하는 줄과 맡겨 두는 줄을 나눠서 읽어요." + REAL + PRET + TIMED, ("p2", "비동기 순서 읽기"))

# timers
o = [sec("timers")] + head(P2, "맡겨 둔 일은 적은 순서가 아니라 끝나는 순서로 돌아와요")
ed, con = pair("timers", 1000, 29, 24, top=196)
o.append(ed.html())
o.append(con.html())
T = TL(380, 940, 1380, 3)
o.append(T.axis(1))
for k, (bell, sec_, li) in enumerate([(12, 3, 6), (13, 1, 7), (14, 2, 8)]):
    y = 748 + k * 60
    o.append(lane(y + 24, f"{bell}번", PRM, 1 + k))
    o.append(T.bar(y, 0, sec_, WAIT, f"{sec_}초", 1 + k, h=46, solid=False))
    o.append(T.dot(y + 23, sec_, PRM, "", 1 + k, r=13))
o.append(box(4, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] * 3 - 4, PRM, 4, 8))
W("timers", o, "69의 진동벨 예제에 하나를 더했어요. 12번은 3초, 13번은 1초, 14번은 2초 뒤에 울리게 맡겼어요. 주문을 다 받았어요 줄이 가장 먼저 찍히고, 진동벨은 13번, 14번, 12번 순서로 울려요. 맡겨 둔 일은 코드에 적은 순서가 아니라 먼저 끝나는 순서로 돌아와요. 실제 카페에서도 늦게 주문한 아메리카노가 먼저 나올 때가 있죠. 그래서 그래서 순서를 지켜야 하는 일은 따로 이어 줘야 해요." + REAL + PRET + TIMED)

# noreturn
o = [sec("noreturn")] + head(P2, "setTimeout 안에서 return해도 바깥은 결과를 못 받아요")
ed, con = pair("noreturn", 1010, 32, 26, top=196)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 2, "    ", "return", RED))
o.append(box(2, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, RED, 4, 8))
o.append(ed.lsp(2, 6, bar=RED))
o.append(lspot_off(3))
SX, SY = 96, 720
o.append(p(f"position:absolute;left:{SX}px;top:{SY}px;font-size:28px;font-weight:700;color:{INK}", "0초: brew가 끝나며 돌려준 값", rise(3)))
o.append(pill(SX, SY + 56, "undefined", RED, 30, rise(3)))
o.append(p(f"position:absolute;left:760px;top:{SY}px;font-size:28px;font-weight:700;color:{WAIT}", "2초: 화살표 함수의 return", rise(4)))
o.append(pill(760, SY + 56, '"라떼 완성"', WAIT, 30, rise(4)))
o.append(tag(1060, SY + 90, "brew는 이미 끝나서 받을 사람이 없어요", WAIT, 4, 28))
o.append(note(96, 900, 1728, "결과가 나중에 나오는 함수는 값 대신 결과를 나중에 줄 약속을 돌려줘야 해요. 그 약속이 다음 파트의 Promise예요.", INK, 30, rise(5)))
W("noreturn", o, "기다린 결과를 return으로 돌려받으려고 하면 안 돼요. brew를 부르면 setTimeout으로 일을 맡기고 바로 끝나요. 69에서 본 것처럼 return이 없는 함수는 undefined를 돌려줘요. 그래서 0초에 받은 커피는 undefined예요. 2초 뒤에 화살표 함수 안의 return이 실행되지만, 그 값은 setTimeout에게 돌아갈 뿐 brew를 부른 쪽은 이미 다음 줄로 지나갔어요. 결과가 나중에 나오는 함수는 값 대신 나중에 결과를 줄 약속을 돌려줘야 해요. 그게 다음 파트의 Promise예요." + REAL + PRET + TIMED)

# =====================================================================================================================
# Part 3: Promise
# =====================================================================================================================
P3 = "3. Promise, 결과를 나중에 주는 진동벨"
o = [sec("bell")] + head(P3, "Promise는 진동벨이에요. 기다리는 중에서 성공이나 실패 하나로 바뀌어요")
CX, CY = 300, 520
o.append(f'<div id="bell-pend"{rise(1)} style="position:absolute;left:{CX - 170}px;top:{CY - 150}px;width:340px;height:300px;box-sizing:border-box;border-radius:28px;background:#FFFFFF;border:4px solid {PRM};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">'
         + p(f"font-size:40px;font-weight:900;color:{PRM}", "진동벨") + p(f"font-size:30px;font-weight:700;color:{INK}", "기다리는 중") + p(f"font-family:{MONO};font-size:26px;color:{GRAY}", "pending") + '</div>')
o.append(p(f"position:absolute;left:{CX - 210}px;top:{CY + 180}px;width:420px;text-align:center;font-size:26px;color:{SUB};white-space:nowrap", "new Promise로 만들면 이 상태", rise(1)))
for k, (yy, col, t1, t2, fn, code, sub) in enumerate([(300, OK_, "성공", "fulfilled", "resolve(값)", ".then(값 => ...)", "다 됐어요: 결과를 들고 울려요"),
                                                     (640, NG, "실패", "rejected", "reject(오류)", ".catch(오류 => ...)", "못 했어요: 이유를 들고 울려요")]):
    o.append(arrow(CX + 190, CY + (yy - CY) * 0.35, 760, yy + 70, col, 2 + 2 * k, 5))
    o.append(p(f"position:absolute;left:780px;top:{yy - 50 if k == 0 else yy + 162}px;font-family:{MONO};font-size:26px;font-weight:700;color:{col}", fn, rise(2 + 2 * k)))
    o.append(f'<div{rise(2 + 2 * k)} style="position:absolute;left:780px;top:{yy}px;width:420px;height:150px;box-sizing:border-box;border-radius:22px;background:#FFFFFF;border:4px solid {col};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">'
             + p(f"font-size:34px;font-weight:900;color:{col}", t1) + p(f"font-family:{MONO};font-size:24px;color:{GRAY}", t2) + '</div>')
    o.append(arrow(1220, yy + 75, 1340, yy + 75, col, 3 + 2 * k, 5))
    o.append(p(f"position:absolute;left:1360px;top:{yy + 34}px;font-family:{MONO};font-size:32px;font-weight:700;color:{col}", e(code), rise(3 + 2 * k)))
    o.append(p(f"position:absolute;left:1360px;top:{yy + 90}px;font-size:24px;color:{SUB}", sub, rise(3 + 2 * k)))
o.append(caption("한 번 성공이나 실패로 바뀌면 다시 바뀌지 않아요. 받는 쪽은 then과 catch에 할 일을 맡겨 둬요.", 900, 6))
W("bell", o, "Promise를 진동벨로 생각해요. 주문하면 진동벨을 먼저 받아요. 이때 진동벨은 기다리는 중이에요. 영어로 pending이에요. 커피가 다 되면 진동벨이 성공으로 바뀌고 결과를 들고 울려요. 이 일을 하는 함수가 resolve예요. 재료가 떨어지면 실패로 바뀌고 이유를 들고 울려요. 이 일을 하는 함수가 reject예요. 한 번 성공이나 실패로 바뀐 진동벨은 다시 바뀌지 않아요. 받는 쪽은 then에 성공했을 때 할 일을, catch에 실패했을 때 할 일을 맡겨 둬요. Promise는 약속이라는 뜻이에요. 지금은 없지만 나중에 결과를 주겠다는 약속이에요.", ("p3", "Promise"))

# new Promise
o = [sec("promise")] + head(P3, "new Promise로 진동벨을 만들고, 다 되면 resolve를 불러요")
ed = eds("promise", 96, 196, 1060, 29)
o.append(ed.html())
o.append(ed.under(1, 1, "  return ", "new Promise", PRM, 6))
o.append(tag(ed.end(1) + 24, ed.cy(1), "진동벨을 만들어 돌려줘요", PRM, 1, 26))
o.append(ed.ringw(2, 1, "  return new Promise((", "resolve", OK_))
o.append(ed.ringw(2, 3, "      ", "resolve", OK_))
o.append(tag(ed.end(3) + 24, ed.cy(3), "다 됐어요 + 결과", OK_, 2, 26))
con = tm("promise", 1196, 196, 628, 24)
o.append(con.html())
o.append(box(3, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, PRM, 4, 8))
o.append(box(4, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] - 4, OK_, 4, 8))
o.append(tag(1196, con.top + con.h + 44, "0초: 기다리는 중 (pending)", PRM, 3, 26, lead=False))
o.append(tag(1196, con.top + con.h + 92, "3초: 결과 '라떼 완성'이 들어 있어요", OK_, 4, 26, lead=False))
o.append(note(1196, con.top + con.h + 150, 628, "new는 76의 new Error처럼 새 물건을 만들 때 붙여요.", GRAY, 24, rise(4)))
o.append(whybox("결과가 나중에 나와도 함수가 진동벨을 바로 돌려주니, 받는 쪽이 들고 기다릴 수 있어요.", 5))
W("promise", o, "진동벨을 직접 만들어요. makeCoffee는 new Promise로 진동벨을 만들어 바로 돌려줘요. new Promise 괄호 안에는 함수를 넘겨요. 그 함수는 resolve를 받아요. resolve는 다 됐어요 버튼이에요. 2초 뒤에 resolve에 결과 글자를 넣고 불러요. bell을 바로 찍으면 Node가 Promise { <pending> }을 보여 줘요. 아직 기다리는 중이라는 뜻이에요. 3초 뒤에 다시 찍으면 Promise { '라떼 완성' }이에요. 진동벨 안에 결과가 들어갔어요. new는 76에서 new Error로 오류를 만들 때 본 말이에요. 새 물건을 만들 때 붙여요." + REAL + PRET + TIMED)

# then
o = [sec("then")] + head(P3, ".then(함수)는 진동벨이 울리면 할 일을 맡겨 둬요")
ed, con = pair("then", 1060, 30, 26, top=196)
o.append(ed.html())
o.append(con.html())
o.append(ed.under(1, 8, 'makeCoffee("라떼")', ".then", OK_, 6))
o.append(ed.ringw(2, 8, 'makeCoffee("라떼").then((', "coffee", OK_))
o.append(ed.ringw(2, 3, "      resolve(", "`${menu} 완성`", OK_))
o.append(link(2, ed.cx(3, "      resolve(`${menu} 완성`") + 10, ed.cy(3), ed.cx(8, 'makeCoffee("라떼").then((coffee') - 6, ed.ly(8) + 4, OK_, 4))
o.append(box(3, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, BL, 4, 8))
o.append(tag(con.left, con.top + con.h + 44, "기다리는 동안 다음 손님부터 받아요", BL, 3, 26, lead=False))
o.append(note(96, ed.top + ed.h + 40, 1060, "resolve에 넣은 값이 then 함수의 매개변수(coffee)로 들어와요.", INK, 28, rise(4)))
o.append(whybox("then에 다 되면 할 일을 맡기면, 기다리는 동안 다음 줄을 먼저 실행해요.", 5))
W("then", o, "진동벨을 받은 쪽은 then으로 울리면 할 일을 맡겨요. then 괄호 안에 함수를 넣으면, 진동벨이 성공으로 울릴 때 그 함수가 불려요. resolve에 넣은 값이 함수의 매개변수 coffee로 들어와요. 69에서 setTimeout에 함수를 넘긴 것과 같은 모양이에요. 터미널을 보면 다음 손님 받을게요가 0초에 먼저 나오고, 2초 뒤에 라떼 완성 받아 가세요가 나와요. 받아 가세요가 이제 커피가 나온 다음에 찍혀요. 1파트에서 뒤엉킨 순서가 풀렸어요." + REAL + PRET + TIMED)

# catch
o = [sec("catch")] + head(P3, "실패하면 reject를 부르고, 받는 쪽은 .catch로 받아요")
ed = eds("catch", 96, 196, 1100, 27)
o.append(ed.html())
o.append(ed.lsp(1, 4, 2, bar=NG))
o.append(ed.lsp(2, 15, bar=NG))
o.append(lspot_off(3))
o.append(ed.ringw(3, 13, "  ", ".then", GRAY))
o.append(tag(ed.cx(13, "  "), ed.cy(11), "실패하면 then은 건너뛰어요", GRAY, 3, 24, lead=False))
con = tm("catch", 1236, 196, 588, 24)
o.append(con.html())
o.append(box(3, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, NG, 4, 8))
o.append(note(1236, con.top + con.h + 40, 588, "reject에 76처럼 new Error(\"이유\")를 넣으면 catch에서 error.message로 이유를 꺼내요.", INK, 26, rise(4)))
o.append(whybox("성공은 then, 실패는 catch 한 곳에서 받아서 두 코드가 섞이지 않아요.", 5))
W("catch", o, "이번에는 실패를 넣었어요. makeCoffee가 resolve와 reject를 둘 다 받아요. 딸기라떼면 재료가 떨어졌다고 reject를 불러요. reject에는 76에서 배운 것처럼 new Error로 만든 오류를 넣어요. 진동벨이 실패로 울리면 then은 건너뛰고 catch로 가요. catch 함수가 받은 error에서 message를 꺼내면 오류를 만들 때 넣은 글자가 나와요. 터미널에는 2초 뒤에 실패: 딸기라떼 재료가 떨어졌어요가 찍혀요. 성공했을 때 할 일은 then에, 실패했을 때 할 일은 catch에 따로 적어서 섞이지 않아요." + REAL + PRET + TIMED)

# finally
o = [sec("finally")] + head(P3, ".finally는 성공해도 실패해도 마지막에 한 번 실행돼요")
ed = edf("finally", 96, 196, 1100, 28)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(12), 4, bar=OK_))
o.append(ed.lsp(2, ed.r(17), 4, bar=NG))
o.append(lspot_off(3))
o.append(ed.ringw(3, ed.r(15), "  ", ".finally", FIN))
o.append(ed.ringw(3, ed.r(20), "  ", ".finally", FIN))
con = Term(1236, 196, 588, term_rows("finally"), 22, times=term_times("finally"),
           row_attrs={0: fade(1), 1: fade(1), 2: fade(2), 3: fade(2)})
o.append(con.html())
o.append(box(3, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] - 4, FIN, 4, 8))
o.append(box(3, con.left + 10, con.ry(3) + 2, con.w - 20, con.ys[3][1] - 4, FIN, 4, 8))
o.append(note(1236, con.top + con.h + 40, 588, "성공한 12번도, 실패한 13번도 진동벨을 돌려받아요.", INK, 26, rise(4)))
o.append(whybox("성공과 실패 양쪽에 같은 정리 줄(진동벨 반납)을 두 번 적지 않아요.", 5))
W("finally", o, "진동벨은 커피를 받든 못 받든 돌려받아야 해요. finally에 맡긴 일은 성공해도 실패해도 마지막에 한 번 실행돼요. 76의 try catch finally에서 finally와 같은 뜻이에요. 라떼는 성공해서 then, 그다음 finally가 실행되고, 딸기라떼는 실패해서 catch, 그다음 finally가 실행돼요. 두 진동벨 모두 2초에 울려서 같은 시각에 찍혔어요. finally가 없으면 진동벨 반납 줄을 then과 catch에 두 번 적어야 해요." + REAL + PRET + FOLDED + TIMED)

# chain
o = [sec("chain")] + head(P3, "then에서 다음 진동벨을 돌려주면 계단 없이 아래로 이어져요")
pyr = Ed(96, 196, 820, code_lines("pyramid")[7:], fs=26, start=8, folder="콜백 (1파트)", attrs=rise(1))
o.append(pyr.html())
for k, (li, n_, col) in enumerate([(0, 7, "#2459C9"), (1, 5, "#1F8A4C"), (2, 3, "#5A3BB8")]):
    x0 = pyr.cx(li, "  " * k)
    o.append(tint(1, x0 - 4, pyr.ly(li), pyr.left + pyr.w - x0 - 16, n_ * pyr.fs * pyr.lh, col, 0.14))
ed = eds("chain", 956, 196, 868, 23)
o.append(ed.html())
o.append(ed.lsp(2, 1, bar=PRM))
o.append(ed.lsp(3, 10, 4, bar=OK_))
o.append(lspot_off(4))
con = tm("chain", 96, pyr.top + pyr.h + 30, 820, 22, attrs=rise(4))
o.append(con.html())
o.append(note(956, ed.top + ed.h + 30, 868, "콜백은 단계마다 오른쪽으로 깊어지지만, then 줄은 왼쪽 끝이 같아요. 찍히는 시각은 1, 3, 4초로 똑같아요.", INK, 26, rise(4)))
o.append(whybox("단계가 늘어도 한 줄씩 아래로 붙어서 순서를 위에서 아래로 읽어요.", 5))
W("chain", o, "1파트의 계단을 Promise로 펴요. step이 이제 진동벨을 돌려줘요. then 안에서 다음 step을 돌려주면, 그 진동벨이 울린 다음에야 다음 then으로 가요. 그래서 then을 아래로 계속 이어 붙일 수 있어요. 이걸 Promise 체인이라고 불러요. 왼쪽 콜백 코드는 단계마다 한 칸씩 안으로 들어가는데, 오른쪽은 단계가 늘어도 왼쪽 끝이 같아요. 터미널을 보면 1초, 3초, 4초에 나오는 결과는 똑같아요. 모양만 읽기 쉬워졌어요." + REAL + PRET + TIMED)

# =====================================================================================================================
# Part 4: async / await
# =====================================================================================================================
P4 = "4. async와 await"
o = [sec("awaitmin")] + head(P4, "async 함수 안에서 await를 붙이면 진동벨이 울릴 때까지 기다려요")
ed, con = pair("awaitmin", 1020, 27, 25, top=196)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 8, "", "async", AWT))
o.append(tag(ed.end(8) + 24, ed.cy(8), "이 함수 안에서 await를 써요", AWT, 1, 24))
o.append(ed.ringw(2, 10, "  const coffee = ", "await", AWT))
o.append(tag(ed.end(10) + 24, ed.cy(10), "여기서 2초", AWT, 2, 24))
o.append(ed.lsp(3, 14, 2, bar=BL))
o.append(box(3, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] - 4, BL, 4, 8))
o.append(lspot_off(4))
o.append(box(4, con.left + 10, con.ry(2) + 2, con.w - 20, con.ys[2][1] - 4, AWT, 4, 8))
o.append(note(con.left, con.top + con.h + 40, con.w, "order 함수만 await에서 멈추고, 바깥의 다음 줄은 먼저 실행돼요. 프로그램 전체가 멈추지 않아요.", INK, 26, rise(4)))
o.append(whybox("then 없이 결과를 변수에 받아서, 동기 코드처럼 위에서 아래로 읽어요.", 5))
W("awaitmin", o, "then 대신 await를 써 봐요. 함수 앞에 async를 붙이면 그 함수 안에서 await를 쓸 수 있어요. 진동벨 앞에 await를 붙이면 진동벨이 울릴 때까지 기다렸다가 결과를 꺼내 줘요. 그래서 const coffee에 진동벨이 아니라 라떼 완성 글자가 담겨요. then 함수의 매개변수로 받던 값을 변수에 바로 받은 거예요. 멈추는 곳은 order 함수 안뿐이에요. order를 부른 바깥은 바로 다음 줄로 가서 다음 손님 받을게요를 0초에 찍어요. 1파트의 while처럼 프로그램 전체가 멈추지 않아요." + REAL + PRET + TIMED, ("p4", "async와 await"))

# async returns a promise
o = [sec("asyncret")] + head(P4, "async 함수는 return한 값을 진동벨에 담아 돌려줘요")
ed, con = pair("asyncret", 1000, 34, 28, top=196)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 0, "", "async", AWT))
o.append(ed.ringw(1, 1, "  return ", '"라떼"', AWT))
o.append(box(2, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, PRM, 4, 8))
o.append(tag(con.left, con.top + con.h + 44, '"라떼"가 아니라 Promise에 담겨 나와요', PRM, 2, 26, lead=False))
o.append(ed.lsp(3, 5, bar=OK_))
o.append(box(3, con.left + 10, con.ry(1) + 2, con.w - 20, con.ys[1][1] - 4, OK_, 4, 8))
o.append(lspot_off(4))
o.append(note(96, 700, 1728, "그래서 async 함수에서 값을 꺼낼 때도 then을 붙이거나, 다른 async 함수 안에서 await를 붙여요.", INK, 30, rise(4)))
W("asyncret", o, "async를 붙인 함수는 늘 진동벨을 돌려줘요. getMenu는 라떼를 return하는데, 부른 결과를 찍으면 Promise { '라떼' }가 나와요. 기다릴 일이 없어도 결과를 진동벨에 담아 돌려줘요. 그래서 꺼낼 때도 then을 붙이거나 다른 async 함수 안에서 await를 붙여요. async 함수가 돌려주는 것도 진동벨이라서 다른 async 함수가 await로 기다릴 수 있어요." + REAL + PRET + TIMED)

# await flow
o = [sec("awaitflow")] + head(P4, "await를 줄마다 붙이면 접수, 제조, 진동벨이 적은 순서대로 일어나요")
ed = edf("awaitflow", 96, 196, 1000, 28)
o.append(ed.html())
for k, li in enumerate([10, 11, 12]):
    o.append(ed.lsp(1 + k, ed.r(li), bar=AWT))
o.append(lspot_off(4))
con = tm("awaitflow", 1136, 196, 688, 24, row_attrs={0: fade(1), 1: fade(2), 2: fade(3), 3: fade(4)})
o.append(con.html())
T = TL(380, 880, 1380, 4)
o.append(T.axis(4))
o.append(lane(810, "serve()", AWT, 4))
o.append(T.bar(786, 0, 1, WAIT, "접수 1초", 4))
o.append(T.bar(786, 1, 3, WAIT, "제조 2초", 4))
o.append(T.bar(786, 3, 4, WAIT, "진동벨 1초", 4))
o.append(whybox("계단도 then도 없이 단계를 한 줄씩 적어서, 단계가 늘어도 한 줄만 더해요.", 5))
W("awaitflow", o, "1파트의 세 단계를 await로 다시 써요. serve 함수 안에서 step마다 await를 붙였어요. 첫 줄의 진동벨이 울려야 둘째 줄로 가고, 둘째가 울려야 셋째로 가요. 그래서 1초, 3초, 4초에 순서대로 찍히고, 마지막에 픽업 완료가 나와요. 결과는 콜백, then 체인과 똑같아요. 코드는 1파트 첫 장의 동기 코드처럼 위에서 아래로 읽혀요. 단계를 하나 더하려면 await 줄 하나만 더하면 돼요." + REAL + PRET + FOLDED + TIMED)

# compare three
o = [sec("compare")] + head(P4, "같은 세 단계를 콜백, then, await로 쓰면 이렇게 달라요")
cols = [("콜백 (69)", "pyramid", 7, RED), ("then 체인", "chain", 9, PRM), ("async await", "awaitflow", 9, AWT)]
for k, (t_, name, start, col) in enumerate(cols):
    x = 96 + k * 584
    lines = code_lines(name)[start:]
    o.append(p(f"position:absolute;left:{x}px;top:196px;font-size:30px;font-weight:900;color:{col}", t_, rise(1 + k)))
    o.append(Ed(x, 252, 552, lines, fs=17, start=start + 1, attrs=rise(1 + k), folder="", lh=1.6).html())
CMP = [("모양", "안으로 계단", "아래로 .then", "위에서 아래로"), ("결과 받기", "콜백 매개변수", "then 매개변수", "const 변수"), ("실패 받기", "단계마다 따로", ".catch 한 곳", "try catch (76)")]
o.append(table(96, 650, 1728, ["", "콜백", "then 체인", "async await"], [[e(a), e(b), e(c), e(d)] for a, b, c, d in CMP], [300, 476, 476, 476], 28, 74,
               attrs=STAGGER(4, 80), colors={1: RED, 2: PRM, 3: AWT, ("h", 1): RED, ("h", 2): PRM, ("h", 3): AWT}))
W("compare", o, "같은 일을 세 가지로 써 봤어요. 셋 다 1초, 3초, 4초에 같은 줄을 찍어요. 콜백은 단계마다 안으로 들어가는 계단이 생기고, 실패 처리도 단계마다 따로 해야 해요. then 체인은 아래로 이어 붙이고 실패는 catch 한 곳에서 받아요. async await는 동기 코드처럼 위에서 아래로 읽고, 결과는 변수에 담고, 실패는 76의 try catch로 받아요. 수업에서는 async await를 기본으로 써요. then과 콜백은 남이 쓴 코드를 읽을 때 알아보면 돼요." + " 위 코드는 앞 장들의 main.js 아랫부분을 그대로 옮겼어요.")

# try catch
o = [sec("trycatch")] + head(P4, "await 줄을 try로 감싸면 실패를 76의 catch에서 받아요")
ed = edf("trycatch", 96, 196, 1100, 28)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(14), bar=AWT))
o.append(ed.lsp(2, ed.r(16), 2, bar=NG))
o.append(ed.lsp(3, ed.r(18), 2, bar=FIN))
o.append(lspot_off(4))
o.append(ed.ringw(4, ed.r(15), "    ", "console.log(coffee, \"받아 가세요\");", GRAY))
con = tm("trycatch", 1236, 196, 588, 24)
o.append(con.html())
o.append(note(1236, con.top + con.h + 40, 588, "실패한 진동벨을 await하면 그 자리에서 오류가 던져져요. 그래서 try 다음 줄은 건너뛰고 catch로 가요.", INK, 26, rise(4)))
o.append(whybox("then과 catch를 따로 달지 않고, 76에서 배운 try catch finally 그대로 실패를 받아요.", 5))
W("trycatch", o, "await로 기다린 진동벨이 실패로 울리면 그 줄에서 오류가 던져져요. 76에서 throw로 오류를 던진 것과 같아요. 그래서 await 줄을 try로 감싸면 catch에서 받을 수 있어요. 딸기라떼는 실패라서 받아 가세요 줄은 건너뛰고 catch로 가서 실패 이유를 찍어요. finally는 성공해도 실패해도 실행돼서 진동벨을 반납해요. then, catch, finally 세 메서드가 try, catch, finally 세 칸으로 바뀌었어요." + REAL + PRET + FOLDED + TIMED)

# Promise.all
o = [sec("all")] + head(P4, "서로 기다릴 필요 없는 일은 Promise.all로 같이 기다려요")
ed = edf("all", 96, 196, 1040, 27)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(9), 2, bar=WAIT))
o.append(ed.lsp(2, ed.r(13), 4, bar=AWT))
o.append(lspot_off(3))
con = tm("all", 1176, 196, 648, 22)
o.append(con.html())
T = TL(1300, 880, 500, 6)
o.append(T.axis(3))
o.append(lane(664, "한 잔씩", WAIT, 3, 120, x=1176, fs=24))
o.append(T.bar(640, 0, 2, WAIT, "라떼", 3, fs=20))
o.append(T.bar(640, 2, 4, WAIT, "아메리카노", 3, fs=20))
o.append(lane(764, "동시에", AWT, 4, 120, x=1176, fs=24))
o.append(T.bar(722, 4, 6, AWT, "라떼", 4, h=40, fs=20))
o.append(T.bar(768, 4, 6, AWT, "아메리카노", 4, h=40, fs=20))
o.append(tag(con.left, con.top + con.h + 44, "4초에서 6초까지, 두 잔에 2초", AWT, 4, 26, lead=False))
o.append(whybox("await를 줄줄이 쓰면 앞 잔이 끝나야 다음 잔을 시작해서, 기다리는 시간이 더해져요.", 5))
W("all", o, "await를 줄마다 붙이면 앞 진동벨이 울려야 다음 일을 시작해요. 라떼와 아메리카노는 서로 기다릴 이유가 없는데 2초 더하기 2초, 4초가 걸렸어요. Promise.all에 진동벨 배열을 넘기면 둘을 같이 시작하고, 모두 울리면 결과를 배열로 돌려줘요. 71에서 배운 구조 분해로 c와 d에 나눠 담았어요. 4초에서 6초까지, 두 잔에 2초가 걸렸어요. 앞 일이 끝나야 하는 일은 await를 줄마다, 순서가 상관없는 일은 Promise.all로 써요. 하나라도 실패하면 Promise.all 전체가 실패로 울려요." + REAL + PRET + FOLDED + TIMED)

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("e-nowait")] + head(P5, "await를 빼먹으면 결과 대신 [object Promise]가 찍혀요")
ed, con = pair("e-nowait", 1020, 29, 26, top=196)
o.append(ed.html())
o.append(con.html())
_sx = (ed.cx(9, "  const coffee =") + ed.cx(9, "  const coffee = ")) / 2  # middle of the space where await belongs
o.append(box(1, _sx - 5, ed.ly(9) + 3, 10, ed.fs * ed.lh - 6, RED, 4, 4))
o.append(tag(ed.end(9) + 24, ed.cy(9), "await가 빠졌어요", RED, 1, 24))
o.append(box(2, con.left + 10, con.ry(0) + 2, ttw("[object Promise]", 26) + 30, con.ys[0][1] - 4, RED, 4, 8))
o.append(tag(con.left, con.top + con.h + 44, "72의 [object Object]처럼, 진동벨을 글자에 붙였어요", RED, 2, 26, lead=False, w=con.w))
fx = Ed(con.left, con.top + con.h + 110, con.w, ['  const coffee = await makeCoffee("라떼");'], fs=22, start=10, folder="고친 줄", attrs=rise(3))
o.append(fx.html())
o.append(f'<span{MARK(3)} style="position:absolute;left:{fx.cx(0, "  const coffee = ") - 4:.0f}px;top:{fx.ly(0):.0f}px;width:{tw("await", 22) + 8:.0f}px;height:{fx.fs * fx.lh:.0f}px;border-radius:6px;background:rgba(31,138,76,0.35)"></span>')
o.append(tag(con.left, fx.top + fx.h + 40, "고치면 '라떼 완성 받아 가세요'가 찍혀요 (4파트 첫 장)", GR, 3, 24, lead=False, w=con.w))
W("e-nowait", o, "가장 흔한 실수예요. makeCoffee 앞에 await를 빼먹으면 coffee에는 결과가 아니라 진동벨이 담겨요. 진동벨을 템플릿 문자열에 넣으면 [object Promise]가 찍혀요. 72에서 객체를 글자에 붙이면 [object Object]가 나온 것과 같은 일이에요. 오류는 나지 않아서 놓치기 쉬워요. 값 대신 [object Promise]나 Promise { <pending> }이 보이면 await를 빠뜨렸는지 봐요. await를 붙이면 4파트 첫 장처럼 라떼 완성 받아 가세요가 찍혀요." + REAL + PRET + TIMED)

o = [sec("e-notasync")] + head(P5, "async를 안 붙인 함수 안에서 await를 쓰면 SyntaxError가 나요")
ed = edf("e-notasync", 96, 196, 960, 29)
o.append(ed.html())
o.append(ed.ringw(1, ed.r(8), "", "function", RED, pad=4))
o.append(tag(ed.end(ed.r(8)) + 20, ed.cy(ed.r(8)), "앞에 async가 없어요", RED, 1, 24))
con = Term(1096, 196, 728, term_rows("e-notasync"), 20)
o.append(con.html())
ER = con.rows[0][1]
eline = next(j for j, l in enumerate(ER) if plain(l).startswith("SyntaxError"))
nerr = 0
for l in ER[eline:]:
    if not plain(l).strip() or plain(l).strip().startswith("…"):
        break
    nerr += 1
o.append(box(2, con.left + 10, con.ly(0, eline) - 2, con.w - 20, con.lh * nerr + 4, RED, 4, 8))
o.append(box(2, con.left + 10, con.ly(0, 1) - 2, con.w - 20, con.lh * 2 + 4, RED, 4, 8))
PE = [l.replace("[error] ", "").replace("out/e-notasync.js", "main.js") for l in NS["e-notasync"]["prettierErr"].strip().split("\n")][0]
o.append(note(96, ed.top + ed.h + 40, 960, "저장할 때 Prettier도 같은 이유로 정리하지 못해요.", GRAY, 24, rise(3)))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 90}px;width:960px;font-family:{MONO};font-size:20px;line-height:1.5;color:{RED};word-break:break-all", e(PE), rise(3)))
o.append(note(96, 900, 1728, "고치는 법: 함수 앞에 async를 붙여요. async function order() { ... }", GR, 30, rise(4)))
W("e-notasync", o, "async를 붙이지 않은 보통 함수 안에서 await를 쓰면 실행도 되기 전에 SyntaxError가 나요. 오류 위쪽의 화살표 표시가 await를 가리키고, 아래 줄은 await는 async 함수 안에서만 쓸 수 있다고 알려 줘요. 문법 오류라서 파일 전체가 실행되지 않고, 저장할 때 Prettier도 같은 이유로 정리하지 못해요. 함수 앞에 async를 붙이면 돼요. 오류 메시지 끝의 top level bodies of modules는 파일 맨 바깥에서도 await를 쓸 수 있다는 뜻이에요. Node 22에서는 main.js 맨 바깥의 await도 돌아가지만 수업에서는 늘 async 함수 안에 써요." + REAL + FOLD + FOLDED + " Prettier 줄은 같은 파일을 Prettier 3.8.1로 정리하려 할 때 나온 메시지이고, 파일 이름만 main.js로 적었어요." + " 긴 줄은 VS Code 터미널처럼 창 폭에서 접어 보여 줘요.")

o = [sec("e-uncaught")] + head(P5, "실패한 진동벨을 아무도 안 받으면 프로그램이 오류를 내고 꺼져요")
ed = edf("e-uncaught", 96, 196, 860, 26)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(12), 4, bar=RED))
o.append(lspot_off(2))
con = tm("e-uncaught", 996, 196, 828, 20)
o.append(con.html())
o.append(box(2, con.left + 10, con.ly(1, 0) - 2, con.w - 20, con.lh * 3 + 4, RED, 4, 8))
eline = next(j for j, l in enumerate(con.rows[1][1]) if plain(l).startswith("Error"))
o.append(box(2, con.left + 10, con.ly(1, eline) - 2, con.w - 20, con.lh + 4, RED, 4, 8))
o.append(shake(3, "e-unc-con") if False else "")
fx = Ed(96, ed.top + ed.h + 50, 860, ['  .catch((error) => console.log("실패:", error.message));'], fs=22, start=15, folder="이어 붙일 줄", attrs=rise(3))
o.append(fx.html())
o.append(note(96, fx.top + fx.h + 30, 860, "15줄 끝의 ;를 지우고 이 줄을 이어 붙이면, 꺼지지 않고 '실패: 딸기라떼 재료가 떨어졌어요'가 찍혀요 (3파트).", GR, 26, rise(3)))
W("e-uncaught", o, "실패할 수 있는 진동벨에 then만 달고 catch를 안 달았어요. 0초에 다음 손님 받을게요는 잘 찍혀요. 2초 뒤에 reject가 불리면 실패를 받을 곳이 없어서 Node가 오류를 찍고 프로그램을 꺼 버려요. 맨 위에 오류가 난 줄과 위치, 그 아래 Error와 우리가 넣은 메시지가 보여요. 진짜 카페 프로그램이라면 딸기라떼 한 잔 때문에 주문 받는 프로그램 전체가 꺼진 거예요. 실패할 수 있는 진동벨에는 catch를 달거나, await를 try로 감싸요." + REAL + PRET + FOLD + FOLDED + TIMED + " 긴 줄은 VS Code 터미널처럼 창 폭에서 접어 보여 줘요.")

o = [sec("e-trynoawait")] + head(P5, "try로 감싸도 await를 빼먹으면 catch가 오류를 못 받아요")
ed = edf("e-trynoawait", 96, 196, 860, 27)
o.append(ed.html())
o.append(box(1, ed.cx(ed.r(14), "    ") - 14, ed.ly(ed.r(14)) + 3, 10, ed.fs * ed.lh - 6, RED, 4, 4))  # caret where await belongs
o.append(tag(ed.end(ed.r(14)) + 24, ed.cy(ed.r(14)), "await가 빠졌어요", RED, 1, 24))
con = tm("e-trynoawait", 996, 196, 828, 20)
o.append(con.html())
o.append(box(2, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, RED, 4, 8))
o.append(tag(con.left, con.top + con.h + 40, "0초: try가 진동벨만 받고 바로 끝났어요", RED, 2, 24, lead=False))
o.append(tag(con.left, con.top + con.h + 84, "2초: 실패는 try가 끝난 뒤에 와서 꺼져요", RED, 3, 24, lead=False))
o.append(note(96, 900, 1728, "고치는 법: await makeCoffee(\"딸기라떼\"); 로 기다리면 4파트처럼 catch가 받아요.", GR, 30, rise(4)))
W("e-trynoawait", o, "76의 try catch로 감쌌는데도 프로그램이 꺼졌어요. await를 빼먹어서 그래요. makeCoffee는 진동벨을 바로 돌려주고, try는 아무 오류 없이 0초에 끝나요. 그래서 주문 처리 끝이 먼저 찍혀요. 2초 뒤에 진동벨이 실패로 울릴 때 try catch는 이미 지나가서 받을 곳이 없어요. 그래서 앞 장처럼 꺼져요. try catch는 지금 그 자리에서 던져진 오류만 받아요. await를 붙여서 그 자리에서 기다려야 실패도 그 자리로 돌아와요." + REAL + PRET + FOLD + FOLDED + TIMED + " 긴 줄은 VS Code 터미널처럼 창 폭에서 접어 보여 줘요.")

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("x-serve")] + head(P6, "두 손님을 같이 받아도, 손님마다 접수, 제조, 진동벨 순서는 지켜요")
ed = edf("x-serve", 96, 196, 1100, 26)
o.append(ed.html())
con = tm("x-serve", 1236, 196, 588, 20)
o.append(con.html())
T = TL(400, 960, 1360, 5)
o.append(T.axis(1))
for k, (bell, menu, secs, col) in enumerate([(12, "라떼", 3, BL), (13, "아메리카노", 1, GR)]):
    y = 760 + k * 84
    o.append(lane(y + 24, f"{bell}번 {menu}", col, 1 + k, 300))
    o.append(T.bar(y, 0, 1, col, "접수", 1 + k, h=46))
    o.append(T.bar(y, 1, 1 + secs, WAIT, f"제조 {secs}초", 1 + k, h=46))
    o.append(T.bar(y, 1 + secs, 2 + secs, PRM, "진동벨", 1 + k, h=46))
o.append(ed.lsp(3, ed.r(15), 2, bar=AWT))
o.append(lspot_off(4))
o.append(tag(con.left, con.top + con.h + 40, "13번을 나중에 불렀어도 먼저 나가요", GR, 3, 24, lead=False, w=con.w))
W("x-serve", o, "주문 접수, 제조, 진동벨 순서를 맞추는 serve 함수예요. 손님마다 세 단계는 await로 순서를 지켜요. 맨 아래에서 serve를 두 번 불렀는데 await 없이 불렀어요. 그래서 12번 손님을 다 끝내기를 기다리지 않고 13번 손님도 바로 시작해요. 아메리카노는 1초, 라떼는 3초라서 13번이 먼저 나가요. 각 손님 안에서는 접수, 제조, 진동벨 순서가 늘 지켜져요. 손님끼리는 같이, 손님 안의 단계는 순서대로예요." + REAL + PRET + FOLDED + TIMED, ("p6", "실제 상황"))

o = [sec("x-fail")] + head(P6, "주문을 하나씩 만들다 실패해도 다음 주문으로 넘어가요")
ed = edf("x-fail", 96, 196, 1100, 22)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(21), bar=AWT))
o.append(ed.lsp(2, ed.r(23), 2, bar=NG))
o.append(ed.lsp(3, ed.r(25), 2, bar=FIN))
o.append(lspot_off(4))
con = Term(1236, 196, 588, term_rows("x-fail"), 20, times=term_times("x-fail"))
o.append(con.html())
o.append(box(2, con.left + 10, con.ry(2) + 2, con.w - 20, con.ys[2][1] - 4, NG, 4, 8))
o.append(note(1236, con.top + con.h + 40, 588, "for...of 안에서 await를 쓰면 한 잔씩 2초씩 차례로 만들어요. 13번이 실패해도 14번을 만들어요.", INK, 24, rise(4)))
W("x-fail", o, "오늘 주문 세 개를 차례로 만들어요. 70의 for...of로 주문을 하나씩 꺼내고, 반복 안에서 await로 한 잔씩 기다려요. 반복 안을 try catch finally로 감쌌어요. 13번 딸기라떼가 실패하면 catch에서 다른 메뉴를 골라 달라고 알리고, finally에서 진동벨을 돌려받아요. try catch가 반복 안에 있어서 실패해도 반복이 멈추지 않고 14번 아메리카노를 만들어요. 한 잔에 2초씩, 2초, 4초, 6초에 나와요. try catch를 반복 바깥에 두면 13번에서 반복이 끝나서 14번은 못 만들어요." + REAL + PRET + FOLDED + TIMED + " 긴 줄은 VS Code 터미널처럼 창 폭에서 접어 보여 줘요.")

o = [sec("x-group")] + head(P6, "단체 주문은 세 잔을 같이 만들고, 다 되면 한 번에 내보내요")
ed = edf("x-group", 96, 196, 1080, 23)
o.append(ed.html())
o.append(ed.lsp(1, ed.r(11), 5, bar=AWT))
o.append(lspot_off(2))
con = tm("x-group", 1216, 196, 608, 20)
o.append(con.html())
T = TL(400, 960, 1360, 3)
o.append(T.axis(2))
for k, (menu, secs) in enumerate([("라떼", 3), ("아메리카노", 1), ("바닐라라떼", 2)]):
    y = 770 + k * 56
    o.append(lane(y + 22, menu, WAIT, 2, 300))
    o.append(T.bar(y, 0, secs, WAIT, f"{secs}초", 2, h=44, solid=False))
o.append(f'<div{rise(3)} style="position:absolute;left:{T.sx(3) - 3:.0f}px;top:756px;width:6px;height:190px;background:{AWT};border-radius:3px"></div>')
o.append(p(f"position:absolute;right:{1920 - T.sx(3) + 16:.0f}px;top:714px;font-size:24px;font-weight:700;color:{AWT};white-space:nowrap", "3초: 한 번에 내보내요", rise(3)))
o.append(box(3, con.left + 10, con.ry(4) + 2, con.w - 20, con.ys[4][1] - 4, AWT, 4, 8))
o.append(note(con.left, con.top + con.h + 40, con.w, "결과 배열은 넘긴 순서(라떼, 아메리카노, 바닐라라떼) 그대로예요. 끝난 순서와 상관없어요.", INK, 24, rise(4)))
W("x-group", o, "단체 손님이 세 잔을 주문했어요. 서로 기다릴 필요가 없으니 Promise.all로 세 잔을 같이 만들어요. 아메리카노가 1초, 바닐라라떼가 2초, 라떼가 3초에 완성돼요. 셋 다 끝나는 3초에 await가 끝나고 한 번에 내보내요. 한 잔씩 만들었다면 1 더하기 2 더하기 3, 6초가 걸렸을 거예요. 받은 cups 배열은 끝난 순서가 아니라 Promise.all에 넘긴 순서 그대로예요. 그래서 라떼, 아메리카노, 바닐라라떼로 찍혀요. 70의 join으로 쉼표를 넣어 이었어요." + REAL + PRET + FOLDED + TIMED)

# =====================================================================================================================
# end
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 보이면 이것부터 봐요")
TR = [("[object Promise], Promise { <pending> }", "await를 빼먹고 진동벨을 그대로 썼어요", "진동벨 앞에 await"),
      ("SyntaxError: await is only valid in async functions", "async 없는 함수 안에 await를 썼어요", "함수 앞에 async"),
      ("Error: ... 뒤에 프로그램이 꺼짐", "실패한 진동벨을 받을 곳이 없어요", ".catch나 try catch"),
      ("try로 감쌌는데도 꺼짐", "try 안에서 await를 빼먹었어요", "await 붙이기"),
      ("받은 값이 undefined", "setTimeout 안에서 return했어요", "Promise로 돌려주기"),
      ("순서가 적은 대로 안 나와요", "맡겨 둔 일은 끝나는 순서로 와요", "순서는 await로 잇기"),
      ("생각보다 오래 걸려요", "같이 해도 될 일을 await로 줄 세웠어요", "Promise.all")]
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = not any('가' <= ch <= '힣' for ch in a)
    rows_.append(f'<div style="height:94px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:760px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{24 if mono_a else 28}px;font-weight:700;color:{RED};word-break:keep-all", e(a))
                 + p(f"width:600px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB};word-break:keep-all", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR};word-break:keep-all", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:220px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 값 대신 진동벨이 보이면 await를 빼먹은 거예요. await 때문에 SyntaxError가 나면 함수 앞에 async가 있는지 봐요. 오류를 찍고 꺼지면 실패를 받을 catch가 있는지, try 안에 await가 있는지 봐요. setTimeout 안에서 return한 값은 받을 수 없어서 Promise로 돌려줘야 해요. 순서가 이상하면 맡겨 둔 일은 끝나는 순서로 온다는 것을 떠올리고 await로 이어요. 너무 오래 걸리면 서로 기다릴 필요 없는 일을 Promise.all로 같이 해요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("나중에 결과가 나오는 함수를 만들 때", "return new Promise((resolve, reject) => { ... })", PRM),
      ("다 되면 할 일, 실패했을 때 할 일", ".then(값 => ...).catch(error => ...)", OK_),
      ("성공해도 실패해도 마지막에 할 일", ".finally(() => ...)", FIN),
      ("결과를 기다렸다가 변수에 받을 때", "const x = await 진동벨;  (async 함수 안)", AWT),
      ("기다리다 실패한 것을 받을 때", "try { await ... } catch (error) { ... }", NG),
      ("순서 상관없는 일을 같이 기다릴 때", "await Promise.all([진동벨1, 진동벨2])", AWT)]
rows_ = []
for k, (when, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:700px;font-size:30px;color:{INK}", e(when))
                 + p(f"flex:1;font-family:{MONO};font-size:27px;font-weight:700;color:{c};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "이어서")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "서버에서 데이터를 받는 fetch도 진동벨을 돌려줘요. 백엔드 수업에서 오늘처럼 await로 받아요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 나중에 결과가 나오는 함수는 new Promise로 진동벨을 만들어 돌려줘요. 받는 쪽은 then과 catch, finally를 달거나, async 함수 안에서 await로 기다려요. 실패는 await를 try로 감싸서 catch에서 받아요. 순서가 상관없는 일은 Promise.all로 같이 기다려요. 서버에서 데이터를 받아 오는 fetch도 진동벨을 돌려줘요. 백엔드 수업에서 오늘처럼 await로 받아요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "비동기에서 자주 쓰는 줄")
CA = [("진동벨 만들기", "new Promise((resolve, reject) => {})"), ("성공", 'resolve("라떼 완성");'), ("실패", 'reject(new Error("품절"));'), ("성공 받기", ".then((coffee) => ...)"),
      ("실패 받기", ".catch((error) => ...)"), ("마지막에", ".finally(() => ...)"), ("나중에 하기", "setTimeout(() => {}, 2000);")]
CB = [("async 함수", "async function order() {}"), ("기다리기", 'const c = await makeCoffee("라떼");'), ("실패 받기", "try { await ... } catch (e) {}"), ("같이 기다리기", "await Promise.all([a, b])"),
      ("async의 결과", "늘 Promise"), ("await 빼먹으면", "[object Promise]"), ("순서", "맡긴 일은 끝나는 순서로")]


def light(s):
    return (jsyn(s).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658")
            .replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99").replace("color:#4FC1FF", "color:#0070C1"))


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b_) in enumerate(rows):
        y = 250 + k * 92
        code = b_[0].isascii() and b_ not in ("늘 Promise",)
        body = light(b_) if code else e(b_)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:92px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:210px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:24px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "Promise와 then", PRM, CA)
o += sheet(984, "async와 await", AWT, CB)
W("cheatsheet", o, "비동기에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 진동벨을 만들고 then, catch, finally로 받는 줄, 오른쪽은 async와 await로 기다리는 줄이에요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요.")

# ---------- order and toc ----------
PARTS = [("Clock", WAIT, "기다리는 일이 끼면", "why-block", "big"), ("Activity", WAIT, "비동기 순서 읽기", "order", "noreturn"),
         ("CheckCircle", PRM, "Promise, 진동벨", "bell", "chain"), ("Key", AWT, "async와 await", "awaitmin", "all"),
         ("Warning", RED, "오류와 함정", "e-nowait", "e-trynoawait"), ("Star", GR, "실제 상황", "x-serve", "x-group")]
want = ["cover", "toc", "setup", "why-block", "why-tangle", "why-pyramid", "big",
        "order", "timers", "noreturn",
        "bell", "promise", "then", "catch", "finally", "chain",
        "awaitmin", "asyncret", "awaitflow", "compare", "trycatch", "all",
        "e-nowait", "e-notasync", "e-uncaught", "e-trynoawait",
        "x-serve", "x-fail", "x-group",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
SECTIONS["p5"] = {"description": "오류와 함정", "start": "e-nowait"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b_) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("setup", 0)}쪽은 준비, {page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 기다리는 일이 끼면 생기는 문제 세 가지를 직접 겪어요. 전부 멈추고, 순서가 뒤엉키고, 계단이 생겨요. 2파트는 맡겨 둔 일이 언제 돌아오는지 순서를 읽는 법이에요. 3파트는 결과를 나중에 주는 진동벨 Promise와 then, catch, finally예요. 4파트는 async와 await로 위에서 아래로 읽는 비동기 코드와 try catch, Promise.all이에요. 5파트는 await와 async를 빼먹어서 나는 오류들이고, 6파트는 주문 순서 맞추기, 제조 실패 처리, 단체 주문이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T05:00:00Z"}, "lists": "js", "title": "JS 13: 동기와 비동기, 기다리는 일을 순서대로", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
