"""Generates every slide of the CSS 1 deck (60: letters and colors) and slides/deck.json.

Story: the profile page (김하늘, ~/profile) that 54 to 59 built has the right structure but looks like a plain white
page. Part 1: why it looks plain (HTML gives meaning, CSS gives looks), the big picture (index.html + style.css, both
read by the browser), the smallest rule h1 { color: tomato; } and how to read it. Part 2: <link> and style.css, what
Prettier does to a CSS file, the other two ways to add CSS. Part 3: selectors (tag, .class, #id, grouping, inside),
class used for the first time (59 postponed it). Part 4: color, font-size, font-weight, font-family, text-align,
line-height, text-decoration. Part 5: color names, #hex, rgb(), background-color, the DevTools color picker.
Part 6: which rule wins (later, id > class > tag, inheritance). Part 7: four mistakes that show no error message and
the real 404, then the real situations (profile, 카페 하루, reading F12 Styles). Then recap and cheat sheet.

Every browser picture is a real Chromium screenshot (tools/shots.js, served at 127.0.0.1:3000 like Live Preview), every
computed color quoted in the deck comes from tools/out/shots.log, and the Prettier output comes from tools/demo.sh.
The DevTools panels are drawn (a real DevTools window cannot be captured here); their rules and line numbers are
the real style.css of examples/profile.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and craft.md, framing.md, motion.md read for this deck):
1. one focal object per slide: the editor, the browser window or one diagram; the rest small (framing.md 1)
2. terms are labelled on the picture with leader tags, not in cards (annotations.md)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the browser window runs to the bottom edge of its column (craft.md, Restraint; framing.md 4)
5. values move instead of swapping: the fixed code morphs, the winner of a clash is marked, not redrawn
6. a comparison changes one thing (teaching.md): the same page without and with one rule
7. one color per kind everywhere: tag selector blue, .class orange, #id magenta; property orange, value green
8. real chrome only where it helps: VS Code dark editor (54's look) and a browser bar with the Live Preview address
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/build_steps.py && node tools/shots.js tools/out && python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "out")
BOXES = json.load(open(os.path.join(SHOTS, "boxes.json")))
SHLOG = open(os.path.join(SHOTS, "shots.log")).read()
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
GRBG = "#E6F4EC"
K1, K2, K3, K4, K5, K6, K7 = BL, OR, TEAL, MAG, PUR, GR, RED
SELC = {"tag": BL, "class": OR, "id": MAG}      # tag selector blue, .class orange, #id magenta, on every slide
PROPC, VALC = OR, GR                            # property orange, value green
WEB = "#E8590C"   # HTML and CSS chapters' eyebrow color
REAL = " 브라우저 화면은 실제 Chromium으로 연 캡처예요."
FONTN = " 리눅스에서 찍어서 맑은 고딕 대신 나눔고딕으로 보여요."
DRAWN = " 개발자 도구 화면은 그림으로 그렸어요. 규칙과 줄 번호는 실제 style.css 그대로예요."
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


def head(eyebrow, title, color):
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


def label(x, y, text, color, size=28, attrs="", mono=False, w=None):
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.35;color:{color}", e(text), attrs)


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, mono=False):
    """A leader label '← text' centred on y. No box."""
    at = fade(order) if order else ""
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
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
    return sum(fs * (1.0 if '가' <= ch <= '힣' or ch == '©' and False else 0.6) for ch in s)


def tint(order, x, y, w, h, color, alpha=0.20):
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = fade(order) if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},{alpha})"></div>'


# ---------- VS Code editor (54's look: Dark Modern, line numbers, file tab) ----------
ED_BG, ED_TAB, ED_LN = "#1F1F1F", "#181818", "#6E7681"
SY = {"tag": "#569CD6", "attr": "#9CDCFE", "val": "#CE9178", "text": "#CCCCCC", "punct": "#808080", "com": "#6A9955", "ent": "#569CD6"}
ED_TABH, ED_PAD = 54, 18


CSYN = {"sel": "#D7BA7D", "prop": "#9CDCFE", "val": "#CE9178", "num": "#B5CEA8", "punct": "#CCCCCC", "com": "#6A9955"}


def csyn(line):
    """CSS line to colored spans (VS Code's default CSS colors)."""
    def sp(c, s):
        return f'<span style="color:{CSYN[c]}">{e(s).replace("  ", "&#160;&#160;")}</span>'
    m = re.match(r"^(\s*)([^{}:]+?)(\s*\{)?\s*$", line)
    if line.strip().startswith("/*"):
        return sp("com", line)
    if line.strip() in ("}", "{"):
        return sp("punct", line)
    m = re.match(r"^(\s*)([a-z-]+)(\s*:\s*)(.*?)(;?)\s*$", line)
    if m and not line.rstrip().endswith("{"):
        ind, pr, co, val, semi = m.groups()
        out = [sp("punct", ind), sp("prop", pr), sp("punct", co)]
        for t in re.split(r"(#[0-9a-fA-F]+|-?[0-9.]+(?:px|rem|em|%)?|\"[^\"]*\"|[(),])", val):
            if not t:
                continue
            if re.match(r"^(#[0-9a-fA-F]+|-?[0-9.]+(?:px|rem|em|%)?)$", t):
                out.append(sp("num", t))
            elif t in "(),":
                out.append(sp("punct", t))
            else:
                out.append(sp("val", t))
        out.append(sp("punct", semi))
        return "".join(out)
    m = re.match(r"^(\s*)(.*?)(\s*\{?)\s*$", line)
    ind, sel, br_ = m.groups()
    return sp("punct", ind) + sp("sel", sel) + sp("punct", br_)


def syn(line):
    """HTML line to colored spans (VS Code's default HTML colors)."""
    out = []
    for chunk in re.split(r"(<!--.*?-->|<[^>]*>)", line):
        if not chunk:
            continue
        if chunk.startswith("<!--"):
            out.append(f'<span style="color:{SY["com"]}">{e(chunk)}</span>')
        elif chunk.startswith("<"):
            m = re.match(r"<(/?)([!a-zA-Z0-9]+)(.*?)(/?)>$", chunk, re.S)
            if not m:
                out.append(f'<span style="color:{SY["text"]}">{e(chunk)}</span>')
                continue
            sl, name, rest, end = m.groups()
            out.append(f'<span style="color:{SY["punct"]}">&lt;{sl}</span><span style="color:{SY["tag"]}">{e(name)}</span>')
            for a in re.split(r'(\s+|[a-zA-Z-]+="[^"]*"|[a-zA-Z-]+)', rest):
                if not a:
                    continue
                am = re.match(r'([a-zA-Z-]+)="([^"]*)"$', a)
                if am:
                    out.append(f'<span style="color:{SY["attr"]}">{am.group(1)}</span><span style="color:{SY["text"]}">=</span><span style="color:{SY["val"]}">"{e(am.group(2))}"</span>')
                elif a.strip():
                    out.append(f'<span style="color:{SY["attr"]}">{e(a)}</span>')
                else:
                    out.append(a.replace(" ", "&#160;"))
            out.append(f'<span style="color:{SY["punct"]}">{end}&gt;</span>')
        else:
            out.append(f'<span style="color:{SY["text"]}">{e(chunk).replace("  ", "&#160;&#160;")}</span>')
    return "".join(out)


class Ed:
    """An editor box; remembers its geometry so overlays can be placed on line i, column c."""
    def __init__(self, left, top, w, lines, fname="index.html", fs=26, start=1, tid=None, attrs="", lh=1.5, h=None, gutter=None, line_attrs=None, folder="profile", nums=None, toks=None, lang="html"):
        self.nums, self.toks, self.lang = nums, toks, lang
        self.left, self.top, self.w, self.lines, self.fs, self.start, self.lh = left, top, w, lines, fs, start, lh
        self.gut = gutter or int(fs * 0.6 * len(str(start + len(lines) - 1)) + 44)
        self.h = h or int(ED_TABH + 2 * ED_PAD + len(lines) * fs * lh)
        self.tid, self.attrs, self.fname, self.line_attrs, self.folder = tid, attrs, fname, line_attrs or {}, folder

    def ly(self, i):
        """Top y of line i."""
        return self.top + ED_TABH + ED_PAD + i * self.fs * self.lh

    def cy(self, i):
        return self.ly(i) + self.fs * self.lh / 2

    def cx(self, i, col_text):
        """x where the text col_text (a prefix of line i) ends."""
        return self.left + self.gut + tw(col_text, self.fs)

    def cell(self, k, l):
        c = ((csyn if self.lang == "css" else syn)(l) if l != "⋯" else f'<span style="color:{ED_LN}">⋯</span>') if l else "&#160;"
        if self.toks:
            c = tok(self.toks[k], c, "white-space:pre")
        return c

    def band(self, i, n=1):
        return (self.left + self.gut + 4, self.ly(i), self.w - self.gut - 12, n * self.fs * self.lh)

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        lh = self.fs * self.lh
        rows = []
        for k, l in enumerate(self.lines):
            la = self.line_attrs.get(k, "")
            rows.append(f'<div{la} style="display:flex;flex-direction:row;height:{lh:.1f}px;align-items:center">'
                        + p(f"width:{self.gut}px;flex:none;padding-right:16px;text-align:right;font-family:{MONO};font-size:{self.fs * 0.8:.0f}px;color:{ED_LN}", str(self.nums[k] if self.nums else self.start + k))
                        + p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{lh:.1f}px;white-space:pre;color:{SY['text']}", self.cell(k, l)) + '</div>')
        tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
               f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
               + p(f"font-family:{SANS};font-size:22px;font-weight:700;color:#E8590C", "&lt;/&gt;")
               + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(self.fname)) + '</div>'
               + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(self.folder)) + '</div>')
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
                + tab + f'<div style="padding:{ED_PAD}px 0;display:flex;flex-direction:column">' + "".join(rows) + '</div></div>')


# ---------- browser window with a real Chromium screenshot ----------
BR_BAR = 62
SHOT_W = 900      # css width the screenshots were taken at (deviceScaleFactor 2)


def crop_b64(name, y0, y1, cw=SHOT_W):
    im = Image.open(os.path.join(SHOTS, name + ".png")).convert("RGB")
    im = im.crop((0, int(y0 * 2), int(cw * 2), min(im.height, int(y1 * 2))))
    if y1 * 2 > im.height + int(y0 * 2):
        pass
    im = im.quantize(256, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


class Br:
    """A browser window showing css px y0.. of a screenshot, scaled to width w."""
    def __init__(self, left, top, w, h, shot, url="127.0.0.1:3000/index.html", y0=0, tid=None, attrs="", title="김하늘의 프로필", cw=SHOT_W):
        self.left, self.top, self.w, self.h, self.shot, self.url, self.y0 = left, top, w, h, shot, url, y0
        self.cw = cw
        self.s = w / cw
        self.tid, self.attrs, self.title = tid, attrs, title

    def X(self, x):
        return self.left + x * self.s

    def Y(self, y):
        return self.top + BR_BAR + (y - self.y0) * self.s

    def box(self, b, pad=0, clip=True):
        x, y, w, h = b
        w = min(w, self.cw - x - 6)
        bx, by, bw, bh = self.X(x) - pad, self.Y(y) - pad, w * self.s + 2 * pad, h * self.s + 2 * pad
        if clip:
            t, btm = self.top + BR_BAR + 4, self.top + self.h - 4
            if by < t:
                bh -= t - by
                by = t
            if by + bh > btm:
                bh = btm - by
        return (bx, by, bw, bh)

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


def obox(x, y, w, h, color, attrs="", width=4, dash=False, r=8, fill=None):
    """An outline drawn over the page picture (the page itself has no CSS)."""
    bg = f"background:{fill};" if fill else ""
    return f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border:{width}px {"dashed" if dash else "solid"} {color};border-radius:{r}px;{bg}"></div>'


def tagchip(x, y, name, attrs="", fs=24, close=False):
    """A tag name in its color, pinned to the top left corner of an outline."""
    c = TC.get(name, GRAY)
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.3;color:#FFFFFF;background:{c};border-radius:8px;padding:2px 12px;white-space:nowrap", e(f"<{'/' if close else ''}{name}>"), attrs)



def read_file(rel):
    return open(os.path.join(HERE, "..", rel)).read().rstrip("\n").split("\n")


PROF = read_file("examples/profile/index.html")
PCSS = read_file("examples/profile/style.css")
CAFE = read_file("examples/cafe-site/index.html")
CCSS = read_file("examples/cafe-site/style.css")
B = BOXES


def pick(lines, nums, dedent=0):
    """Lines by 1-based number; 0 gives a fold mark. dedent "auto" drops the common indent. Returns (texts, numbers)."""
    if dedent == "auto":
        dedent = min(len(lines[k - 1]) - len(lines[k - 1].lstrip()) for k in nums if k)
    t, n = [], []
    for k in nums:
        if k == 0:
            t.append("⋯")
            n.append("")
        else:
            t.append(lines[k - 1][dedent:])
            n.append(k)
    return t, n


def lineno(lines, needle, start=0):
    for i in range(start, len(lines)):
        if needle in lines[i]:
            return i + 1
    raise KeyError(needle)


def rule_lines(css, sel):
    """1-based first and last line numbers of the rule that starts with sel."""
    a = next(i for i, l in enumerate(css) if l.startswith(sel + " {") or l == sel + ",")
    b = next(i for i in range(a, len(css)) if css[i] == "}")
    return a + 1, b + 1


def computed(sel, prop):
    m = re.search(re.escape(sel) + r" -> .*?" + prop + r": ([^;\n]+)", SHLOG)
    return m.group(1)


def mono(s, color=INK, fs=28, w=700):
    return f'<span style="font-family:{MONO};font-size:{fs}px;font-weight:{w};color:{color}">{e(s)}</span>'


def tint_x(order, x, y, w, h, color, alpha=0.22, r=6):
    """A color band that fades in with MARK, for pairing code with code."""
    c = color.lstrip("#")
    rr, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f'<div{MARK(order)} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{r}px;background:rgba({rr},{g},{b},{alpha})"></div>'


def card(x, y, w, h, inner, attrs="", border=LINE, bg="#FFFFFF", pad=28, gap=14, r=18, extra=""):
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border:3px solid {border};border-radius:{r}px;padding:{pad}px;'
            f'display:flex;flex-direction:column;gap:{gap}px;{extra}">{inner}</div>')


def sample(x, y, w, h, inner, attrs="", bg="#FFFFFF", border=LINE, pad=24):
    """A little box of live CSS: the demo text is drawn by the browser with the very property being taught."""
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border:3px solid {border};border-radius:16px;padding:{pad}px;'
            f'display:flex;flex-direction:column;justify-content:center;overflow:hidden;color:{INK}">{inner}</div>')


def cmp_side(shot, y0, w_, h_, crop=470):
    """Browser window picture drawn at (0, 0) of a compare box; only the left `crop` css px of the page, so the text fills the box."""
    return Br(0, 0, w_, h_, shot, y0=y0, cw=crop).html()


