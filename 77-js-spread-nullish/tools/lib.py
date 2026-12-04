"""Generates every slide of JS 12 펼치기 2와 ?. ?? (77) and slides/deck.json. Shared helpers first, then parts/*.py in order.
Usage: python3 tools/gen.py slides
"""
import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
META = json.load(open(os.path.join(HERE, "out", "meta.json")))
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
    return open(os.path.join(HERE, "out", name + ".js")).read().rstrip("\n").split("\n")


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


# ---------- 77 additions ----------
SPR, REST, OPT, NUL, ORC = PUR, TEAL, BL, GR, OR   # ... spread, ...rest, ?., ??, ||
EMPTY = "#8A8F99"   # undefined and null drawn as an empty slot


def fold_err(name):
    """Keep the error up to its type line, then the first at-line (main.js when there is one), then the Node version line.
    The other at-lines are Node internals."""
    ls = NS[name]["stderr"].rstrip("\n").split("\n")
    keep, ats = [], []
    head_done = False
    for l in ls:
        pl = plain(l)
        if pl.startswith("Node.js v"):
            break
        if not head_done:
            keep.append(l)
            if re.match(r"^\w*Error", pl):
                head_done = True
        elif pl.startswith("    at "):
            ats.append(l)
    main_at = [a for a in ats if "main.js" in plain(a)]
    keep.append((main_at or ats)[0])
    keep += ["", "Node.js " + NODE_V]
    NS[name]["stderr"] = "\n".join(keep) + "\n"


def one(x, y, w, h, text, color, order=None, kind="fade", fs=24, src=None, did=None, bg="#FFFFFF", tcol=INK, mono=True):
    at = ""
    if order:
        at = fly(order, src) if kind == "fly" else (rise(order) if kind == "rise" else fade(order))
    i_ = f' id="{did}"' if did else ""
    return (f'<div{i_}{at} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:3px solid {color};border-radius:12px;display:flex;align-items:center;justify-content:center">'
            + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{tcol};white-space:nowrap", e(text)) + '</div>')


WHY_TOP = 952


def why(text, order=None, color=JSC, w=None):
    """The "왜 이렇게 쓰나요?" line: same place on every slide, bottom left (the bottom-right corner stays for the copyright line).
    One sentence on what is inconvenient without the new syntax."""
    at = rise(order) if order else ""
    ws = f"width:{w}px;" if w else "max-width:1560px;"
    return (f'<div id="why"{at} style="position:absolute;left:96px;top:{WHY_TOP}px;{ws}height:76px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:2px solid {LINE};border-left:10px solid {color};display:flex;flex-direction:row;align-items:center;gap:22px;padding:0 30px 0 24px">'
            + p(f"font-size:26px;font-weight:900;color:{color};white-space:nowrap", "왜 이렇게 쓰나요?")
            + p(f"font-size:27px;line-height:1.35;color:{INK};word-break:keep-all;white-space:nowrap", text) + '</div>')


def anchor(aid, x, y):
    """An invisible 1px point a fly-in can start from."""
    return f'<p id="{aid}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:1px;height:1px"></p>'


def objbox(x, y, w, title, rows, color=KEY, fs=26, rowh=58, keyw=None, ids=None, attrs=None, box_attrs="", tcol=None, row_bg=None, strike=None):
    """An object card drawn as separate rows so each row can arrive (fly) or be struck through on its own.
    rows: [(key, value)], ids/attrs per row. Returns (html, top of row k function)."""
    keyw = keyw or int(w * 0.42)
    hh = int(fs * 1.7)
    total = hh + rowh * len(rows) + 6
    out = [f'<div{box_attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{total}px;box-sizing:border-box;background:#FFFFFF;border:3px solid {color};border-radius:14px;overflow:hidden">'
           f'<div style="height:{hh}px;background:{color};display:flex;align-items:center;padding:0 22px">' + p(f"font-family:{MONO};font-size:{fs * 0.85:.0f}px;font-weight:700;color:#FFFFFF", e(title)) + '</div></div>']
    for k, (kk, vv) in enumerate(rows):
        i_ = f' id="{ids[k]}"' if ids and ids[k] else ""
        a_ = attrs[k] if attrs and attrs[k] else ""
        bg = (row_bg or {}).get(k, "transparent")
        out.append(f'<div{i_}{a_} style="position:absolute;left:{x + 3}px;top:{y + 3 + hh + rowh * k}px;width:{w - 6}px;height:{rowh}px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;background:{bg};border-top:{"2px solid " + LINE if k else "none"}">'
                   + p(f"width:{keyw}px;flex:none;box-sizing:border-box;padding-left:20px;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{KEY};white-space:nowrap", e(kk))
                   + p(f"flex:1;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{tcol or VAL};white-space:nowrap", e(vv)) + '</div>')
    return "".join(out), (lambda k: y + 3 + hh + rowh * k), total
