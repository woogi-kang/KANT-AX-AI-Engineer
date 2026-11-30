"""Generates every slide of the HTML semantic tags deck (59) and slides/deck.json.

Story: the profile page homework (김하늘, ~/profile, names from the HTML chapters' shared-names.md) built in 54 to 58
is all div. Part 1: a wall of closing </div> tags, what a screen reader hears from it (a flat list) against the same
page in meaningful tags (banner, navigation, main, contentinfo), the page as a floor plan. Part 2: block and inline
boxes drawn on the real page, div and span as boxes with no meaning, the tags of 55 to 58 sorted into the two kinds.
Part 3: the smallest page with header, main and footer, then header, nav, main, section, article, aside and footer
one per slide on the real page, the two versions side by side (they look the same), which box to choose. Part 4:
id (the #contact jump from 56), class, lang, the title attribute against <title>. Part 5: the W3C validator, then
five real errors (two main, a repeated id, a section with no heading, a div inside p, a space in an id). Part 6:
the homework turned div into meaningful tags, checked with Prettier and the validator, and 카페 하루 in the same tags.
Then trouble, recap (class leads to CSS next), cheat sheet.

Every browser picture is a real Chromium screenshot (tools/shots.js, served at 127.0.0.1:3000 like Live Preview), the
screen-reader tree is Chromium's accessibility tree (Playwright ariaSnapshot), and every validator message comes from
the Nu Html Checker (vnu, the engine of validator.w3.org/nu) run by tools/demo.sh. All of it is kept in tools/demo.log.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and every file in references/ read for this deck):
1. one focal object per slide: the editor, the browser window or one diagram; the rest small (framing.md 1)
2. terms are labelled on the page picture with leader tags in the tag's own color, not in cards (annotations.md)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the browser window runs to the bottom edge of its column (craft.md, Restraint; framing.md 4)
5. values move instead of swapping: the article flies out to its own page, the menu link travels to #contact,
   div turns into header in the editor by code morph (motion.md, Changing text and values)
6. a comparison changes one thing (teaching.md, Making a comparison): div page against meaningful page, the same
   screenshot with block boxes and with inline boxes
7. one color per tag on every slide: header blue, nav teal, main green, section orange, article purple, aside magenta,
   footer slate, div gray (craft.md, Color and looks)
8. real chrome only where it helps: VS Code dark editor (54's look) and a browser bar with the Live Preview address
   (craft.md, Chrome and devices)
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
SHOTS = os.path.join(HERE, "out")
BOXES = json.load(open(os.path.join(SHOTS, "boxes.json")))
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
GRBG = "#E6F4EC"
# one color per tag, every slide
TC = {"header": BL, "nav": TEAL, "main": GR, "section": OR, "article": PUR, "aside": MAG, "footer": SLATE, "div": GRAY, "span": GRAY}
TBG = {"header": "#E5ECFA", "nav": "#E2F2F3", "main": "#E6F4EC", "section": "#F7EEDD", "article": "#ECE7F8", "aside": "#F6E7EF", "footer": "#E6EAF0", "div": "#ECEDEF", "span": "#ECEDEF"}
K1, K2, K3, K4, K5, K6 = BL, OR, TEAL, MAG, RED, PUR
WEB = "#E8590C"   # HTML chapters' eyebrow color (HTML5 orange)
REAL = " 브라우저 화면은 실제 Chromium으로 연 캡처예요."
FONTN = " 리눅스에서 찍어서 맑은 고딕 대신 나눔고딕으로 보여요."
VNU = " 검사 결과는 validator.w3.org/nu와 같은 검사 엔진(vnu)을 실제로 돌린 출력이에요."
ARIA = " 낭독기 쪽 글은 Chromium이 화면 낭독기에 넘기는 구조(접근성 트리)를 실제로 뽑은 거예요."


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
    def __init__(self, left, top, w, lines, fname="index.html", fs=26, start=1, tid=None, attrs="", lh=1.5, h=None, gutter=None, line_attrs=None, folder="profile", nums=None, toks=None):
        self.nums, self.toks = nums, toks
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
        c = (syn(l) if l != "⋯" else f'<span style="color:{ED_LN}">⋯</span>') if l else "&#160;"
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


# ---------- validator result and screen-reader tree ----------
VK = {"Error": (RED, "#F8E6E6"), "Warning": (OR, "#F7EEDD"), "Info": (BL, "#E5ECFA")}


def vnu_panel(left, top, w, msgs, done, attrs="", tid=None, fs=24):
    """msgs: (kind, message, where). Looks like the result list of validator.w3.org/nu."""
    idt = f' id="{tid}"' if tid else ""
    o = [f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;background:#FFFFFF;border:2px solid {LINE};border-radius:16px;padding:22px 30px;display:flex;flex-direction:column;gap:16px">']
    for k, m, wh in msgs:
        c, bg = VK[k]
        o.append(f'<div style="display:flex;flex-direction:column;gap:4px;border-left:6px solid {c};padding-left:18px">'
                 + p(f"font-size:{fs}px;line-height:1.45;color:{INK}", f'<span style="font-weight:900;color:{c};background:{bg};border-radius:6px;padding:0 10px;margin-right:12px">{k}</span>{e(m)}')
                 + (p(f"font-size:{fs - 4}px;color:{GRAY}", e(wh)) if wh else "") + '</div>')
    o.append(p(f"font-size:{fs}px;font-weight:700;color:{GR if 'No errors' in done else INK}", e(done)))
    o.append('</div>')
    return "".join(o)


def aria_lines(name):
    t = open(os.path.join(SHOTS, "shots.log")).read()
    m = re.search(r"### aria " + re.escape(name) + r" \([^)]*\)\n(.*?)(?=\n### |\Z)", t, re.S)
    return [l for l in m.group(1).rstrip("\n").split("\n")]


LAND = {"banner": "header", "navigation": "nav", "main": "main", "contentinfo": "footer", "complementary": "aside", "article": "article"}


def tree(left, top, lines, fs=22, lh=1.42, attrs="", tid=None, w=None, land=True):
    """Accessibility tree lines; landmark roles in their tag's color."""
    idt = f' id="{tid}"' if tid else ""
    ws = f"width:{w}px;" if w else ""
    rows = []
    for l in lines:
        m = re.match(r"^(\s*- )(banner|navigation|main|contentinfo|complementary|article)(:?)(.*)$", l)
        if m and land:
            c = TC[LAND[m.group(2)]]
            rows.append(f'<span style="color:{GRAY}">{e(m.group(1))}</span><span style="color:#FFFFFF;background:{c};border-radius:6px;padding:0 8px;font-weight:700">{m.group(2)}</span>{e(m.group(3) + m.group(4))}')
        else:
            rows.append(e(l))
    body = "<br>".join(rows)
    return f'<p{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;{ws}font-family:{MONO};font-size:{fs}px;line-height:{lh};white-space:pre;color:{INK}">{body}</p>'


def fix(left, top, bad, good, order, size=30, w=1728):
    return (f'<div data-build-in="rise order {order}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:{size}px;font-weight:900;color:{RED}", "✕")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};text-decoration:line-through;text-decoration-thickness:3px;white-space:pre", e(bad))
            + arrow(70)
            + p(f"font-size:{size}px;font-weight:900;color:{GR}", "✓")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{INK};background:{GRBG};border:3px solid {GR};border-radius:14px;padding:6px 20px;white-space:pre", e(good)) + '</div>')


def read_file(rel):
    return open(os.path.join(HERE, "..", rel)).read().rstrip("\n").split("\n")


PROF = read_file("examples/profile/index.html")
PDIV = read_file("examples/profile-div/index.html")
CAFE = read_file("examples/cafe-site/index.html")
PSTART = read_file("examples/profile-start/index.html")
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


def condense(lines):
    """Shortens an accessibility tree: no /url rows, nothing under list or table."""
    out, cut = [], None
    for l in lines:
        ind = len(l) - len(l.lstrip())
        if cut is not None:
            if ind > cut:
                continue
            cut = None
        if "/url:" in l:
            continue
        m = re.match(r"^(\s*- )(list|table)\b(.*?):?$", l)
        if m:
            out.append(m.group(1) + m.group(2) + m.group(3) + " …")
            cut = ind
            continue
        out.append(l)
    # a row whose only children were /url rows loses its colon
    res = []
    for i, l in enumerate(out):
        ind = len(l) - len(l.lstrip())
        nxt = out[i + 1] if i + 1 < len(out) else ""
        if l.endswith(":") and (len(nxt) - len(nxt.lstrip()) <= ind):
            l = l[:-1]
        res.append(l)
    return res


def ochip(br, b, name, attrs="", fs=22, pad=0, at="tr"):
    """A tag chip at the top right (tr) or bottom right (br) of an outline box."""
    x, y, w, h = br.box(b, pad)
    cw = tw(f"<{name}>", fs) + 26
    ch = fs * 1.3 + 4
    return tagchip(x + w - cw - 6, y + 4 if at == "tr" else y + h - ch - 4, name, attrs, fs)


def obr(br, b, name, attrs="", pad=0, width=4, chip=True, fs=22, fill=False, at="tr"):
    x, y, w, h = br.box(b, pad)
    if h <= 0:
        return ""
    if h < 40:
        chip = False
    c = TC[name]
    out = obox(x, y, w, h, c, attrs, width, fill=(TBG[name] + "66") if fill else None)
    if chip:
        out += ochip(br, b, name, attrs, fs, pad, at)
    return out


def plan(left, top, w, h, attrs=lambda k: "", fs=24, names=True):
    """The profile page as a floor plan: boxes stacked the way the page has no CSS."""
    o = []
    def bx(k, x, y, ww, hh, name):
        c = TC[name]
        o.append(f'<div{attrs(k)} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{ww:.0f}px;height:{hh:.0f}px;border:4px solid {c};border-radius:10px;background:{TBG[name]}">'
                 + (p(f"position:absolute;left:12px;top:6px;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{c}", e(f"<{name}>")) if names else "") + '</div>')
    g = 14
    hh = h * 0.2
    bx(0, left, top, w, hh, "header")
    bx(1, left + w * 0.38, top + g, w * 0.62 - g, hh * 0.42, "nav")
    my = top + hh + g
    mh = h * 0.66
    bx(2, left, my, w, mh, "main")
    sx, sw = left + w * 0.05, w * 0.9
    sy = my + fs * 1.8
    rows = [("section", 0.17), ("section", 0.17), ("section", 0.27), ("aside", 0.17)]
    for k, (nm, fr) in enumerate(rows):
        rh = mh * fr
        bx(3 + k, sx, sy, sw, rh, nm)
        if k == 2:
            bx(7, sx + sw * 0.08, sy + fs * 2.1, sw * 0.88, rh - fs * 2.1 - g, "article")
        sy += rh + g * 0.8
    bx(8, left, my + mh + g, w, h - hh - mh - 2 * g, "footer")
    return "".join(o)


# ---------- cover ----------
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">KANT AX/AI 엔지니어 트랙 · 보충 학습 자료</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">의미 있는 태그로<br>페이지 완성하기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">프로필 페이지의 상자마다<br>무슨 칸인지 이름을 붙여요</p>']
cov.append(f'<div id="cov-card" style="position:absolute;left:1120px;top:170px;width:660px;height:740px;background:#FFFFFF;border-radius:24px"></div>')
cov.append(plan(1160, 210, 580, 660, attrs=lambda k: f' data-build-in="rise order 2"{DELAY(k * 70)}', fs=24))
cov.append(shine(3, "cov-h1"))
W("cover", cov, "54부터 58까지 프로필 페이지에 제목, 글, 링크, 사진, 목록, 표, 폼을 하나씩 넣었어요. 오늘은 수업 과제인 프로필 페이지를 마무리해요. 화면 모양은 그대로 두고, 페이지를 머리, 메뉴, 본문, 덤, 바닥 칸으로 나눠서 칸마다 이름이 있는 태그로 감싸요. 오른쪽 그림이 오늘 완성할 페이지의 칸 나누기예요. CSS는 쓰지 않고 HTML 태그만 써요.", ("intro", "들어가기"))
ORDER.append("toc")

# ---------- setup ----------
o = [sec("setup")] + head("들어가기", "58까지 만든 profile 폴더를 VS Code로 열어요", WEB)
TREE = [("profile/", INK, 0, True, None), (".vscode/", GRAY, 1, True, "54 실행 설정"), ("about.html", GRAY, 1, False, "56"), ("blog/", GRAY, 1, True, None),
        ("first.html", GRAY, 2, False, "56, 오늘 article로 다시 봐요"), ("images/", GRAY, 1, True, None), ("me.png", GRAY, 2, False, "56 사진"), ("index.html", WEB, 1, False, "오늘 고칠 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 220 + i * 74
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:32px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 32) + 30, y + 32, t_, WEB if c_ == WEB else GRAY, 1, 26))
STEPS = [("VS Code에서 폴더 열기로 profile 열기", "54"), ("index.html을 열고 Live Preview로 보기", "127.0.0.1:3000"), ("저장하면 Prettier가 줄을 맞춰 줘요", "54"), ("CSS 없이 HTML 태그만 써요", "수업 과제")]
for i, (t_, s2) in enumerate(STEPS):
    y = 250 + i * 150
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, WEB, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("오늘 고칠 파일은 index.html 하나예요. 화면 모양은 끝까지 그대로예요.", 940, 6))
W("setup", o, "54에서 만든 profile 폴더를 그대로 써요. VS Code에서 폴더 열기로 profile 폴더를 열고, index.html을 Live Preview로 띄워 둬요. 주소는 127.0.0.1:3000/index.html이에요. 저장할 때마다 Prettier가 들여쓰기를 맞춰 줘서, 오늘처럼 태그로 감싸는 일이 많을 때 특히 편해요. about.html과 blog/first.html, images/me.png는 56에서 만든 파일이에요. 오늘 고칠 파일은 index.html 하나예요. 수업 과제처럼 CSS 없이 HTML 태그만 써요.")