def devtools(x, y, w, h, rules, tid=None, attrs="", fs=24, head_text="Styles", sel_html=""):
    """A drawn DevTools Styles pane. rules: list of (selector, source, [(prop, value, state)]) with state "" | "off" | "x" (overridden)."""
    idt = f' id="{tid}"' if tid else ""
    out = [f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#FFFFFF;border:2px solid #C9CED8;border-radius:14px;overflow:hidden;display:flex;flex-direction:column">',
           f'<div style="height:52px;flex:none;background:#F1F3F4;border-bottom:2px solid #D3D7DE;display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 22px;font-family:{SANS};font-size:21px;color:#5F6368">'
           f'<span>Elements</span><span style="color:#1A73E8;font-weight:700;border-bottom:4px solid #1A73E8;padding:12px 0">{head_text}</span><span>Computed</span><span>Network</span></div>',
           f'<div style="flex:1;padding:16px 22px;display:flex;flex-direction:column;gap:14px;font-family:{MONO};font-size:{fs}px;line-height:1.5;overflow:hidden">']
    nsw = 0
    for ri, (sel, src, props) in enumerate(rules):
        if sel.startswith("§"):
            out.append(f'<div style="font-family:{SANS};font-size:{fs - 4}px;font-weight:700;color:#5F6368;background:#F1F3F4;margin:4px -22px 0;padding:4px 22px">{e(sel[1:])}</div>')
            continue
        out.append(f'<div style="display:flex;flex-direction:column"><div style="display:flex;flex-direction:row;justify-content:space-between"><span><span style="color:#B45F06">{e(sel)}</span> {{</span>'
                   f'<span style="color:#80868B;font-size:{fs - 4}px">{e(src)}</span></div>')
        for pj, (pr, val, st) in enumerate(props):
            sw = ""
            if val.startswith("#") and len(val) == 7:
                sw = f'<span id="{tid}-sw{nsw}" style="display:inline-block;width:{fs * 0.62:.0f}px;height:{fs * 0.62:.0f}px;border:2px solid #80868B;background:{val};margin-right:8px;vertical-align:middle"></span>'
                nsw += 1
            deco = "text-decoration:line-through;color:#80868B;" if st == "x" else ""
            cb = "☐" if st == "off" else "☑"
            out.append(f'<div id="{tid}-r{ri}p{pj}" style="padding-left:34px;{deco}"><span style="color:#80868B;margin-left:-34px;display:inline-block;width:34px">{cb}</span>'
                       f'<span style="color:#C5221F;{"text-decoration:line-through;" if st == "off" else ""}">{e(pr)}</span>: <span style="color:#1967D2;{"text-decoration:line-through;" if st == "off" else ""}">{sw}{e(val)}</span>;</div>')
        out.append("}</div>")
    out.append("</div></div>")
    return "".join(out)


# ---------- cover ----------
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 60</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">CSS로 글자와 색을<br>입혀요</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">흰 바탕의 프로필 페이지를<br>파일 하나(style.css)로 꾸며요</p>',
       f'<p id="cov-code" style="position:absolute;right:128px;top:330px;font-family:{MONO};font-size:46px;font-weight:700;line-height:1.5;color:#E6E6E6;background:#1F1F1F;border-radius:20px;padding:30px 44px;white-space:pre">'
       f'<span style="color:{CSYN["sel"]}">h1</span> <span style="color:{CSYN["punct"]}">{{</span>\n  <span style="color:{CSYN["prop"]}">color</span><span style="color:{CSYN["punct"]}">:</span> <span style="color:#FF6347">tomato</span><span style="color:{CSYN["punct"]}">;</span>\n<span style="color:{CSYN["punct"]}">}}</span></p>']
cov.insert(-1, "")
cov = [c for c in cov if c != ""]
W("cover", cov, "59까지 만든 김하늘 프로필은 구조는 맞는데 흰 바탕에 검은 글자예요. 오늘은 파일 하나, style.css를 더해서 글자 크기와 색, 글꼴, 바탕색을 바꿔요. 오른쪽 세 줄이 오늘 배울 CSS 규칙의 가장 작은 모양이에요. HTML 파일은 한 줄만 더하고 거의 그대로예요. 도구는 54와 같아요. Live Preview와 저장할 때 정리하는 Prettier를 그대로 써요.", ("intro", "들어가기"))

# ---------- part 1: why, big picture, the smallest rule ----------
NB = B["none"]
o = [sec("why")] + head("왜 필요한가", "59까지의 프로필은 뼈대만 있어요: 흰 바탕에 검은 글자", K1)
br = Br(96, 196, 900, 724, "none", tid="br-why")
o.append(br.html())
WH = [("h1", "제목 크기와 색은 브라우저가 정한 기본값", 1), ("hello", "글꼴도 기본값이에요", 2), ("nava", "링크는 파란색 밑줄이에요", 3)]
for key, txt, od in WH:
    bx_ = NB[key][0]
    y_ = br.Y(bx_[1] + bx_[3] / 2)
    o.append(tag(1030, y_, txt, GRAY if key != "nava" else GRAY, od, 30, w=790))
    x_, yy, w_, h_ = br.box(bx_, 0)
    tw_ = {"h1": 125, "hello": 400, "nava": 62}[key]
    hh = {"h1": 44, "hello": 21, "nava": 17 * 3 + 5}[key]
    o.append(ring(od, x_ + 2, yy + 1, tw_, hh, K5 if key != "h1" else RED, 5))
o.append(f'<div{rise(4)} style="position:absolute;left:1030px;top:640px;width:790px;display:flex;flex-direction:column;gap:18px">'
         + p(f"font-size:34px;font-weight:700;color:{INK}", "HTML은 무엇인지(뜻)를 정해요.")
         + p(f"font-size:34px;font-weight:700;color:{WEB}", "CSS는 어떻게 보이는지(모양)를 정해요.") + '</div>')
o.append(caption("뜻은 59까지 다 갖췄어요. 오늘부터 모양을 입혀요.", 960, 5))
W("why", o, "59까지 만든 김하늘 프로필 페이지예요. 칸 이름도, 제목도, 링크도, 표도 다 있는데 화면은 흰 바탕에 검은 글자예요. 제목 크기와 글꼴과 링크 색은 모두 브라우저가 정해 둔 기본값이에요. 55에서 태그는 크기가 아니라 뜻을 알려 준다고 했어요. 그래서 모양은 다른 곳에서 정해요. 그게 CSS예요. HTML은 무엇인지, CSS는 어떻게 보이는지를 맡아요." + REAL, ("p1", "왜 필요한가"))

# big picture
o = [sec("big")] + head("큰 그림", "브라우저는 파일 두 개를 받아서 합쳐 그려요", K1)
o.append(card(96, 230, 440, 560, "", extra="background:#FFFFFF"))
o.append(label(130, 256, "~/profile", GRAY, 30, mono=True))
FILES = [("index.html", "HTML: 뜻", BL, "#E5ECFA"), ("style.css", "CSS: 모양", OR, "#F7EEDD"), ("images/", "그림", GRAY, "#ECEDEF")]
for k, (fn, tx, c, bg) in enumerate(FILES):
    at = ' id="f-css"' if fn == "style.css" else ""
    o.append(f'<div{at}{rise(1) + (DELAY(120) if fn == "style.css" else "")} style="position:absolute;left:130px;top:{330 + k * 128}px;width:372px;height:100px;border-radius:14px;background:{bg};display:flex;flex-direction:column;justify-content:center;padding:0 28px;gap:2px">'
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{c}", e(fn)) + p(f"font-size:24px;color:{SUB}", e(tx)) + '</div>')
o.append(arrow(70, "#C9CED8", rise(1) + DELAY(250), "position:absolute;left:550px;top:490px"))
o.append(card(640, 330, 340, 360, p(f"font-size:30px;font-weight:700;color:{INK}", "Live Preview 서버") + p(f"font-family:{MONO};font-size:24px;color:{GRAY}", "127.0.0.1:3000") + p(f"font-size:26px;line-height:1.5;color:{SUB};word-break:keep-all", "파일을 달라고 하면 그대로 내줘요 (31, 54)"), rise(1) + DELAY(250), pad=30, gap=14))
o.append(card(1330, 230, 494, 560, "", rise(2), border=LINE))
o.append(Br(1330, 230, 494, 560, "none", tid="br-big", attrs=rise(2), cw=900, y0=0).html())
o.append(Br(1330, 230, 494, 560, "x3", tid="br-big2", attrs=rise(4), cw=900, y0=0).html())
o.append(p(f"position:absolute;left:1010px;top:380px;font-family:{MONO};font-size:28px;font-weight:700;color:{BL}", "① index.html", rise(2)))
o.append(arrow(280, BL, rise(2), "position:absolute;left:1010px;top:440px"))
o.append(p(f"position:absolute;left:1010px;top:520px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", "② style.css", rise(3)))
o.append(arrow(280, OR, rise(3), "position:absolute;left:1010px;top:580px"))
o.append(note(96, 830, 1728, "HTML 안의 link 줄을 읽다가 style.css가 나오면 한 번 더 달라고 해요. 두 파일이 모이면 그제야 모양이 입혀져요.", INK, 30, rise(4)))
o.append(caption("파일은 둘이고, 화면은 하나예요.", 960, 5))
W("big", o, "큰 그림이에요. 폴더 안에 index.html과 style.css가 있어요. 54와 31에서 본 것처럼 Live Preview 서버가 파일을 달라는 요청에 그대로 내줘요. 브라우저는 먼저 index.html을 받아서 읽어요. 그러다 head 안에서 link 줄을 만나면 style.css도 달라고 해요. 두 번째 파일이 도착하면 그제야 모양을 입혀서 그려요. 그래서 style.css가 없거나 이름이 틀리면 HTML만 그려져요. 이건 오류 장에서 실제로 봐요." + REAL)

# smallest rule: compare slider
o = [sec("smallest")] + head("가장 작은 규칙", "한 줄이면 제목 색이 바뀌어요", K1)
CW1, CH1 = 860, 724
o.append(compare("cmp1", 96, 196, CW1, CH1, cmp_side("none", 0, CW1, CH1), cmp_side("h1tomato", 0, CW1, CH1), 14))
ed = Ed(1010, 196, 814, ["h1 {", "  color: tomato;", "}"], fname="style.css", fs=34, tid="ed-small", lang="css", nums=[1, 2, 3])
o.append(ed.html())
o.append(f'<div{rise(1)} style="position:absolute;left:1010px;top:{ed.top + ed.h + 50}px;width:814px;display:flex;flex-direction:column;gap:22px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:700;color:{BL}", "막대 왼쪽: CSS 없는 페이지")
         + p(f"font-size:30px;font-weight:700;color:{OR}", "막대 오른쪽: 위 규칙을 붙인 페이지")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "막대를 오른쪽으로 끌어 보세요. 글자가 한 칸도 안 움직이고 색만 달라져요.") + '</div>')
o.append(caption("제목만 바뀌고 나머지는 그대로예요.", 960, 2))
W("smallest", o, "가장 작은 CSS 규칙이에요. h1 중괄호 안에 color 콜론 tomato 세미콜론, 이 세 줄을 style.css에 적어요. 가운데 파란 막대를 끌어 보면 왼쪽은 CSS가 없는 페이지, 오른쪽은 이 규칙을 붙인 페이지예요. 제목 김하늘만 토마토색으로 바뀌고 다른 글자는 그대로예요. 규칙이 고른 것만 바뀌어요. 막대를 끌면 같은 글자가 한 칸도 안 움직이고 색만 달라지는 걸 볼 수 있어요. PDF에는 막대가 가운데에 있는 화면이 들어가요." + REAL, ("p1b", "규칙 한 줄"))

# anatomy of a rule
o = [sec("anatomy")] + head("규칙 읽기", "선택자, 속성, 값 세 조각이에요", K1)
FS = 64
ed = Ed(96, 196, 900, ["h1 {", "  color: tomato;", "}"], fname="style.css", fs=FS, tid="ed-anat", lang="css", nums=[1, 2, 3], lh=1.45)
o.append(ed.html())
parts_ = [(0, "", "h1", SELC["tag"], 1, "선택자", "누구를 꾸밀까요? 모든 h1을 골라요"), (1, "  ", "color", PROPC, 2, "속성", "무엇을 바꿀까요? 글자 색을 바꿔요"), (1, "  color: ", "tomato", VALC, 3, "값", "어떻게 바꿀까요? 토마토색으로요")]
for ln, pre, tx, c, od, nm, desc in parts_:
    x0 = ed.cx(ln, pre)
    o.append(tint_x(od, x0, ed.ly(ln) + 4, tw(tx, FS), FS * 1.45 - 8, c, 0.30))
    o.append(f'<div{rise(od)} style="position:absolute;left:1060px;top:{ed.cy(ln) - 40 if od != 3 else ed.cy(ln) + 52}px;width:764px;display:flex;flex-direction:row;align-items:center;gap:20px">'
             + p(f"font-size:34px;font-weight:900;color:{c};white-space:nowrap", "← " + nm) + p(f"font-size:28px;color:{INK};word-break:keep-all", desc) + '</div>')
CMPX = [("{ }", "28의 상자 안의 상자예요. 중괄호가 규칙의 범위예요", GRAY), (";", "한 줄이 끝났다는 표시예요. 줄마다 꼭 붙여요", OR), ('"color": "tomato"', "15의 딕셔너리처럼 이름과 값이 짝이에요", PUR)]
o.append(f'<div{STAGGER(4)} style="position:absolute;left:96px;top:760px;width:1728px;display:flex;flex-direction:row;gap:30px">'
         + "".join(f'<div style="flex:1;height:150px;border-top:4px solid {c};padding-top:16px;display:flex;flex-direction:column;gap:10px">'
                   + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{c}", e(code_)) + p(f"font-size:26px;line-height:1.45;color:{INK};word-break:keep-all", e(d)) + '</div>'
                   for code_, d, c in CMPX) + '</div>')
o.append(caption("한 규칙은 선택자 하나와 속성: 값; 줄 여러 개예요.", 975, 5))
W("anatomy", o, "규칙을 읽어 봐요. 맨 앞 h1은 선택자예요. 누구를 꾸밀지 정해요. 중괄호 안의 color는 속성이에요. 무엇을 바꿀지 정해요. 콜론 뒤 tomato는 값이에요. 어떻게 바꿀지 정해요. 줄 끝에는 세미콜론을 붙여요. 15에서 본 딕셔너리처럼 이름과 값이 짝이고, 28에서 본 것처럼 중괄호가 범위를 묶어요. 속성과 값 줄은 얼마든지 더할 수 있어요. 세미콜론을 빼먹으면 어떻게 되는지는 오류 장에서 봐요.")

# ---------- part 2: attach the file ----------
o = [sec("link")] + head("CSS 붙이기", "head 안의 link 줄 하나로 style.css를 붙여요", K2)
HEADL = ["<head>", '  <meta charset="UTF-8" />', "  <title>김하늘의 프로필</title>", '  <link rel="stylesheet" href="style.css" />', "</head>"]
ed = Ed(96, 196, 1060, HEADL, fname="index.html", fs=34, tid="ed-link", nums=[3, 4, 5, 6, 7], lh=1.5)
o.append(ed.html())
o.append(lspot(1, 96, 196, 1060, ed.h, ed.ly(3), 34 * 1.5, bg=ED_BG, bar=OR))
base = "  <link "
for k, (txt, c, nm, d, od) in enumerate([('rel="stylesheet"', BL, "rel", "이 파일의 역할이에요. 스타일시트(CSS)라고 알려요", 2), ('href="style.css"', OR, "href", "파일 위치예요. 56의 상대 경로와 같아요. index.html 옆의 style.css", 3)]):
    y_ = ed.top + ed.h + 50 + k * 100
    o.append(f'<div{rise(od)} style="position:absolute;left:96px;top:{y_}px;width:1728px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + chip(txt, c, "#FFFFFF", 30) .replace("border-radius:10px", f"border-radius:10px;border:3px solid {c}")
             + p(f"font-size:30px;color:{INK}", e(d)) + '</div>')
