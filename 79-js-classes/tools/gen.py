"""DOCSTRING"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"    # JS chapters' eyebrow color (66 to 70)
WEB = "#E8590C"    # web chapters' eyebrow color
PYC = "#3F5873"    # Python satellite
IDX, KEY, VAL = BL, PUR, TEAL   # index numbers, object keys, values
CLS = "#A23B72"   # the class (the mold): one color on every slide
THIS = OR         # this: the object being made or the one the method was called on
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



# ---------- the "왜 이렇게 쓰나요?" line: bottom left, same place as 74 (CLAUDE.md 2-3) ----------
def why(text):
    return (f'<div id="why" style="position:absolute;left:96px;top:976px;max-width:1360px;height:60px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;gap:18px;padding:0 26px;border-radius:12px;background:#FFF8E6;border:2px solid #E9D18C">'
            + p(f"flex:none;font-size:24px;font-weight:900;color:{JSC};white-space:nowrap", "왜 이렇게 쓰나요?")
            + p(f"font-size:24px;line-height:1.3;color:{INK};white-space:nowrap", text) + '</div>')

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
KW = {"const", "let", "var", "true", "false", "null", "undefined", "new", "typeof", "delete", "in", "of", "function", "this", "class", "extends", "super", "instanceof"}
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
        elif re.match(r"[A-Z][a-z]", t) and t not in ("console",):
            c = JS["cls"]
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
        lh = float(self.fs) * float(self.lh)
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


# ---------- VS Code terminal (where the class runs `node main.js`) ----------
NODE = json.load(open(os.path.join(HERE, "out", "node.json")))
NS = NODE["snippets"]
SN = NS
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


def trim_err(text):
    """Node's error: keep the place, the code line, ^, the error line and the at-lines that point into main.js.
    The gray at-lines from Node's own files are cut to the first one, and the version line is dropped."""
    out = []
    for l in text.rstrip("\n").split("\n"):
        if l.startswith("Node.js v"):
            break
        if l.startswith("\x1b[90m    at"):
            out.append(l)
            break
        out.append(l)
    while out and not plain(out[-1]).strip():
        out.pop()
    return out


def term_rows(name, only=None):
    """One row per console call (its lines), and one row for an uncaught error."""
    rows = []
    for k, c in enumerate(NS[name]["logs"]):
        if only is None or k in only:
            rows.append(("out", c.rstrip("\n").split("\n")))
    if NS[name]["stderr"] and (only is None or "err" in only):
        rows.append(("err", trim_err(NS[name]["stderr"])))
    return rows


def twrap(line, cols):
    """Wrap a plain line the way a terminal does: at the column edge, a Hangul letter taking two cells."""
    pl = plain(line)
    if ttw(pl, 1) / 0.6 <= cols + 0.01:
        return [line]
    gray = line.startswith("\x1b[90m")
    out, cur, n = [], "", 0
    for ch in pl:
        w = 2 if "가" <= ch <= "힣" else 1
        if n + w > cols:
            out.append(cur)
            cur, n = "", 0
        cur += ch
        n += w
    out.append(cur)
    return ["\x1b[90m" + x + "\x1b[39m" for x in out] if gray else out