# ---------- start ----------
o = [sec("start")] + head("들어가기", "58까지 만든 index.html이에요. 모양은 다 갖췄어요", WEB)
SN = [8, 12, 13, 14, 15, 16, 17, 18, 19, 29, 30, 31, 59, 60, 61, 62, 63, 64, 66, 68]
t_, n_ = pick(PSTART, SN, 2)
ed = Ed(96, 196, 1020, t_, fs=22, nums=n_, lh=1.38, tid="ed-start")
o.append(ed.html())
br = Br(1180, 196, 520, 62 + 1207 * 520 / 900, "profile-start", tid="br-start")
o.append(br.html())
o.append(tag(1180 + 540, 300, "메뉴?", BL, 1, 26))
o.append(tag(1180 + 540, 560, "본문?", GR, 1, 26))
o.append(tag(1180 + 540, 840, "바닥?", SLATE, 1, 26))
o.append(caption("태그는 위에서 아래로 줄만 서 있어요. 어디까지가 메뉴고 어디부터 본문일까요?", 960, 2))
W("start", o, "58까지 만든 index.html이에요. 메뉴 목록, 이름과 인사말, 소개와 사진, 할 줄 아는 것 목록, 시간표, 공부 일기, 연락처, 요즘 듣는 노래, 맨 아래 저작권 한 줄까지 다 있어요. 왼쪽 편집기는 표 안쪽처럼 긴 곳을 점 세 개로 줄여 보여 줘요. 그런데 body 안의 태그가 모두 같은 높이로 줄만 서 있어요. 사람은 화면을 보고 위쪽 세 줄이 메뉴라는 걸 알지만, HTML만 읽는 쪽은 어디까지가 메뉴고 어디부터 본문인지 알 수 없어요. 이 페이지를 칸으로 나누는 게 오늘 할 일이에요." + REAL + FONTN)

# ---------- part 1: why ----------
o = [sec("why")] + head("왜 필요한가", "div로 묶으면 칸은 생겨요. 그런데 끝이 모두 &lt;/div&gt;예요", K1)
t_, n_ = pick(PDIV, list(range(71, 91)), 2)
ed = Ed(96, 196, 1060, t_, fs=22, nums=n_, lh=1.38, tid="ed-why")
o.append(ed.html())
for k, i in enumerate([5, 6, 15, 16, 19]):
    ind = t_[i][:len(t_[i]) - len(t_[i].lstrip())]
    x0 = ed.cx(i, ind)
    o.append(box(1, x0 - 6, ed.ly(i) + 2, tw("</div>", 22) + 12, 22 * 1.38 - 4, RED, 4, 6))
o.append(tag(1180, ed.cy(5.5), "어느 칸을 닫는 줄일까요?", RED, 1, 28))
o.append(tag(1180, ed.cy(16), "이것도 </div>, 저것도 </div>", RED, 1, 28))
o.append(f'<div{rise(2)} style="position:absolute;left:1180px;top:520px;width:650px;display:flex;flex-direction:column;gap:16px;word-break:keep-all">'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{GRAY}", "&lt;div&gt; … &lt;/div&gt;")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "div는 칸을 나누는(division) 태그예요. 화면은 그대로이고 칸만 생겨요.")
         + p(f"font-size:28px;line-height:1.5;color:{SUB}", "칸에 이름이 없어서 메뉴인지 본문인지는 여전히 몰라요.") + '</div>')
o.append(caption("칸마다 이름이 있으면 읽기 쉬워요. 그 이름이 오늘 배울 태그예요.", 960, 3))
W("why", o, "start에서 본 페이지를 칸으로 나누는 가장 쉬운 방법은 div예요. div는 division, 나눔의 앞 글자로, 여러 태그를 한 칸으로 묶어요. 화면 모양은 전혀 안 바뀌어요. 그런데 div로만 묶은 파일의 아래쪽을 보면 닫는 태그가 모두 </div>예요. 어느 줄이 공부 일기를 닫고 어느 줄이 본문 전체를 닫는지 위로 올라가서 세어 봐야 알아요. 칸에 이름이 없어서 메뉴인지 본문인지도 여전히 몰라요. 칸마다 이름이 붙은 태그가 있으면 이 문제가 풀려요. 그게 오늘 배울 header, nav, main, section, article, aside, footer예요.")

o = [sec("why-reader")] + head("왜 필요한가", "화면 낭독기는 태그 이름으로 페이지를 나눠 읽어요", K1)
LT = condense(aria_lines("profile-div"))
RT = condense(aria_lines("profile"))
o.append(label(96, 196, "div로 묶은 페이지", GRAY, 28))
o.append(label(1000, 196, "이름 있는 태그로 묶은 페이지", K1, 28, fade(1)))
o.append(tree(96, 250, LT, fs=18, lh=1.38, land=False, w=860))
o.append(tree(1000, 250, RT, fs=18, lh=1.38, attrs=rise(1), w=860))
o.append(note(96, 250 + len(LT) * 18 * 1.38 + 24, 820, "제목과 글이 한 줄로 이어져요. 어디가 메뉴인지 낭독기도 몰라요.", RED, 26, fade(2)))
o.append(caption("banner, navigation, main으로 나뉘면 낭독기에서 메뉴, 본문으로 바로 건너뛸 수 있어요.", 965, 3))
W("why-reader", o, "화면 낭독기는 눈이 잘 안 보이는 사람에게 화면의 글을 소리로 읽어 주는 프로그램이에요. 브라우저는 HTML을 읽어서 낭독기에 이런 목록을 넘겨요. 왼쪽 div로 묶은 페이지는 제목, 글, 목록이 한 줄로 이어져서 div 칸이 아예 안 보여요. 오른쪽은 header가 banner, nav가 navigation, main이 main, aside가 complementary, footer가 contentinfo라는 이름으로 나와요. 낭독기 사용자는 이 이름으로 메뉴나 본문으로 바로 건너뛰어요. 목록과 표 안쪽, 링크 주소 줄은 점 세 개로 줄였어요." + ARIA)

o = [sec("big")] + head("큰 그림", "태그 이름은 페이지의 평면도예요. 여럿이 같이 읽어요", K1)
o.append(plan(96, 200, 700, 720, attrs=lambda k: f' data-build-in="rise order 1"{DELAY(k * 60)}', fs=26))
RD = [("Users", "사람", "Live Preview 화면은 그대로예요. 대신 파일을 열면 칸이 바로 보여요.", INK),
      ("Chat", "화면 낭독기", "메뉴, 본문, 바닥으로 바로 건너뛰어요.", K1),
      ("Search", "검색 엔진", "main 안의 글을 이 페이지의 본문으로 봐요.", K2),
      ("Code", "다음 챕터의 CSS", "태그와 class를 골라 색과 자리를 정해요.", WEB)]
for i, (ic, h_, d, c) in enumerate(RD):
    y = 220 + i * 170
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:900px;top:{y}px;width:920px;height:150px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             f'<x-icon name="{ic}" style="width:56px;height:56px;flex:none;color:{c}"></x-icon>'
             + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:34px;font-weight:700;color:{c}", e(h_)) + p(f"font-size:27px;color:{SUB}", e(d)) + '</div></div>')
o.append(caption("오늘은 왼쪽 평면도처럼 프로필 페이지를 칸으로 나눠요.", 960, 6))
W("big", o, "header, nav, main 같은 태그는 페이지의 평면도예요. 집 평면도에 현관, 거실, 방이 적혀 있듯이 페이지에 머리, 메뉴, 본문, 덤, 바닥이 적혀요. 이 평면도는 여럿이 같이 읽어요. 사람은 화면이 그대로라 차이를 못 느끼지만, 파일을 열면 어디가 무엇인지 바로 보여요. 화면 낭독기는 칸 이름으로 건너뛰어요. 검색 엔진은 main 안의 글을 이 페이지의 본문으로 보고 내용을 파악해요. 다음 챕터에서 배울 CSS는 태그 이름과 class로 꾸밀 곳을 골라요. CSS를 쓰지 않은 페이지라서 칸이 모두 위에서 아래로 쌓여 있어요.", ("p1", "왜 필요한가"))