o.append(card(1230, 196, 594, 345, p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{GRAY}", "~/profile")
              + p(f"font-family:{MONO};font-size:30px;color:{BL}", "index.html")
              + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{OR};background:#F7EEDD;border-radius:10px;padding:4px 14px", "style.css  ← 새 파일")
              + p(f"font-family:{MONO};font-size:30px;color:{GRAY}", "images/"), rise(1), pad=30, gap=22))
o.append(note(96, ed.top + ed.h + 270, 1728, "link는 빈 태그예요. 닫는 태그가 없어요. 54의 meta, 56의 img와 같아요.", SUB, 28, fade(4)))
o.append(caption("link 한 줄이 두 파일을 이어요. HTML은 이 한 줄만 늘어요.", 960, 5))
W("link", o, "index.html의 head 안에 link 한 줄을 더해요. rel은 이 파일이 어떤 역할인지 알려요. stylesheet, 곧 CSS 파일이라는 뜻이에요. href는 파일 위치예요. 56에서 배운 상대 경로 그대로예요. index.html과 같은 폴더에 있는 style.css라서 이름만 적어요. 이 줄이 두 파일을 이어요. 폴더가 다르면 images/me.png처럼 앞에 폴더를 적어요. 56의 경로 규칙 그대로예요. link는 meta나 img처럼 닫는 태그가 없는 빈 태그예요. Prettier가 끝에 슬래시를 붙여 줘요.", ("p2", "CSS 붙이기"))

# prettier on a css file: code morph
o = [sec("style-file")] + head("CSS 붙이기", "style.css를 저장하면 Prettier가 CSS도 정리해요", K2)
def ctok(key, kind, text):
    return tok(key, f'<span style="color:{CSYN[kind]}">{e(text)}</span>')
def edbox(left, top, w, h, body, attrs="", tid=None, fname="style.css", folder="profile", fs=40):
    idt = f' id="{tid}"' if tid else ""
    tab = (f'<div style="height:{ED_TABH}px;flex:none;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end;border-radius:16px 16px 0 0">'
           f'<div style="height:{ED_TABH - 8}px;padding:0 26px;background:{ED_BG};border-top:2px solid #0078D4;display:flex;align-items:center;gap:12px">'
           + p(f"font-family:{SANS};font-size:22px;font-weight:700;color:#3A9BDC", "#") + p(f"font-family:{SANS};font-size:22px;color:#FFFFFF", e(fname)) + '</div>'
           + p(f"margin-left:auto;margin-right:22px;align-self:center;font-family:{SANS};font-size:20px;color:#8B949E", e(folder)) + '</div>')
    return (f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;background:{ED_BG};border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
            + tab + f'<div style="padding:30px 36px"><p style="font-family:{MONO};font-size:{fs}px;line-height:1.55;white-space:pre;color:{CSYN["punct"]};margin:0">{body}</p></div></div>')
A = (ctok("h1", "sel", "h1") + ctok("lb", "punct", "{") + ctok("c", "prop", "color") + ctok("c1", "punct", ":") + ctok("t", "val", "tomato") + ctok("s1", "punct", ";")
     + ctok("f", "prop", "font-size") + ctok("f1", "punct", ":") + ctok("v", "num", "44px") + ctok("s2", "punct", ";") + ctok("rb", "punct", "}"))
Bm = (ctok("h1", "sel", "h1") + " " + ctok("lb", "punct", "{") + "\n  " + ctok("c", "prop", "color") + ctok("c1", "punct", ":") + " " + ctok("t", "val", "tomato") + ctok("s1", "punct", ";")
      + "\n  " + ctok("f", "prop", "font-size") + ctok("f1", "punct", ":") + " " + ctok("v", "num", "44px") + ctok("s2", "punct", ";") + "\n" + ctok("rb", "punct", "}"))
o.append(edbox(96, 220, 1100, 460, A, MORPH_FROM(), "ed-pa", fs=40))
o.append(edbox(96, 220, 1100, 460, Bm, MORPH(1, "ed-pa"), "ed-pb", fs=40))
o.append(keys(1, 1290, 250, "control+S", 34))
o.append(note(1290, 340, 534, "Mac은 command+S예요.", SUB, 28, fade(1)))
o.append(f'<div{rise(2)} style="position:absolute;left:1290px;top:430px;width:534px;display:flex;flex-direction:column;gap:18px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:700;color:{INK}", "띄어쓰기, 줄바꿈, 들여쓰기 두 칸을 맞춰요.") + p(f"font-size:28px;line-height:1.5;color:{SUB}", "뜻은 그대로예요. 줄만 읽기 좋게 바뀌어요.") + '</div>')
o.append(p(f"position:absolute;left:96px;top:740px;width:1728px;font-family:{MONO};font-size:26px;line-height:1.5;color:{GRAY}", "$ prettier style.css", fade(3)))
o.append(note(96, 800, 1728, "54에서 정한 Format On Save 설정이 CSS 파일에도 그대로 들어가요. 세미콜론을 빼먹은 파일은 정리가 안 돼요. 그게 문법이 틀렸다는 신호예요.", INK, 30, rise(3)))
o.append(caption("저장할 때 모양이 바뀌면 문법이 맞다는 뜻이에요.", 960, 4))
W("style-file", o, "style.css 파일도 HTML처럼 저장하면 Prettier가 줄을 정리해요. 한 줄로 붙여 쓴 규칙이 저장하는 순간 속성마다 줄이 나뉘고 들여쓰기 두 칸이 생겨요. 위쪽 화면이 저장 전, 정리된 화면이 저장 후예요. 뜻은 그대로예요. 54에서 정한 Format On Save 설정이 CSS 파일에도 그대로 들어가요. 그래서 저장했는데 모양이 안 바뀌면 문법이 틀렸다는 신호예요. 세미콜론을 빼먹은 파일에서는 Prettier가 Missed semicolon이라는 오류를 내고 정리하지 않아요. 이건 오류 장에서 봐요. 출력은 Prettier를 실제로 실행한 결과예요.")

# three ways
o = [sec("ways")] + head("CSS 붙이기", "CSS를 붙이는 방법은 세 가지예요. 수업에서는 파일로 써요", K2)
WAYS = [("파일", "link + style.css", ['<link rel="stylesheet"', '  href="style.css" />'], "쓰는 방법", "한 파일로 모든 페이지를 꾸밀 수 있어요", GR, "오늘 배워요"),
        ("style 태그", "head 안에 직접", ["<style>", "  h1 { color: tomato; }", "</style>"], "이름만 봐요", "페이지 하나에만 먹어요", GRAY, "이름만"),
        ("style 속성", "태그 하나에 직접", ['<h1 style="color: tomato;">'], "이름만 봐요", "그 태그에만 먹고 규칙을 찾기 어려워요", GRAY, "이름만")]
for k, (nm, sub, code_, _, why_, c, badge) in enumerate(WAYS):
    x = 96 + k * 584
    lines = code_
    h = 54 + 36 + len(lines) * 26 * 1.5
    ed = Ed(x, 220, 556, [l for l in lines], fname="index.html", fs=26, tid=f"ed-w{k}", lh=1.5, folder="", nums=[1 + i for i in range(len(lines))])
    ed.attrs = rise(1 + k)
    o.append(ed.html())
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{x}px;top:540px;width:556px;display:flex;flex-direction:column;gap:12px;word-break:keep-all">'
             + p(f"font-size:40px;font-weight:900;color:{c}", e(nm)) + p(f"font-size:28px;font-weight:700;color:{INK}", e(sub)) + p(f"font-size:28px;line-height:1.5;color:{SUB}", e(why_))
             + p(f"font-size:26px;font-weight:700;color:#FFFFFF;background:{c};border-radius:10px;padding:4px 18px;align-self:flex-start;margin-top:10px", e(badge)) + '</div>')
o.append(caption("파일로 쓰면 규칙이 한곳에 모여요. 페이지가 늘어도 link 한 줄이면 돼요.", 960, 4))
W("ways", o, "CSS를 붙이는 방법은 세 가지예요. 첫째는 오늘 쓰는 방법이에요. 파일을 따로 만들고 link로 이어요. 둘째는 head 안에 style 태그를 두고 거기에 직접 쓰는 방법이에요. 셋째는 태그 하나에 style 속성으로 쓰는 방법이에요. 둘째와 셋째는 그 페이지, 그 태그에만 먹어서 페이지가 늘면 같은 규칙을 계속 복사해야 해요. 그래서 수업에서는 파일로 써요. 다른 사람의 코드를 읽다가 마주쳐도 놀라지 않게 이름만 알아 두세요.")

# ---------- part 3: selectors ----------
def htok(key, kind, text, sty=""):
    return tok(key, f'<span style="color:{SY[kind]}">{e(text)}</span>', sty)


NP = len(B["ptag"]["p"])
o = [sec("sel-tag")] + head("선택자", "태그 선택자: p라고 쓰면 페이지의 모든 p가 바뀌어요", K3)
ed = Ed(96, 196, 640, ["p {", "  color: teal;", "}"], fname="style.css", fs=34, tid="ed-sel1", lang="css", nums=[1, 2, 3])
o.append(ed.html())
o.append(f'<p{COUNT(1)} id="np" style="position:absolute;left:96px;top:{ed.top + ed.h + 50}px;font-size:140px;font-weight:900;line-height:1;color:{TEAL}">{NP}개</p>')
o.append(note(96, ed.top + ed.h + 220, 640, "페이지의 p 일곱 개가 모두 청록색이 됐어요.", INK, 30, fade(1)))
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:760px;width:640px;display:flex;flex-direction:row;flex-wrap:wrap;gap:14px">'
         + "".join(chip(t_, SELC["tag"], "#E5ECFA", 30) for t_ in ["h1", "h2", "p", "li", "a", "table"]) + '</div>')
o.append(note(96, 840, 640, "HTML 태그 이름을 그대로 적어요.", SUB, 28, fade(2)))
br = Br(800, 196, 1024, 724, "ptag", y0=60, tid="br-sel1", cw=900)
o.append(br.html())
for k, bx_ in enumerate(B["ptag"]["p"]):
    if 60 < bx_[1] < 60 + (724 - BR_BAR) / br.s - 30:
        x_, y_, w_, h_ = br.box(bx_, 0)
        o.append(obox(x_ - 4, y_ - 4, 520, h_ + 8, TEAL, rise(1) + DELAY(k * 100), 4, dash=True))
o.append(caption("태그 이름 하나로 같은 태그를 한꺼번에 골라요.", 975, 3))
W("sel-tag", o, "첫 번째 선택자는 태그 이름이에요. p 중괄호 안에 color teal이라고 쓰면 페이지의 모든 p가 한꺼번에 청록색이 돼요. 이 프로필에는 p가 일곱 개 있어요. 인사말, 소개, 공부 일기 글, 연락처 두 줄, 요즘 듣는 노래, 맨 아래 저작권 줄이에요. 일곱 개가 한 번에 바뀌었어요. 장점이기도 하고 단점이기도 해요. 일부만 바꾸고 싶을 때는 다음 장의 class가 필요해요. h1, h2, li, a, table 같은 HTML 태그 이름을 그대로 쓸 수 있어요." + REAL, ("p3", "선택자"))

CB = B["cafe-tag"]
o = [sec("why-class")] + head("선택자", "태그로는 가격만 고를 수 없어요. 직접 지은 이름이 필요해요", K3)
br = Br(96, 196, 700, 724, "cafe-tag", url="127.0.0.1:3000/index.html", tid="br-wc", title="카페 하루", cw=520, y0=150)
o.append(br.html())
pb = CB["p"][0]
x_, y_, w_, h_ = br.box(pb, 0)
o.append(ring(1, x_ + 4, y_ - 2, 330 * br.s, h_ * br.s * 1.0 + 4, RED, 5))
CHT_A = htok("o", "tag", "<p>") + htok("n", "text", "4500원") + htok("r", "text", " 우유를 듬뿍 넣었어요.") + htok("c", "tag", "</p>")
CHT_B = htok("o", "tag", "<p>") + htok("sp", "tag", '<span class="price">') + htok("n", "text", "4500원") + htok("se", "tag", "</span>") + htok("r", "text", " 우유를 듬뿍 넣었어요.") + htok("c", "tag", "</p>")
def hcode(inner, attrs, tid, h):
    return edbox(840, 196, 984, h, inner, attrs, tid, "index.html", "cafe-site", fs=26)