class Term:
    """A drawn VS Code terminal panel: the prompt and `node main.js`, then each output row, then the prompt again.
    Same handles as the old Console drawing: ys, cy(i), ry(i), h, html(); lx(i, j, prefix) for a spot inside line j of row i."""
    def __init__(self, left, top, w, rows, fs=26, h=None, tid=None, attrs="", row_attrs=None, prompt=True, row_h=None, first=None, cmd="node main.js", lh=1.5, cmd_h=None):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.lh = fs * lh
        self.tid, self.attrs, self.row_attrs, self.prompt, self.force, self.cmd = tid, attrs, row_attrs or {}, prompt, row_h, cmd
        self.pad = 6
        cols = int((w - 48) // (fs * 0.6))
        self.rows = rows = [(k_, [x for l in ls for x in twrap(l, cols)]) for k_, ls in rows]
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




class PyEd:
    """A light Python code card with line geometry, so pen boxes can land on a word (same handles as Ed)."""
    def __init__(self, left, top, w, lines, title, fs=26, lh=1.5, out=None, attrs=""):
        self.left, self.top, self.w, self.lines, self.title, self.fs, self.lh, self.out, self.attrs = left, top, w, lines, title, fs, lh, out or [], attrs
        self.head = 52
        self.pad = 24
        self.h = int(self.head + 14 + len(lines) * fs * lh + (len(self.out) * fs * lh + 30 if self.out else 0) + 22)

    def ly(self, i):
        return self.top + self.head + 14 + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, prefix):
        return self.left + self.pad + tw(prefix, self.fs)

    def ringw(self, order, i, prefix, word, color=RED, pad=1):
        x1 = self.cx(i, prefix)
        return box(order, x1 - pad, self.ly(i) - 1, tw(word, self.fs) + 2 * pad, self.fs * self.lh + 2, color, 3, 6)

    def html(self):
        lh = float(self.fs) * float(self.lh)
        rows = "".join(p(f"height:{lh:.1f}px;font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{PY['punc']}", pysyn(l) if l else "&#160;") for l in self.lines)
        if self.out:
            rows += f'<div style="height:1px;background:{LINE};margin:14px 0 15px"></div>' + "".join(p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{GRAY}", e(o)) for o in self.out)
        return (f'<div{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;box-sizing:border-box;background:#FFFFFF;border:2px solid #D5DAE3;border-radius:14px;overflow:hidden">'
                + f'<div style="height:{self.head}px;background:#EEF1F5;display:flex;align-items:center;padding:0 {self.pad}px">' + p(f"font-family:{SANS};font-size:22px;font-weight:700;color:{PYC}", e(self.title)) + '</div>'
                + f'<div style="padding:14px {self.pad}px 0">' + rows + '</div></div>')


def mold(x, y, w, h, label, attrs="", tid=None, fs=34):
    """The class drawn as a mold: a dashed frame with the class name."""
    idt = f' id="{tid}"' if tid else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border:4px dashed {CLS};border-radius:18px;background:#EAF6F4;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">'
            + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;color:{CLS}", label) + '</div>')


PYD = NODE["py"]
PYV = NODE["python"]
P_ = "#A23B72"


def objc(x, y, w, cls, pairs, fs=28, attrs="", tid=None, rowh=None, keyw=None, vals_id=None):
    """An object made by a class: a card titled with the class name in the class color."""
    return objcard(x, y, w, pairs, title=cls, fs=fs, attrs=attrs, tid=tid, rowh=rowh, keyw=keyw, vals_id=vals_id).replace(
        f"background:{KEY};display:flex", f"background:{CLS};display:flex").replace(f"border:3px solid {KEY}", f"border:3px solid {CLS}", 1)


def arrow(x1, y1, x2, y2, color=GRAY, width=4, attrs=""):
    """A plain straight arrow (no animation unless attrs say so)."""
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 18 * math.cos(ang), y2 - 18 * math.sin(ang)
    lx, ly = hx + 10 * math.cos(ang + math.pi / 2), hy + 10 * math.sin(ang + math.pi / 2)
    rx, ry = hx - 10 * math.cos(ang + math.pi / 2), hy - 10 * math.sin(ang + math.pi / 2)
    minx, miny = min(x1, x2) - 20, min(y1, y2) - 20
    W_, H_ = abs(x2 - x1) + 40, abs(y2 - y1) + 40
    return (f'<svg{attrs} style="position:absolute;left:{minx:.0f}px;top:{miny:.0f}px;width:{W_:.0f}px;height:{H_:.0f}px;overflow:visible" viewBox="{minx:.0f} {miny:.0f} {W_:.0f} {H_:.0f}">'
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.0f},{y2:.0f} {lx:.0f},{ly:.0f} {rx:.0f},{ry:.0f}" fill="{color}"/></svg>')


def bullets(x, y, w, items, color=INK, fs=30, gap=26, group="b", base=1, numc=JSC):
    """Numbered steps that come one by one and dim the past ones (DIM)."""
    out = []
    for k, t_ in enumerate(items):
        out.append(f'<div{rise(base + k)}{DIM(group)} style="position:absolute;left:{x}px;top:{y + k * (fs * 1.45 + gap + 16):.0f}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
                   + num(k + 1, numc, 34) + p(f"font-size:{fs}px;font-weight:700;line-height:1.45;color:{color};word-break:keep-all", t_) + '</div>')
    return "".join(out)


ERRN = " 오류 아래 Node 안쪽의 회색 at 줄은 첫 줄만 남기고, 맨 끝 Node.js 버전 줄은 뺐어요."

# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 79</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">클래스로<br>객체 찍어 내기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">틀 하나로 같은 모양 메뉴를 여러 개<br>파이썬 24~27의 붕어빵 틀과 나란히 봐요</p>']
CX = 1180
cov.append(f'<div id="cov-mold"{rise(2)} style="position:absolute;left:{CX}px;top:236px;width:600px;height:150px;box-sizing:border-box;border:4px dashed #E08BB8;border-radius:20px;display:flex;align-items:center;justify-content:center">'
           + p(f"font-family:{MONO};font-size:40px;font-weight:700;color:#F6F5F1", '<span style="color:#569CD6">class</span> <span style="color:#4EC9B0">Menu</span>') + '</div>')
for k, (n_, pr) in enumerate([("아메리카노", "4500"), ("라떼", "5000"), ("모카", "5500")]):
    x = CX + k * 204
    cov.append(f'<div{fly(3, "cov-mold")}{DELAY(k * 120)} style="position:absolute;left:{x}px;top:560px;width:192px;height:200px;box-sizing:border-box;border-radius:16px;background:#2B3242;border:3px solid #E08BB8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">'
               + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:#C9B8F2;white-space:nowrap", e(n_)) + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#7FD6DC", pr) + '</div>')
cov.append(p(f"position:absolute;left:{CX}px;top:440px;width:600px;text-align:center;font-family:{MONO};font-size:30px;font-weight:700;color:#E08BB8", "new ↓ ↓ ↓", rise(3)))
W("cover", cov, "클래스는 같은 모양 객체를 여러 개 찍어 내는 틀이에요. 70에서는 메뉴 하나를 객체 하나에 담았어요. 메뉴가 늘면 같은 키를 매번 다시 적어야 해요. 오늘은 class로 메뉴 틀을 한 번 만들고 new로 메뉴를 찍어 내요. 파이썬 24부터 27에서 배운 붕어빵 틀과 같은 생각이라 나란히 놓고 봐요.")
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
st = Term(96, 440, 820, [("out", [NODE["nodeV"].strip()])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치기", "결과는 그 터미널에 바로 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("예제마다 main.js를 바꿔 저장하고 node main.js로 실행해요. 결과는 터미널에 나와요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더와 main.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. node -v를 쳐서 버전이 나오면 Node.js가 깔려 있는 거예요. 오늘도 예제마다 main.js 내용을 바꿔 저장하고 node main.js를 쳐요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: class, constructor, new, this
# =====================================================================================================================
P1 = "1. 틀 만들고 객체 찍기"
o = [sec("why")] + head(P1, "메뉴마다 객체를 손으로 적으면 키를 매번 다시 써요")
ed, con = pair("why", 1160, 28, 30, top=200)
o.append(ed.html())
o.append(con.html())
for i in range(3):
    o.append(ed.under(1, i, ' ' * 0 + 'const ' + ['americano', 'latte', 'mocha'][i] + ' = { ', 'name', KEY, 4))
o.append(ed.ringw(2, 2, 'const mocha = { name: "모카", ', 'prcie', RED))
o.append(box(2, con.left + 10, con.ry(2) + 2, 220, con.ys[2][1] - 4, RED, 4, 8))
o.append(tag(ed.left, ed.top + ed.h + 50, "키 name, price, hot을 메뉴마다 다시 적어요", KEY, 1, 30, lead=False))
o.append(tag(ed.left, ed.top + ed.h + 110, "한 군데 오타(prcie)는 오류 없이 undefined가 돼요", RED, 2, 30, lead=False))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:720px;width:1728px;height:2px;background:{LINE}"></div>')
o.append(p(f"position:absolute;left:96px;top:760px;font-size:34px;font-weight:700;color:{CLS}", "모양은 한 번만 정하고, 값만 바꿔 넣어 찍어 낼 수 있으면 좋겠어요", rise(3)))
o.append(p(f"position:absolute;left:96px;top:830px;font-family:{MONO};font-size:34px;font-weight:700;color:{INK}", f'new Menu(<span style="color:{VAL}">"모카"</span>, <span style="color:{VAL}">5500</span>)', rise(4)))
o.append(tag(760, 860, "이게 오늘 배울 클래스예요", CLS, 4, 30))
W("why", o, "메뉴를 객체로 하나씩 적으면 키 이름을 메뉴마다 다시 적어야 해요. 70에서 메뉴 하나를 객체 하나로 만들었어요. 메뉴가 셋이면 name, price, hot을 세 번 적어요. 세 번째 줄은 price를 prcie로 잘못 적었어요. 오류는 안 나고 모카 가격만 undefined가 돼요. 메뉴가 서른 개면 이런 실수가 숨기 쉬워요. 모양은 한 번만 정해 두고 값만 넣어서 찍어 내면 좋겠죠. 그 틀이 클래스예요." + REAL + PRET, ("p1", "틀 만들고 객체 찍기"))

# big picture
o = [sec("big")] + head(P1, "class는 틀, new로 찍어 낸 것이 객체예요")
o.append(mold(96, 330, 560, 380, f'<span style="color:#0000FF">class</span> Menu', tid="big-mold", fs=44))
o.append(p(f"position:absolute;left:96px;top:740px;width:560px;text-align:center;font-size:30px;font-weight:700;color:{CLS}", "틀: 어떤 칸이 있는지 정해요"))
o.append(p(f"position:absolute;left:96px;top:260px;width:560px;text-align:center;font-size:28px;font-weight:700;color:{GRAY}", "파이썬 24의 붕어빵 틀"))
for k, (n_, pr) in enumerate([("아메리카노", "4500"), ("라떼", "5000"), ("모카", "5500")]):
    y = 250 + k * 230
    o.append(objc(1220, y, 560, "Menu", [("name", f'"{n_}"'), ("price", pr)], fs=28, rowh=60, attrs=fly(1 + k, "big-mold")))
    o.append(p(f"position:absolute;left:720px;top:{y + 72}px;font-family:{MONO};font-size:24px;font-weight:700;color:{INK};white-space:nowrap", f'new Menu("{e(n_)}", {pr})', fade(1 + k)))
o.append(p(f"position:absolute;left:1220px;top:950px;width:560px;text-align:center;font-size:30px;font-weight:700;color:{KEY}", "객체: 틀로 찍은 하나하나", rise(4)))
W("big", o, "클래스는 틀이고, new로 찍어 낸 하나하나가 객체예요. 파이썬 24에서 붕어빵 틀과 붕어빵으로 배운 그림과 같아요. 틀 Menu는 name과 price 칸이 있다는 것만 정해요. new Menu에 값을 넣을 때마다 그 값이 든 객체가 하나씩 나와요. 셋 다 모양은 같고 값만 달라요. 찍어 낸 객체는 70에서 배운 객체와 같아서 점으로 꺼내요.")

# smallest
o = [sec("smallest")] + head(P1, "class와 constructor로 틀을 만들고 new로 찍어요")
ed = eds("smallest", 96, 196, 1728, 26, lh=1.5)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 24, 1100, term_rows("smallest"), 26)
o.append(con.html())
o.append(ed.under(1, 0, "class ", "Menu", CLS, 6))
o.append(tag(ed.end(0) + 40, ed.cy(0), "틀 이름은 대문자로 시작해요", CLS, 1, 26))
o.append(ed.under(2, 1, "  ", "constructor", OR, 6))
o.append(tag(ed.end(1) + 40, ed.cy(1), "찍을 때 저절로 불리는 함수", OR, 2, 26))
o.append(ed.under(3, 7, "const latte = ", "new", GR, 6))
o.append(tag(ed.end(7) + 40, ed.cy(7), "틀로 객체 하나 찍기", GR, 3, 26))
o.append(box(4, con.left + 16, con.ly(0) - 2, ttw("Menu { name: '라떼', price: 5000 }", con.fs) + 16, con.lh + 4, CLS, 4, 8))
o.append(tag(con.left + con.w + 40, con.ly(0) + con.lh / 2, "앞에 틀 이름이 붙어요", CLS, 4, 28))
o.append(tag(con.left + con.w + 40, con.ly(0) + con.lh / 2 + 60, "{ } 안은 70의 객체와 같아요", KEY, 4, 26, lead=False))
o.append(why("틀로 모양을 한 번만 정해 두면 메뉴가 늘어도 키를 다시 적지 않아요."))
W("smallest", o, "class 뒤에 틀 이름을 적고 중괄호 안에 constructor를 둬요. 틀 이름은 Menu처럼 대문자로 시작하는 게 약속이에요. constructor는 new로 찍는 순간 저절로 불리는 함수예요. 괄호 안 name, price가 매개변수예요. new Menu에 라떼와 5000을 넣으면 순서대로 들어가요. console.log로 찍으면 70의 객체 모양 앞에 틀 이름 Menu가 붙어요. 어느 틀로 찍었는지 알려 주는 표시예요. 꺼낼 때는 latte.name처럼 70과 똑같이 점을 써요." + REAL + PRET)

# what new does
o = [sec("flow")] + head(P1, "new를 칠 때마다 constructor가 한 번씩 돌아요")
ed = eds("flow", 96, 200, 1040, 27, lh=1.5)
o.append(ed.html())
con = Term(1176, 200, 648, term_rows("flow"), 24, row_attrs={0: rise(1), 1: rise(4), 2: rise(5), 3: rise(5)})
o.append(con.html())
o.append(ed.lsp(1, 8, bar=GR))
o.append(ed.lsp(2, 1, 4))
o.append(ed.lsp(3, 9, bar=GR))
o.append(lspot_off(4))
NY = con.top + con.h + 50
o.append(p(f"position:absolute;left:1176px;top:{NY}px;font-size:26px;font-weight:700;color:{GRAY}", "new Menu(\"아메리카노\", 4500)가 하는 일", rise(1)))
o.append(bullets(1176, NY + 56, 648, ["빈 객체 하나를 만들어요. 이 객체가 this예요",
                                     "constructor를 불러 this에 칸을 채워요",
                                     "다 채운 객체를 돌려줘서 변수 a에 담겨요"], fs=26, gap=14, group="nw", base=1, numc=GR))
o.append(why("new가 빈 객체를 새로 만들어 줘요. 빼면 채울 객체가 없어서 TypeError가 나요."))
W("flow", o, "new를 칠 때마다 constructor가 한 번씩 저절로 불려요. constructor 첫 줄에 console.log를 넣어서 확인해요. new가 하는 일은 세 단계예요. 먼저 빈 객체를 하나 만들어요. 그 객체를 this라는 이름으로 constructor에 넘겨서 칸을 채워요. 다 채우면 그 객체를 돌려줘서 변수 a에 담겨요. 두 번째 new도 같은 순서로 라떼 객체를 하나 더 만들어요. 그래서 터미널에 constructor 실행 줄이 두 번 찍혀요. 파이썬 24에서 Bread를 부르면 __init__이 저절로 불렸던 것과 같아요." + REAL + PRET)

# this: each new is its own object
o = [sec("this")] + head(P1, "this는 지금 찍고 있는 바로 그 객체예요")
ed = eds("two", 96, 200, 1040, 28, lh=1.5)
o.append(ed.html())
con = Term(1176, 200, 648, term_rows("two"), 26)
o.append(con.html())
o.append(ed.under(1, 2, "    ", "this", THIS, 5))
o.append(ed.under(1, 3, "    ", "this", THIS, 5))
CY = con.top + con.h + 70
o.append(p(f"position:absolute;left:1176px;top:{CY - 50}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "a"))
o.append(objc(1176, CY, 310, "Menu", [("name", '"라떼"'), ("price", "5000")], fs=24, rowh=54, keyw=120))
o.append(p(f"position:absolute;left:1514px;top:{CY - 50}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "b"))
o.append(objc(1514, CY, 310, "Menu", [("name", '"라떼"'), ("price", '<span id="b-price" data-start="5000">5500</span>')], fs=24, rowh=54, keyw=120))
o.append(text(2, "b-price", "5500"))
o.append(tint(2, 1514 + 3, CY + 3 + int(24 * 1.7) + 54, 304, 54, OR, 0.18, 0))
o.append(tag(1176, CY + 230, "b만 바뀌고 a는 그대로예요", OR, 2, 28, lead=False))
o.append(tag(1176, CY + 290, "a === b는 false: 서로 다른 객체예요", BL, 3, 28, lead=False))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 30}px;font-size:28px;font-weight:700;color:{THIS}", "this.name = name: 이 객체의 name 칸에, 받은 재료 name을 넣어요", rise(1)))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 80}px;font-size:26px;color:{PYC}", "파이썬 24의 self.flavor = flavor와 같은 자리예요", rise(4)))
o.append(why("this.가 있어야 지금 찍는 객체의 칸과 받은 재료를 구별해요."))
W("this", o, "this는 지금 찍고 있는 바로 그 객체예요. 파이썬 24에서 self가 방금 찍은 붕어빵이었던 것과 같아요. this.name = name은 이 객체의 name 칸에 매개변수 name 값을 넣으라는 뜻이에요. 왼쪽 this.name이 객체의 칸, 오른쪽 name이 받은 재료예요. 같은 값으로 두 번 찍어도 new마다 새 객체가 생겨요. b의 가격만 5500으로 바꾸면 a는 5000 그대로예요. a === b가 false인 것도 둘이 다른 객체라서예요. 파이썬과 달리 JS는 constructor 괄호에 self 같은 칸을 적지 않아요. this는 적지 않아도 늘 있어요." + REAL + PRET)

# =====================================================================================================================
# Part 2: methods
# =====================================================================================================================
P2 = "2. 메서드: 객체가 하는 일"
o = [sec("method")] + head(P2, "틀 안에 함수를 두면 찍은 객체마다 부를 수 있어요")
ed = eds("method", 96, 200, 1100, 28, lh=1.5)
o.append(ed.html())
con = Term(1236, 200, 588, term_rows("method"), 24)
o.append(con.html())
o.append(ed.ringw(1, 6, "  ", "intro() {", OR))
o.append(tag(ed.end(6) + 40, ed.cy(6), "function 없이 이름()만", OR, 1, 26))
o.append(tag(ed.end(4) + 40, ed.cy(4) + 10, "메서드 사이에 쉼표 없음", GRAY, 1, 24))
o.append(ed.lsp(2, 14, bar=BL))
o.append(ed.lsp(3, 15, bar=GR))
o.append(lspot_off(4))
o.append(p(f"position:absolute;left:1236px;top:{con.top + con.h + 50}px;width:588px;font-family:{MONO};font-size:28px;font-weight:700;line-height:1.6;color:{INK}",
           f'<span style="color:{BL}">a</span>.intro() → this는 <span style="color:{BL}">a</span><br><span style="color:{GR}">b</span>.intro() → this는 <span style="color:{GR}">b</span>', rise(3)))
o.append(p(f"position:absolute;left:1236px;top:{con.top + con.h + 200}px;width:588px;font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all", "점 앞의 객체가 그 메서드의 this가 돼요", rise(4)))
o.append(why("할 일을 틀 안에 두면 객체마다 함수를 따로 만들지 않고 latte.intro()로 불러요."))
W("method", o, "틀 안에 함수를 두면 찍은 객체마다 그 함수를 부를 수 있어요. 이런 함수를 메서드라고 불러요. 클래스 안에서는 function을 적지 않고 intro() 처럼 이름과 괄호만 적어요. constructor와 intro 사이에 쉼표도 없어요. 부를 때는 a.intro()처럼 객체 뒤에 점을 찍어요. 이때 점 앞에 있는 객체가 this가 돼요. 그래서 a.intro()는 아메리카노, b.intro()는 라떼를 찍어요. 파이썬 24에서 a.intro()가 self에 a를 넣어 준 것과 같아요." + REAL + PRET, ("p2", "메서드"))

# return
o = [sec("ret")] + head(P2, "메서드도 return으로 값을 돌려줄 수 있어요")
ed = eds("ret", 96, 200, 1100, 30, lh=1.5)
o.append(ed.html())
con = Term(1236, 200, 588, term_rows("ret"), 32)
o.append(con.html())
o.append(ed.lsp(1, 7, bar=GR))
o.append(ed.lsp(2, 12))
o.append(ed.lsp(3, 14))
o.append(lspot_off(4))
o.append(p(f"position:absolute;left:1236px;top:{con.top + con.h + 50}px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.7;color:{INK}",
           f"this.price * qty<br>= 5000 * 3<br>= <span style=\"color:{GR}\">15000</span>", rise(2)))
o.append(tag(1236, con.top + con.h + 290, "돌려받은 값은 담거나 더 계산해요", GR, 3, 26, lead=False, w=588))
W("ret", o, "메서드도 69의 함수처럼 return으로 값을 돌려줄 수 있어요. total은 가격에 잔 수를 곱한 값을 돌려줘요. 가격은 객체의 칸이라 this.price로 꺼내고, 잔 수는 부를 때 넣은 qty예요. latte.total(3)은 5000 곱하기 3인 15000을 돌려줘요. 돌려받은 값은 변수에 담을 수도 있고, 바로 4500을 더할 수도 있어요. 화면에 찍기만 하는 console.log와 달리 return은 값을 다음 계산에 넘겨요." + REAL + PRET)

# state
o = [sec("state")] + head(P2, "메서드로 객체 안의 값을 바꾸고, if로 막아요")
ed = eds("state", 96, 196, 1100, 23, lh=1.4)
o.append(ed.html())
con = Term(1236, 196, 588, term_rows("state"), 21)
o.append(con.html())
o.append(ed.lsp(1, 8, 4, bar=RED))
o.append(ed.lsp(2, 12, 2, bar=GR))
o.append(lspot_off(3))
SY = con.top + con.h + 60
o.append(p(f"position:absolute;left:1236px;top:{SY + 14}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "latte.stock"))
o.append(f'<p id="stk"{rise(1)} data-start="5" style="position:absolute;left:1500px;top:{SY}px;width:120px;height:72px;box-sizing:border-box;border:3px solid {VAL};border-radius:12px;background:#FFFFFF;font-family:{MONO};font-size:36px;font-weight:700;line-height:66px;text-align:center;color:{VAL}">3</p>')
o.append(text(2, "stk", "3"))
o.append(p(f"position:absolute;left:1236px;top:{SY + 110}px;font-size:28px;font-weight:700;color:{GR}", "sell(2): 5잔에서 3잔으로", rise(2)))
o.append(p(f"position:absolute;left:1236px;top:{SY + 170}px;font-size:28px;font-weight:700;color:{RED}", "sell(4): if에 막혀 그대로 3잔", rise(3)))
W("state", o, "메서드 안에서 this의 칸을 바꾸면 객체의 값이 바뀌어요. sell은 잔 수만큼 재고를 줄여요. 그 전에 if로 재고보다 많이 팔려는지 물어요. 67에서 배운 if예요. 모자라면 안내를 찍고 return으로 바로 끝내서 재고를 건드리지 않아요. 처음 재고는 5잔이에요. 2잔을 팔면 3잔이 남고, 4잔은 모자라서 막혀요. 마지막에 찍은 재고도 3이에요. 파이썬 25에서 메서드로 상태를 바꾸고 if로 막던 것과 같아요." + REAL + PRET)

# default values and start values
o = [sec("dflt")] + head(P2, "재료로 안 받는 칸은 constructor에서 처음 값을 넣어요")
ed = eds("dflt", 96, 196, 1728, 23, lh=1.3)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 18, 1728, term_rows("dflt"), 25)
o.append(con.html())
o.append(ed.ringw(1, 1, "  constructor(name, price, ", 'size = "M"', OR))
o.append(tag(ed.end(1) + 40, ed.cy(1), "안 넣으면 \"M\" (69의 기본값)", OR, 1, 26))
o.append(ed.ringw(2, 5, "    ", "this.sold = 0;", GR))
o.append(tag(ed.end(5) + 40, ed.cy(5), "재료와 상관없이 늘 0에서 시작", GR, 2, 26))
o.append(box(3, con.left + 16 + ttw("Menu { name: '라떼', price: 5000, ", con.fs), con.ly(0) - 2, ttw("size: 'M'", con.fs) + 8, con.lh + 4, OR, 4, 8))
o.append(box(3, con.left + 16 + ttw("Menu { name: '라떼', price: 5500, ", con.fs), con.ly(1) - 2, ttw("size: 'L'", con.fs) + 8, con.lh + 4, OR, 4, 8))
o.append(why("기본값을 두면 거의 늘 같은 M 사이즈를 찍을 때마다 적지 않아도 돼요."))
W("dflt", o, "모든 칸을 재료로 받을 필요는 없어요. size는 69에서 배운 기본값을 써서 안 넣으면 M이 돼요. 기본값이 있는 칸은 맨 뒤에 둬요. sold는 판 잔 수예요. 처음 찍을 때는 늘 0이라 재료로 받지 않고 constructor 안에서 바로 0을 넣어요. a는 size를 안 넣어서 M, b는 L을 넣어서 L이에요. 둘 다 sold는 0에서 시작해요. 파이썬 24에서 재료로 받지 않는 처음 값과 __init__ 기본값을 본 것과 같아요." + REAL + PRET)

# toString
o = [sec("tostr")] + head(P2, "글자 속에 객체를 넣으려면 toString을 만들어요")
A = Term(96, 200, 1728, term_rows("tostr0"), 30, attrs="")
o.append(p(f"position:absolute;left:96px;top:200px;font-size:26px;font-weight:700;color:{RED}", "toString이 없을 때"))
A.top = 250
A = Term(96, 250, 1000, term_rows("tostr0"), 26)
o.append(A.html())
o.append(box(1, A.left + 16 + ttw("오늘의 추천: ", A.fs), A.ly(0) - 2, ttw("[object Object]", A.fs) + 8, A.lh + 4, RED, 4, 8))
o.append(tag(A.left + A.w + 40, A.ly(0) + A.lh / 2, "글자로 바꾸는 법을 몰라서 이렇게 나와요", RED, 1, 26, w=640))
ed = eds("tostr1", 96, A.top + A.h + 24, 1000, 20, lh=1.36)
o.append(ed.html().replace(f'style="position:absolute;left:96px;top:{ed.top}px', f'{rise(2)} style="position:absolute;left:96px;top:{ed.top}px', 1))
o.append(ed.ringw(3, 6, "  ", "toString() {", GR))
con = Term(1136, ed.top, 688, term_rows("tostr1"), 24, attrs=rise(3))
o.append(con.html())
o.append(pybox(1136, con.top + con.h + 30, 688, ["def __str__(self):", "    return f\"{self.name} {self.price}원\""], "파이썬 25의 __str__과 같은 자리예요", 24, None, rise(4)))
o.append(why("toString이 없으면 글자 속에서 [object Object]만 보여요."))
W("tostr", o, "템플릿 문자열 안에 객체를 그대로 넣으면 object Object라는 글자가 나와요. JS가 객체를 글자로 바꾸는 법을 몰라서예요. 틀 안에 toString이라는 이름으로 글자를 돌려주는 메서드를 만들면, 글자가 필요한 곳에서 JS가 그 메서드를 저절로 불러요. 이름은 꼭 toString이어야 해요. 파이썬 25에서 print가 __str__을 불렀던 것과 같아요. console.log(latte)는 toString과 상관없이 틀 이름과 칸을 보여 줘요." + REAL + PRET)

# objects in an array
o = [sec("arr")] + head(P2, "찍은 객체를 배열에 담으면 70의 메서드를 그대로 써요")
ed = eds("arr", 96, 200, 1000, 24, lh=1.45)
o.append(ed.html())
con = Term(1136, 200, 688, term_rows("arr"), 21)
o.append(con.html())
o.append(ed.lsp(1, 12, 5, bar=CLS))
o.append(ed.lsp(2, 17, 3))
o.append(ed.lsp(3, 20))
o.append(ed.lsp(4, 21))
o.append(lspot_off(5))
o.append(tag(1136, con.top + con.h + 50, "for...of, filter, map은 70에서 배운 그대로예요", INK, 2, 26, lead=False, w=688))
o.append(tag(1136, con.top + con.h + 130, "m은 Menu 객체라 m.intro()도 부를 수 있어요", CLS, 3, 26, lead=False, w=688))
W("arr", o, "new로 찍은 객체도 배열에 담을 수 있어요. 70의 장바구니처럼 객체가 담긴 배열이 돼요. for...of로 하나씩 꺼내면 m은 Menu 객체라서 m.intro()를 부를 수 있어요. filter로 5000원보다 싼 메뉴만 고르면 아메리카노 하나가 남아요. 찍을 때 Menu 이름이 같이 나와요. map으로 이름만 뽑으면 70에서 본 글자 배열이 나와요." + REAL + PRET)

# =====================================================================================================================
# Part 3: extends
# =====================================================================================================================
P3 = "3. 상속: 틀 물려받기"
o = [sec("inh-why")] + head(P3, "음료와 디저트 틀에 같은 줄이 두 번 나와요")
L = code_lines("inhwhy")
A = Ed(96, 200, 860, L[:7], fs=28, lh=1.5)
B_ = Ed(996, 200, 828, L[8:15], fs=28, lh=1.5, start=9)
o.append(A.html())
o.append(B_.html())
for Ex in (A, B_):
    x, y, w, h = Ex.band(2, 2)
    o.append(tint(1, x, y, w, h, RED, 0.22, 4))
o.append(tag(96, A.top + A.h + 44, "name, price 두 줄이 틀마다 똑같아요", RED, 1, 30, lead=False))
TY = A.top + A.h + 110
o.append(mold(760, TY, 400, 110, "Menu", fs=34, attrs=rise(2)))
o.append(tag(1190, TY + 55, "같은 칸은 부모 틀에 한 번만", CLS, 2, 28))
o.append(arrow(860, TY + 116, 560, TY + 176, GRAY, 4, rise(3)))
o.append(arrow(1060, TY + 116, 1360, TY + 176, GRAY, 4, rise(3)))
o.append(mold(360, TY + 184, 400, 90, "Drink + hot", fs=28, attrs=rise(3)))
o.append(mold(1160, TY + 184, 400, 90, "Dessert + pieces", fs=28, attrs=rise(3)))
W("inh-why", o, "음료 틀과 디저트 틀을 따로 만들면 name과 price를 넣는 두 줄이 틀마다 똑같이 나와요. 메뉴 종류가 늘면 같은 줄도 늘어요. 공통 칸은 부모 틀 Menu에 한 번만 두고, 음료와 디저트는 자기만 가진 칸만 더하면 좋겠어요. 파이썬 26에서 Animal을 Dog와 Cat이 물려받은 것과 같은 생각이에요. 음료는 메뉴의 한 종류, 디저트도 메뉴의 한 종류라서 상속이 어울려요.", ("p3", "상속"))

# extends and super
o = [sec("extends")] + head(P3, "extends로 물려받고, super로 부모 constructor를 불러요")
ed = eds("extends", 96, 190, 1040, 20, lh=1.6)
o.append(ed.html())
con = Term(1176, 196, 648, term_rows("extends"), 21)
o.append(con.html())
o.append(ed.ringw(1, 11, "class Drink ", "extends Menu", CLS))
o.append(tag(ed.end(11) + 40, ed.cy(11), "Menu를 물려받아요", CLS, 1, 26))
o.append(ed.ringw(2, 13, "    ", "super(name, price);", OR))
o.append(tag(ed.end(13) + 40, ed.cy(13), "부모 constructor에 맡겨요", OR, 2, 22))
o.append(ed.ringw(3, 14, "    ", "this.hot = hot;", GR))
o.append(tag(ed.end(14) + 40, ed.cy(14), "자기 칸만 더해요", GR, 3, 22))
o.append(ed.under(4, 20, "", "latte.intro();", BL, 5))
o.append(tag(1176, con.top + con.h + 50, "intro는 Drink에 없지만 Menu에서 물려받아 불려요", BL, 4, 26, lead=False, w=648))
o.append(why("extends로 물려받으면 공통 칸과 메서드를 Drink 틀에 다시 적지 않아요."))
W("extends", o, "class Drink extends Menu라고 적으면 Drink가 Menu 틀을 물려받아요. 물려주는 Menu를 부모, 물려받는 Drink를 자식이라고 불러요. 자식의 constructor에서는 맨 먼저 super(name, price)로 부모 constructor를 불러요. 공통 칸 name과 price는 부모가 채워요. 그다음 자기 칸 hot만 this에 더해요. 찍어 보면 Drink 앞에 세 칸이 다 있어요. intro는 Drink에 적지 않았지만 Menu에서 물려받아서 부를 수 있어요. 파이썬 26의 super().__init__(name)과 같은 일이에요." + REAL + PRET)

# override
OVL = code_lines("override")
o = [sec("override")] + head(P3, "같은 이름 메서드를 다시 만들면 자식 것이 불려요")
ed = Ed(96, 196, 1160, OVL[11:], fs=24, lh=1.45, start=12)
o.append(ed.html())
con = Term(1296, 196, 528, term_rows("override"), 22)
o.append(con.html())
o.append(ed.ringw(1, 6, "  ", "intro() {", OR))
o.append(tag(ed.end(6) + 40, ed.cy(6), "Menu의 intro를 덮어써요", OR, 1, 26))
o.append(ed.ringw(2, 7, "    ", "super.intro();", CLS))
o.append(tag(ed.end(7) + 40, ed.cy(7), "부모 것을 먼저 부르고", CLS, 2, 26))
o.append(box(4, con.left + 10, con.ry(0) + 2, con.w - 20, con.ys[0][1] - 4, CLS, 4, 8))
o.append(tag(1296, con.top + con.h + 50, "치즈케이크는 Menu라서 한 줄만 나와요", CLS, 4, 26, lead=False, w=528))
o.append(p(f"position:absolute;left:1296px;top:700px;font-size:24px;color:{GRAY}", "1~11번 줄의 Menu 틀은 앞 장과 같아요"))
o.append(why("super.intro()로 부모 문장을 부르면 같은 코드를 자식 틀에 복사하지 않아요."))
W("override", o, "자식 틀에 부모와 같은 이름의 메서드를 만들면 자식 것이 불려요. 덮어쓰기라고 불러요. Drink의 intro는 먼저 super.intro()로 부모의 intro를 불러서 이름과 가격 줄을 찍어요. 그다음 hot에 따라 따뜻하게나 차갑게를 한 줄 더 찍어요. 67의 삼항 연산자예요. 치즈케이크는 Drink가 아니라 Menu로 찍었으니 Menu의 intro만 불려서 한 줄이에요. 파이썬 26의 speak 덮어쓰기, super().eat()과 같아요." + REAL + PRET)

# instanceof
o = [sec("instof")] + head(P3, "instanceof로 어느 틀로 찍었는지 물어요")
IL = code_lines("instof")
ed = Ed(96, 200, 1000, IL[14:], fs=32, lh=1.6, start=15)
o.append(ed.html())
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 16}px;font-size:24px;color:{GRAY}", "1~13번 줄의 Menu와 Drink 틀은 앞 장과 같아요"))
con = Term(1136, 200, 688, term_rows("instof"), 32, row_h=int(32 * 1.6), first=int(ed.ly(2) - 200 - T_TAB - 32 * 1.6 - 4), cmd_h=int(32 * 1.6))
o.append(con.html())
for k, (li, oi, col) in enumerate([(2, 0, GR), (3, 1, GR), (4, 2, RED)]):
    o.append(link(k + 1, ed.end(li) + 14, ed.cy(li), con.left + 12, con.cy(oi), col, 4))
TY = 680
o.append(mold(300, TY, 360, 90, "Menu", fs=32))
o.append(mold(300, TY + 170, 360, 90, "Drink", fs=32))
o.append(arrow(480, TY + 168, 480, TY + 96, GRAY, 4))
o.append(p(f"position:absolute;left:500px;top:{TY + 112}px;font-family:{MONO};font-size:24px;color:{GRAY}", "extends"))
o.append(objc(900, TY + 150, 320, "Drink", [("name", '"라떼"')], fs=24, rowh=50, attrs=rise(2)))
o.append(arrow(890, TY + 210, 670, TY + 215, GR, 4, rise(2)))
o.append(arrow(890, TY + 180, 670, TY + 60, GR, 4, rise(2)))
o.append(objc(1300, TY, 320, "Menu", [("name", '"치즈케이크"')], fs=24, rowh=50, keyw=110, attrs=rise(3)))
o.append(tag(1300, TY + 160, "Drink 틀로 찍지 않았어요", RED, 3, 24, lead=False))
o.append(pybox(1440, 270 + 480, 384, ["isinstance(d, Animal)"], "파이썬 26", 22, None, rise(4)) if False else "")
o.append(why("여러 틀이 한 배열에 섞여도 어느 틀로 찍었는지 물어서 나눠 다룰 수 있어요."))
W("instof", o, "instanceof는 이 객체가 어느 틀로 찍혔는지 true나 false로 알려 줘요. 라떼는 Drink로 찍었으니 Drink에 true예요. Drink는 Menu를 물려받았으니 Menu에도 true예요. 음료도 메뉴의 한 종류라는 뜻이에요. 치즈케이크는 Menu로 찍어서 Drink에는 false예요. 파이썬 26의 isinstance(d, Animal)와 같은 질문이에요. 파이썬은 함수, JS는 두 값 사이에 적는 연산자라는 모양만 달라요." + REAL + PRET)

# =====================================================================================================================
# Part 4: Python side by side
# =====================================================================================================================
P4 = "4. 파이썬 클래스와 비교"
o = [sec("py-class")] + head(P4, "파이썬 24의 붕어빵 틀을 JS로 옮겨요")
BP = PYD["bread"]
pyl = BP["code"].rstrip("\n").split("\n")
pyout = BP["out"].rstrip("\n").split("\n")
pe = PyEd(96, 196, 820, pyl, "파이썬 24 · Bread", fs=22, lh=1.45, out=pyout)
o.append(pe.html())
je = eds("bread", 956, 196, 868, 22, lh=1.45)
o.append(je.html())
jc = Term(956, je.top + je.h + 20, 868, term_rows("bread"), 22)
o.append(jc.html())
PAIRS = [((0, "class ", "Bread:"), (0, "class ", "Bread {"), CLS), ((1, "    def ", "__init__(self, flavor, price):"), (1, "  ", "constructor(flavor, price) {"), OR),
         ((2, "        ", "self"), (2, "    ", "this"), THIS), ((8, "a = ", 'Bread("팥", 1000)'), (11, "const a = ", 'new Bread("팥", 1000)'), GR)]
for k, (pa, ja, col) in enumerate(PAIRS):
    o.append(pe.ringw(k + 1, pa[0], pa[1], pa[2], col))
    o.append(je.ringw(k + 1, ja[0], ja[1], ja[2], col))
o.append(box(5, pe.left + pe.pad - 6, pe.ly(len(pyl)) + 30 + pe.fs * pe.lh, tw(pyout[1], pe.fs) + 12, pe.fs * pe.lh, RED, 4, 8))
o.append(box(5, jc.left + 16, jc.ly(1) - 2, ttw(plain(NS["bread"]["logs"][1].rstrip()), jc.fs) + 16, jc.lh + 4, GR, 4, 8))
o.append(tag(96, pe.top + pe.h + 40, "파이썬은 __repr__(25)이 없으면 주소만 보여요", RED, 5, 24, lead=False, w=820))
W("py-class", o, "파이썬 24의 붕어빵 틀을 줄마다 그대로 JS로 옮겼어요. 같은 색 상자끼리 같은 일을 해요. class 뒤 콜론은 중괄호로 바뀌어요. __init__은 constructor가 되고, 괄호 맨 앞의 self는 사라져요. self는 this로 바뀌어요. 찍을 때는 JS만 앞에 new를 붙여요. 붕어빵 객체를 찍어 보면 파이썬은 25의 __repr__을 만들지 않으면 어디 있는지 주소만 보여 줘요. Node는 틀 이름과 칸을 바로 보여 줘요. 파이썬 주소는 실행할 때마다 바뀌어요." + REAL + " 파이썬 칸은 " + PYV + "으로 같은 코드를 실제로 실행한 출력이에요.", ("p4", "파이썬과 비교"))

o = [sec("py-inherit")] + head(P4, "파이썬 26의 상속도 같은 순서로 옮겨요")
AP = PYD["animal"]
pyl = AP["code"].rstrip("\n").split("\n")
pyout = AP["out"].rstrip("\n").split("\n")
pe = PyEd(96, 196, 840, pyl, "파이썬 26 · Animal, Dog", fs=18, lh=1.4, out=pyout)
o.append(pe.html())
JL = code_lines("animal")
je = Ed(976, 196, 848, JL, fs=19, lh=1.4)
o.append(je.html())
PAIRS = [((7, "class Dog", "(Animal):"), (10, "class Dog ", "extends Animal {"), CLS), ((9, "        ", "super().__init__(name)"), (12, "    ", "super(name);"), OR),
         ((17, "print(", "isinstance(d, Animal)"), (23, "console.log(", "d instanceof Animal"), GR)]
for k, (pa, ja, col) in enumerate(PAIRS):
    o.append(pe.ringw(k + 1, pa[0], pa[1], pa[2], col))
    o.append(je.ringw(k + 1, ja[0], ja[1], ja[2], col))
jc = Term(96, pe.top + pe.h + 20, 840, term_rows("animal"), 20, prompt=False)
o.append(jc.html())
o.append(p(f"position:absolute;left:976px;top:{je.top + je.h + 24}px;font-size:24px;color:{GRAY}", "결과는 같아요. 참을 True와 true로 적는 대소문자만 달라요 (67)", rise(4)))
W("py-inherit", o, "파이썬 26의 Animal과 Dog도 줄마다 옮겼어요. 부모 이름을 괄호에 넣던 자리가 extends 부모 이름으로 바뀌어요. super().__init__(name)은 super(name) 한 번으로 줄어요. isinstance(d, Animal)는 d instanceof Animal이 돼요. 결과도 같고, 참을 True와 true로 적는 대소문자만 달라요. 메서드 덮어쓰기는 두 언어 모두 같은 이름으로 다시 만들면 돼요." + REAL + " 파이썬 칸은 " + PYV + "으로 실제로 실행한 출력이에요.")

o = [sec("py-table")] + head(P4, "파이썬 클래스와 JS 클래스를 표로 맞춰 봐요")
ROWS = [("틀 만들기", "class Menu {", "class Menu:", False), ("찍을 때 불리는 함수", "constructor(name, price) {", "def __init__(self, name, price):", True),
        ("지금 그 객체", "this.name", "self.name", True), ("객체 찍기", 'new Menu("라떼", 5000)', 'Menu("라떼", 5000)', True),
        ("메서드 만들기", "intro() {", "def intro(self):", True), ("글자로 바꾸기", "toString() {", "def __str__(self):", True),
        ("물려받기", "class Drink extends Menu {", "class Drink(Menu):", True), ("부모 constructor", "super(name, price);", "super().__init__(name, price)", True),
        ("부모 메서드", "super.intro();", "super().intro()", True), ("어느 틀인지", "latte instanceof Menu", "isinstance(latte, Menu)", True)]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "하는 일"))
o.append(p(f"position:absolute;left:520px;top:196px;font-size:26px;font-weight:700;color:{JSC}", "JS"))
o.append(p(f"position:absolute;left:1210px;top:196px;font-size:26px;font-weight:700;color:{PYC}", "파이썬 (24~26)"))
rows_ = []
for k, (what, js, py, diff) in enumerate(ROWS):
    rows_.append(f'<div style="height:72px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:424px;font-size:28px;font-weight:700;color:{INK}", e(what))
                 + p(f"width:690px;font-family:{MONO};font-size:27px;font-weight:700;color:{OR if diff else INK};white-space:pre", e(js))
                 + p(f"flex:1;font-family:{MONO};font-size:27px;color:{PYC};white-space:pre", e(py)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(p(f"position:absolute;left:96px;top:{244 + 72 * len(ROWS) + 30}px;font-size:26px;color:{OR};font-weight:700", "주황 줄은 파이썬과 모양이 달라요. JS는 self를 괄호에 적지 않아요"))
W("py-table", o, "두 언어의 클래스를 표로 맞췄어요. 생각은 같고 적는 모양만 달라요. 가장 큰 차이는 self예요. 파이썬은 메서드마다 괄호 맨 앞에 self를 적지만 JS는 적지 않고 this로 바로 꺼내요. 찍을 때 new를 붙이는 것, __init__ 대신 constructor, 괄호 대신 extends도 기억해요.")

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"


def err_slide(sid, name, title, notes, where_i, prefix, word, fix, ed_fs=24, con_fs=19, section=None, raw=False, fixc=None):
    o = [sec(sid)] + head(P5, title, RED)
    ed = eds(name, 96, 196, 860, ed_fs, lh=1.42, unsaved=raw)
    o.append(ed.html())
    con = Term(996, 196, 828, term_rows(name), con_fs, lh=1.45)
    o.append(con.html())
    o.append(ed.ringw(1, where_i, prefix, word, RED))
    ER = len(con.rows) - 1
    lines = con.rows[ER][1]
    j = next(k for k, l in enumerate(lines) if "Error" in l)
    o.append(underline(2, con.lx(ER, j, ""), con.lx(ER, j, plain(lines[j])), con.ly(ER, j) + con.lh, RED, 4))
    lt = lambda f_: jsyn(f_).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#4EC9B0", "color:#267F99")
    o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{ed.top + ed.h + 32}px;width:860px;display:flex;flex-direction:column;gap:10px">'
             + p(f"font-size:28px;font-weight:700;color:{GR}", "고치기")
             + "".join(p(f"font-family:{MONO};font-size:28px;font-weight:700;line-height:1.45;color:{GR};white-space:pre", lt(f_) if f_ else "&#160;") for f_ in fix)
             + (p(f"font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all;margin-top:6px", fixc) if fixc else "") + '</div>')
    W(sid, o, notes, section)


err_slide("e-new", "enew", "new를 빼면 틀을 함수처럼 불렀다고 TypeError가 나요",
          "클래스는 new 없이 부를 수 없어요. 8번 줄에 new를 빠뜨렸더니 Class constructor Menu cannot be invoked without new라는 오류가 났어요. 틀을 함수처럼 불렀다는 뜻이에요. 파이썬은 Menu(\"라떼\", 5000)처럼 new 없이 찍었으니 파이썬 습관으로 자주 빠뜨려요. 오류 줄의 ^ 표시가 Menu 앞을 가리켜요. 앞에 new를 붙이면 돼요." + REAL + PRET + ERRN,
          7, "const latte = ", 'Menu("라떼", 5000)', ['const latte = new Menu("라떼", 5000);'], fixc="파이썬은 new 없이 찍었지만 JS 클래스는 꼭 new를 붙여요.", section=("p5", "오류와 함정"))
err_slide("e-this", "ethis", "메서드 안에서 this.를 빼면 그런 변수가 없다고 해요",
          "메서드 안에서 객체의 칸을 쓸 때 this.를 빼면 price is not defined 오류가 나요. price는 객체의 칸이지 변수가 아니라서예요. qty는 매개변수라 그냥 쓰지만, 객체의 칸은 늘 this.price처럼 this를 앞에 붙여요. 파이썬 24에서 self.를 빼면 NameError가 났던 것과 같아요. 오류 아래 at Menu.total 줄이 Menu의 total 메서드 안이라고 알려 줘요." + REAL + PRET + ERRN,
          7, "    return ", "price", ["return this.price * qty;"], fixc="객체의 칸은 this.칸, 받은 재료(매개변수)는 이름만 적어요.")
err_slide("e-comma", "ecomma", "메서드 사이에 쉼표를 찍으면 SyntaxError예요",
          "70의 객체처럼 메서드 사이에 쉼표를 찍으면 Unexpected token 쉼표라는 SyntaxError가 나요. 클래스 안은 객체와 모양이 비슷하지만 칸을 쉼표로 나누지 않아요. 문법 오류라 파일 전체가 실행되지 않고, 저장해도 Prettier가 줄을 정리하지 못해서 탭에 흰 점이 남아요. 쉼표를 지우면 돼요." + REAL + " 편집기 칸은 저장했지만 Prettier가 문법 오류로 정리하지 못한 모양이에요." + ERRN,
          4, "  }", ",", ["  },  →  }"], raw=True, fixc="클래스 안의 메서드는 쉼표 없이 줄만 바꿔 이어 적어요.")
err_slide("e-func", "efunc", "클래스 안에 function을 붙이면 SyntaxError예요",
          "69의 함수처럼 메서드 앞에 function을 붙이면 Unexpected identifier intro라는 SyntaxError가 나요. 클래스 안에서는 이름과 괄호만 적어야 해요. ^ 표시가 intro 아래 있어요. function을 보고 다음에 올 모양을 기다렸는데 intro가 나와서 막혔다는 뜻이에요. function을 지우면 돼요." + REAL + " 편집기 칸은 저장했지만 Prettier가 문법 오류로 정리하지 못한 모양이에요." + ERRN,
          6, "  ", "function", ["intro() {"], raw=True, fixc="클래스 안에서는 function도 쉼표도 없이 이름() { }만 적어요.")
err_slide("e-super", "esuper", "자식 constructor에서 super()를 빼면 this를 못 써요",
          "자식 틀의 constructor에서 super를 부르지 않고 this를 쓰면 Must call super constructor라는 ReferenceError가 나요. 부모 constructor를 먼저 불러야 this를 쓸 수 있다는 뜻이에요. 자식의 this는 부모가 먼저 만들어 줘야 생겨요. 그래서 super(name, price)는 늘 자식 constructor의 첫 줄에 둬요." + REAL + PRET + ERRN,
          9, "    ", "this.hot = hot;", ["super(name, price);", "this.hot = hot;"], ed_fs=24, fixc="super(...)를 constructor 첫 줄에 두고, this는 그 아래에서 써요.")
err_slide("e-before", "ebefore", "class를 적기 전에 new를 치면 아직 못 쓴다고 해요",
          "클래스를 적은 줄보다 위에서 new를 치면 Cannot access Menu before initialization 오류가 나요. 69에서 const로 만든 함수를 위에서 불렀을 때와 같은 오류예요. function 선언은 위에서 불러도 됐지만 class는 const 함수처럼 적은 줄을 지난 뒤에만 쓸 수 있어요. 틀을 파일 위쪽에 먼저 두고 찍는 코드는 아래에 둬요." + REAL + PRET + ERRN,
          0, "const latte = new ", "Menu", ["class Menu { … }", "", 'const latte = new Menu("라떼", 5000);'], fixc="틀은 파일 위쪽에, 찍는 코드는 그 아래에 둬요. 69의 const 함수와 같은 규칙이에요.")

# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("x-cart")] + head(P6, "28의 장바구니를 Cart 클래스로 만들어요", GR)
XL = code_lines("xcart")
ed = Ed(96, 196, 1180, XL[7:], fs=21, lh=1.38, start=8)
o.append(ed.html())
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 12}px;font-size:22px;color:{GRAY}", "1~6번 줄의 Menu 틀은 앞에서 본 것과 같아요"))
con = Term(1316, 196, 508, term_rows("xcart"), 26)
o.append(con.html())
o.append(ed.lsp(1, 2))
o.append(ed.lsp(2, 6, 2, bar=GR))
o.append(ed.lsp(3, 10, 6, bar=OR))
o.append(lspot_off(4))
o.append(p(f"position:absolute;left:1316px;top:{con.top + con.h + 40}px;font-size:28px;font-weight:700;color:{GRAY}", "합계"))
o.append(p(f"position:absolute;left:1316px;top:{con.top + con.h + 80}px;font-family:{MONO};font-size:96px;font-weight:700;color:{GR}", "14000", ' id="sum"' + COUNT(4)))
o.append(tag(1316, con.top + con.h + 240, "4500 × 2 + 5000 × 1", GRAY, 4, 28, lead=False, mono=True))
W("x-cart", o, "28에서 파이썬으로 만든 장바구니를 JS 클래스로 옮겨요. Cart는 constructor에서 빈 배열 items로 시작해요. add는 메뉴 객체와 잔 수를 객체 하나로 묶어 items에 push해요. total은 for...of로 items를 돌면서 가격 곱하기 잔 수를 더해 돌려줘요. it.menu.price처럼 점을 두 번 찍어 안쪽 객체의 칸까지 꺼내요. 아메리카노 2잔과 라떼 1잔이라 담긴 줄은 2개, 합계는 14000원이에요." + REAL + PRET, ("p6", "실제 상황"))

o = [sec("x-stamp")] + head(P6, "도장 10개를 모으면 쿠폰이 나오는 스탬프 카드", GR)
ed = eds("xstamp", 96, 196, 1140, 23, lh=1.42)
o.append(ed.html())
con = Term(1276, 196, 548, term_rows("xstamp"), 21, row_attrs={0: rise(3), 1: rise(4)})
o.append(con.html())
o.append(ed.lsp(1, 2, 2, bar=CLS))
o.append(ed.lsp(2, 6, 7, bar=GR))
o.append(lspot_off(3))
STY = con.top + con.h + 50
for k in range(10):
    x, y = 1276 + (k % 5) * 110, STY + (k // 5) * 110
    o.append(f'<div{rise(3)}{DELAY(k * 60)} style="position:absolute;left:{x}px;top:{y}px;width:90px;height:90px;box-sizing:border-box;border-radius:50%;border:4px solid {GR};background:#EAF5EE;display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{GR}", str(k + 1)) + '</div>')
o.append(tag(1276, STY + 250, "10번째에 쿠폰, 그리고 0으로", GR, 3, 26, lead=False))
for k in range(2):
    x = 1276 + k * 110
    o.append(f'<div{rise(4)} style="position:absolute;left:{x}px;top:{STY + 300}px;width:90px;height:90px;box-sizing:border-box;border-radius:50%;border:4px solid {OR};background:#FFF4E3;display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", str(k + 1)) + '</div>')
o.append(tag(1510, STY + 345, "남은 도장 2개", OR, 4, 26))
W("x-stamp", o, "카페 스탬프 카드를 클래스로 만들어요. 카드마다 주인 이름과 도장 수가 있어요. stamp 메서드는 도장을 하나 더하고, 10개가 되면 쿠폰 안내를 찍은 뒤 0으로 되돌려요. 68의 for로 도장을 12번 찍으면 10번째에서 쿠폰이 한 번 나오고, 남은 도장은 2개예요. 손님마다 new StampCard로 카드를 찍으면 도장 수가 서로 섞이지 않아요." + REAL + PRET)

o = [sec("x-board")] + head(P6, "음료와 디저트를 한 배열에 담아 메뉴판을 찍어요", GR)
BL_ = code_lines("xboard")
ed = Ed(96, 196, 1180, BL_[11:], fs=23, lh=1.42, start=12)
o.append(ed.html())
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 12}px;font-size:22px;color:{GRAY}", "1~11번 줄의 Menu 틀에는 line()이 있어요: return `${this.name} ${this.price}원`"))
con = Term(1316, 196, 508, term_rows("xboard"), 22)
o.append(con.html())
o.append(ed.lsp(1, 6, 3, bar=OR))
o.append(ed.lsp(2, 16, 3, bar=GR))
o.append(ed.lsp(3, 19))
o.append(lspot_off(4))
o.append(tag(1316, con.top + con.h + 50, "같은 m.line()이라도 틀마다 다른 줄이 나와요", OR, 2, 26, lead=False, w=508))
o.append(tag(1316, con.top + con.h + 170, "음료는 instanceof Drink로 2개", GR, 3, 26, lead=False, w=508))
W("x-board", o, "음료와 디저트를 한 배열에 담아 메뉴판을 찍어요. Menu의 line은 이름과 가격 글자를 돌려줘요. Drink는 line을 덮어써서 super.line() 뒤에 HOT이나 ICE를 붙여요. for...of에서 m.line()을 똑같이 불러도 음료는 Drink의 line, 치즈케이크는 Menu의 line이 불려요. 마지막 줄은 filter와 instanceof로 음료만 골라 개수를 세요. 파이썬 26에서 동물 리스트를 돌며 speak를 부른 것과 같아요." + REAL + PRET)

# =====================================================================================================================
# end
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("cannot be invoked without 'new'", "new 없이 틀을 불렀어요", "new Menu(...)로 찍어요"),
      ("price is not defined", "메서드 안에서 this.를 뺐어요", "this.price"),
      ("Unexpected token ','", "메서드 사이에 쉼표를 찍었어요", "쉼표를 지워요"),
      ("Unexpected identifier 'intro'", "메서드 앞에 function을 붙였어요", "intro() { }만 적어요"),
      ("Must call super constructor", "자식 constructor에서 super를 안 불렀어요", "첫 줄에 super(...)"),
      ("Cannot access 'Menu' before", "class를 적기 전에 new를 쳤어요", "class를 위로 올려요"),
      ("[object Object]", "글자 속에 객체를 넣었어요", "toString()을 만들어요"),
      ("[Function: total]", "메서드를 괄호 없이 꺼냈어요", "latte.total(2)처럼 괄호까지"),
      ("undefined가 나와요", "constructor에서 this에 안 넣은 칸이에요", "this.칸 = 값을 확인해요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:740px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1340px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii()
    rows_.append(f'<div style="height:80px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:644px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{25 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:600px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b))
                 + p(f"flex:1;font-family:{MONO if c[0].isascii() else SANS};font-size:26px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 오늘 본 오류 여섯 가지와 오류 없이 이상하게 나오는 세 가지를 모았어요. 파이썬 습관으로 new를 빼거나, 69 습관으로 function을 붙이거나, 70 습관으로 쉼표를 찍는 실수가 가장 많아요. 메서드를 괄호 없이 꺼내면 69처럼 Function 글자가 찍혀요. undefined가 나오면 constructor에서 그 칸을 this에 넣었는지 봐요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("같은 모양 객체를 여러 개 만들 때", "class와 new", 'new Menu("라떼", 5000)', CLS),
      ("찍을 때 칸을 채울 때", "constructor와 this", "this.price = price;", OR),
      ("객체가 할 일을 붙일 때", "메서드", "intro() { … }", BL),
      ("글자 속에 객체를 넣을 때", "toString", "toString() { return … }", TEAL),
      ("공통 칸은 두고 조금 다른 틀", "extends와 super", "class Drink extends Menu", KEY),
      ("어느 틀로 찍었는지 물을 때", "instanceof", "latte instanceof Menu", GR)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:640px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:400px;font-size:30px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:26px;color:{SUB};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{JSC};white-space:nowrap", "72와 잇기")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "찍은 객체도 72의 JSON.stringify로 글자가 돼요. JSON.parse로 되돌리면 칸만 남은 그냥 객체라서 Menu 메서드는 없어요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 같은 모양 객체가 여러 개 필요하면 class로 틀을 만들고 new로 찍어요. 찍을 때 칸은 constructor에서 this에 채워요. 객체가 할 일은 메서드로 붙이고, 공통 칸을 두고 조금 다른 틀이 필요하면 extends와 super로 물려받아요. 72의 JSON과 같이 쓰면 하나 조심해요. new로 찍은 라떼를 JSON.stringify하면 {\"name\":\"라떼\",\"price\":5000}처럼 칸만 글자가 돼요. JSON.parse로 되돌린 값은 Menu로 찍은 객체가 아니라서 instanceof Menu는 false이고 intro 메서드도 없어요. 노드로 실제로 확인한 결과예요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "클래스에서 자주 쓰는 줄")
CA = [("틀 만들기", "class Menu {"), ("찍을 때 칸 채우기", "constructor(name, price) {"), ("", "  this.name = name;"), ("기본값", 'constructor(name, size = "M")'), ("처음 값", "this.sold = 0;"),
      ("메서드", "intro() { … }"), ("값 돌려주기", "total(qty) { return this.price * qty; }"), ("글자로", "toString() { return `${this.name}`; }"), ("찍기", 'const a = new Menu("라떼", 5000);'),
      ("꺼내고 부르기", "a.name   a.intro()   a.total(2)")]
CB = [("물려받기", "class Drink extends Menu {"), ("부모에 맡기기", "super(name, price);"), ("자기 칸 더하기", "this.hot = hot;"), ("덮어쓰기", "intro() { super.intro(); … }"),
      ("어느 틀", "a instanceof Menu"), ("배열에 담기", "[new Menu(…), new Menu(…)]"), ("고르기", "menus.filter((m) => m.price < 5000)"), ("주의", "new 빼지 않기, this. 빼지 않기"), ("주의", "메서드에 function, 쉼표 없음"),
      ("주의", "class는 쓰기 전에 위에")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 66
        code = not ("빼지" in b or "없음" in b or "위에" in b)
        body = jsyn(b).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99") if code else e(b)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:66px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:220px;flex:none;font-size:24px;font-weight:700;color:{RED if a == '주의' else SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:24px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "틀과 객체", CLS, CA)
o += sheet(984, "상속과 함께 쓰기", KEY, CB)
W("cheatsheet", o, "클래스에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 틀을 만들고 찍는 법, 오른쪽은 물려받기와 자주 하는 실수예요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요.")

# ---------- order and toc ----------
PARTS = [("Archive", CLS, "틀 만들고 객체 찍기", "why", "this"), ("Play", BL, "메서드", "method", "arr"),
         ("Users", KEY, "상속: 틀 물려받기", "inh-why", "instof"), ("Book", PYC, "파이썬 클래스와 비교", "py-class", "py-table"),
         ("Warning", RED, "오류와 함정", "e-new", "e-before"), ("Star", GR, "실제 상황", "x-cart", "x-board")]
want = ["cover", "toc", "setup", "why", "big", "smallest", "flow", "this",
        "method", "ret", "state", "dflt", "tostr", "arr",
        "inh-why", "extends", "override", "instof",
        "py-class", "py-inherit", "py-table",
        "e-new", "e-this", "e-comma", "e-func", "e-super", "e-before",
        "x-cart", "x-stamp", "x-board",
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
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a, 0)}–{page.get(b, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("setup", 0)}쪽은 준비, {page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 class로 틀을 만들고 new로 메뉴 객체를 찍어요. 2파트는 객체가 할 일을 붙이는 메서드예요. 3파트는 extends로 틀을 물려받는 상속이에요. 4파트에서 파이썬 24부터 26의 클래스와 줄마다 맞춰 보고, 5파트는 자주 나는 오류 여섯 가지예요. 6파트는 장바구니, 스탬프 카드, 메뉴판을 클래스로 만들어요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-03T09:00:00Z"}, "lists": "js", "title": "JS 14: 클래스로 객체 찍어 내기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