# ---------- part 2: block and inline ----------
BK, IN_ = WEB, "#1098AD"
BI = B["blockinline"]
o = [sec("block")] + head("블록과 인라인", "블록 태그는 한 줄을 통째로 차지해요", K2)
br = Br(96, 200, 1728, 62 + 190 * 1728 / 900, "blockinline", url="127.0.0.1:3000/block.html", tid="br-bi", title="")
o.append(br.html())
for k, (nm, b) in enumerate([("h2", BI["h2"][0]), ("p", BI["p"][0]), ("div", BI["div"][0]), ("p", BI["p"][1])]):
    x, y, w, h = br.box(b, 3)
    o.append(obox(x, y, w, h, BK, rise(1) + DELAY(k * 120), 3))
    o.append(label(x + w - tw(f"<{nm}>", 28) - 20, y + h / 2 - 19, f"<{nm}>", BK, 28, rise(1) + DELAY(k * 120), mono=True))
o.append(note(96, 640, 1728, "주황 상자는 그림으로 덧그렸어요. 글이 짧아도 상자는 오른쪽 끝까지 가요. 다음 태그는 다음 줄에서 시작해요.", SUB, 28, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:740px;width:1728px;display:flex;flex-direction:row;gap:24px;flex-wrap:wrap">'
         + "".join(chip(t, BK, "#FCE9DD", 30) for t in ["<h1>~<h6>", "<p>", "<ul> <ol> <li>", "<table>", "<form>", "<div>"]) + '</div>')
o.append(label(96, 840, "오늘 배울 header, nav, main, section, article, aside, footer도 모두 블록이에요.", INK, 30, fade(4)))
o.append(caption("블록은 벽돌처럼 위에서 아래로 쌓여요.", 960, 5))
W("block", o, "HTML 태그는 화면에 놓이는 방식이 두 가지예요. 첫째는 블록이에요. h2, p, div는 글이 짧아도 상자가 화면 오른쪽 끝까지 가고, 다음 태그는 다음 줄에서 시작해요. 그래서 벽돌처럼 위에서 아래로 쌓여요. 주황 상자는 상자 자리를 보여 주려고 그림으로 덧그린 거예요. 55부터 58까지 배운 h1부터 h6, p, 목록, 표, 폼이 모두 블록이에요. 오늘 배울 칸 태그들도 모두 블록이라서 감싸도 줄이 바뀌지 않아요." + REAL + FONTN)

o = [sec("inline", "magic")] + head("블록과 인라인", "인라인 태그는 글 줄 안에 끼어 들어가요", K2)
o.append(br.html())
x, y, w, h = br.box(BI["p"][1], 3)
o.append(obox(x, y, w, h, BK, "", 3))
for k, nm in enumerate(["strong", "a", "span"]):
    x, y, w, h = br.box(BI[nm][0], 3)
    o.append(obox(x, y, w, h, IN_, rise(1) + DELAY(k * 120), 4))
    o.append(label(x + w / 2 - tw(f"<{nm}>", 26) / 2, y + h + 14, f"<{nm}>", IN_, 26, rise(1) + DELAY(k * 120), mono=True))
o.append(note(96, 640, 1728, "청록 상자는 글자만큼만 차지해요. 앞뒤 글과 같은 줄에 그대로 이어져요.", SUB, 28, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:740px;width:1728px;display:flex;flex-direction:row;gap:24px;flex-wrap:wrap">'
         + "".join(chip(t, IN_, "#DDF3F6", 30) for t in ["<a>", "<strong> <em>", "<span>", "<img>", "<br>", "<input>"]) + '</div>')
o.append(note(96, 860, 1728, "p 같은 글 블록 안에는 인라인만 넣어요. p 안에 div를 넣으면 어떻게 되는지는 5파트에서 봐요.", SUB, 28, fade(4)))
o.append(caption("인라인은 글자처럼 옆으로 이어져요. 블록 안에 들어가요.", 960, 5))
W("inline", o, "둘째는 인라인이에요. strong, a, span은 글자만큼만 자리를 차지하고, 앞뒤 글과 같은 줄에 이어져요. 같은 p 줄 안에 세 개가 들어가 있어요. 링크 a와 강조 strong, 55의 span, 56의 img, 58의 input이 인라인이에요. 블록 안에 인라인을 넣는 건 자연스러워요. 반대로 p 같은 글 블록 안에 div 같은 블록을 넣으면 오류가 나요. 5파트에서 실제로 봐요." + REAL)

o = [sec("divspan")] + head("블록과 인라인", "div와 span은 뜻 없는 상자예요. 크기만 달라요", K2)
for k, (t_, kind, c, bg, d) in enumerate([("<div>", "블록 상자", BK, "#FCE9DD", "여러 줄을 한 칸으로 묶어요"), ("<span>", "인라인 상자", IN_, "#DDF3F6", "글 줄 안의 몇 글자를 묶어요")]):
    x = 96 + k * 880
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{x}px;top:220px;width:840px;height:330px;background:#FFFFFF;border:3px solid {c};border-radius:20px;padding:40px;display:flex;flex-direction:column;gap:18px">'
             + p(f"font-family:{MONO};font-size:56px;font-weight:700;color:{c}", e(t_)) + p(f"font-size:36px;font-weight:700;color:{INK}", e(kind)) + p(f"font-size:28px;color:{SUB}", e(d)) + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:610px;width:1720px;height:200px;border-radius:20px;background:#ECEDEF;padding:36px 40px;display:flex;flex-direction:column;gap:14px">'
         + p(f"font-size:34px;font-weight:700;color:{INK}", "둘 다 화면에는 아무 표시가 없고, 뜻도 없어요.")
         + p(f"font-size:28px;line-height:1.5;color:{SUB}", "뜻이 있는 태그(header, nav, strong …)가 맞으면 그 태그를 먼저 써요. 맞는 태그가 없을 때만 div와 span을 써요.") + '</div>')
o.append(caption("오늘의 순서: 맞는 태그가 있으면 그 태그, 없으면 div.", 960, 4))
W("divspan", o, "div와 span은 둘 다 아무 뜻이 없는 상자예요. 다른 점은 크기뿐이에요. div는 블록이라 여러 줄을 한 칸으로 묶고, span은 인라인이라 글 줄 안의 몇 글자만 묶어요. 둘 다 화면에는 아무 표시가 없어요. 그래서 뜻이 있는 태그가 맞으면 그 태그를 먼저 쓰고, 맞는 태그가 없을 때만 div와 span을 써요. span은 55에서 이름만 봤어요. div와 span은 다음 챕터 CSS에서 class와 같이 많이 써요.", ("p2", "블록과 인라인"))

# ---------- part 3: meaningful boxes ----------
MINI = read_file("tools/samples/mini.html")
PB = B["profile"]


def mark_lines(ed, idxs, color, order, w=None):
    """Tints whole editor lines i (0-based) in a tag's color."""
    out = []
    for i in idxs:
        x, y, ww, h = ed.band(i)
        out.append(tint(order, x, y, w or ww, h, color, 0.30))
    return out


o = [sec("minimal")] + head("뜻이 있는 상자", "가장 작은 페이지: 머리, 본문, 바닥 세 칸", K3)
t_, n_ = pick(MINI, list(range(7, 18)), 2)
ed = Ed(96, 196, 860, t_, fs=26, nums=n_, tid="ed-mini")
o.append(ed.html())
for k, (nm, a, b_) in enumerate([("header", 1, 3), ("main", 4, 6), ("footer", 7, 9)]):
    o += mark_lines(ed, [a, b_], TC[nm], k + 1, tw(f"  </{nm}>", 26) + 30)
    o.append(tag(ed.cx(a, f"  <{nm}>") + 26, ed.cy(a), {"header": "머리", "main": "본문", "footer": "바닥"}[nm], TC[nm], k + 1, 26))
br = Br(1010, 196, 810, 62 + 150 * 810 / 560, "mini", url="127.0.0.1:3000/mini.html", tid="br-mini", cw=560)
o.append(br.html())
for k, nm in enumerate(["header", "main", "footer"]):
    o.append(obr(br, B["mini"][nm][0], nm, rise(k + 1), pad=4, fs=20))
o.append(label(1010, 560, "낭독기가 받는 구조", GRAY, 24, fade(4)))
o.append(tree(1010, 602, aria_lines("mini"), fs=22, attrs=fade(4)))
o.append(caption("세 태그를 감싸도 화면은 그대로예요. 대신 칸마다 이름이 생겨요.", 960, 5))
W("minimal", o, "가장 작은 예부터 봐요. 제목 h1을 header로, 인사말 p를 main으로, 저작권 줄을 footer로 감쌌어요. header는 머리, main은 본문, footer는 바닥이에요. 오른쪽 브라우저 화면은 감싸기 전과 똑같아요. 색 상자는 칸 자리를 보여 주려고 덧그린 거예요. 그 아래 낭독기가 받는 구조에는 banner, main, contentinfo라는 이름이 생겼어요. 이 세 칸만 있어도 낭독기에서 본문으로 바로 갈 수 있어요." + REAL + ARIA, ("p3", "뜻이 있는 상자"))


def tagslide(sid, name, title, nums, marks, y0, boxes, rules, cap, notes, brw=760, extra=None, fs=24, chip=True, cw=480, bh=724):
    o = [sec(sid)] + head("뜻이 있는 상자", title, TC[name])
    t_, n_ = pick(PROF, nums, "auto")
    ed = Ed(96, 196, 880, t_, fs=fs, nums=n_, tid="ed-" + sid)
    o.append(ed.html())
    o += mark_lines(ed, marks, TC[name], 1, max(tw(t_[i], fs) for i in marks) + 30)
    br = Br(1840 - brw, 196, brw, bh, "profile", y0=y0, tid="br-" + sid, cw=cw)
    o.append(br.html())
    for k, bx_ in enumerate(boxes):
        nm, b, pad = bx_[:3]
        at = bx_[3] if len(bx_) > 3 else "tr"
        o.append(obr(br, b, nm, rise(1) + DELAY(k * 100), pad=pad, fs=20, chip=chip, at=at))
    y = ed.top + ed.h + 36
    for k, r in enumerate(rules):
        o.append(f'<div{rise(2 + k)} style="position:absolute;left:96px;top:{y + k * 66}px;width:880px;display:flex;flex-direction:row;align-items:center;gap:16px">'
                 + p(f"width:14px;height:14px;flex:none;border-radius:50%;background:{TC[name]}", "") + p(f"font-size:28px;line-height:1.4;color:{INK}", r) + '</div>')
    if extra:
        o += extra(ed, br)
    o.append(caption(cap, 960, 2 + len(rules)))
    W(sid, o, notes + REAL)
    return ed, br


tagslide("header", "header", "header: 페이지의 머리. 제목과 인사말, 메뉴를 담아요",
         list(range(8, 19)), [0, 10], 0, [("header", PB["header"][0], 6, "br")],
         ["페이지 맨 위의 이름, 인사말, 로고", "메뉴(nav)도 header 안에 자주 넣어요"],
         "header는 페이지 맨 위에서 이 페이지가 누구 것인지 알려 줘요.",
         "header는 머리 칸이에요. 김하늘이라는 이름 h1과 인사말, 메뉴를 묶었어요. 브라우저 화면의 파란 상자가 header 자리예요. header는 페이지 맨 위에 한 번 쓰는 게 보통이지만, 6파트의 공부 일기 글처럼 글 하나의 머리에도 쓸 수 있어요. 화면 낭독기는 페이지 맨 위 header를 banner라고 불러요.")

tagslide("nav", "nav", "nav: 다른 곳으로 가는 링크 묶음을 감싸요",
         list(range(8, 16)), [1, 7], 0, [("header", PB["header"][0], 6, "br"), ("nav", PB["nav"][0], 0)],
         ["56에서 만든 메뉴(홈, 소개, 연락처)를 감싸요", "링크 하나하나가 아니라 메뉴 묶음 전체를 감싸요", "56처럼 | 로 잇는 메뉴도 nav로 감싸요(카페 예제)"],
         "href로 만든 메뉴는 nav 안에 둬요. 본문 속 링크 한두 개는 그냥 a예요.",
         "nav는 navigation, 길 안내의 앞 글자예요. 56에서 href로 만든 메뉴, 57에서 ul과 li로 바꾼 메뉴를 nav로 감쌌어요. 링크 하나마다 nav를 붙이지 않고, 메뉴 묶음 전체를 한 번 감싸요. 연락처 칸의 이메일, GitHub 링크처럼 본문 속 링크는 메뉴가 아니라서 nav에 넣지 않아요. 6파트 카페 예제처럼 ul 없이 | 로 이은 메뉴도 nav로 감싸요. 낭독기는 nav를 navigation이라고 부르고, 메뉴로 바로 건너뛰게 해 줘요.")

tagslide("main", "main", "main: 이 페이지의 주인공 내용. 한 페이지에 하나예요",
         [19, 20, 21, 0, 82, 83, 0, 86, 87], [0, 8], 150, [("main", PB["main"][0], 6)],
         ["header와 footer를 뺀 본문 전체를 감싸요", "한 페이지에 하나만 써요(5파트 오류)"],
         "main은 낭독기의 '본문으로 건너뛰기'가 도착하는 곳이에요.",
         "main은 이 페이지의 주인공 내용이에요. 머리 header와 바닥 footer를 뺀 소개, 할 줄 아는 것, 시간표, 공부 일기, 연락처, 요즘 듣는 노래를 모두 감쌌어요. 페이지가 길어서 브라우저 화면은 아랫부분이 잘렸어요. main은 한 페이지에 하나만 써요. 두 개를 쓰면 검사기가 오류를 내요. 5파트에서 실제 오류를 봐요.", brw=600, cw=900)

tagslide("section", "section", "section: 제목이 붙는 한 묶음을 감싸요",
         [20, 21, 22, 23, 24, 25, 26, 0, 38, 39, 40, 0, 70], [0, 4, 5, 8, 9, 12], 180,
         [("section", b, 6) for b in PB["section"]],
         ["h2 제목과 그 아래 내용을 한 칸으로", "제목이 없으면 section이 아니라 div예요"],
         "소개, 할 줄 아는 것, 시간표처럼 h2 하나에 section 하나예요.",
         "section은 제목이 붙는 한 묶음이에요. 소개, 할 줄 아는 것, 이번 주 시간표, 공부 일기, 연락처가 h2 제목을 하나씩 달고 있어서 각각 section으로 감쌌어요. 책의 장이나 절과 같아요. 그래서 section 안에는 제목 h2를 먼저 둬요. 제목을 붙일 수 없는 묶음이면 section 대신 div를 써요. 제목 없는 section은 검사기가 경고를 내요.", brw=700, fs=22, cw=700)


def art_extra(ed, br):
    x, y, w, h = br.box(PB["article"][0], 6)
    c = TC["article"]
    o = [obox(x, y, w, h, c, ' id="art-box"', 0, r=8)]
    o.append(f'<div{fly(3, "art-box")} style="position:absolute;left:{1840 - 760}px;top:690px;width:760px;height:200px;background:#FFFFFF;border:4px solid {c};border-radius:14px;padding:22px 28px;display:flex;flex-direction:column;gap:10px">'
             + p(f"font-size:22px;font-weight:700;color:{c}", "blog/first.html로 옮겨도")
             + p(f"font-size:30px;font-weight:700;color:{INK}", "처음 만든 웹 페이지") + p(f"font-size:24px;color:{INK}", "오늘 HTML로 내 프로필 페이지를 만들었어요.") + '</div>')
    o.append(label(1840 - 760, 900, "제목과 글이 그대로 말이 돼요.", c, 24, fade(3)))
    return o


tagslide("article", "article", "article: 따로 떼어 내도 말이 되는 글 한 편",
         list(range(71, 78)), [2, 5], 820, [("section", PB["section"][3], 12), ("article", PB["article"][0], 2, "br")],
         ["일기 한 편, 블로그 글, 댓글, 상품 하나", "section 안에 article이 여러 개 들어가도 돼요"],
         "다른 페이지로 옮겨도 말이 되면 article, 앞뒤를 봐야 말이 되면 section이에요.",
         "article은 따로 떼어 내도 혼자 말이 되는 글 한 편이에요. 공부 일기 칸 안의 일기 '처음 만든 웹 페이지'는 56에서 만든 blog/first.html로 그대로 옮겨도 제목과 내용이 말이 돼요. 그래서 article로 감쌌어요. 블로그 글, 뉴스 기사, 댓글, 쇼핑몰의 상품 하나가 article이에요. 공부 일기 section 안에 일기가 늘어나면 article을 여러 개 넣으면 돼요. 아래 카드는 옮겨 가는 모습을 그린 그림이에요.", extra=art_extra, bh=460)

tagslide("aside", "aside", "aside: 본문 옆에 곁들이는 덤",
         [78, 79, 0, 82, 83, 84, 85, 86, 87], [4, 7], 1207 - 418, [("section", PB["section"][4], 6), ("aside", PB["aside"][0], 6)],
         ["빼도 본문을 읽는 데 문제가 없는 내용", "요즘 듣는 노래, 광고, 관련 글 목록"],
         "CSS가 없어서 아래에 놓였어요. 옆으로 옮기는 건 다음 챕터 CSS가 해요.",
         "aside는 본문 옆에 곁들이는 덤이에요. 요즘 듣는 노래는 빼도 김하늘을 소개하는 데 문제가 없어서 aside로 감쌌어요. 이름처럼 보통은 본문 옆 칸에 놓이지만, CSS가 없는 지금은 위에서 아래로 쌓여서 연락처 아래에 보여요. 자리를 옆으로 옮기는 건 다음 챕터의 CSS가 해요. 낭독기는 aside를 complementary, 보충이라고 불러요.", fs=21)

tagslide("footer", "footer", "footer: 페이지의 바닥. 저작권과 연락처를 담아요",
         list(range(86, 92)), [2, 4], 1207 - 418, [("main", PB["main"][0], 6, "br"), ("footer", PB["footer"][0], 6)],
         ["저작권 줄, 주소, 전화번호, 맨 위로 가는 링크", "main 밖, body 맨 끝에 둬요"],
         "header와 footer는 페이지의 머리와 바닥이에요. main 바깥에 둬요.",
         "footer는 바닥 칸이에요. © 2026 김하늘 저작권 줄을 감쌌어요. 카페 예제처럼 주소와 전화번호를 넣기도 해요. footer는 main 바깥, body 맨 끝에 둬요. header, main, footer 셋이 body를 위에서 아래로 나누는 큰 칸이에요. 낭독기는 페이지 바닥 footer를 contentinfo라고 불러요.")

# ---------- same look, choosing ----------
o = [sec("same")] + head("뜻이 있는 상자", "div 페이지와 이름 있는 태그 페이지는 화면이 똑같아요", K3)
CW_, CH_ = 1160, 724


def cmp_side(shot, names):
    br_ = Br(0, -BR_BAR, CW_, CH_ + BR_BAR, shot, cw=600)
    img = f'<img src="data:image/png;base64,{crop_b64(shot, 0, CH_ / br_.s, 600)}" style="position:absolute;left:0;top:0;width:{CW_}px">'
    out = [f'<div style="position:absolute;inset:0;background:#FFFFFF">{img}</div>']
    for nm, b, pad, at in names:
        x, y, w, h = br_.box(b, pad)
        c = TC[nm] if shot == "profile" else GRAY
        out.append(obox(x, y, w, h, c, "", 4, dash=(shot != "profile")))
        lab = nm if shot == "profile" else "div"
        cw = tw(f"<{lab}>", 22) + 26
        out.append(tagchip(x + w - cw - 6, y + 4 if at == "tr" else y + h - 22 * 1.3 - 8, lab, "", 22))
    return "".join(out)


NM = [("header", PB["header"][0], 8, "br"), ("nav", PB["nav"][0], 0, "tr"), ("main", PB["main"][0], 8, "br"), ("section", PB["section"][0], 0, "tr"), ("section", PB["section"][1], 0, "tr")]
o.append(compare("cmp", 96, 196, CW_, CH_, cmp_side("profile-div", NM), cmp_side("profile", NM), 50))
o.append(f'<div{rise(1)} style="position:absolute;left:1310px;top:220px;width:520px;display:flex;flex-direction:column;gap:28px;word-break:keep-all">'
         + p(f"font-size:30px;font-weight:700;color:{GRAY}", "왼쪽: div로 묶은 페이지")
         + p(f"font-size:30px;font-weight:700;color:{K3}", "오른쪽: 이름 있는 태그로 묶은 페이지")
         + p(f"font-size:28px;line-height:1.5;color:{INK}", "가운데 막대를 좌우로 끌어 보세요. 글자는 한 칸도 안 움직여요.")
         + p(f"font-size:28px;line-height:1.5;color:{SUB}", "상자는 덧그린 그림이에요. 달라진 건 HTML 파일 속 태그 이름뿐이에요.") + '</div>')
o.append(caption("태그 이름은 화면이 아니라 읽는 쪽(사람, 낭독기, 검색 엔진, CSS)을 위해 붙여요.", 960, 2))
W("same", o, "가운데 파란 막대를 끌어서 두 페이지를 비교해 봐요. 왼쪽은 div로만 묶은 페이지, 오른쪽은 header, nav, main, section으로 묶은 페이지예요. 두 캡처는 글자 하나, 줄 하나 다르지 않아요. 태그 이름은 화면 모양을 바꾸지 않아요. 상자와 태그 이름은 칸 자리를 보여 주려고 덧그린 그림이에요. 바뀐 건 파일 속 태그 이름뿐이고, 그 이름은 파일을 읽는 사람, 화면 낭독기, 검색 엔진, 다음 챕터의 CSS가 읽어요. PDF에는 막대가 가운데에 있는 화면이 들어가요." + REAL)

o = [sec("choose")] + head("뜻이 있는 상자", "어느 태그로 감쌀지 위에서부터 차례로 물어봐요", K3)
QS = [("페이지 맨 위의 이름, 인사말, 로고인가요?", "header"), ("다른 페이지나 칸으로 가는 메뉴 묶음인가요?", "nav"), ("머리와 바닥을 뺀 이 페이지의 주인공 내용인가요?", "main"),
      ("다른 페이지로 옮겨도 말이 되는 글 한 편인가요?", "article"), ("빼도 본문을 읽는 데 문제가 없는 덤인가요?", "aside"), ("h2 같은 제목이 붙는 한 묶음인가요?", "section"),
      ("맨 아래 저작권, 주소, 연락처인가요?", "footer"), ("모두 아니면, 묶기만 하는 상자", "div")]
for i, (q, nm) in enumerate(QS):
    y = 200 + i * 88
    o.append(f'<div{rise(1 + i // 3)}{DELAY((i % 3) * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:80px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + num(i + 1, TC[nm], 30) + p(f"flex:1;font-size:30px;color:{INK}", e(q)) + p(f"font-size:28px;color:{GRAY}", "예 →" if nm != "div" else "→")
             + p(f"width:200px;flex:none;font-family:{MONO};font-size:30px;font-weight:700;color:#FFFFFF;background:{TC[nm]};border-radius:10px;padding:4px 0;text-align:center", e(f"<{nm}>")) + '</div>')
o.append(caption("맞는 이름이 있으면 그 태그, 없으면 div예요. 헷갈리면 검사기가 알려 줘요.", 960, 4))
W("choose", o, "태그를 고를 때는 위에서부터 차례로 물어봐요. 페이지 맨 위의 이름과 인사말이면 header, 메뉴 묶음이면 nav, 이 페이지의 주인공 내용 전체면 main이에요. main 안에서는 따로 떼어도 말이 되는 글이면 article, 빼도 되는 덤이면 aside, 제목이 붙는 묶음이면 section이에요. 맨 아래 저작권 줄은 footer예요. 아무것도 맞지 않고 묶기만 하고 싶으면 div를 써요. 완벽하게 고르지 못해도 화면이 깨지지는 않아요. 5파트의 검사기가 잘못 쓴 곳을 알려 줘요.")

# ---------- part 4: attributes ----------
LOG = open(os.path.join(HERE, "demo.log")).read()


def vnu_msgs(rel, info=False):
    """(kind, message, where) of one vnu run in demo.log."""
    m = re.search(r"--format text " + re.escape(rel) + r"\n(.*?)\nDocument checking completed\.( No errors found\.)?", LOG, re.S)
    out, cur = [], None
    for l in m.group(1).split("\n"):
        k = re.match(r"^(Error|Warning|Info): (.*)$", l)
        if k:
            cur = [k.group(1), k.group(2), ""]
            out.append(cur)
        elif l.startswith("From line") and cur:
            a = re.match(r"From line (\d+), column \d+; to line (\d+)", l)
            cur[2] = f"{a.group(1)}번째 줄" if a.group(1) == a.group(2) else f"{a.group(1)}~{a.group(2)}번째 줄"
        elif l.startswith("At line") and cur:
            a = re.match(r"At line (\d+)", l)
            cur[2] = f"{a.group(1)}번째 줄"
    done = "Document checking completed." + (m.group(2) or "")
    return [tuple(x) for x in out if info or x[0] != "Info"], done


o = [sec("id")] + head("속성", "id: 페이지에 하나뿐인 이름. #으로 그 자리로 가요", K4)
t_, n_ = pick(PROF, [9, 10, 11, 12, 13, 14, 15, 0, 78, 79], "auto")
ed = Ed(96, 196, 900, t_, fs=22, nums=n_, tid="ed-id")
o.append(ed.html())
i13, i79 = 4, 9
x1 = ed.cx(i13, t_[i13][:t_[i13].index("#contact")])
o.append(box(1, x1 - 4, ed.ly(i13) + 3, tw("#contact", 22) + 8, 22 * 1.5 - 6, K4, 4, 6))
x2 = ed.cx(i79, t_[i79][:t_[i79].index('id="contact"')])
o.append(box(2, x2 - 4, ed.ly(i79) + 3, tw('id="contact"', 22) + 8, 22 * 1.5 - 6, K4, 4, 6))
br = Br(1080, 196, 760, 724, "profile-contact", url="127.0.0.1:3000/index.html#contact", tid="br-id", cw=480, y0=200)
o.append(br.html())
hy = PB["h2"][4][1] - 507
o.append(obox(br.X(4), br.Y(hy) - 6, 300, 28 * br.s + 12, K4, rise(3), 4))
o.append(tag(br.X(4) + 320, br.Y(hy) + 14 * br.s, "연락처를 누르면 여기로", K4, 3, 24))
ry = ed.top + ed.h + 30
for k, r in enumerate(["56에서 메뉴의 연락처를 누르면 이 자리로 내려왔어요", "한 페이지에 같은 id는 하나만, 띄어쓰기 없이 써요"]):
    o.append(f'<div{rise(4 + k)} style="position:absolute;left:96px;top:{ry + k * 62}px;width:900px;display:flex;flex-direction:row;align-items:center;gap:16px">'
             + p(f"width:14px;height:14px;flex:none;border-radius:50%;background:{K4}", "") + p(f"font-size:28px;color:{INK}", e(r)) + '</div>')
o.append(caption("주소 끝의 #contact가 id=\"contact\"인 태그를 찾아가요.", 960, 6))
W("id", o, "속성은 여는 태그 안에 이름=\"값\"으로 적는 설정이에요. 56에서 href, src, alt를 써 봤어요. 오늘은 어느 태그에나 붙일 수 있는 속성 네 개를 봐요. 첫째 id는 페이지에 하나뿐인 이름이에요. 56에서 연락처 제목에 id=\"contact\"를 붙이고 메뉴 링크를 index.html#contact로 걸었어요. 메뉴의 연락처를 누르면 주소 끝에 #contact가 붙고 브라우저가 그 id를 찾아 내려가요. 오른쪽은 실제로 눌러 본 화면이에요. 이 페이지는 연락처 아래 내용이 짧아서 더 내려가지 못하고, 연락처가 화면 중간쯤에 보여요. 같은 id를 두 번 쓰거나 띄어 쓰면 검사기가 오류를 내요. 5파트에서 봐요." + REAL)

o = [sec("class")] + head("속성", "class: 여러 태그가 같이 쓰는 이름. 다음 챕터 CSS가 읽어요", K4)
CL = ['<section class="card">', '  <h2>소개</h2>', '  ⋯', '</section>', '<section class="card">', '  <h2>할 줄 아는 것</h2>', '  ⋯', '</section>', '<li class="done">파이썬</li>']
ed = Ed(96, 196, 860, CL, fs=26, nums=[20, 21, "", 24, 25, 26, "", 38, ""], tid="ed-class")
o.append(ed.html())
for i in (0, 4):
    x0 = ed.cx(i, '<section ')
    o.append(box(1, x0 - 4, ed.ly(i) + 4, tw('class="card"', 26) + 8, 26 * 1.5 - 8, K4, 4, 6))
o.append(tag(ed.cx(0, '<section class="card">') + 24, ed.cy(0), "같은 이름", K4, 1, 26))
o.append(tag(ed.cx(4, '<section class="card">') + 24, ed.cy(4), "또 써도 돼요", K4, 1, 26))
o.append(note(96, ed.top + ed.h + 24, 860, "설명을 위한 예시예요. 오늘 완성할 페이지에는 class를 넣지 않아요.", SUB, 24, fade(1)))
ROWS = [("", "id", "class"), ("같은 이름을", "페이지에 하나만", "여러 태그에"), ("한 태그에", "이름 하나", 'card big처럼 여럿'), ("어디에 쓰나", "#contact로 이동", "다음 챕터 CSS로 꾸미기")]
for r, (a, b_, c_) in enumerate(ROWS):
    y = 220 + r * 120
    hd = r == 0
    o.append(f'<div{rise(2 + (r > 0))} style="position:absolute;left:1020px;top:{y}px;width:800px;height:110px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:200px;flex:none;font-size:26px;font-weight:700;color:{GRAY}", e(a))
             + p(f"width:260px;flex:none;font-size:{30 if hd else 26}px;font-weight:700;color:{INK};{'font-family:' + MONO if hd else ''}", e(b_))
             + p(f"flex:1;font-size:{30 if hd else 26}px;font-weight:700;color:{K4};{'font-family:' + MONO if hd else ''}", e(c_)) + '</div>')
o.append(caption("class를 붙여도 화면은 그대로예요. 다음 챕터에서 class로 칸을 골라 색을 칠해요.", 960, 4))
W("class", o, "둘째 class는 여러 태그가 같이 쓰는 이름이에요. id가 학번처럼 한 사람에게 하나라면, class는 반 이름처럼 여러 사람이 같이 써요. 소개와 할 줄 아는 것 section에 똑같이 class=\"card\"를 붙일 수 있어요. 한 태그에 class를 여러 개 붙일 때는 class=\"card big\"처럼 띄어 써요. class는 화면을 바꾸지 않아요. 다음 챕터의 CSS가 'card라는 class가 붙은 칸은 테두리를 그려라'처럼 class로 꾸밀 곳을 골라요. 왼쪽 코드는 설명을 위한 예시예요. 오늘 완성할 페이지에는 class를 넣지 않고, 다음 챕터에서 같이 넣어요.")

o = [sec("lang")] + head("속성", "lang: 이 페이지가 무슨 말로 쓰였는지 알려요", K4)
ed = Ed(96, 196, 860, ["<!doctype html>", '<html lang="ko">', "  <head>"], fs=30, tid="ed-lang")
o.append(ed.html())
x0 = ed.cx(1, "<html ")
o.append(box(1, x0 - 4, ed.ly(1) + 4, tw('lang="ko"', 30) + 8, 30 * 1.5 - 8, K4, 4, 6))
o.append(tag(ed.cx(1, '<html lang="ko">') + 24, ed.cy(1), "ko = 한국어 (54)", K4, 1, 28))
LG = [("낭독기", "한국어 발음으로 읽어요"), ("번역 기능", "한국어 페이지라는 걸 알아요"), ("검색 엔진", "한국어 검색에 보여 줘요")]
for k, (a, b_) in enumerate(LG):
    o.append(f'<div{rise(2)}{DELAY(k * 100)} style="position:absolute;left:96px;top:{470 + k * 96}px;width:860px;height:84px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">'
             + p(f"width:200px;flex:none;font-size:30px;font-weight:700;color:{K4}", e(a)) + p(f"font-size:28px;color:{INK}", e(b_)) + '</div>')
msgs, done = vnu_msgs("tools/samples/no-lang.html")
o.append(label(1020, 200, 'lang을 뺀 <html>을 검사하면', GRAY, 26, fade(3)))
o.append(vnu_panel(1020, 250, 800, msgs, done, rise(3), fs=24))
o.append(note(1020, 500, 800, '영어로 쓴 페이지라면 lang="en"이에요. 검사 결과는 Warning이라 고치지 않아도 페이지는 열려요.', SUB, 26, fade(3)))
o.append(caption("lang을 빼도 화면은 같아요. 그래도 검사기는 넣으라고 알려 줘요.", 960, 4))
W("lang", o, "셋째 lang은 페이지가 무슨 말로 쓰였는지 알려 줘요. 54에서 html 여는 태그에 lang=\"ko\"를 넣었어요. ko는 한국어라는 약속이에요. 화면에는 아무 변화가 없지만, 낭독기가 한국어 발음으로 읽고, 브라우저 번역 기능과 검색 엔진도 한국어 페이지라는 걸 알아요. lang을 뺀 파일을 검사기에 넣어 보면 Warning으로 lang 속성을 넣으라고 알려 줘요. 영어 페이지라면 lang=\"en\"이에요." + VNU)

o = [sec("title")] + head("속성", "title 속성: 마우스를 올리면 뜨는 말풍선", K4)
ed = Ed(96, 196, 980, ['<a href="about.html" title="김하늘을 더 자세히 소개해요">소개</a>', "", "<title>김하늘의 프로필</title>"], fs=24, tid="ed-title", nums=[12, "", 5])
o.append(ed.html())
x0 = ed.cx(0, '<a href="about.html" ')
o.append(box(1, x0 - 4, ed.ly(0) + 4, tw('title="김하늘을 더 자세히 소개해요"', 24) + 8, 24 * 1.5 - 8, K4, 4, 6))
o.append(box(3, ed.cx(2, "") - 4, ed.ly(2) + 4, tw("<title>김하늘의 프로필</title>", 24) + 8, 24 * 1.5 - 8, BL, 4, 6))
br = Br(96, 430, 980, 490, "profile", tid="br-title", cw=480)
o.append(br.html())
lx, ly_ = br.X(48 + 18), br.Y(48)
o.append(f'<div{rise(2)} style="position:absolute;left:{lx + 20:.0f}px;top:{ly_ + 30:.0f}px;background:#FFFFFF;border:2px solid #9AA0AB;border-radius:6px;padding:6px 14px;box-shadow:0 4px 10px rgba(0,0,0,0.15)">'
         + p(f"font-size:24px;color:{INK};white-space:nowrap", "김하늘을 더 자세히 소개해요") + '</div>')
o.append(f'<x-shape{rise(2)} kind="ellipse" style="position:absolute;left:{lx - 6:.0f}px;top:{ly_ - 6:.0f}px;width:22px;height:22px;background:{K4}"></x-shape>')
o.append(f'<div{rise(3)} style="position:absolute;left:1160px;top:196px;width:660px;height:150px;background:#E9EBEF;border-radius:16px;padding:24px 28px;display:flex;flex-direction:column;gap:14px">'
         + p(f"font-size:22px;color:{GRAY}", "브라우저 탭 (head의 &lt;title&gt;)")
         + p(f"align-self:flex-start;font-size:26px;color:{INK};background:#FFFFFF;border-radius:10px 10px 0 0;padding:8px 24px", e("김하늘의 프로필")) + '</div>')
o.append(note(1160, 400, 660, "두 title은 이름만 같고 다른 거예요. head의 &lt;title&gt;은 태그, a의 title은 속성이에요.", INK, 28, fade(4)))
o.append(note(1160, 560, 660, "말풍선은 마우스가 있을 때만 떠요. 휴대폰에서는 안 보이니 중요한 내용은 화면 글자로 적어요.", SUB, 26, fade(5)))
o.append(caption("title 속성은 덧붙이는 설명이에요. 꼭 필요한 내용은 넣지 않아요.", 960, 6))
W("title", o, "넷째 title 속성은 마우스를 올리면 잠깐 뜨는 말풍선이에요. 메뉴의 소개 링크에 title=\"김하늘을 더 자세히 소개해요\"를 붙이면 마우스를 올렸을 때 이 글이 떠요. 말풍선은 화면 캡처에 찍히지 않아서 그림으로 그렸어요. 54에서 배운 head의 title 태그와 이름이 같아서 헷갈려요. head의 title은 브라우저 탭에 뜨는 페이지 이름이고, 오늘 배운 title은 아무 태그에나 붙이는 속성이에요. 탭 이름 '김하늘의 프로필'은 실제 페이지에서 읽은 값이에요. 말풍선은 휴대폰이나 키보드로는 보기 어려워서, 꼭 알아야 할 내용은 화면 글자로 적어요." + REAL)

# ---------- part 5: the validator and errors ----------
o = [sec("validator")] + head("검사기와 오류", "W3C 검사기에 붙여 넣으면 잘못 쓴 곳을 알려 줘요", K5)
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:196px;width:820px;height:520px;background:#FFFFFF;border:2px solid {LINE};border-radius:16px;overflow:hidden">'
         + f'<div style="height:{BR_BAR}px;background:#E9EBEF;border-bottom:2px solid #D3D7DE;display:flex;align-items:center;padding:0 20px">'
         + f'<div style="flex:1;height:38px;border-radius:19px;background:#FFFFFF;display:flex;align-items:center;padding:0 20px">' + p(f"font-size:21px;color:{SUB}", "validator.w3.org/nu") + '</div></div>'
         + f'<div style="padding:26px 30px;display:flex;flex-direction:column;gap:18px">'
         + p(f"font-size:30px;font-weight:700;color:{INK}", "Nu Html Checker")
         + f'<div style="display:flex;flex-direction:row;align-items:center;gap:14px">' + p(f"font-size:24px;color:{INK}", "Check by")
         + p(f"font-size:24px;color:{INK};border:2px solid #9AA0AB;border-radius:6px;padding:2px 14px", "text input ▾") + '</div>'
         + p(f"height:180px;font-family:{MONO};font-size:20px;line-height:1.5;color:{SUB};border:2px solid #9AA0AB;border-radius:6px;padding:10px 14px;white-space:pre", e('<!doctype html>\n<html lang="ko">\n  <head>\n    <meta charset="UTF-8" />\n    ⋯'))
         + p(f"align-self:flex-start;font-size:24px;font-weight:700;color:#FFFFFF;background:{BL};border-radius:8px;padding:6px 26px", "Check") + '</div></div>')