o.append(hcode(CHT_A, MORPH_FROM(), "ed-wca", 170))
o.append(hcode(CHT_B, MORPH(2, "ed-wca"), "ed-wcb", 170))
o.append(f'<div{rise(1)} style="position:absolute;left:840px;top:420px;width:984px;display:flex;flex-direction:column;gap:22px;word-break:keep-all">'
         + p(f"font-size:32px;font-weight:700;color:{RED}", "p 규칙은 설명 글까지 한 문장을 통째로 칠해요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "가격 4500원만 칠하고 싶은데, 태그 이름만으로는 그 부분만 가리킬 수 없어요.") + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:840px;top:620px;width:984px;display:flex;flex-direction:column;gap:22px;word-break:keep-all">'
         + p(f"font-size:32px;font-weight:700;color:{OR}", "가격만 span으로 감싸고 class라는 속성으로 이름을 붙여요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "이름은 내가 짓고, 영어 소문자로 써요. price, menu-name처럼요.") + '</div>')
o.append(caption("59에서 미뤄 둔 class를 오늘 처음 써요.", 975, 3))
W("why-class", o, "카페 하루 페이지예요. p 규칙으로 글자 색을 바꿨더니 가격 뒤의 설명까지 한 문장이 통째로 같은 색이 됐어요. 가격 4500원만 눈에 띄게 하고 싶은데 태그 이름으로는 그 부분만 고를 수 없어요. 이럴 때 가격만 span으로 감싸고 class라는 속성으로 이름을 붙여요. 59에서 class는 다음 챕터 CSS에서 쓴다고 미뤄 뒀어요. 오늘이 그 순서예요. 이름은 내가 짓고 영어 소문자로 써요. 가격은 price, 메뉴 이름은 menu-name처럼 뜻이 보이게 지어요. 코드는 클릭하면 두 번째 모양으로 바뀌어요." + REAL)

# class selector, both ends paired by color
CLS = SELC["class"]
o = [sec("sel-class")] + head("선택자", "class 선택자: HTML의 class 이름 앞에 점(.)을 붙여요", K3)
HT = ["<h1>김하늘</h1>", '<p class="hello">안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>']
ed1 = Ed(96, 196, 940, HT, fname="index.html", fs=24, tid="ed-c1", nums=[17, 18], lh=1.5, folder="profile")
o.append(ed1.html())
ed2 = Ed(1080, 196, 744, [".hello {", "  color: tomato;", "}"], fname="style.css", fs=34, tid="ed-c2", lang="css", nums=[1, 2, 3])
o.append(ed2.html())
tx1 = ed1.cx(1, '<p class="')
o.append(tint_x(1, tx1, ed1.ly(1) + 3, tw("hello", 24), 24 * 1.5 - 6, CLS, 0.38))
o.append(tint_x(1, ed2.cx(0, ""), ed2.ly(0) + 4, tw(".hello", 34), 34 * 1.5 - 8, CLS, 0.38))
br = Br(96, 470, 1000, 450, "hello", y0=80, tid="br-c")
o.append(br.html())
hb = B["hello"]["hello"][0]
x_, y_, w_, h_ = br.box(hb, 0)
o.append(pulse(2, "br-c"))
o.append(obox(x_ - 4, y_ - 4, 420 * br.s, h_ * br.s + 8, CLS, rise(2), 4, dash=True))
o.append(f'<div{rise(3)} style="position:absolute;left:1140px;top:500px;width:684px;display:flex;flex-direction:column;gap:26px;word-break:keep-all">'
         + p(f"font-size:34px;font-weight:700;color:{CLS}", "점(.) = 이 이름은 class예요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "같은 class를 여러 태그에 붙일 수 있어요. 한 번 쓰면 전부 바뀌어요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "점을 빼면 hello라는 태그를 찾아요. 그런 태그는 없으니 아무 일도 안 일어나요.") + '</div>')
o.append(caption("HTML의 class=\"hello\"와 CSS의 .hello가 짝이에요.", 975, 3))
W("sel-class", o, "class 선택자예요. HTML 태그에 class 속성으로 hello라는 이름을 붙였어요. CSS에서는 그 이름 앞에 점을 붙여서 .hello라고 써요. 주황색 두 곳이 짝이에요. 점은 이 이름이 class라는 표시예요. 같은 class를 여러 태그에 붙이면 한 번에 다 바뀌고, 하나만 붙이면 그 태그만 바뀌어요. 점을 빼고 hello라고만 쓰면 hello라는 이름의 태그를 찾아요. 그런 태그는 없으니 오류도 없이 아무 일도 안 일어나요. 이건 오류 장에서 봐요." + REAL)

# id selector
IDC = SELC["id"]
o = [sec("sel-id")] + head("선택자", "id 선택자: 하나뿐인 id 이름 앞에는 샵(#)을 붙여요", K3)
HT2 = ['<a href="index.html#contact">연락처</a>', '<h2 id="contact">연락처</h2>']
ed1 = Ed(96, 196, 940, HT2, fname="index.html", fs=24, tid="ed-i1", nums=[10, 66], lh=1.5, folder="profile")
o.append(ed1.html())
ed2 = Ed(1080, 196, 744, ["#contact {", "  color: tomato;", "}"], fname="style.css", fs=34, tid="ed-i2", lang="css", nums=[1, 2, 3])
o.append(ed2.html())
tx1 = ed1.cx(1, '<h2 id="')
o.append(tint_x(1, tx1, ed1.ly(1) + 3, tw("contact", 24), 24 * 1.5 - 6, IDC, 0.38))
o.append(tint_x(1, ed2.cx(0, ""), ed2.ly(0) + 4, tw("#contact", 34), 34 * 1.5 - 8, IDC, 0.38))
br = Br(96, 470, 1000, 450, "contact", y0=985, tid="br-i")
o.append(br.html())
hb = B["contact"]["contact"][0]
x_, y_, w_, h_ = br.box(hb, 0)
o.append(obox(x_ - 4, y_ - 4, 120 * br.s, h_ * br.s + 8, IDC, rise(2), 4, dash=True))
o.append(f'<div{rise(3)} style="position:absolute;left:1140px;top:500px;width:684px;display:flex;flex-direction:column;gap:26px;word-break:keep-all">'
         + p(f"font-size:34px;font-weight:700;color:{IDC}", "샵(#) = 이 이름은 id예요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "id는 한 페이지에 하나뿐이에요. 56에서 연락처 링크가 이동하던 바로 그 이름이에요.")
         + p(f"font-size:30px;line-height:1.5;color:{INK}", "여러 곳에 칠하려면 id 말고 class를 써요.") + '</div>')
o.append(caption("id는 하나뿐인 칸을 콕 집어 고를 때 써요.", 975, 3))
W("sel-id", o, "id 선택자예요. 56에서 연락처 링크가 index.html샵contact로 이동했어요. 그때 이동한 자리가 id가 contact인 h2예요. 이 id를 CSS에서는 샵을 붙여 샵contact라고 써요. 마젠타색 두 곳이 짝이에요. 59에서 id는 한 페이지에 하나뿐이라고 했어요. 그래서 하나만 콕 집어 고를 때 써요. 여러 곳에 같은 모양을 주려면 class를 써요. 화면에서 연락처 제목만 토마토색으로 바뀐 걸 볼 수 있어요." + REAL)

# grouping and inside
o = [sec("sel-group")] + head("선택자", "묶어서 고르기와 안쪽 고르기", K3)
for k, (ttl, lines, shot, y0_, od, c) in enumerate([("쉼표(,)로 묶어요", ["h1,", "h2 {", "  color: #2459c9;", "}"], "group", 90, 1, BL), ("띄어쓰기로 안쪽만 골라요", ["nav a {", "  color: tomato;", "}"], "nav", 0, 2, OR)]):
    x = 96 + k * 900
    o.append(p(f"position:absolute;left:{x}px;top:196px;font-size:34px;font-weight:900;color:{c}", e(ttl), rise(od)))
    ed = Ed(x, 256, 828, lines, fname="style.css", fs=30, tid=f"ed-g{k}", attrs=rise(od), lang="css", nums=list(range(1, len(lines) + 1)))
    o.append(ed.html())
    br = Br(x, 256 + ed.h + 30, 828, 920 - (256 + ed.h + 30), shot, y0=y0_, tid=f"br-g{k}", attrs=rise(od), cw=450)
    o.append(br.html())
    if shot == "group":
        for bx_ in B[shot]["h1"] + B[shot]["h2"][:1]:
            x_, y_, w_, h_ = br.box(bx_, 0)
            if y_ < br.top + br.h - 20:
                o.append(obox(x_ - 4, y_ - 2, (140 if bx_ in B[shot]["h1"] else 80) * br.s, h_ * br.s + 4, BL, rise(od), 4, dash=True))
    else:
        bx_ = B[shot]["nava"][0]
        x_, y_, w_, h_ = br.box(bx_, 0)
        o.append(obox(x_ - 4, y_ - 3, 80 * br.s, 17 * 3 * br.s + 14, OR, rise(od), 4, dash=True))
o.append(caption("쉼표는 둘 다, 띄어쓰기는 안쪽만이에요.", 975, 3))
W("sel-group", o, "선택자를 조합하는 방법이 두 가지 있어요. 왼쪽은 쉼표예요. h1 쉼표 h2라고 쓰면 둘 다에 같은 규칙을 줘요. 화면에서 제목 김하늘과 소개 같은 h2가 함께 파란색이 됐어요. 오른쪽은 띄어쓰기예요. nav 띄어쓰기 a는 nav 안에 있는 a만 골라요. 연락처 칸의 이메일과 GitHub 링크는 nav 안에 있지 않아서 그대로예요. 쉼표는 이거 또 저거, 띄어쓰기는 이 안의 저거라고 읽으면 돼요." + REAL)

# comparison table of selectors
o = [sec("sel-table")] + head("선택자", "선택자 다섯 가지를 한눈에 봐요", K3)
ROWS = [("p", "태그 선택자", "<p>", "그 태그 전부", SELC["tag"]), (".hello", "class 선택자", 'class="hello"', "같은 class를 붙인 것 전부", SELC["class"]), ("#contact", "id 선택자", 'id="contact"', "딱 하나", SELC["id"]),
        ("h1, h2", "묶기", "<h1> <h2>", "쉼표로 이은 것 모두", GRAY), ("nav a", "안쪽 고르기", "<nav> 안의 <a>", "nav 안에 있는 a만", GRAY)]
o.append(f'<div style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:row;gap:30px;padding-bottom:10px;border-bottom:4px solid {INK}">'
         + "".join(p(f"width:{w}px;flex:none;font-size:26px;font-weight:900;color:{GRAY}", t_) for w, t_ in [(280, "CSS에 쓰는 모양"), (260, "이름"), (360, "HTML에서"), (700, "고르는 것")]) + '</div>')
for i, (code_, nm, ht, d, c) in enumerate(ROWS):
    od = 1 if i < 3 else 2
    o.append(f'<div{rise(od)}{DELAY((i % 3) * 120)} style="position:absolute;left:96px;top:{270 + i * 118}px;width:1728px;height:100px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:280px;flex:none;font-family:{MONO};font-size:38px;font-weight:700;color:{c}", e(code_))
             + p(f"width:260px;flex:none;font-size:32px;font-weight:700;color:{INK}", e(nm))
             + p(f"width:360px;flex:none;font-family:{MONO};font-size:28px;color:{SUB}", e(ht))
             + p(f"width:700px;font-size:32px;color:{INK}", e(d)) + '</div>')
o.append(caption("파란색은 태그, 주황색은 class, 마젠타는 id예요. 이 색은 오늘 내내 같아요.", 960, 3))
W("sel-table", o, "지금까지 본 선택자를 표로 모았어요. p는 그 태그 전부, 점 hello는 같은 class를 붙인 태그 전부, 샵 contact는 딱 하나예요. 쉼표로 이으면 둘 다 고르고, 띄어쓰기로 이으면 안쪽만 골라요. 오늘 슬라이드에서 태그 선택자는 파란색, class는 주황색, id는 마젠타색으로 쓰고 있어요. 쉬운 것부터 순서를 외우면 돼요. 태그 하나, class 여럿, id 하나예요.")

# ---------- part 4: text properties ----------
def drow(code_, demo, w_code=360, h=132, attrs="", cc=PROPC):
    return (f'<div{attrs} style="height:{h}px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
            + p(f"width:{w_code}px;flex:none;font-family:{MONO};font-size:26px;font-weight:700;color:{cc}", e(code_)) + f'<div style="flex:1">{demo}</div></div>')


def dtext(txt, style):
    return f'<p style="margin:0;font-family:{SANS};{style}">{e(txt)}</p>'


o = [sec("size-color")] + head("글자 꾸미기", "color는 글자 색, font-size는 글자 크기예요", K4)
rows1 = [("color: tomato;", dtext("안녕하세요", "font-size:44px;font-weight:700;color:tomato")), ("color: teal;", dtext("안녕하세요", "font-size:44px;font-weight:700;color:teal")), ("color: #2459c9;", dtext("안녕하세요", "font-size:44px;font-weight:700;color:#2459c9"))]
rows2 = [("font-size: 16px;", dtext("안녕하세요", "font-size:16px;font-weight:700")), ("font-size: 24px;", dtext("안녕하세요", "font-size:24px;font-weight:700")), ("font-size: 40px;", dtext("안녕하세요", "font-size:40px;font-weight:700"))]
for k, (rws, ttl, nt) in enumerate([(rows1, "color", "글자 색. 이름, #hex, rgb()로 써요"), (rows2, "font-size", "글자 크기. 숫자 뒤에 px를 붙여요")]):
    x = 96 + k * 884
    o.append(p(f"position:absolute;left:{x}px;top:200px;font-family:{MONO};font-size:44px;font-weight:700;color:{PROPC}", ttl, rise(1 + k)))
    o.append(p(f"position:absolute;left:{x}px;top:262px;width:844px;font-size:28px;color:{SUB}", e(nt), rise(1 + k)))
    o.append(f'<div{STAGGER(1 + k, 120)} style="position:absolute;left:{x}px;top:330px;width:844px;display:flex;flex-direction:column">' + "".join(drow(c_, d_, 340) for c_, d_ in rws) + '</div>')
o.append(note(96, 760, 1728, "px는 화면의 점 하나예요. 아무것도 안 정하면 브라우저는 보통 16px로 그려요. 크기만 키우고 싶으면 숫자만 바꿔요.", INK, 30, fade(3)))
o.append(caption("색과 크기만 바꿔도 글의 인상이 달라져요.", 960, 4))
W("size-color", o, "글자 꾸미기의 첫 두 속성이에요. color는 글자 색이에요. 이름으로도 쓰고, 샵과 숫자로도 쓰고, rgb로도 써요. 색 쓰는 법은 5파트에서 따로 봐요. font-size는 글자 크기예요. 숫자 뒤에 px를 붙여요. px는 화면의 점 하나예요. 아무것도 정하지 않으면 브라우저는 보통 16px로 그려요. 같은 안녕하세요가 16, 24, 40px로 달라지는 걸 보세요. 오른쪽 글자는 이 슬라이드를 그리는 브라우저가 실제로 그린 거예요. 단위는 오늘 px 하나만 써요.", ("p4", "글자 꾸미기"))

o = [sec("weight")] + head("글자 꾸미기", "font-weight는 굵기예요. 400은 보통, 700은 굵게예요", K4)
rows = [("font-weight: 400;", dtext("안녕하세요. 김하늘이에요.", "font-size:44px;font-weight:400")), ("font-weight: 700;", dtext("안녕하세요. 김하늘이에요.", "font-size:44px;font-weight:700")), ("font-weight: bold;", dtext("안녕하세요. 김하늘이에요.", "font-size:44px;font-weight:bold")),
        ("h1 { font-weight: 400; }", dtext("김하늘", "font-size:56px;font-weight:400"))]
o.append(f'<div{STAGGER(1, 140)} style="position:absolute;left:96px;top:220px;width:1728px;display:flex;flex-direction:column">' + "".join(drow(c_, d_, 520, 150) for c_, d_ in rows) + '</div>')
o.append(note(96, 840, 1728, "bold는 700과 같은 말이에요. 제목(h1)이 굵은 건 브라우저가 기본으로 700을 줬기 때문이에요. 굵기 숫자는 글꼴에 따라 구분되지 않을 때도 있어서 400과 700 둘만 써요.", INK, 30, fade(2)))
o.append(caption("굵게는 700, 보통은 400이에요.", 960, 3))
W("weight", o, "font-weight는 글자 굵기예요. 400은 보통, 700은 굵게예요. bold라고 써도 700과 같아요. 제목 h1이 굵은 건 55에서 본 것처럼 브라우저가 기본으로 700을 주기 때문이에요. 그 기본값을 바꾸려면 h1 규칙에 font-weight 400을 쓰면 돼요. 마지막 줄을 보세요. 굵은 글자가 보통 글자로 바뀌어요. 숫자는 100부터 900까지 있지만 글꼴에 따라 구분되지 않을 때가 많아서 400과 700 둘만 써요.")

o = [sec("family")] + head("글자 꾸미기", "font-family는 글꼴이에요. 왼쪽부터 찾아서 처음 있는 걸 써요", K4)
fam = [("font-family: serif;", "serif", "Haneul 안녕하세요"), ("font-family: sans-serif;", "sans-serif", "Haneul 안녕하세요"), ("font-family: monospace;", "monospace", "Haneul 안녕하세요")]
o.append(f'<div{STAGGER(1, 140)} style="position:absolute;left:96px;top:200px;width:860px;display:flex;flex-direction:column">'
         + "".join(drow(c_, f'<p style="margin:0;font-family:{ff};font-size:40px">{e(t_)}</p>', 400, 140, cc=PROPC).replace("font-size:26px", "font-size:24px") for c_, ff, t_ in fam) + '</div>')
o.append(note(96, 650, 860, "serif는 획 끝에 장식이 있는 글꼴, sans-serif는 없는 글꼴, monospace는 글자 폭이 모두 같은 글꼴이에요.", SUB, 26, fade(1)))
o.append(p(f"position:absolute;left:1000px;top:200px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.5;color:{INK};white-space:pre", f'font-family: <span style="color:{GR}">"Malgun Gothic"</span>,\n  <span style="color:{GR}">"Apple SD Gothic Neo"</span>,\n  <span style="color:{GR}">sans-serif</span>;', rise(2)))
FB = [("Windows", "Malgun Gothic", 0, "✓"), ("Mac", "Malgun Gothic", 1, "✕"), ("Mac", "Apple SD Gothic Neo", 1, "✓"), ("둘 다 없으면", "sans-serif", 2, "✓")]
FB = [("Windows 컴퓨터", [("Malgun Gothic", "✓")]), ("Mac", [("Malgun Gothic", "✕"), ("Apple SD Gothic Neo", "✓")]), ("둘 다 없는 컴퓨터", [("Malgun Gothic", "✕"), ("Apple SD Gothic Neo", "✕"), ("sans-serif", "✓")])]
for i, (pc, lst) in enumerate(FB):
    y = 440 + i * 130
    o.append(f'<div{rise(3 + i)} style="position:absolute;left:1000px;top:{y}px;width:824px;height:110px;border-top:2px solid {LINE};padding-top:14px;display:flex;flex-direction:column;gap:8px">'
             + p(f"font-size:28px;font-weight:700;color:{INK}", e(pc))
             + '<div style="display:flex;flex-direction:row;gap:18px;align-items:center">' + "".join(
                 f'<span style="font-family:{MONO};font-size:24px;font-weight:700;color:{GR if m == "✓" else RED};background:{GRBG if m == "✓" else "#F8E6E6"};border-radius:8px;padding:2px 12px">{m} {e(n)}</span>' for n, m in lst) + '</div></div>')
o.append(caption("목록은 대체 글꼴이에요. 앞 글꼴이 없는 컴퓨터를 위해 뒤에 더 적어 둬요.", 975, 6))
W("family", o, "font-family는 글꼴이에요. 왼쪽 세 줄은 글꼴 종류 이름 세 가지예요. serif는 획 끝에 장식이 있고, sans-serif는 없고, monospace는 글자 폭이 같아요. 오른쪽은 실제로 쓰는 모양이에요. 글꼴 이름을 쉼표로 여러 개 적어요. 브라우저는 왼쪽부터 찾아서 그 컴퓨터에 처음 있는 글꼴을 써요. Windows에는 맑은 고딕이 있고, Mac에는 없어서 두 번째 Apple SD Gothic Neo를 써요. 둘 다 없으면 마지막 sans-serif예요. 공백이 있는 글꼴 이름은 따옴표로 감싸요. 웹 폰트를 내려받아 쓰는 방법은 오늘 다루지 않아요." + FONTN.replace("나눔고딕으로 보여요", "나눔고딕 계열로 보여요"))

o = [sec("align-line")] + head("글자 꾸미기", "text-align은 줄 맞춤, line-height는 줄 간격이에요", K4)
txt_ = "터미널부터 시작해서 파이썬과 SQL을 배우고 있어요."
for k, al in enumerate(["left", "center", "right"]):
    x = 96 + k * 584
    o.append(p(f"position:absolute;left:{x}px;top:196px;font-family:{MONO};font-size:26px;font-weight:700;color:{PROPC}", f"text-align: {al};", rise(1)))
    o.append(sample(x, 246, 556, 190, f'<p style="margin:0;font-family:{SANS};font-size:28px;line-height:1.5;text-align:{al}">{e(txt_)}</p>', rise(1) + DELAY(k * 100)))
for k, lh in enumerate(["1.0", "1.7", "2.4"]):
    x = 96 + k * 584
    o.append(p(f"position:absolute;left:{x}px;top:490px;font-family:{MONO};font-size:26px;font-weight:700;color:{PROPC}", f"line-height: {lh};", rise(2)))
    o.append(sample(x, 540, 556, 380, f'<p style="margin:0;font-family:{SANS};font-size:26px;line-height:{lh}">{e(txt_ + " " + txt_)}</p>', rise(2) + DELAY(k * 100)))
o.append(caption("줄 간격은 단위 없는 숫자로 써요. 글자 크기의 몇 배인지예요.", 960, 3))
W("align-line", o, "위쪽은 text-align이에요. 줄을 어느 쪽에 맞출지 정해요. left, center, right 세 가지예요. 기본은 왼쪽이에요. 아래쪽은 line-height예요. 줄 사이 간격이에요. 숫자 뒤에 단위를 붙이지 않아요. 글자 크기의 몇 배인지를 뜻해요. 1.0이면 빽빽하고 1.7쯤이면 읽기 편해요. 2.4는 너무 떠서 줄이 흩어져 보여요. 오늘 프로필에는 body에 1.7을 줘요. 오른쪽 글자도 이 슬라이드를 그리는 브라우저가 실제로 그린 거예요.")

o = [sec("deco")] + head("글자 꾸미기", "text-decoration으로 밑줄을 없애요", K4)
rows = [("text-decoration: underline;", '<a style="font-family:%s;font-size:40px;color:#2459c9;text-decoration:underline">소개 보기</a>' % SANS), ("text-decoration: none;", '<a style="font-family:%s;font-size:40px;color:#2459c9;text-decoration:none">소개 보기</a>' % SANS),
        ("text-decoration: line-through;", '<a style="font-family:%s;font-size:40px;color:#2459c9;text-decoration:line-through">소개 보기</a>' % SANS)]
o.append(f'<div{STAGGER(1, 140)} style="position:absolute;left:96px;top:220px;width:820px;display:flex;flex-direction:column">' + "".join(drow(c_, d_, 400, 140).replace("font-size:26px", "font-size:22px") for c_, d_ in rows) + '</div>')
o.append(note(96, 680, 820, "링크(a)에는 브라우저가 밑줄을 기본으로 그려 줘요. 메뉴처럼 링크가 줄지어 있으면 밑줄을 빼는 경우가 많아요.", INK, 28, fade(2)))
br = Br(1000, 196, 824, 600, "x3", y0=0, tid="br-deco", cw=450)
o.append(br.html())
nb = B["x3"]["nava"]
ytop, ybot = min(b_[1] for b_ in nb), max(b_[1] + b_[3] for b_ in nb)
x_, y_, w_, h_ = br.box((nb[0][0] - 2, ytop - 2, 40, ybot - ytop + 4), 0)
o.append(obox(x_ - 4, y_ - 2, 40 * br.s + 8, h_ + 4, OR, rise(2), 4, dash=True))
o.append(tag(x_ + 130, y_ + h_ / 2, "nav a { text-decoration: none; }", OR, 2, 26, mono=True))
o.append(caption("밑줄이 없어도 색이 달라서 링크인 줄 알아요.", 960, 3))
W("deco", o, "text-decoration은 글자 장식이에요. underline은 밑줄, none은 없애기, line-through는 취소선이에요. 링크 a는 브라우저가 기본으로 밑줄을 그려요. 메뉴처럼 링크가 줄지어 있으면 밑줄을 빼는 경우가 많아요. 오른쪽 프로필에서 nav 안의 링크는 밑줄 없이 파란색으로 보여요. 오늘 최종 style.css에 들어 있는 규칙이에요." + REAL, ("p4b", "글자 꾸미기"))

# ---------- part 5: colors ----------
o = [sec("colors3")] + head("색", "같은 색을 세 가지 방법으로 쓸 수 있어요", K5)
CS3 = [("color: tomato;", "이름", "색 이름 140가지쯤을 영어로 쓸 수 있어요. 쉽지만 고를 수 있는 색이 한정돼요", 1), ("color: #ff6347;", "#16진수", "디자인 도구와 개발자 도구가 알려 주는 값을 그대로 복사해요", 2), ("color: rgb(255, 99, 71);", "rgb()", "빨강, 초록, 파랑을 0부터 255까지 숫자 셋으로 써요", 3)]
for i, (code_, nm, d, od) in enumerate(CS3):
    y = 210 + i * 220
    o.append(f'<div{rise(od)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:190px;display:flex;flex-direction:row;align-items:center;gap:40px;border-bottom:2px solid {LINE}">'
             + p(f"width:150px;flex:none;font-size:34px;font-weight:900;color:{K5}", e(nm))
             + p(f"width:760px;flex:none;font-family:{MONO};font-size:44px;font-weight:700;color:{INK}", e(code_))
             + f'<div style="width:220px;height:110px;flex:none;border-radius:16px;background:tomato"></div>'
             + p(f"flex:1;font-size:28px;line-height:1.5;color:{SUB};word-break:keep-all", e(d)) + '</div>')
o.append(caption("셋 다 똑같은 토마토색이에요. 어떤 방법을 써도 결과는 같아요.", 960, 4))
W("colors3", o, "색을 쓰는 방법은 세 가지예요. 첫째는 이름이에요. tomato, teal, gray처럼 영어 이름을 써요. 둘째는 샵과 여섯 글자 16진수예요. 샵 ff6347이 토마토색이에요. 셋째는 rgb예요. 빨강, 초록, 파랑을 0부터 255까지 숫자 셋으로 써요. 255, 99, 71이에요. 오른쪽 세 네모는 같은 색이에요. 결과가 똑같으니 편한 걸 쓰면 돼요. 보통 색 이름은 연습할 때, 16진수는 디자인 시안이나 개발자 도구에서 복사한 값을 쓸 때 많이 써요.")

R_, G_, B_ = 36, 89, 201
o = [sec("hex")] + head("색", "#2459c9는 빨강 24, 초록 59, 파랑 c9 세 쌍이에요", K5)
o.append(p(f"position:absolute;left:96px;top:210px;font-family:{MONO};font-size:130px;font-weight:700;line-height:1;color:{INK}", "#" + "".join(f'<span style="color:{c}">{h2}</span>' for h2, c in [("24", RED), ("59", GR), ("c9", BL)]), rise(1)))
for i, (nm, hx, val, c) in enumerate([("빨강", "24", R_, RED), ("초록", "59", G_, GR), ("파랑", "c9", B_, BL)]):
    y = 400 + i * 110
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:96px;top:{y}px;width:1100px;height:90px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + p(f"width:100px;flex:none;font-size:30px;font-weight:900;color:{c}", nm) + p(f"width:80px;flex:none;font-family:{MONO};font-size:34px;font-weight:700;color:{c}", hx)
             + f'<div style="width:640px;height:34px;flex:none;border-radius:17px;background:#E6E3DB"><div style="width:{640 * val / 255:.0f}px;height:34px;border-radius:17px;background:{c}"></div></div>'
             + f'<p{COUNT(2 + i)} style="width:90px;flex:none;font-family:{MONO};font-size:34px;font-weight:700;color:{c}">{val}</p></div>')
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:760px;width:1100px;display:flex;flex-direction:row;align-items:center;gap:30px">'
         + f'<div style="width:200px;height:90px;flex:none;border-radius:16px;background:#2459c9"></div>'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{INK}", f"rgb({R_}, {G_}, {B_})") + '</div>')
SW = [("#000000", "검정", "#000000"), ("#ffffff", "흰색", "#FFFFFF"), ("#ff0000", "빨강", "#FF0000"), ("#808080", "회색", "#808080")]
o.append(f'<div{STAGGER(5, 120)} style="position:absolute;left:1280px;top:230px;width:544px;display:flex;flex-direction:column;gap:22px">'
         + p(f"font-size:28px;font-weight:700;color:{GRAY}", "00은 없음, ff는 가장 진함")
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:22px"><div style="width:90px;height:60px;flex:none;border-radius:12px;background:{bg};border:2px solid #C9CED8"></div>'
                   + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK};width:220px", e(h_)) + p(f"font-size:28px;color:{SUB}", nm_) + '</div>' for h_, nm_, bg in SW) + '</div>')
o.append(caption("16진수 두 자리가 0부터 255까지의 숫자 하나예요. 계산 결과는 개발자 도구가 알려 줘요.", 960, 6))
W("hex", o, "16진수 색을 읽는 법이에요. 샵 뒤 여섯 글자를 두 글자씩 끊어요. 24는 빨강, 59는 초록, c9는 파랑이에요. 각 쌍은 0부터 255까지의 숫자 하나예요. 24는 36, 59는 89, c9는 201이에요. 그래서 rgb 36, 89, 201과 같은 색이에요. 이 숫자는 실제 브라우저가 계산한 값이에요. 00은 없음이고 ff는 가장 진해요. 모두 00이면 검정, 모두 ff면 흰색이에요. 16진수를 직접 계산할 일은 거의 없어요. 값을 복사해서 쓰면 돼요. 숫자가 올라가는 건 두 자리 수가 어떤 크기인지 보여 주려는 거예요. rgb 값은 브라우저의 계산값을 그대로 옮겼어요.")

HB = B["x3"]["header"][0]
o = [sec("bg")] + head("색", "background-color는 바탕색이에요. 글자색과 짝으로 골라요", K5)
br = Br(96, 196, 860, 724, "x3", y0=0, tid="br-bg")
o.append(br.html())
x_, y_, w_, h_ = br.box(HB, 0)
o.append(spot(1, x_, y_, w_, h_, pad=8, r=10, dim=0.35))
ed = Ed(1020, 196, 804, ["header {", "  background-color: #e5ecfa;", "}"], fname="style.css", fs=30, tid="ed-bg", lang="css", nums=[1, 2, 3])
o.append(ed.html())
o.append(spot_off(2))
for k, (bgc, fg, ttl, mk, cc) in enumerate([("#E5ECFA", "#1D2330", "읽기 좋아요", "✓", GR), ("#E5ECFA", "#C9D4EE", "안 읽혀요", "✕", RED)]):
    o.append(sample(1020 + k * 410, 520, 394, 190, f'<p style="margin:0;font-family:{SANS};font-size:34px;font-weight:700;color:{fg};text-align:center">김하늘</p>', rise(2) + DELAY(k * 120), bg=bgc, border=cc))
    o.append(p(f"position:absolute;left:{1020 + k * 410}px;top:726px;font-size:30px;font-weight:900;color:{cc}", f"{mk} {ttl}", rise(2) + DELAY(k * 120)))
o.append(note(1020, 790, 804, "바탕색을 정하면 글자색도 같이 봐요. 둘이 비슷하면 안 읽혀요.", INK, 28, fade(2)))
o.append(caption("바탕을 연하게, 글자를 진하게 두면 읽기 쉬워요.", 960, 3))
W("bg", o, "background-color는 바탕색이에요. header 규칙에 연한 파란색을 줬더니 맨 위 영역에 띠가 생겼어요. 이 띠는 header 상자가 차지한 자리예요. 여백을 줘서 띠를 두껍게 하는 방법은 다음 챕터 박스 모델에서 배워요. 바탕색을 고를 때는 글자색과 짝으로 봐야 해요. 연한 바탕에 진한 글자는 읽기 좋고, 연한 바탕에 연한 글자는 안 읽혀요. 색을 바꿨는데 글자가 사라졌다면 이 짝부터 의심해요." + REAL)

# DevTools color picker
H1S, H1E = rule_lines(PCSS, "h1")
HS, HE = rule_lines(PCSS, ".hello")
o = [sec("picker")] + head("색", "F12 개발자 도구에서 색을 눈으로 골라요", K5)
o.append(devtools(96, 196, 940, 520, [("h1", f"style.css:{H1S}", [("color", "#2459c9", ""), ("font-size", "44px", "")]), (".hello", f"style.css:{HS}", [("font-size", "22px", ""), ("font-weight", "700", ""), ("color", "#4a5262", "")])], tid="dt-pick", fs=28))
o.append(cursor(1, target="dt-pick-sw0"))
GRAD = "linear-gradient(to top,#000,rgba(0,0,0,0)),linear-gradient(to right,#fff,#2459c9)"
pk = (f'<div{rise(2)} style="position:absolute;left:1090px;top:196px;width:734px;height:520px;background:#FFFFFF;border:2px solid #C9CED8;border-radius:16px;box-shadow:0 14px 36px rgba(29,35,48,0.18);padding:26px;display:flex;flex-direction:column;gap:20px">'
      f'<div style="position:relative;height:250px;border-radius:10px;background:{GRAD}"><div style="position:absolute;left:520px;top:62px;width:30px;height:30px;border-radius:50%;border:4px solid #FFFFFF;box-shadow:0 0 0 2px #1D2330"></div></div>'
      f'<div style="height:22px;border-radius:11px;background:linear-gradient(to right,#f00,#ff0,#0f0,#0ff,#00f,#f0f,#f00);position:relative"><div style="position:absolute;left:400px;top:-4px;width:30px;height:30px;border-radius:50%;background:#2459c9;border:4px solid #FFFFFF;box-shadow:0 0 0 2px #1D2330"></div></div>'
      f'<div style="display:flex;flex-direction:row;align-items:center;gap:20px"><div style="width:70px;height:70px;border-radius:10px;background:#2459c9;border:2px solid #C9CED8"></div>'
      f'<p style="font-family:{MONO};font-size:34px;font-weight:700;color:{INK};border:2px solid #C9CED8;border-radius:8px;padding:6px 18px;margin:0">#2459C9</p><p style="font-size:24px;color:{GRAY};margin:0">HEX</p></div>'
      f'<p style="font-size:26px;color:{SUB};margin:0">네모 안을 눌러 보며 색을 골라요</p></div>')
o.append(pk)
STP = ["F12를 눌러 개발자 도구를 열어요 (Mac은 command+option+I)", "Elements에서 태그를 고르면 Styles에 규칙이 보여요", "색 네모를 누르면 색 고르개가 열려요", "마음에 드는 값을 style.css에 옮겨 적어요"]
o.append(f'<div{STAGGER(3, 160)} style="position:absolute;left:96px;top:750px;width:1728px;display:flex;flex-direction:row;gap:26px">'
         + "".join(f'<div style="flex:1;display:flex;flex-direction:row;gap:14px;align-items:flex-start">{num(i + 1, K5, 28)}' + p(f"font-size:24px;line-height:1.45;color:{INK};word-break:keep-all", e(s_)) + '</div>' for i, s_ in enumerate(STP)) + '</div>')
o.append(caption("고르개로 바꾼 값은 내 화면에서만 바뀌어요. 파일에는 직접 옮겨 적어야 해요.", 975, 4))
W("picker", o, "색을 숫자로 고르기 어려울 때는 개발자 도구를 써요. F12를 누르고 Elements에서 태그를 고르면 오른쪽 Styles에 그 태그에 붙은 규칙이 보여요. 색 값 옆의 작은 네모를 누르면 색 고르개가 열려요. 네모 안을 눌러 보며 마음에 드는 색을 고르면 위쪽 값이 같이 바뀌어요. 다만 이건 내 화면에서만 바뀌는 연습장이에요. 새로 고침하면 돌아와요. 마음에 드는 값을 style.css에 직접 옮겨 적어야 해요." + DRAWN, ("p5", "색"))

# ---------- part 6: who wins ----------
o = [sec("later")] + head("겹칠 때", "같은 선택자가 겹치면 뒤에 쓴 규칙이 이겨요", K6)
for k, (c1, c2, win) in enumerate([("tomato", "teal", "teal"), ("teal", "tomato", "tomato")]):
    x = 96 + k * 900
    lines = ["p {", f"  color: {c1};", "}", "p {", f"  color: {c2};", "}"]
    ed = Ed(x, 196, 828, lines, fname="style.css", fs=30, tid=f"ed-l{k}", lang="css", nums=list(range(1, 7)), lh=1.45, attrs=rise(1 + k))
    o.append(ed.html())
    x1 = ed.cx(1, "  ")
    o.append(f'<div{MARK(1 + k)} style="position:absolute;left:{x1:.0f}px;top:{ed.cy(1) - 2:.0f}px;width:{tw("color: " + c1 + ";", 30):.0f}px;height:5px;background:{RED}"></div>')
    o.append(tint_x(1 + k, ed.left + ed.gut + 4, ed.ly(4), ed.w - ed.gut - 12, 30 * 1.45, GR, 0.30))
    o.append(p(f"position:absolute;left:{x}px;top:{ed.top + ed.h + 30}px;font-size:28px;font-weight:700;color:{INK}", "결과", rise(1 + k)))
    o.append(sample(x, ed.top + ed.h + 80, 828, 180, f'<p style="margin:0;font-family:{SANS};font-size:56px;font-weight:700;color:{win}">안녕하세요. 김하늘이에요.</p>', rise(1 + k), pad=30))
    o.append(p(f"position:absolute;left:{x}px;top:{ed.top + ed.h + 290}px;width:828px;font-size:30px;font-weight:700;color:{win if win != 'teal' else TEAL}", f"결과: {win}. 아래에 쓴 규칙이 이겼어요.", rise(1 + k)))
o.append(caption("순서를 바꾸면 결과도 바뀌어요. 마지막에 쓴 규칙이 이겨요.", 960, 3))
W("later", o, "같은 선택자가 두 번 나오면 뒤에 쓴 규칙이 이겨요. 왼쪽은 tomato 다음에 teal을 썼고 결과는 teal이에요. 앞의 tomato 줄에 빨간 줄이 그어졌어요. 오른쪽은 순서만 바꿨어요. teal 다음에 tomato를 썼더니 결과는 tomato예요. 오른쪽 글자 색은 실제 브라우저가 계산한 값이에요. 앞의 규칙이 지워지는 건 아니에요. 이긴 규칙이 위에 덮어쓰는 거예요. 그래서 색이 바뀌지 않을 때는 파일 아래쪽에 같은 선택자가 또 있는지 찾아봐요." , ("p6", "겹칠 때"))

CLH = ["#hello {", "  color: #5a3bb8;", "}", "", ".hello {", "  color: tomato;", "}", "", "p {", "  color: teal;", "}"]
o = [sec("specificity")] + head("겹칠 때", "선택자 종류가 다르면 순서가 아니라 센 쪽이 이겨요", K6)
ed = Ed(96, 196, 780, CLH, fname="style.css", fs=30, tid="ed-sp", lang="css", nums=list(range(1, 12)), lh=1.45)
o.append(ed.html())
for ln, c in [(5, OR), (9, BL)]:
    x1 = ed.cx(ln, "  ")
    o.append(f'<div{MARK(2)} style="position:absolute;left:{x1:.0f}px;top:{ed.cy(ln) - 2:.0f}px;width:{tw("color: " + ("tomato" if ln == 5 else "teal") + ";", 30):.0f}px;height:5px;background:{RED}"></div>')
o.append(tint_x(2, ed.left + ed.gut + 4, ed.ly(0), ed.w - ed.gut - 12, 30 * 1.45 * 3, GR, 0.30))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 20}px;font-size:28px;color:{SUB}", '<span style="font-family:%s;font-weight:700">&lt;p id="hello" class="hello"&gt;</span> 하나에 규칙 셋이 다 해당돼요' % MONO, fade(1)))
LAD = [("#id", "아이디 선택자", MAG, 760, 1), ("class", ".이름 선택자", OR, 560, 2), ("태그", "p 같은 선택자", BL, 360, 3)]
o.append(p(f"position:absolute;left:960px;top:200px;font-size:28px;font-weight:700;color:{GRAY}", "센 순서", rise(1)))
for i, (nm, d, c, w_, rk) in enumerate(LAD):
    y = 260 + i * 128
    o.append(f'<div{rise(1)}{DELAY(i * 140)} style="position:absolute;left:960px;top:{y}px;width:{w_}px;height:100px;border-radius:14px;background:{c};display:flex;flex-direction:row;align-items:center;gap:22px;padding:0 28px">'
             + p(f"font-size:44px;font-weight:900;color:#FFFFFF;width:50px", str(rk)) + p(f"font-size:30px;font-weight:700;color:#FFFFFF", e(d)) + '</div>')
o.append(sample(960, 660, 864, 150, f'<p style="margin:0;font-family:{SANS};font-size:50px;font-weight:700;color:#5a3bb8">안녕하세요. 김하늘이에요.</p>', rise(2), pad=26, border=MAG))
o.append(p(f"position:absolute;left:960px;top:830px;font-size:28px;font-weight:700;color:{MAG}", "p를 맨 아래에 썼지만 #hello가 이겼어요", rise(2)))
o.append(caption("같은 종류면 뒤가 이기고, 종류가 다르면 id, class, 태그 순으로 세요.", 960, 3))
W("specificity", o, "이번에는 선택자 종류가 달라요. p 하나에 id도 있고 class도 있어요. 규칙 세 개가 모두 이 p에 해당돼요. 파일에서는 p 규칙을 맨 아래에 썼는데 이긴 건 id 규칙이에요. 순서보다 선택자의 세기가 먼저예요. 센 순서는 id, class, 태그예요. 같은 종류끼리일 때만 뒤에 쓴 게 이겨요. 이 순서는 오늘 쓴 색 세 가지를 떠올리면 외우기 쉬워요. 점수를 계산하는 방법은 오늘 다루지 않아요. 센 선택자를 많이 쓰면 나중에 고치기 어려워서 보통은 class를 써요." + " 오른쪽 글자 색은 실제 브라우저가 계산한 값이에요.")

o = [sec("inherit")] + head("겹칠 때", "body에 정한 글꼴과 색은 안쪽 태그가 물려받아요", K6)
def tnode(x, y, w, name, kind="box", order=None, sub=""):
    inner = p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{INK};margin:0", e(name))
    if kind == "leaf":
        inner += f'<span{MARK(2) if name != "a" else ""} style="font-family:serif;font-size:26px;font-weight:700;color:{PUR if name != "a" else "#0000EE"}">김하늘</span>'
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{110 if kind == "leaf" else 100}px;border:3px solid {LINE if name != "body" else GR};border-radius:14px;background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px">{inner}</div>')
o.append(tnode(330, 200, 340, "body"))
o.append(p(f"position:absolute;left:700px;top:232px;width:360px;font-family:{MONO};font-size:22px;line-height:1.5;color:{GR};white-space:pre", "font-family: serif;\ncolor: #5a3bb8;", rise(1)))
o.append(tnode(110, 400, 300, "header"))
o.append(tnode(590, 400, 300, "main"))
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><g fill="none" stroke="#C9CED8" stroke-width="3">'
         + "".join(f'<path d="M{a},{b} C{a},{(b + d) // 2} {c},{(b + d) // 2} {c},{d}"/>' for a, b, c, d in [(500, 300, 260, 400), (500, 300, 740, 400), (260, 500, 190, 590), (260, 500, 350, 590), (740, 500, 660, 590), (740, 500, 820, 590)]) + '</g></svg>')
for x, nm in [(100, "h1"), (270, "p"), (590, "p"), (750, "a")]:
    o.append(tnode(x, 590, 150, nm, "leaf"))
o.append(p(f"position:absolute;left:100px;top:735px;width:600px;font-size:28px;line-height:1.45;color:{SUB};word-break:keep-all", "자식 태그에 아무 규칙도 없어도 body 값이 내려와요.", fade(2)))
o.append(p(f"position:absolute;left:730px;top:710px;width:230px;font-size:26px;font-weight:700;line-height:1.4;color:#0000EE;word-break:keep-all", "a만 안 바뀌어요", fade(2)))
INH = ["color", "font-family", "font-size", "font-weight", "line-height", "text-align"]
o.append(f'<div{STAGGER(3, 90)} style="position:absolute;left:1060px;top:200px;width:764px;display:flex;flex-direction:column;gap:16px">'
         + p(f"font-size:30px;font-weight:900;color:{GR}", "물려받는 속성")
         + '<div style="display:flex;flex-direction:row;flex-wrap:wrap;gap:14px">' + "".join(chip(t_, GR, GRBG, 28) for t_ in INH) + '</div>'
         + p(f"font-size:30px;font-weight:900;color:{RED};margin-top:20px", "안 물려받는 속성")
         + '<div style="display:flex;flex-direction:row;flex-wrap:wrap;gap:14px">' + chip("background-color", RED, "#F8E6E6", 28) + '</div>'
         + p(f"font-size:28px;line-height:1.5;color:{INK};margin-top:20px;word-break:keep-all", "글자 모양은 내려가고, 바탕색은 안 내려가요.")
         + p(f"font-size:28px;line-height:1.5;color:{INK};word-break:keep-all", "링크 a의 파란색은 브라우저가 a에 직접 정해 둔 값이라 body 색을 안 따라가요. 바꾸려면 nav a처럼 a에 직접 규칙을 줘요.") + '</div>')
o.append(caption("안쪽 태그가 직접 정하면 안쪽 규칙이 이겨요.", 960, 4))
W("inherit", o, "마지막 규칙은 물려받기예요. body 규칙에 글꼴과 색을 정하면 header, main, 그리고 그 안의 h1, p까지 모두 같은 글꼴과 색이 돼요. 자식에게 아무 규칙이 없어도 부모 값이 내려와요. 그래서 body에 글꼴을 한 번만 정하면 페이지 전체가 바뀌어요. 글자 색, 글꼴, 크기, 굵기, 줄 간격, 줄 맞춤이 물려받는 속성이에요. 바탕색은 안 내려가요. 예외도 있어요. 링크 a는 브라우저가 파란색을 직접 정해 둬서 body 색을 따라가지 않아요. 아래 숫자는 실제 브라우저가 계산한 값이에요. a만 rgb 0, 0, 238 파란색이고 나머지는 모두 body의 보라색이에요." + REAL.replace(" 브라우저 화면은 실제 Chromium으로 연 캡처예요.", ""))

# ---------- part 7: mistakes ----------
def demolog(cmd_part):
    t = open(os.path.join(HERE, "demo.log")).read()
    m = re.search(r"\$ [^\n]*" + re.escape(cmd_part) + r"[^\n]*\n(.*?)(?=\n\n\$ |\Z)", t, re.S)
    return m.group(1).strip("\n").split("\n")


o = [sec("e-semicolon")] + head("오류와 함정", "세미콜론이 빠지면 그 줄과 다음 줄이 같이 무시돼요", K7)
ES = ["h1 {", "  color: tomato", "  font-size: 60px;", "  font-weight: 400;", "}"]
ed = Ed(96, 196, 860, ES, fname="style.css", fs=32, tid="ed-es", lang="css", nums=[1, 2, 3, 4, 5], lh=1.5)
o.append(ed.html())
o.append(underline(1, ed.cx(1, "  color: ") + 4, ed.cx(1, "  color: tomato") + 30, ed.ly(1) + 32 * 1.5 - 2, RED, 6))
o.append(tag(ed.cx(1, "  color: tomato") + 44, ed.cy(1), "; 가 없어요", RED, 1, 30))
br = Br(1000, 196, 824, 724, "e-semicolon", y0=60, tid="br-es")
o.append(br.html())
for i, (ok, t_) in enumerate([(False, "color 줄은 안 먹어요"), (False, "font-size 줄도 안 먹어요"), (True, "font-weight 줄만 먹어서 제목이 가늘어졌어요")]):
    c = GR if ok else RED
    o.append(f'<div{rise(2)}{DELAY(i * 100)} style="position:absolute;left:96px;top:{ed.top + ed.h + 44 + i * 64}px;width:860px;display:flex;flex-direction:row;align-items:center;gap:16px">'
             + p(f"font-size:30px;font-weight:900;color:{c}", "✓" if ok else "✕") + p(f"font-size:28px;color:{INK}", e(t_)) + '</div>')
pl = [l.replace("tools/samples/css/e-semicolon.css", "style.css") for l in demolog("prettier tools/samples/css/e-semicolon.css")[:2]]
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 260}px;width:860px;font-family:{MONO};font-size:18px;line-height:1.5;color:#E6E6E6;background:#1F1F1F;border-radius:14px;padding:18px 24px;white-space:pre", e("저장할 때 Prettier가 알려 줘요\n" + "\n".join(pl)), rise(3)))
o.append(caption("저장해도 줄이 안 정리되면 줄 끝의 세미콜론부터 찾아봐요.", 975, 4))
W("e-semicolon", o, "첫 번째 함정은 세미콜론이에요. 두 번째 줄 끝에 세미콜론이 없어요. 오류 메시지는 화면에 안 나와요. 브라우저는 color 콜론 tomato font-size 콜론 60px을 한 줄로 읽어요. 그건 올바른 값이 아니라서 그 줄을 통째로 버려요. 그래서 color도 font-size도 안 먹고, 세 번째 줄 font-weight만 먹어요. 그래서 제목이 가늘어졌어요. 단서는 저장할 때 나와요. Prettier가 Missed semicolon이라는 오류를 내고 줄을 정리하지 않아요. 저장했는데 모양이 안 바뀌면 이 오류부터 의심해요." + REAL + " Prettier 메시지는 실제로 실행한 결과예요.", ("p7", "오류와 함정"))

o = [sec("e-dot")] + head("오류와 함정", "점이 빠지거나 class 이름이 틀리면 아무 일도 안 일어나요", K7)
for k, (ttl, ht, css, shot, bad) in enumerate([("점이 빠졌어요", '<p class="hello">안녕하세요.</p>', ["hello {", "  color: tomato;", "}"], "e-dot", "css"), ("class 이름이 틀렸어요", '<p class="helo">안녕하세요.</p>', [".hello {", "  color: tomato;", "}"], "e-class", "html")]):
    x = 96 + k * 900
    o.append(p(f"position:absolute;left:{x}px;top:196px;font-size:32px;font-weight:900;color:{RED}", ttl, rise(1 + k)))
    e1 = Ed(x, 250, 828, [ht], fname="index.html", fs=26, tid=f"ed-d{k}a", nums=[18], attrs=rise(1 + k))
    o.append(e1.html())
    e2 = Ed(x, 250 + e1.h + 16, 828, css, fname="style.css", fs=28, tid=f"ed-d{k}b", lang="css", nums=[1, 2, 3], attrs=rise(1 + k))
    o.append(e2.html())
    if bad == "css":
        o.append(tint_x(1 + k, e2.cx(0, ""), e2.ly(0) + 4, tw("hello", 28), 28 * 1.5 - 8, RED, 0.40))
        o.append(tag(e2.cx(0, "hello {") + 24, e2.cy(0), "앞에 . 이 없어요", RED, 1 + k, 26))
    else:
        o.append(tint_x(1 + k, e1.cx(0, '<p class="'), e1.ly(0) + 3, tw("helo", 26), 26 * 1.5 - 6, RED, 0.40))
        o.append(tag(e1.cx(0, '<p class="helo">안녕하세요.</p>') + 24, e1.cy(0), "hello가 아니에요", RED, 1 + k, 26))
    top = 250 + e1.h + 16 + e2.h + 24
    o.append(Br(x, top, 828, 920 - top, shot, y0=80, tid=f"br-d{k}", attrs=rise(1 + k)).html())