STP = ["주소창에 validator.w3.org/nu", "Check by에서 text input 고르기", "index.html 내용을 모두 복사해 붙여 넣기", "Check 누르기"]
for i, t_ in enumerate(STP):
    o.append(f'<div{rise(2)}{DELAY(i * 90)} style="position:absolute;left:96px;top:{740 + i * 50}px;display:flex;flex-direction:row;align-items:center;gap:14px">'
             + num(i + 1, K5, 22) + p(f"font-size:26px;color:{INK}", e(t_)) + '</div>')
msgs, done = vnu_msgs("examples/profile/index.html", info=True)
o.append(label(980, 196, "완성한 프로필 페이지의 결과", GRAY, 26, fade(3)))
o.append(vnu_panel(980, 246, 844, msgs, done, rise(3), fs=23))
for k, (kind, d) in enumerate([("Error", "꼭 고쳐요. HTML 규칙에 어긋나요."), ("Warning", "살펴봐요. 대부분 고치는 게 좋아요."), ("Info", "참고만 해요. Prettier가 붙인 />예요(54).")]):
    c, bg = VK[kind]
    o.append(f'<div{rise(4)}{DELAY(k * 90)} style="position:absolute;left:980px;top:{660 + k * 66}px;display:flex;flex-direction:row;align-items:center;gap:18px">'
             + p(f"width:150px;flex:none;font-size:26px;font-weight:900;color:{c};background:{bg};border-radius:8px;padding:2px 0;text-align:center", kind) + p(f"font-size:26px;color:{INK}", e(d)) + '</div>')
o.append(caption("Error가 없으면 'No errors found'가 나와요. 화면이 멀쩡해도 꼭 한 번 돌려요.", 960, 5))
W("validator", o, "HTML은 잘못 써도 브라우저가 알아서 고쳐서 보여 줘요. 그래서 화면만 보면 틀린 곳을 모르고 지나가요. W3C는 HTML 규칙을 정하는 단체이고, validator.w3.org/nu가 그 규칙으로 파일을 검사해 줘요. Check by에서 text input을 고르고 index.html 내용을 통째로 붙여 넣은 뒤 Check를 눌러요. 결과는 세 가지예요. 빨간 Error는 규칙에 어긋나서 꼭 고쳐야 하고, 주황 Warning은 살펴보고 고치는 게 좋고, 파란 Info는 참고만 해요. 완성한 프로필 페이지는 Info 두 줄만 나왔어요. 줄 끝 /는 Prettier가 붙인 모양이라 그대로 둬도 돼요. 왼쪽 검사기 화면은 그림이고, 오른쪽 결과는 실제 출력을 한국어 줄 번호로만 바꿔 옮겼어요." + VNU, ("p5", "검사기와 오류"))


def errslide(sid, rel, nums, marks, title, good, cap, notes, extra=None, fs=24, msgs=None):
    o = [sec(sid)] + head("검사기와 오류", title, K5)
    lines = read_file(rel)
    t_, n_ = pick(lines, nums, "auto")
    ed = Ed(96, 196, 820, t_, fs=fs, nums=n_, tid="ed-" + sid, fname=os.path.basename(rel))
    o.append(ed.html())
    o += mark_lines(ed, marks, RED, 1, max(tw(t_[i], fs) for i in marks) + 30)
    m, done = msgs or vnu_msgs(rel)
    o.append(vnu_panel(960, 196, 864, m, done, rise(1), fs=22, tid="vnu-" + sid))
    if extra:
        o += extra(ed)
    gy = ed.top + ed.h + 34
    o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{gy:.0f}px;width:820px;background:{GRBG};border:3px solid {GR};border-radius:16px;padding:18px 26px;display:flex;flex-direction:column;gap:8px">'
             + p(f"font-size:24px;font-weight:700;color:{GR}", "✓ 이렇게 고쳐요")
             + p(f"font-family:{MONO};font-size:{fs}px;line-height:1.5;color:{INK};white-space:pre", e("\n".join(good))) + '</div>')
    o.append(caption(cap, 960, 4))
    W(sid, o, notes + VNU)