o.append(caption("오류 메시지가 없어요. 화면이 그대로면 이름을 나란히 놓고 비교해요.", 975, 3))
W("e-dot", o, "두 번째 함정은 이름이에요. 왼쪽은 class 규칙인데 점을 빼먹었어요. 점이 없으면 hello라는 이름의 태그를 찾아요. 그런 태그는 없으니 아무 일도 안 일어나요. 오른쪽은 반대예요. CSS는 맞는데 HTML의 class 이름이 hello가 아니라 helo예요. 철자 하나 차이로 짝이 안 맞아요. 두 경우 모두 오류 메시지가 없고 화면은 그대로예요. 그때는 HTML의 class 이름과 CSS의 선택자를 나란히 놓고 글자 하나하나 비교해요. 속성 이름 오타도 마찬가지예요. colour라고 써도 오류 없이 그냥 무시돼요." + REAL)

o = [sec("e-404")] + head("오류와 함정", "화면에 CSS가 하나도 안 먹으면 F12에서 404를 찾아요", K7)
ed = Ed(96, 196, 1100, ['<link rel="stylesheet" href="sytle.css" />'], fname="index.html", fs=30, tid="ed-404", nums=[6])
o.append(ed.html())
o.append(underline(1, ed.cx(0, '<link rel="stylesheet" href="') + 2, ed.cx(0, '<link rel="stylesheet" href="sytle.css') + 2, ed.ly(0) + 30 * 1.5 - 2, RED, 6))
o.append(note(1240, 200, 584, "파일 이름은 style.css인데 href에는 sytle.css라고 적었어요. 56에서 본 404와 같은 번호예요.", INK, 28, rise(1)))
o.append(Br(96, 380, 760, 540, "e-404", tid="br-404", cw=900).html())
# a drawn Console and Network panel with the real message
panel = (f'<div id="dt-404" style="position:absolute;left:900px;top:380px;width:924px;height:540px;background:#FFFFFF;border:2px solid #C9CED8;border-radius:14px;overflow:hidden;font-family:{MONO};font-size:22px">'
         f'<div style="height:52px;background:#F1F3F4;border-bottom:2px solid #D3D7DE;display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 22px;font-family:{SANS};font-size:21px;color:#5F6368"><span>Elements</span><span style="color:#1A73E8;font-weight:700;border-bottom:4px solid #1A73E8;padding:12px 0">Console</span><span style="color:#1A73E8;font-weight:700;border-bottom:4px solid #1A73E8;padding:12px 0;display:none"></span><span>Network</span></div>'
         f'<div id="dt-404-msg" style="background:#FCEBEB;border-bottom:2px solid #F3C6C6;padding:16px 22px;line-height:1.45;color:#C5221F"><span style="font-weight:900">✕</span> Failed to load resource: the server responded with a status of 404 (Not Found)</div>'
         f'<div style="padding:22px;font-family:{SANS};font-size:22px;font-weight:700;color:#5F6368;border-bottom:2px solid #E1E3E6">Network</div>'
         + "".join(f'<div style="display:flex;flex-direction:row;padding:12px 22px;gap:20px;border-bottom:2px solid #F1F3F4;{"background:#FCEBEB;color:#C5221F;font-weight:900;" if st == "404" else "color:#202124;"}"><span style="width:300px">{nm}</span><span style="width:90px">{st}</span><span>{ty}</span></div>'
                    for nm, st, ty in [("index.html", "200", "document"), ("sytle.css", "404", "stylesheet"), ("me.png", "200", "png")]) + '</div>')