H1W = " 맨 아래 h1 경고는 예제를 짧게 줄이느라 h1을 빼서 나온 거예요. 완성한 페이지에는 h1이 있어서 안 나와요."
errslide("e-two-main", "tools/samples/e-two-main.html", list(range(8, 16)), [0, 4], "main을 두 번 쓰면 Error예요",
         ["<main>", "  <section>소개 ⋯</section>", "  <section>연락처 ⋯</section>", "</main>"],
         "main은 하나. 나누고 싶으면 main 안에서 section으로 나눠요.",
         "소개와 연락처를 각각 main으로 감싸면 검사기가 Error를 내요. 화면은 멀쩡하게 나와서 검사기 없이는 모르고 지나가요. 문장 뜻은 '보이는 main 요소가 둘 이상 있으면 안 된다'예요. 본문은 한 페이지에 하나라서 그래요. 본문 안을 나누고 싶으면 main 하나 안에 section을 여러 개 둬요." + H1W)

errslide("e-dup-id", "tools/samples/e-dup-id.html", list(range(8, 17)), [1, 5], "같은 id를 두 번 쓰면 Error예요",
         ['<section id="contact"> ⋯ </section>', '<section id="github"> ⋯ </section>'],
         "id는 페이지에 하나뿐인 이름이에요. 두 번째 칸에는 다른 이름을 붙여요.",
         "연락처 section과 GitHub section에 똑같이 id=\"contact\"를 붙였어요. 검사기는 13번째 줄에서 'contact라는 id가 겹친다'는 Error를 내고, 첫 번째 contact가 9번째 줄에 있다고 Warning으로 알려 줘요. 이 상태에서 '연락처로 가기'를 누르면 브라우저는 첫 번째 칸으로만 가요. 두 번째 칸에는 github처럼 다른 이름을 붙여요." + H1W)

errslide("e-no-heading", "tools/samples/e-no-heading.html", list(range(8, 13)), [1, 3], "제목 없는 section은 Warning이에요",
         ["<section>", "  <h2>소개</h2>", "  <p>터미널부터 ⋯</p>", "</section>"],
         "section에는 h2 같은 제목을 달아요. 제목을 붙일 수 없으면 div로 바꿔요.",
         "section 안에 글 p만 있고 제목이 없어요. 검사기는 Warning으로 'section에 제목이 없다, h2~h6으로 제목을 달거나 제목이 필요 없으면 div를 쓰라'고 알려 줘요. 검사기가 고치는 방법을 두 가지 다 적어 줬어요. 소개처럼 제목을 붙일 수 있으면 h2를 넣고, 묶기만 하는 칸이면 div로 바꿔요. Warning이라서 'No errors found'는 그대로 나와요.")


def divp_extra(ed):
    dom = re.search(r"### dom e-div-in-p[^\n]*\n(.*?)\n### ", open(os.path.join(SHOTS, "shots.log")).read(), re.S).group(1)
    dom = re.sub(r"\s+", " ", dom).strip().replace("</p><div>", "</p>\n<div>").replace("</div> <p>", "</div>\n<p>")
    o = [label(960, 470, "브라우저가 고쳐 읽은 모양", GRAY, 24, fade(2))]
    o.append(p(f"position:absolute;left:960px;top:510px;width:864px;font-family:{MONO};font-size:24px;line-height:1.5;color:{INK};background:#FFFFFF;border:2px solid {LINE};border-radius:12px;padding:14px 22px;white-space:pre", e(dom), fade(2)))
    pe = [l for l in LOG.split("\n") if l.startswith("[error] tools/samples/e-div-in-p.html")][0]
    pe = pe.replace("[error] tools/samples/e-div-in-p.html: ", "").split(". It may")[0]
    o.append(label(960, 680, "Prettier도 저장할 때 정리를 멈춰요", GRAY, 24, fade(2)))
    o.append(p(f"position:absolute;left:960px;top:720px;width:864px;font-family:{MONO};font-size:22px;color:{RED};white-space:nowrap", e(pe), fade(2)))
    return o


errslide("e-div-in-p", "tools/samples/e-div-in-p.html", list(range(8, 12)), [2, 3], "p 안에 div를 넣으면 p가 둘로 쪼개져요",
         ["<p>", "  좋아하는 것", "  <span>피아노 연주곡</span>", "</p>"],
         "글 블록 p 안에는 인라인(span, strong, a)만 넣어요.",
         "p 안에 블록 div를 넣었어요. 브라우저는 div를 만나는 순간 p를 닫아 버려요. 실제로 브라우저가 고쳐 읽은 모양을 보면 '좋아하는 것' p가 닫히고, div가 그 밖으로 나오고, 남은 </p>는 빈 p가 돼요. 검사기는 11번째 줄에서 'p가 열려 있지 않은데 </p>가 나왔다'는 Error를 내요. Prettier도 이 파일은 정리하지 못하고 오류를 띄워요. p 안에서 몇 글자를 묶고 싶으면 인라인 span을 써요. 2파트의 블록과 인라인이 여기서 쓰여요.", extra=divp_extra)

errslide("e-id-space", "tools/samples/e-id-space.html", list(range(8, 12)), [0], "id에 띄어쓰기를 넣으면 Error예요",
         ['<section id="my-skills">'],
         "id는 한 낱말로 써요. 띄우고 싶으면 - 를 넣어요.",
         "id 값 my skills 사이에 띄어쓰기가 있어요. 검사기는 'id에는 공백이 들어갈 수 없다'는 Error를 내요. 띄어쓰기는 class에서 이름 여러 개를 나누는 데 쓰는 글자라서 그래요. 두 낱말을 잇고 싶으면 my-skills처럼 - 를 넣어요. 56에서 파일 이름에 띄어쓰기를 넣지 않은 것과 같은 습관이에요." + H1W)

# ---------- part 6: real situations ----------
o = [sec("x-morph")] + head("실제 상황", "과제 1: div 자리에 이름 있는 태그를 넣어요", K6)
NUMS = list(range(8, 20)) + [0, 71, 72, 73, 0, 83, 0, 87, 88, 89, 90]
ta, na = pick(PDIV, NUMS, 2)
tb, nb = pick(PROF, NUMS, 2)
ka = [("s%d" % k if ta[k] == tb[k] else "a%d" % k) for k in range(len(ta))]
kb = [("s%d" % k if ta[k] == tb[k] else "b%d" % k) for k in range(len(tb))]
eda = Ed(96, 196, 960, ta, fs=21, nums=na, tid="ed-xa", attrs=MORPH_FROM(), toks=ka, lh=1.32)
edb = Ed(96, 196, 960, tb, fs=21, nums=nb, tid="ed-xb", attrs=MORPH(1, "ed-xa"), toks=kb, lh=1.32)
o += [eda.html(), edb.html()]
ORDER7 = [("header", "맨 위 이름과 인사말"), ("nav", "메뉴 ul"), ("main", "나머지 본문 전체"), ("section", "h2가 붙은 칸 다섯"), ("article", "공부 일기 한 편"), ("aside", "요즘 듣는 노래"), ("footer", "저작권 줄")]
for i, (nm, d) in enumerate(ORDER7):
    o.append(f'<div{rise(2)}{DELAY(i * 70)} style="position:absolute;left:1120px;top:{200 + i * 96}px;width:700px;height:84px;display:flex;flex-direction:row;align-items:center;gap:22px;border-bottom:2px solid {LINE}">'
             + p(f"width:190px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:#FFFFFF;background:{TC[nm]};border-radius:10px;padding:4px 0;text-align:center", e(f"<{nm}>")) + p(f"font-size:28px;color:{INK}", e(d)) + '</div>')
o.append(caption("여는 태그와 닫는 태그를 짝으로 같이 바꿔요. 저장하면 Prettier가 줄을 맞춰요.", 960, 3))
W("x-morph", o, "이제 수업 과제를 마무리해요. 1파트에서 div로 묶어 둔 파일에서 div 자리에 이름 있는 태그를 넣어요. 오른쪽 순서대로 header, nav, main, section, article, aside, footer를 하나씩 바꿔요. 여는 태그 <div>를 <header>로 바꿨으면 짝이 되는 닫는 </div>도 </header>로 바꿔요. 짝을 찾기 어려우면 VS Code에서 여는 태그를 클릭해 보세요. 짝이 되는 닫는 태그에 표시가 생겨요. 처음부터 div 없이 시작해도 돼요. start 장의 파일에서 칸마다 감싸면 같은 결과가 나와요. 편집기는 시간표처럼 긴 곳을 점 세 개로 줄였어요.", ("p6", "실제 상황"))

o = [sec("x-final")] + head("실제 상황", "완성한 프로필 페이지의 평면도", K6)
fh = 920 - 196
fw = (fh - BR_BAR) / 1207 * 900
br = Br(96, 196, fw, fh, "profile", tid="br-final")
o.append(br.html())
LMK = [("header", PB["header"][0], 6, "br"), ("nav", PB["nav"][0], 1, "tr"), ("main", PB["main"][0], 6, "none")] + [("section", b, 1, "tr") for b in PB["section"]] + [("article", PB["article"][0], -3, "tr"), ("aside", PB["aside"][0], 1, "tr"), ("footer", PB["footer"][0], 3, "none")]
for k, (nm, b, pad, at) in enumerate(LMK):
    o.append(obr(br, b, nm, rise(1) + DELAY(k * 60), pad=pad, fs=16, at=at, chip=at != "none"))
x_, y_, w_, h_ = br.box(PB["main"][0], 6)
o.append(tag(x_ + w_ + 14, y_ + h_ / 2, "<main>", GR, 1, 24, mono=True))
x_, y_, w_, h_ = br.box(PB["footer"][0], 3)
o.append(tag(x_ + w_ + 14, y_ + h_ / 2, "<footer>", SLATE, 1, 24, mono=True))
tx = 96 + fw + 200
o.append(label(tx, 200, "낭독기가 받는 큰 칸", GRAY, 26, fade(2)))
big_ = [l for l in condense(aria_lines("profile")) if re.match(r"^(  )?- (banner|navigation|main|article|complementary|contentinfo)", l)]
o.append(tree(tx, 250, big_, fs=26, lh=1.6, attrs=fade(2)))
CNT = [("header", "1"), ("nav", "1"), ("main", "1"), ("section", "5"), ("article", "1"), ("aside", "1"), ("footer", "1")]
o.append(f'<div{rise(3)} style="position:absolute;left:{tx:.0f}px;top:560px;width:{1824 - tx:.0f}px;display:flex;flex-direction:row;flex-wrap:wrap;gap:16px">'
         + "".join(p(f"font-family:{MONO};font-size:26px;font-weight:700;color:#FFFFFF;background:{TC[n]};border-radius:10px;padding:4px 16px", e(f"<{n}> × {c}")) for n, c in CNT) + '</div>')
o.append(note(tx, 720, 1824 - tx, "main은 하나, section은 h2마다 하나, footer는 맨 아래 하나예요. 화면 글자는 58까지와 한 글자도 다르지 않아요.", INK, 28, fade(4)))
o.append(caption("과제 완성: 같은 화면, 이름 있는 칸 일곱 가지.", 960, 5))
W("x-final", o, "완성한 프로필 페이지 전체예요. 왼쪽 실제 화면 위에 칸마다 상자와 태그 이름을 덧그렸어요. header 안에 nav, main 안에 section 다섯 개와 article 하나, aside 하나가 있고, 맨 아래 footer가 있어요. 오른쪽은 낭독기가 받는 구조에서 큰 칸만 골라 적은 거예요. 화면 글자는 58까지 만든 페이지와 똑같아요. 바뀐 건 칸의 이름이에요." + REAL + ARIA)

o = [sec("x-check")] + head("실제 상황", "과제 2: 저장하고, 검사기로 확인하고 끝내요", K6)
pl = re.search(r"\$ npx [^\n]*prettier --check examples/[^\n]*\n(.*?)\n\n", LOG, re.S).group(1).split("\n")
o.append(label(96, 200, "저장할 때 Prettier가 정리한 결과를 다시 검사하면", GRAY, 26))
o.append(p(f"position:absolute;left:96px;top:250px;width:820px;font-family:{MONO};font-size:24px;line-height:1.6;color:#E6E6E6;background:#1F1F1F;border-radius:16px;padding:22px 28px;white-space:pre", e("\n".join(pl)) + f'\n<span style="color:{"#7EE2A8"}">✓</span>'))
msgs, done = vnu_msgs("examples/profile/index.html", info=True)
o.append(label(980, 200, "검사기 결과", GRAY, 26, fade(1)))
o.append(vnu_panel(980, 250, 844, msgs, done, rise(1), fs=22))
CHK = ["header, nav, main, section, article, aside, footer를 썼어요", "main은 하나, section마다 h2 제목이 있어요", "id=\"contact\"는 한 번만, 띄어쓰기 없이", "html에 lang=\"ko\"가 있어요", "검사기에 Error가 없어요"]
for i, t_ in enumerate(CHK):
    o.append(f'<div{rise(2)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{560 + i * 70}px;width:1728px;display:flex;flex-direction:row;align-items:center;gap:18px">'
             + p(f"width:40px;height:40px;flex:none;border-radius:8px;background:{GR};color:#FFFFFF;font-size:28px;font-weight:900;line-height:40px;text-align:center", "✓") + p(f"font-size:30px;color:{INK}", e(t_)) + '</div>')