o.append(panel)
o.append(zoom(2, 900, 432, 924, 76, pad=30, max_scale=2.2))
o.append(zoom_off(3))
o.append(caption("404 Not Found: 파일을 못 찾았어요. 이름과 위치를 맞추면 돼요.", 975, 4))
W("e-404", o, "세 번째는 가장 큰 함정이에요. link의 파일 이름이 틀렸어요. 파일은 style.css인데 href에는 sytle.css라고 적었어요. 브라우저는 파일을 못 찾고 CSS 없이 HTML만 그려요. 화면 어디에도 오류가 안 나와서 CSS가 하나도 안 먹은 것처럼 보여요. 이럴 때 F12를 열어요. Console에 404 Not Found 메시지가 나오고, Network에서는 sytle.css 줄만 빨갛게 404예요. 56에서 이미지 경로가 틀렸을 때 본 그 404와 같은 번호예요. 이름을 고치면 바로 해결돼요. 화면 속 메시지는 실제로 브라우저가 낸 글이에요." + REAL + " 개발자 도구 모양은 그림으로 그렸어요.")

o = [sec("trouble")] + head("정리", "막히면 증상부터 맞춰 보세요", K7)
TBL = [("저장했는데 줄이 안 바뀌어요", "세미콜론이나 중괄호가 빠졌어요", "Prettier 오류의 줄 번호로 가서 ; 붙이기"),
       ("화면이 하나도 안 바뀌어요", "link의 파일 이름이 틀렸거나 저장 전이에요", "F12 Console의 404 확인, 탭의 ● 확인"),
       ("규칙 하나만 안 먹어요", "점 빠짐, class 이름 오타, 속성 이름 오타", "HTML의 class와 CSS 선택자를 나란히 비교"),
       ("색을 바꿨는데 그대로예요", "더 센 규칙이나 뒤의 규칙이 덮어썼어요", "F12 Styles에서 줄 그어진 규칙 찾기"),
       ("글자가 안 보여요", "글자색과 바탕색이 비슷해요", "color와 background-color를 짝으로 보기")]
o.append(f'<div style="position:absolute;left:96px;top:196px;width:1728px;display:flex;flex-direction:row;gap:30px;padding-bottom:10px;border-bottom:4px solid {INK}">'
         + "".join(p(f"width:{w}px;flex:none;font-size:26px;font-weight:900;color:{GRAY}", t_) for w, t_ in [(520, "증상"), (620, "원인"), (500, "고치기")]) + '</div>')