o.append(caption("다섯 줄이 모두 맞으면 과제 완성이에요.", 960, 3))
W("x-check", o, "마지막으로 확인해요. VS Code에서 저장하면 Prettier가 들여쓰기를 맞춰 줘요. 왼쪽은 정리된 파일을 Prettier로 다시 검사한 결과예요. 더 고칠 게 없다는 뜻이에요. 수강생은 저장만 하면 되고, 이 명령은 강사가 같은 검사를 돌려 본 거예요. 다음은 검사기예요. index.html을 붙여 넣고 Check를 누르면 Info 두 줄과 No errors found가 나와요. 아래 다섯 가지 체크 목록이 모두 맞으면 과제 완성이에요." + VNU)

o = [sec("x-cafe")] + head("실제 상황", "카페 하루 첫 페이지도 같은 칸으로 나눠요", K6)
t_, n_ = pick(CAFE, [8, 9, 10, 0, 13, 14, 15, 16, 17, 18, 0, 22, 23, 0, 26, 27, 28, 0, 31, 32, 0, 35, 36, 37, 0, 40], "auto")
ed = Ed(96, 180, 900, t_, fs=20, nums=n_, tid="ed-cafe", folder="cafe-site", lh=1.3)
o.append(ed.html())
CB = B["cafe"]
br = Br(1040, 180, 700, 62 + 701 * 700 / 760, "cafe", url="127.0.0.1:3000/index.html", tid="br-cafe", cw=760)
o.append(br.html())
CL_ = [("header", CB["header"][0], 6, "tr"), ("nav", CB["nav"][0], 1, "none"), ("main", CB["main"][0], 6, "none")] + [("section", b, 1, "tr") for b in CB["section"]] + [("article", b, -3, "tr") for b in CB["article"]] + [("aside", CB["aside"][0], 1, "tr"), ("footer", CB["footer"][0], 4, "tr")]
for k, (nm, b, pad, at) in enumerate(CL_):
    o.append(obr(br, b, nm, rise(1) + DELAY(k * 60), pad=pad, fs=16, at=at, chip=at != "none"))
for nm in ("nav", "main"):
    x_, y_, w_, h_ = br.box(CB[nm][0], 6 if nm == "main" else 1)
    o.append(tag(x_ + w_ + 10, y_ + h_ / 2, f"<{nm}>", TC[nm], 1, 20, mono=True))
o.append(caption("메뉴 하나하나가 article, 주소와 전화번호는 footer예요.", 975, 2))
W("x-cafe", o, "두 번째 예제는 56부터 만든 카페 하루의 첫 페이지예요. 카페 이름과 메뉴 링크는 header와 nav로, 오늘의 메뉴와 여는 시간은 main 안의 section으로 감쌌어요. 카페라테와 아메리카노는 메뉴 하나하나가 따로 떼어도 말이 되니까 article이에요. 이번 주 행사는 빼도 되는 덤이라 aside, 주소와 전화번호는 footer예요. 메뉴는 56처럼 | 로 이은 링크라서 ul 없이 nav로 바로 감쌌어요. 이 페이지도 검사기에서 Error 없이 통과했어요." + REAL + VNU)

# ---------- closing ----------
o = [sec("trouble")] + head("정리", "막히면 검사기 결과의 첫 줄부터 읽어요", RED)
TBL = [("화면이 하나도 안 바뀌었어요", "정상이에요. 칸 이름은 화면을 바꾸지 않아요", "검사기로 확인"),
       ("Error: A document must not include more than one visible “main” element.", "main을 두 번 썼어요", "main 하나 + section"),
       ("Error: Duplicate ID “contact”.", "같은 id를 두 번 썼어요", "id=\"github\"처럼 다른 이름"),
       ("Warning: Section lacks heading. Consider using “h2”-“h6” elements ...", "section에 제목이 없어요", "h2 넣기, 아니면 div"),
       ("Error: No “p” element in scope but a “p” end tag seen.", "p 안에 블록(div)을 넣었어요", "<span>으로 바꾸기"),
       ("저장해도 Prettier가 줄을 안 맞춰요", "태그 짝이 안 맞거나 p 안에 div가 있어요", "여는 태그, 닫는 태그 짝 보기")]
for i, (q, a_, cmd) in enumerate(TBL):
    o.append(f'<div data-build-in="rise order {i // 2 + 1}" style="position:absolute;left:96px;top:{190 + i * 120}px;width:1728px;height:120px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:4px">' + p(f"font-size:24px;font-weight:700;color:{RED};white-space:nowrap", e(q)) + p(f"font-size:26px;color:{INK}", e(a_)) + '</div>'
             + p(f"width:470px;flex:none;font-family:{MONO};font-size:24px;font-weight:700;color:{GR};white-space:pre", '✓ ' + e(cmd)) + '</div>')
o.append(caption("화면이 멀쩡해도 검사기를 한 번 돌려요. Error부터 고쳐요.", 940, 4))
W("trouble", o, "막히면 이 표를 봐요. 첫째, 화면이 안 바뀌는 건 고장이 아니에요. 칸 이름은 원래 화면을 바꾸지 않아요. 둘째부터 다섯째는 검사기가 실제로 내는 문장이에요. main 두 개, 겹친 id, 제목 없는 section, p 안의 div예요. 마지막으로 저장해도 Prettier가 줄을 맞추지 않으면 태그 짝이 어긋났거나 p 안에 div가 들어간 경우가 많아요. 여는 태그를 클릭해서 짝이 되는 닫는 태그를 찾아봐요.", ("trouble", "정리"))

o = [sec("recap")] + head("정리", "칸마다 이름 붙이기: 언제 어떤 태그를 쓰나요", K1)
RC = [("header", "페이지 맨 위의 이름, 인사말", "김하늘, 인사말, 메뉴"), ("nav", "메뉴 링크 묶음", "홈, 소개, 연락처"), ("main", "주인공 내용 전체 (하나만)", "소개부터 요즘 듣는 노래까지"),
      ("section", "제목이 붙는 한 묶음", "소개, 할 줄 아는 것, 시간표 …"), ("article", "떼어 내도 말이 되는 글", "공부 일기 한 편"), ("aside", "빼도 되는 덤", "요즘 듣는 노래"),
      ("footer", "맨 아래 저작권, 연락처", "© 2026 김하늘"), ("div", "맞는 이름이 없을 때 묶기만", "다음 챕터 CSS에서 자주 써요")]
for i, (nm, d, ex) in enumerate(RC):
    y = 190 + i * 86
    o.append(f'<div{rise(1 + i // 4)}{DELAY((i % 4) * 70)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:80px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:200px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:#FFFFFF;background:{TC[nm]};border-radius:10px;padding:4px 0;text-align:center", e(f"<{nm}>"))
             + p(f"width:640px;flex:none;font-size:30px;font-weight:700;color:{INK}", e(d)) + p(f"font-size:26px;color:{SUB}", e(ex)) + '</div>')
o.append(caption("다음 챕터: class로 칸을 골라 CSS로 색과 자리를 정해요.", 940, 3))
W("recap", o, "오늘 배운 태그를 언제 쓰는지 정리해요. 페이지 맨 위는 header, 메뉴 묶음은 nav, 주인공 내용 전체는 main 하나예요. main 안에서 제목이 붙는 묶음은 section, 떼어 내도 말이 되는 글은 article, 빼도 되는 덤은 aside예요. 맨 아래는 footer예요. 맞는 이름이 없으면 div로 묶어요. 속성 id는 하나뿐인 이름, class는 같이 쓰는 이름, lang은 페이지의 말, title은 말풍선이에요. 다음 챕터에서는 오늘 나눈 칸과 class를 골라서 CSS로 색을 칠하고, aside를 본문 옆으로 옮겨요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 페이지 뼈대</h2>']
SK = ['<html lang="ko">', '  <body>', '    <header>', '      <nav> 메뉴 ul </nav>', '      <h1>김하늘</h1>', '    </header>', '    <main>', '      <section> <h2>소개</h2> ⋯ </section>',
      '      <section> <h2>공부 일기</h2>', '        <article> <h3>처음 만든 웹 페이지</h3> ⋯ </article>', '      </section>', '      <aside> 요즘 듣는 노래 </aside>', '    </main>', '    <footer> © 2026 김하늘 </footer>', '  </body>', '</html>']
ed = Ed(96, 180, 1040, SK, fs=24, tid="ed-cheat", lh=1.4, nums=list(range(1, 17)))
o.append(ed.html())
CS = [("속성", 'id="contact"  하나뿐인 이름, #contact로 이동\nclass="card"  같이 쓰는 이름 (다음 챕터 CSS)\nlang="ko"  페이지의 말\ntitle="..."  마우스를 올리면 뜨는 말풍선'),
      ("블록과 인라인", "블록: div, p, h1~h6, ul, table, 오늘 배운 칸 태그\n인라인: span, a, strong, img\np 안에는 인라인만"),
      ("검사", "저장하면 Prettier가 줄 맞추기\nvalidator.w3.org/nu → text input → Check")]
y = 180
for k, d in CS:
    n_ = d.count("\n") + 1
    h = 54 + n_ * 36
    o.append(f'<div style="position:absolute;left:1190px;top:{y}px;width:634px;height:{h}px;display:flex;flex-direction:column;gap:6px;border-bottom:2px solid {LINE}">'
             + p(f"font-size:26px;font-weight:700;color:{K4}", e(k)) + p(f"font-size:22px;line-height:1.6;color:{INK};white-space:pre", e(d)) + '</div>')
    y += h + 24
W("cheatsheet", o, "오늘 만든 페이지 뼈대를 한 장에 모았어요. 다음 페이지를 만들 때도 header, main, footer 세 칸부터 나누고, main 안을 section, article, aside로 나눠요. 오른쪽은 속성 네 개, 블록과 인라인, 검사 방법이에요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "start", "why", "why-reader", "big",
        "block", "inline", "divspan",
        "minimal", "header", "nav", "main", "section", "article", "aside", "footer", "same", "choose",
        "id", "class", "lang", "title",
        "validator", "e-two-main", "e-dup-id", "e-no-heading", "e-div-in-p", "e-id-space",
        "x-morph", "x-final", "x-check", "x-cafe", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.update({"p4": {"description": "속성", "start": "id"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "big"), ("Archive", K2, "블록과 인라인", "block", "divspan"), ("Home", K3, "뜻이 있는 상자", "minimal", "choose"),
          ("Key", K4, "속성", "id", "title"), ("Warning", K5, "검사기와 오류", "validator", "e-id-space"), ("Star", K6, "실제 상황", "x-morph", "x-cafe")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:44px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}–{page["start"]}쪽은 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 div로만 묶은 페이지의 불편함과 낭독기가 읽는 모습을 보고, 2파트에서 블록과 인라인을 나눠요. 3파트는 header, nav, main, section, article, aside, footer를 하나씩 프로필 페이지에 붙여요. 4파트는 id, class, lang, title 속성이에요. 5파트는 W3C 검사기와 자주 나는 오류 다섯 가지, 6파트는 수업 과제를 완성하고 카페 페이지에도 써 보는 실제 상황이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T09:00:00Z"}, "lists": "css", "title": "의미 있는 태그로 페이지 완성하기 (HTML 6)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