for i, (a, b_, c_) in enumerate(TBL):
    o.append(f'<div{rise(1 + i // 3)}{DELAY((i % 3) * 120)} style="position:absolute;left:96px;top:{262 + i * 132}px;width:1728px;height:116px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:520px;flex:none;font-size:30px;font-weight:700;color:{RED};word-break:keep-all", e(a)) + p(f"width:620px;flex:none;font-size:28px;line-height:1.4;color:{INK};word-break:keep-all", e(b_)) + p(f"width:500px;font-size:28px;line-height:1.4;color:{GR};word-break:keep-all", e(c_)) + '</div>')
o.append(caption("CSS 오류는 소리 없이 와요. 저장 표시, 404, Prettier 메시지 세 곳을 먼저 봐요.", 960, 3))
W("trouble", o, "CSS는 틀려도 화면에 오류가 나오지 않아요. 그래서 증상부터 맞춰 보는 게 빨라요. 저장했는데 줄이 안 바뀌면 문법 오류예요. 화면이 하나도 안 바뀌면 link 파일 이름이나 저장 여부를 봐요. 규칙 하나만 안 먹으면 이름 오타예요. 색이 안 바뀌면 더 센 규칙이 덮어썼는지 F12에서 확인해요. 글자가 안 보이면 글자색과 바탕색이 비슷한 거예요.", ("trouble", "정리"))

# ---------- part 8: real situations ----------
o = [sec("x-profile")] + head("실제 상황", "과제 1: 프로필 페이지를 style.css 하나로 꾸며요", K6)
CW2, CH2 = 860, 724
o.append(compare("cmp2", 96, 196, CW2, CH2, cmp_side("none", 0, CW2, CH2), cmp_side("x3", 0, CW2, CH2), 14))
XR = [("body", "글꼴, 글자색, 줄 간격 1.7", SELC["tag"]), ("header", "연한 파란 바탕", SELC["tag"]), ("h1", "파란 색, 크기 44px", SELC["tag"]), (".hello", "크기 22px, 굵게, 회색 글자", SELC["class"]),
      ("nav a", "링크 파란색, 밑줄 없음", SELC["tag"]), ("h2", "크기 30px", SELC["tag"]), ("#contact", "연락처 제목만 주황색", SELC["id"]), ("footer", "가운데 맞춤, 회색", SELC["tag"])]
o.append(f'<div{STAGGER(1, 110)} style="position:absolute;left:1010px;top:200px;width:814px;display:flex;flex-direction:column">'
         + "".join(f'<div style="height:86px;display:flex;flex-direction:column;justify-content:center;gap:2px;border-bottom:2px solid {LINE}">' + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c}", e(s_)) + p(f"font-size:26px;color:{INK}", e(d)) + '</div>' for s_, d, c in XR) + '</div>')
o.append(caption("HTML은 link 한 줄만 늘었어요. 나머지는 모두 style.css에서 바꿨어요.", 960, 2))
W("x-profile", o, "실제 상황이에요. 59에서 완성한 프로필 페이지를 style.css 하나로 꾸며요. 가운데 가까운 막대를 끌면 왼쪽은 CSS 없는 페이지, 오른쪽은 style.css를 붙인 페이지예요. 제목이 한 글자씩 달라지는 걸 보세요. 오른쪽 목록이 규칙 여덟 개예요. body에 글꼴과 줄 간격을 줘서 페이지 전체를 바꾸고, header에 바탕색을, h1과 hello에 글자 크기와 색을, nav 안의 링크에서 밑줄을, h2에 크기를, 연락처 제목에 id 규칙으로 주황색을, footer에 가운데 맞춤을 줬어요. HTML은 head에 link 한 줄과 인사말 p에 class 하나만 더했어요. 이 줄들은 바로 다음 장에서 한 줄씩 읽어요. PDF에는 막대가 가운데에 있는 화면이 들어가요." + REAL, ("p8", "실제 상황"))

o = [sec("x-profile-css")] + head("실제 상황", "style.css 전체: 태그는 파랑, class는 주황, id는 마젠타", K6)
FS_, LH_ = 18, 1.4
left_n = 20
ed1 = Ed(96, 196, 860, PCSS[:left_n], fname="style.css", fs=FS_, tid="ed-pc1", lang="css", nums=list(range(1, left_n + 1)), lh=LH_)
ed2 = Ed(984, 196, 840, PCSS[left_n + 1:], fname="style.css", fs=FS_, tid="ed-pc2", lang="css", nums=list(range(left_n + 2, len(PCSS) + 1)), lh=LH_)
o += [ed1.html(), ed2.html()]
for ed_, off in [(ed1, 0), (ed2, left_n + 1)]:
    for i, l in enumerate(ed_.lines):
        if l.endswith("{"):
            sel = l[:-2]
            kind = "class" if sel.startswith(".") else "id" if sel.startswith("#") else "tag"
            od = {"tag": 1, "class": 2, "id": 3}[kind]
            o.append(tint_x(od, ed_.cx(i, ""), ed_.ly(i) + 2, tw(sel, FS_), FS_ * LH_ - 4, SELC[kind], 0.40))
o.append(f'<div{STAGGER(1, 100)} style="position:absolute;left:96px;top:900px;width:1728px;display:flex;flex-direction:row;gap:30px;align-items:center">'
         + chip("태그 선택자: body header h1 nav a h2 footer", SELC["tag"], "#E5ECFA", 24) + chip(".class 선택자: .hello", SELC["class"], "#F7EEDD", 24) + chip("#id 선택자: #contact", SELC["id"], "#F6E7EF", 24) + '</div>')
o.append(caption(f"규칙 여덟 개, {len(PCSS)}줄이에요.", 975, 2))
W("x-profile-css", o, "프로필 페이지의 style.css 전체예요. 규칙 여덟 개, 서른여덟 줄이에요. 선택자만 색으로 표시했어요. 태그 선택자는 파랑이에요. body, header, h1, nav a, h2, footer예요. class 선택자 .hello는 주황이에요. id 선택자 #contact는 마젠타예요. body 규칙에는 글꼴과 줄 간격이 있어서 페이지 전체에 내려가요. 각 규칙을 한 줄씩 읽어 보면 지금까지 배운 속성이 다 들어 있어요. color, font-size, font-weight, font-family, text-align, line-height, text-decoration, background-color예요.")

o = [sec("x-cafe")] + head("실제 상황", "과제 2: 카페 하루의 메뉴 이름과 가격을 다른 색으로", K6)
br = Br(96, 196, 700, 724, "cafe", url="127.0.0.1:3000/index.html", tid="br-cafe", title="카페 하루", cw=560, y0=170)
o.append(br.html())
mn, pr = B["cafe"]["menuname"][0], B["cafe"]["price"][0]
x_, y_, w_, h_ = br.box((4, mn[1] - 14, 540, 262), 0)
o.append(spot(1, x_, y_, w_, h_, pad=8, r=10, dim=0.35))
o.append(spot_off(2))
a_ = lineno(CAFE, 'class="menu-name"') - 1
CHL = [CAFE[a_ - 1], CAFE[a_], CAFE[a_ + 1], CAFE[a_ + 2], CAFE[a_ + 3]]
CHL = [l[8:] for l in CHL]
ed1 = Ed(840, 196, 984, CHL, fname="index.html", fs=22, tid="ed-cf1", nums=list(range(a_, a_ + 5)), lh=1.45, folder="cafe-site")
o.append(ed1.html())
ms, me = rule_lines(CCSS, ".menu-name")
ps, pe = rule_lines(CCSS, ".price")
ed2 = Ed(840, 196 + ed1.h + 24, 984, CCSS[ms - 1:pe], fname="style.css", fs=24, tid="ed-cf2", lang="css", nums=list(range(ms, pe + 1)), lh=1.4, folder="cafe-site")
o.append(ed2.html())
for ed_, ln, pre, tx_, fsz in [(ed1, 1, '<h3 class="', "menu-name", 22), (ed1, 3, '<p><span class="', "price", 22)]:
    o.append(tint_x(1, ed_.cx(ln, pre), ed_.ly(ln) + 2, tw(tx_, fsz), fsz * 1.45 - 4, OR, 0.42))
o.append(tint_x(1, ed2.cx(0, ""), ed2.ly(0) + 2, tw(".menu-name", 24), 24 * 1.4 - 4, OR, 0.42))
o.append(tint_x(1, ed2.cx(ps - ms, ""), ed2.ly(ps - ms) + 2, tw(".price", 24), 24 * 1.4 - 4, OR, 0.42))
o.append(caption("태그만으로 못 고르던 가격이 class 하나로 색이 달라졌어요.", 975, 2))
W("x-cafe", o, "두 번째 예제는 카페 하루예요. 메뉴 이름 h3에는 class menu-name을, 가격 span에는 class price를 붙였어요. 그리고 style.css에 점 menu-name과 점 price 규칙을 썼어요. 메뉴 이름은 갈색 26px, 가격은 주황색에 굵게 바뀌었어요. 같은 p 안에서 가격만 따로 색을 준 것이 포인트예요. 메뉴가 열 개가 되어도 class만 붙이면 같은 모양이 돼요. 주황색 두 쌍이 HTML의 class와 CSS 선택자의 짝이에요." + REAL)

o = [sec("x-devtools")] + head("실제 상황", "F12 Styles 탭에서 어떤 규칙이 먹었는지 읽어요", K6)
BS_, BE_ = rule_lines(PCSS, "body")
o.append(devtools(96, 196, 1020, 720, [("§이 태그에 붙은 규칙", "", []), (".hello", f"style.css:{HS}", [("font-size", "22px", ""), ("font-weight", "700", ""), ("color", "#4a5262", "")]),
                                     ("p", "user agent stylesheet", [("display", "block", ""), ("margin-block-start", "1em", ""), ("margin-block-end", "1em", "")]),
                                     ("§Inherited from body", "", []), ("body", f"style.css:{BS_}", [("font-family", '"Malgun Gothic", ...', ""), ("line-height", "1.7", "")])], tid="dt-x", fs=24))
o.append(cursor(1, target="dt-x-r1p0"))
o.append(cursor(2, target="dt-x-r2p0"))
o.append(cursor(3, target="dt-x-r4p1"))
o.append(cursor_off(4))
XD = [("style.css:%d" % HS, "내가 쓴 규칙이에요. 파일 이름과 줄 번호가 나와서 어디를 고칠지 알 수 있어요.", 1), ("user agent stylesheet", "회색 글씨는 브라우저가 미리 정해 둔 기본 규칙이에요. 내 규칙이 덮어써요.", 2), ("Inherited from body", "body에서 물려받은 값이에요. 이 태그에 직접 쓰지 않았어도 적용돼요.", 3)]
for i, (hd, d, od) in enumerate(XD):
    o.append(f'<div{rise(od)} style="position:absolute;left:1160px;top:{210 + i * 170}px;width:664px;display:flex;flex-direction:row;gap:20px">{num(i + 1, K6, 30)}'
             f'<div style="display:flex;flex-direction:column;gap:8px">' + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{K6}", e(hd)) + p(f"font-size:26px;line-height:1.5;color:{INK};word-break:keep-all", e(d)) + '</div></div>')
o.append(note(1160, 740, 664, "다른 사이트에서도 F12로 Styles를 읽어 볼 수 있어요. 읽기만 하고, 고쳐 본 값은 새로 고침하면 돌아와요.", SUB, 26, fade(4)))
o.append(caption("안 먹는 규칙은 줄이 그어져요. F12가 가장 믿을 만한 답이에요.", 975, 5))
W("x-devtools", o, "마지막 실제 상황은 F12예요. Elements에서 인사말 p를 고르면 오른쪽 Styles에 이 태그에 붙은 규칙이 모두 나와요. 첫째, 내가 쓴 규칙이에요. 파일 이름과 줄 번호가 있어서 어디를 고칠지 알 수 있어요. 둘째, 회색으로 쓰인 user agent stylesheet는 브라우저가 미리 정해 둔 기본 규칙이에요. 셋째, Inherited from body는 body에서 물려받은 값이에요. 내 규칙이 덮어쓴 값은 줄이 그어져요. 색이 왜 안 바뀌는지 모를 때 이 화면을 보면 답이 있어요. 다른 사이트에서도 F12로 읽어 볼 수 있어요. 고쳐 본 건 내 화면에서만 바뀌고 새로 고침하면 돌아와요." + DRAWN, )

# ---------- closing ----------
o = [sec("recap")] + head("정리", "글자와 색 속성 여덟 개와 규칙을 쓰는 순서", K1)
RC = [("color", "글자 색", "tomato  #2459c9"), ("background-color", "바탕색", "#e5ecfa"), ("font-size", "글자 크기", "24px"), ("font-weight", "굵기", "700"),
      ("font-family", "글꼴", '"Malgun Gothic", sans-serif'), ("text-align", "줄 맞춤", "center"), ("line-height", "줄 간격", "1.7"), ("text-decoration", "밑줄", "none")]
for i, (nm, d, ex) in enumerate(RC):
    o.append(f'<div{rise(1 + i // 4)}{DELAY((i % 4) * 70)} style="position:absolute;left:96px;top:{200 + i * 80}px;width:1100px;height:72px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + p(f"width:340px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:{PROPC}", e(nm)) + p(f"width:190px;flex:none;font-size:28px;font-weight:700;color:{INK}", e(d)) + p(f"font-family:{MONO};font-size:24px;color:{VALC}", e(ex)) + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:1280px;top:200px;width:544px;display:flex;flex-direction:column;gap:20px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:900;color:{K1}", "규칙을 쓰는 순서")
         + "".join(f'<div style="display:flex;flex-direction:row;gap:16px;align-items:center">{num(i + 1, K1, 26)}' + p(f"font-size:28px;line-height:1.4;color:{INK}", e(s_)) + '</div>' for i, s_ in enumerate(["style.css를 만들어요", "head에 link 한 줄을 넣어요", "누구를 꾸밀지 선택자를 정해요", "속성: 값; 줄을 적고 저장해요", "새로 고쳐서 확인해요"]))
         + p(f"font-size:30px;font-weight:900;color:{GR};margin-top:26px", "다음 챕터")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "61 박스 모델. 글자 둘레의 여백과 테두리를 CSS로 줘요.") + '</div>')
o.append(caption("오늘 배운 속성은 여덟 개예요. 나머지는 이 틀에 속성만 바꿔 끼우면 돼요.", 975, 4))
W("recap", o, "오늘 배운 속성 여덟 개를 정리해요. color는 글자 색, background-color는 바탕색, font-size는 크기, font-weight는 굵기, font-family는 글꼴, text-align은 줄 맞춤, line-height는 줄 간격, text-decoration은 밑줄이에요. 규칙을 쓰는 순서는 다섯 단계예요. style.css를 만들고, head에 link를 넣고, 선택자를 정하고, 속성과 값을 적고, 새로 고쳐서 확인해요. 다음 챕터는 박스 모델이에요. 글자 둘레의 여백과 테두리를 CSS로 줘서 페이지가 더 페이지다워져요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 CSS 규칙</h2>']
CHS = ["body {", '  font-family: "Malgun Gothic", sans-serif;', "  line-height: 1.7;", "}", "", "h1,", "h2 {", "  color: #2459c9;", "}", "", ".hello {", "  font-size: 22px;", "  font-weight: 700;", "}", "", "#contact {", "  color: tomato;", "}"]
ed = Ed(96, 180, 1000, CHS, fname="style.css", fs=26, tid="ed-cheat", lang="css", nums=list(range(1, len(CHS) + 1)), lh=1.4)
o.append(ed.html())
CSH = [("붙이기", '<link rel="stylesheet" href="style.css" />\nhead 안에, index.html과 같은 폴더의 style.css'),
       ("선택자", "p  태그    .hello  class\n#contact  id    h1, h2  묶기    nav a  안쪽"),
       ("색", "tomato   #ff6347   rgb(255, 99, 71)"),
       ("겹칠 때", "같은 종류면 뒤가 이겨요. 종류가 다르면 id, class, 태그 순\nbody에 정한 글꼴과 색은 안쪽이 물려받아요"),
       ("막히면", "저장 안 함(탭의 ●), F12의 404\nPrettier의 Missed semicolon, 점과 class 이름")]
y = 180
for k, d in CSH:
    n_ = d.count("\n") + 1
    h = 60 + n_ * 40
    o.append(f'<div style="position:absolute;left:1140px;top:{y}px;width:684px;height:{h}px;display:flex;flex-direction:column;gap:6px;border-bottom:2px solid {LINE}">'
             + p(f"font-size:26px;font-weight:700;color:{K4}", e(k)) + p(f"font-family:{MONO};font-size:21px;line-height:1.7;color:{INK};white-space:pre", e(d)) + '</div>')
    y += h + 26
W("cheatsheet", o, "오늘 배운 것을 한 장에 모았어요. 왼쪽은 선택자 종류가 다 들어 있는 style.css 예시예요. 오른쪽은 붙이는 법, 선택자 모양, 색 쓰는 법, 겹칠 때의 규칙, 막혔을 때 볼 곳이에요. 새 페이지를 꾸밀 때 이 한 장을 열어 놓고 따라 하면 돼요.")

# ---------- order and toc ----------
want = ["cover", "toc", "why", "big", "smallest", "anatomy", "link", "style-file", "ways", "sel-tag", "why-class", "sel-class", "sel-id", "sel-group", "sel-table",
        "size-color", "weight", "family", "align-line", "deco", "colors3", "hex", "bg", "picker", "later", "specificity", "inherit",
        "e-semicolon", "e-dot", "e-404", "trouble", "x-profile", "x-profile-css", "x-cafe", "x-devtools", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER + ["toc"]), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.clear()
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"}, "p1": {"description": "왜 필요한가", "start": "why"}, "p2": {"description": "CSS 붙이기", "start": "link"}, "p3": {"description": "선택자", "start": "sel-tag"},
                 "p4": {"description": "글자 꾸미기", "start": "size-color"}, "p5": {"description": "색", "start": "colors3"}, "p6": {"description": "겹칠 때", "start": "later"}, "p7": {"description": "오류와 함정", "start": "e-semicolon"},
                 "p8": {"description": "실제 상황", "start": "x-profile"}, "recap": {"description": "정리", "start": "recap"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "anatomy"), ("Link", K2, "CSS 붙이기", "link", "ways"), ("Search", K3, "선택자", "sel-tag", "sel-table"), ("Book", K4, "글자 꾸미기", "size-color", "deco"),
          ("Star", K5, "색", "colors3", "picker"), ("Tool", K6, "겹칠 때", "later", "inherit"), ("Warning", K7, "오류와 실제 상황", "e-semicolon", "x-devtools")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 4) * 884, 220 + (i % 4) * 170
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:140px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:42px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:980px;top:760px;width:844px;font-size:30px;line-height:1.5;color:{SUB}">{page["trouble"]}쪽은 막힐 때, {page["recap"]}–{page["cheatsheet"]}쪽은 정리와 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 59까지의 프로필이 왜 흰 바탕인지, HTML과 CSS의 역할을 보고 규칙 하나를 읽어요. 2파트는 link로 style.css를 붙이고 저장하면 Prettier가 CSS를 정리하는 것까지 봐요. 3파트는 선택자예요. 태그, class, id를 쓰고 묶기와 안쪽 고르기를 해요. 4파트는 글자 속성, 5파트는 색 쓰는 법과 바탕색이에요. 6파트는 규칙이 겹칠 때 누가 이기는지, 7파트는 소리 없이 틀리는 실수와 404예요. 마지막에 프로필과 카페 페이지를 꾸미고 F12로 읽어요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-01T09:00:00Z"}, "lists": "css", "title": "CSS로 글자와 색 입히기 (CSS 1)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
