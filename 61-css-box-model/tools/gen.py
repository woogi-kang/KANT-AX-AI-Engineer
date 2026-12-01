"""Generates every slide of the CSS box model deck (61) and slides/deck.json.

Story: chapter 60 changed the colors and fonts of the profile page (김하늘) but the text still sticks to the left edge of
the window. Part 1: one border on every tag shows that each tag is a box, the four layers (content, padding, border,
margin) as one picture, the same numbers in F12's box diagram, and the margins the browser already gives (body 8px,
p 16px, ul 40px). Part 2: padding and margin side by side, one, two and four values read clockwise, one-side properties,
the profile page before and after (slider). Part 3: border (width, style, color), border-radius for a round photo, an
article turned into a card line by line. Part 4: width and max-width, margin: 0 auto, block against inline, and the
300px that becomes 360px until box-sizing: border-box. Part 5: margin that merges, border without solid, margin: 0 auto
without a width. Part 6: the profile as a centered column, article cards for the blog and the cafe menu, header and footer
bands, 카페 하루 in the same rules. Then trouble, recap, cheat sheet.

Every browser picture is a real Chromium screenshot (tools/shots.js, served at 127.0.0.1:3000 like Live Preview). Each CSS
stage of the profile page (tools/stages/s0.css to s6.css, s6 is examples/profile/style.css) is loaded for its own
screenshot. Every number in F12's box diagram is read from the browser (computed style) and kept in tools/out/shots.log.
Drawings that are not a browser screenshot (the layer picture, F12's diagram) are drawn in the slide with the same CSS the
chapter teaches, and the notes say so.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review read for this deck):
1. one focal object per slide: the layer picture, the browser window or the editor; the rest small (framing.md 1)
2. terms are labelled on the picture with leader tags in the layer's own color, not in cards (annotations.md)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the browser window runs to the bottom edge of its column (craft.md, Restraint; framing.md 4)
5. values move instead of swapping: the 360px total counts up, the layers come in from the inside out
   (motion.md, Changing text and values)
6. a comparison changes one thing (teaching.md, Making a comparison): the same page before and after one rule
7. one color per layer on every slide: content blue, padding green, border purple, margin orange (craft.md, Color and looks)
8. real chrome only where it helps: VS Code dark editor (54's look) and a browser bar with the Live Preview address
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
WEB = "#E8590C"   # web chapters' eyebrow color
CSSC = "#1F6FEB"   # CSS chapters' eyebrow color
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
        c = (SYNFN(l) if l != "⋯" else f'<span style="color:{ED_LN}">⋯</span>') if l else "&#160;"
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

# ---------- the four layers: one color each, every slide ----------
LC = {"content": (BL, "#DCE6FA", "#8FAEEA"), "padding": (GR, "#D8EFE3", "#8CCBA9"), "border": (PUR, "#E4DCF6", PUR), "margin": (OR, "#F7E9CF", "#E0B268")}
LK = {"content": "content", "padding": "padding", "border": "border", "margin": "margin"}
KO = {"content": "내용", "padding": "안쪽 여백", "border": "테두리", "margin": "바깥 여백"}


def _rect(x, y, w, h, color, bg, attrs="", dash=False, bw=0, r=10, extra=""):
    b = f"border:{bw}px {'dashed' if dash else 'solid'} {color};" if bw else ""
    return f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;box-sizing:border-box;background:{bg};{b}border-radius:{r}px;{extra}"></div>'


def boxes4(x, y, w, h, m=76, b=40, pd=76, attrs=None, labels=True, fs=26, content=None, nums=None, numfs=26):
    """Four nested rectangles drawn as siblings (margin, border, padding, content from the back to the front) so each one can
    enter on its own step. attrs(name) gives the data-build-in for a layer; nums gives (name, text) per side."""
    at = attrs or (lambda k: "")
    out = []
    ix = {"margin": 0, "border": m, "padding": m + b, "content": m + b + pd}
    for k in ("margin", "border", "padding", "content"):
        c, bg, edge = LC[k]
        o = ix[k]
        out.append(_rect(x + o, y + o, w - 2 * o, h - 2 * o, c, bg if k != "border" else "#B9A6EA", at(k), dash=(k == "margin"), bw=3 if k == "margin" else 0, r=14 if k == "margin" else 6))
        if labels:
            t = {"margin": o + 10, "border": o + (b - fs) / 2 - 2, "padding": o + 8, "content": None}[k]
            if t is not None:
                out.append(p(f"position:absolute;left:{x + o + 18:.0f}px;top:{y + t:.0f}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.2;color:{c if k != 'border' else '#FFFFFF'}", e(LK[k]), at(k)))
    if content is not None:
        cx, cy, cw, ch = x + ix["content"], y + ix["content"], w - 2 * ix["content"], h - 2 * ix["content"]
        out.append(f'<div{at("content")} style="position:absolute;left:{cx:.0f}px;top:{cy:.0f}px;width:{cw:.0f}px;height:{ch:.0f}px;display:flex;align-items:center;justify-content:center">' + content + '</div>')
    if nums:
        for k, side, txt in nums:
            o = ix[k]
            band = {"margin": m, "border": b, "padding": pd}[k]
            c = LC[k][0] if k != "border" else "#FFFFFF"
            wd, ht = w - 2 * o, h - 2 * o
            if side == "t":
                px_, py_ = x + o + wd / 2, y + o + band / 2
            elif side == "b":
                px_, py_ = x + o + wd / 2, y + o + ht - band / 2
            elif side == "l":
                px_, py_ = x + o + band / 2, y + o + ht / 2
            else:
                px_, py_ = x + o + wd - band / 2, y + o + ht / 2
            out.append(p(f"position:absolute;left:{px_ - 40:.0f}px;top:{py_ - numfs * 0.62:.0f}px;width:80px;text-align:center;font-family:{MONO};font-size:{numfs}px;font-weight:700;line-height:1.2;color:{c}", e(txt), at(k)))
    return "".join(out)


# ---------- CSS in the editor (54's Dark Modern colors) ----------
CS = {"sel": "#D7BA7D", "prop": "#9CDCFE", "num": "#B5CEA8", "kw": "#CE9178", "col": "#CE9178", "punct": "#CCCCCC", "com": "#6A9955"}


def cval(v):
    out = []
    for t in re.split(r"(\s+|,)", v):
        if not t:
            continue
        if t.isspace() or t == ",":
            out.append(e(t).replace(" ", "&#160;"))
        elif re.match(r"^-?[\d.]+(px|%|em|rem)?$", t):
            out.append(f'<span style="color:{CS["num"]}">{e(t)}</span>')
        elif t.startswith("#"):
            out.append(f'<span style="color:{CS["col"]}">{e(t)}</span>')
        elif t.startswith('"') or t.startswith("'"):
            out.append(f'<span style="color:{CS["kw"]}">{e(t)}</span>')
        else:
            out.append(f'<span style="color:{CS["kw"]}">{e(t)}</span>')
    return "".join(out)


def csyn(line):
    ind = len(line) - len(line.lstrip())
    sp = "&#160;" * ind
    s = line.strip()
    if s.startswith("/*"):
        return sp + f'<span style="color:{CS["com"]}">{e(s)}</span>'
    if s in ("}", "},"):
        return sp + f'<span style="color:{CS["punct"]}">{e(s)}</span>'
    if s.endswith("{") or s.endswith(","):
        return sp + f'<span style="color:{CS["sel"]}">{e(s[:-1] if s.endswith("{") else s)}</span>' + (f'<span style="color:{CS["punct"]}">&#160;{{</span>' if s.endswith("{") else "")
    m = re.match(r"^([a-z-]+):\s*(.*?);?$", s)
    if m:
        semi = f'<span style="color:{CS["punct"]}">;</span>' if s.endswith(";") else ""
        return sp + f'<span style="color:{CS["prop"]}">{m.group(1)}</span><span style="color:{CS["punct"]}">:&#160;</span>{cval(m.group(2))}{semi}'
    return sp + f'<span style="color:{CS["punct"]}">{e(s)}</span>'


SYNFN = csyn
SHOTS_LOG = open(os.path.join(SHOTS, "shots.log")).read()


def cssfile(name, start=1, end=None):
    ln = open(os.path.join(HERE, "stages", name + ".css")).read().rstrip("\n").split("\n")
    return ln


def csel(lines, pat):
    """The lines of the first rule whose selector line contains pat (up to the closing brace)."""
    for i, l in enumerate(lines):
        if l.strip().endswith("{") and pat in l:
            j = i
            while lines[j].strip() != "}":
                j += 1
            return lines[i:j + 1]
    raise KeyError(pat)


def shotimg(name, y0, y1, w, cw=SHOT_W):
    """A cropped screenshot as a bare <img> (no browser chrome) for slides that show a piece of the page."""
    return f'<img src="data:image/png;base64,{crop_b64(name, y0, y1, cw)}" style="width:{w}px;display:block">'


def chipc(text, color, bg, fs=26, attrs=""):
    return chip(text, color, bg, fs, attrs)


def dim_h(x1, x2, y, text, color, attrs="", fs=24, tcolor=None):
    """A horizontal dimension line with end ticks and its value above it."""
    tc = tcolor or color
    return (f'<div{attrs} style="position:absolute;left:{x1:.0f}px;top:{y - 2:.0f}px;width:{x2 - x1:.0f}px;height:4px;background:{color}"></div>'
            f'<div{attrs} style="position:absolute;left:{x1 - 2:.0f}px;top:{y - 14:.0f}px;width:4px;height:28px;background:{color}"></div>'
            f'<div{attrs} style="position:absolute;left:{x2 - 2:.0f}px;top:{y - 14:.0f}px;width:4px;height:28px;background:{color}"></div>'
            + p(f"position:absolute;left:{x1:.0f}px;top:{y - fs - 18:.0f}px;width:{x2 - x1:.0f}px;text-align:center;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{tc};white-space:nowrap", e(text), attrs))


def dim_v(x, y1, y2, text, color, attrs="", fs=24, side="r"):
    tx = x + 22 if side == "r" else x - 22 - tw(text, fs)
    return (f'<div{attrs} style="position:absolute;left:{x - 2:.0f}px;top:{y1:.0f}px;width:4px;height:{y2 - y1:.0f}px;background:{color}"></div>'
            f'<div{attrs} style="position:absolute;left:{x - 14:.0f}px;top:{y1 - 2:.0f}px;width:28px;height:4px;background:{color}"></div>'
            f'<div{attrs} style="position:absolute;left:{x - 14:.0f}px;top:{y2 - 2:.0f}px;width:28px;height:4px;background:{color}"></div>'
            + p(f"position:absolute;left:{tx:.0f}px;top:{(y1 + y2) / 2 - fs * 0.7:.0f}px;font-family:{MONO};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", e(text), attrs))


B = BOXES
PROF_LABEL = "127.0.0.1:3000/index.html"

DEF = json.loads(re.search(r"### browser defaults \(no CSS\)\n(.*)", SHOTS_LOG).group(1))
COMP = json.loads(re.search(r"### computed final profile\n(.*)", SHOTS_LOG).group(1))

# ---------- cover ----------
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 61</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">박스 모델로<br>여백과 테두리 주기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">모든 태그는 상자예요<br>안쪽 여백, 테두리, 바깥 여백을 CSS로 정해요</p>']
cov.append(f'<div id="cov-card" style="position:absolute;left:1180px;top:170px;width:620px;height:740px;background:#FFFFFF;border-radius:24px"></div>')
cov.append(boxes4(1220, 230, 540, 620, m=70, b=34, pd=60, attrs=lambda k: rise({"content": 2, "padding": 3, "border": 4, "margin": 5}[k]), fs=24,
                  content=p(f"font-family:{SANS};font-size:34px;font-weight:700;color:{BL}", "김하늘")))
cov.append(shine(6, "cov-h1"))
W("cover", cov, "모든 태그는 안쪽부터 내용, 안쪽 여백, 테두리, 바깥 여백 네 겹으로 된 상자예요. 60에서 색과 글꼴을 바꿨지만 글자가 창 왼쪽 끝에 붙어 있었어요. 오늘은 여백과 테두리를 줘서 페이지답게 만들어요. 고치는 파일은 style.css 하나예요.")
ORDER.append("toc")

# ---------- setup ----------
o = [sec("setup")] + head("들어가기", "60에서 만든 profile 폴더의 style.css를 이어서 고쳐요", WEB)
TREE = [("profile/", INK, 0, True, None), (".vscode/", GRAY, 1, True, "54 실행 설정"), ("about.html", GRAY, 1, False, "56"), ("blog/", GRAY, 1, True, None),
        ("images/", GRAY, 1, True, None), ("me.png", GRAY, 2, False, "56 사진"), ("index.html", GRAY, 1, False, "그대로 둬요"), ("style.css", WEB, 1, False, "오늘 고칠 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 220 + i * 74
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:32px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 32) + 30, y + 32, t_, WEB if c_ == WEB else GRAY, 1, 26))
STEPS = [("VS Code에서 profile 폴더 열기", "54"), ("index.html을 Live Preview로 띄우기", "127.0.0.1:3000"), ("style.css를 고치고 저장하면 화면이 바뀌어요", "60"), ("Prettier가 CSS도 저장할 때 정리해요", "54 설정 그대로")]
for i, (t_, s2) in enumerate(STEPS):
    y = 250 + i * 150
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, WEB, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("HTML 파일은 건드리지 않아요. 오늘 쓰는 규칙은 모두 style.css 안에 넣어요.", 940, 6))
W("setup", o, "60에서 만든 profile 폴더를 그대로 써요. VS Code에서 폴더를 열고 index.html을 Live Preview로 띄워 둬요. 주소는 127.0.0.1:3000/index.html이에요. 오늘은 style.css에 규칙을 더해 가요. 60에서 head에 style.css를 연결해 뒀으니 index.html은 고치지 않아요.")

# ---------- why ----------
o = [sec("why")] + head("왜 필요한가", "60에서 색은 바꿨는데 페이지처럼 안 보여요", CSSC)
br = Br(96, 190, 780, 800, "profile-s0", PROF_LABEL, 0, tid="br-why")
o.append(br.html())
S = br.s
PAINS = [("글자가 창 왼쪽 끝에 붙어 있어요", (0, 104, 470, 120)), ("머리 띠가 본문에 딱 붙어 있어요", (0, 206, 900, 66)), ("사진 모서리가 각져 있어요", (0, 282, 216, 216))]
pcol = [RED, OR, BL]
for i, (t_, (bx, by, bw, bh)) in enumerate(PAINS):
    o.append(box(i + 1, round(br.X(bx + 4)), round(br.Y(by)), round(bw * S - 4), round(bh * S), pcol[i], 5, 10))
    y = 250 + i * 190
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:1000px;top:{y}px;width:824px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, pcol[i], 44) + p(f"font-size:36px;font-weight:700;line-height:1.35;color:{INK};word-break:keep-all", e(t_)) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:1000px;top:830px;width:824px">' + p(f"font-size:30px;line-height:1.5;color:{SUB};word-break:keep-all", "세 가지 모두 여백, 테두리, 모양을 정하면 풀려요. 그 규칙을 박스 모델이 정해요.") + '</div>')
W("why", o, "60까지 만든 프로필 화면이에요. 색과 글꼴은 바뀌었지만 세 가지가 눈에 걸려요. 첫째, 글자가 창 왼쪽 끝에 바짝 붙어 있어요. 둘째, 파란 머리 띠와 본문 사이에 간격이 없고 화면 폭 끝까지 늘어나요. 셋째, 사진 모서리가 각져 있어요. 세 가지 모두 태그의 상자를 어떻게 꾸미느냐의 문제예요." + REAL + FONTN)

# ---------- smallest example ----------
o = [sec("smallest")] + head("가장 작은 예제", "한 줄만 써도 문단이 상자였다는 게 보여요", CSSC)
ed = Ed(96, 196, 780, ["p {", "  border: 1px solid black;", "}"], fname="style.css", fs=42, nums=[1, 2, 3], tid="ed-small", lh=1.55, h=420, folder="profile")
o.append(ed.html())
o.append(lspot(1, 96, 196, 780, 420, ed.ly(1), 42 * 1.55, ED_BG, CSSC))
br = Br(930, 196, 890, 560, "one-border", "127.0.0.1:3000/box.html", 0, tid="br-small", title="문단도 상자", cw=900)
o.append(br.html())
b1, b2 = B["one-border"]["p"][:2]
for k, bb in enumerate((b1, b2)):
    x_, y_, w_, h_ = br.box(bb, 0)
    o.append(spot(2 + k, round(x_), round(y_), round(w_), round(h_), pad=14, r=10))
o.append(tag(96, 700, "글자는 짧아도 상자는 창 끝까지 이어져요", RED, 2, 34, lead=False))
o.append(tag(96, 780, "문단 둘은 상자 둘이에요", BL, 3, 34, lead=False))
o.append(spot_off(4))
o.append(caption("태그 하나가 상자 하나예요. border는 그 상자의 가장자리를 눈에 보이게 해 줘요.", 800, 4, 930, 890))
W("smallest", o, "p에 테두리 한 줄을 주면 문단이 상자였다는 게 보여요. 글자는 짧은데 테두리는 창 끝까지 이어져요. p가 블록 태그라서 한 줄 전체를 차지하기 때문이에요. 59에서 본 블록이 바로 이 상자예요. border의 값 1px solid black은 뒤에서 하나씩 풀어요." + REAL + FONTN)

# ---------- every tag is a box ----------
o = [sec("map")] + head("가장 작은 예제", "모든 태그에 테두리를 걸면 상자 지도가 나와요", CSSC)
ed = Ed(96, 196, 640, ["* {", "  border: 1px solid red;", "}"], fname="style.css", fs=30, nums=[1, 2, 3], tid="ed-map", lh=1.55, h=290)
o.append(ed.html())
br = Br(800, 190, 1020, 790, "profile-s1", PROF_LABEL, 20, tid="br-map")
o.append(br.html())
bs = B["profile-s1"]
nx, ny, nw, nh = br.box(bs["nav"][0])
ux, uy, uw, uh = br.box(bs["ul"][0])
hx, hy, hw, hh = br.box(bs["header"][0])
o.append(box(1, round(hx), round(hy + 4), round(hw), round(hh - 10), BL, 5, 10))
o.append(box(2, round(nx), round(ny), round(nw), round(nh), TEAL, 5, 10))
o.append(box(3, round(ux), round(uy), round(uw), round(uh), OR, 5, 10))
o.append(f'<div style="position:absolute;left:96px;top:560px;width:640px;display:flex;flex-direction:column;gap:44px">'
         + "".join(f'<div{rise(i + 1)} style="display:flex;flex-direction:row;align-items:center;gap:18px">' + chip(n_, "#FFFFFF", c_, 34) + p(f"font-size:34px;font-weight:700;color:{INK}", e(t_)) + '</div>'
                   for i, (n_, c_, t_) in enumerate([("header", BL, "머리 상자 안에"), ("nav", TEAL, "메뉴 상자가 있고"), ("ul", OR, "목록 상자가 또 들어 있어요")])) + '</div>')
o.append(caption("상자 안에 상자가 들어 있어요. 이 지도를 보는 눈이 오늘의 목표예요.", 970, 4, 96, 640))
W("map", o, "별표 선택자는 모든 태그를 고르는 선택자예요. 모든 태그에 빨간 테두리를 걸면 페이지가 상자 안의 상자로 보여요. header 안에 nav가, nav 안에 ul이 들어 있어요. 28에서 본 상자 안의 상자와 같은 모양이에요. 확인이 끝나면 이 규칙은 지워요." + REAL + FONTN)

# ---------- the four layers ----------
o = [sec("layers")] + head("큰 그림", "모든 상자는 안쪽부터 네 겹이에요", CSSC)
o.append(boxes4(96, 190, 900, 770, m=100, b=50, pd=100, fs=30, attrs=lambda k: rise({"content": 1, "padding": 2, "border": 3, "margin": 4}[k]),
                content=p(f"font-family:{SANS};font-size:34px;font-weight:700;color:{BL};line-height:1.5;text-align:center", f'<span style="font-family:{MONO};font-size:30px">content</span><br>글자, 그림, 표')))
ROWS = [("content", "내용", "선물 그 자체예요. 글자, 그림, 표가 들어가요."), ("padding", "안쪽 여백", "선물과 상자 벽 사이 완충재예요. 배경색이 칠해져요."),
        ("border", "테두리", "상자 벽이에요. 선의 굵기, 모양, 색을 정해요."), ("margin", "바깥 여백", "상자와 상자 사이 빈 자리예요. 투명해서 색이 없어요.")]
for i, (k, ko, d) in enumerate(ROWS):
    c = LC[k][0]
    y = 210 + i * 180
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:1080px;top:{y}px;width:744px;display:flex;flex-direction:column;gap:10px;border-left:10px solid {c};padding-left:26px">'
             + f'<div style="display:flex;flex-direction:row;align-items:center;gap:18px">' + chip(k, "#FFFFFF" if k != "margin" else "#FFFFFF", c, 30) + p(f"font-size:36px;font-weight:700;color:{INK}", e(ko)) + '</div>'
             + p(f"font-size:28px;line-height:1.45;color:{SUB};word-break:keep-all", e(d)) + '</div>')
W("layers", o, "상자는 안쪽부터 내용, 안쪽 여백, 테두리, 바깥 여백 네 겹이에요. 선물 상자로 생각하면 쉬워요. 선물이 내용이고, 선물과 상자 벽 사이의 완충재가 안쪽 여백이에요. 상자 벽이 테두리고, 상자와 상자 사이 빈 자리가 바깥 여백이에요. 안쪽 여백에는 배경색이 칠해지지만 바깥 여백은 투명해요. 이 장의 그림은 같은 규칙을 슬라이드에 직접 그린 거예요.")

# ---------- F12 ----------
o = [sec("f12")] + head("큰 그림", "F12의 박스 그림에서 실제 숫자를 볼 수 있어요", CSSC)
ART = B["profile-s6"]["article"][0]
y0 = ART[1] - 130
br = Br(96, 190, 820, 722, "profile-s6", PROF_LABEL, y0, tid="br-f12")
o.append(br.html())
ax_, ay_, aw_, ah_ = br.box(ART, 0)
S = br.s
o.append(obox(ax_, ay_, aw_, ah_, PUR, ' id="art-f12" data-build-in="fade order 1"', 3, r=int(12 * S), fill="rgba(140,182,192,0.0)"))
# padding tint (four strips) and margin-bottom strip, drawn like the browser's hover overlay
pt, pr, pb, pl = 16 * S, 20 * S, 16 * S, 20 * S
bw_ = 2 * S
for (x_, y_, w_, h_) in [(ax_ + bw_, ay_ + bw_, aw_ - 2 * bw_, pt), (ax_ + bw_, ay_ + ah_ - bw_ - pb, aw_ - 2 * bw_, pb), (ax_ + bw_, ay_ + bw_ + pt, pl, ah_ - 2 * bw_ - pt - pb), (ax_ + aw_ - bw_ - pr, ay_ + bw_ + pt, pr, ah_ - 2 * bw_ - pt - pb)]:
    o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{x_:.0f}px;top:{y_:.0f}px;width:{w_:.0f}px;height:{h_:.0f}px;background:rgba(31,138,76,0.28)"></div>')
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{ax_ + bw_ + pl:.0f}px;top:{ay_ + bw_ + pt:.0f}px;width:{aw_ - 2 * bw_ - pl - pr:.0f}px;height:{ah_ - 2 * bw_ - pt - pb:.0f}px;background:rgba(36,89,201,0.14)"></div>')
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{ax_:.0f}px;top:{ay_ + ah_:.0f}px;width:{aw_:.0f}px;height:{16 * S:.0f}px;background:rgba(224,178,104,0.5)"></div>')
o.append(cursor(1, target="art-f12"))
cwid, chei = COMP["article"]["w"] - 4 - 40, COMP["article"]["h"] - 4 - 32
o.append(boxes4(1000, 190, 820, 700, m=110, b=60, pd=110, fs=28, attrs=lambda k: rise(2),
                nums=[("margin", "t", "0"), ("margin", "r", "0"), ("margin", "b", "16"), ("margin", "l", "0"),
                      ("border", "t", "2"), ("border", "r", "2"), ("border", "b", "2"), ("border", "l", "2"),
                      ("padding", "t", "16"), ("padding", "r", "20"), ("padding", "b", "16"), ("padding", "l", "20")], numfs=30,
                content=p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{BL}", f"{cwid:.0f} × {chei:.0f}")))
o.append(label(1000, 915, "article 하나의 값이에요. 단위는 px(화면 점 하나)예요.", SUB, 28, rise(3)))
o.append(spot(3, 1000, 190, 820, 700, pad=10, r=18, dim=0.45))
o.append(spot_off(4))
W("f12", o, "크롬에서 F12를 누르고 Elements에서 태그를 고르면 오른쪽 아래에 박스 그림이 나와요. 마우스를 태그에 올리면 화면에서도 같은 색으로 칠해져요. 파랑이 내용, 초록이 안쪽 여백, 보라가 테두리, 주황이 바깥 여백이에요. 왼쪽은 공부 일기의 article이에요. 테두리 2px, 안쪽 여백 위아래 16px 좌우 20px, 아래 바깥 여백 16px이에요. 개발자 도구 화면은 실제 값을 읽어 와서 슬라이드에 그린 그림이에요." + REAL + FONTN)

# ---------- browser defaults ----------
o = [sec("defaults")] + head("큰 그림", "CSS를 안 써도 브라우저가 여백을 조금씩 줘요", CSSC)
br = Br(96, 190, 780, 790, "profile-s0", PROF_LABEL, 0, tid="br-def")
o.append(br.html())
S = br.s
b0 = B["profile-s0"]
h1x, h1y, h1w, h1h = b0["h1"][0]
m1 = 21.44
for (yy, hh) in [(h1y - m1, m1), (h1y + h1h, m1)]:
    o.append(f'<div data-build-in="fade order 2" style="position:absolute;left:{br.X(8):.0f}px;top:{br.Y(yy):.0f}px;width:{884 * S:.0f}px;height:{hh * S:.0f}px;background:rgba(224,178,104,0.55)"></div>')
o.append(f'<div data-build-in="fade order 1" style="position:absolute;left:{br.X(0):.0f}px;top:{br.Y(0):.0f}px;width:{8 * S:.0f}px;height:{(790 - 62):.0f}px;background:rgba(224,178,104,0.8)"></div>')
ux, uy, uw, uh = b0["ul"][0]
o.append(f'<div data-build-in="fade order 3" style="position:absolute;left:{br.X(ux):.0f}px;top:{br.Y(uy):.0f}px;width:{40 * S:.0f}px;height:{uh * S:.0f}px;background:rgba(31,138,76,0.4)"></div>')
DROWS = [("margin", "body", f"margin: {DEF['body']['marginLeft']}", "창 가장자리와 글자 사이", 1), ("margin", "h1", f"위아래 margin: {DEF['h1']['marginTop']}", "제목이 위아래로 떨어져 있어요", 2),
         ("margin", "p", f"위아래 margin: {DEF['p']['marginTop']}", "문단 사이 간격", 2), ("padding", "ul", f"왼쪽 padding: {DEF['ul']['paddingLeft']}", "목록 점이 안쪽으로 들어간 이유", 3)]
for i, (k, tg, v, d, od) in enumerate(DROWS):
    c = LC[k][0]
    y = 220 + i * 150
    o.append(f'<div{rise(od)} style="position:absolute;left:960px;top:{y}px;width:860px;display:flex;flex-direction:column;gap:8px;border-left:10px solid {c};padding-left:26px">'
             + '<div style="display:flex;flex-direction:row;align-items:center;gap:18px">' + chip(tg, "#FFFFFF", c, 30) + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{INK}", e(v)) + '</div>'
             + p(f"font-size:28px;color:{SUB}", e(d)) + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:960px;top:850px;width:860px">' + p(f"font-size:30px;line-height:1.5;color:{INK};word-break:keep-all;font-weight:700", "이 값들은 브라우저의 기본 규칙이에요. 오늘은 우리 규칙으로 덮어써요.") + '</div>')
W("defaults", o, "아무 CSS도 안 쓴 페이지에도 여백이 있어요. 브라우저가 기본 규칙으로 미리 줘 둔 거예요. body에는 8px 바깥 여백이 있어서 글자가 창에 딱 붙지는 않아요. 제목과 문단에도 위아래 바깥 여백이 있고, ul에는 왼쪽 안쪽 여백 40px이 있어서 목록 점이 안쪽으로 들어가요. 그래서 우리가 쓴 값이 기본값을 덮어쓴다고 생각하면 돼요. 숫자는 이 브라우저에서 실제로 읽은 값이에요." + REAL + FONTN)

# ---------- padding and margin side by side ----------
o = [sec("pad-margin")] + head("안쪽 여백과 바깥 여백", "padding은 상자 안쪽, margin은 상자 바깥이에요", CSSC)
PMC = ["p {", "  background-color: #cfe0ff;", "  padding: 24px;", "  margin: 40px;", "}"]
ed = Ed(96, 196, 700, PMC, fname="style.css", fs=32, nums=[1, 2, 3, 4, 5], tid="ed-pm", lh=1.55, h=380, folder="profile")
o.append(ed.html())
o.append(lspot(1, 96, 196, 700, 380, ed.ly(2), 32 * 1.55, ED_BG, GR))
o.append(lspot(2, 96, 196, 700, 380, ed.ly(3), 32 * 1.55, ED_BG, OR))
br = Br(850, 196, 970, 520, "pad-margin", "127.0.0.1:3000/pm.html", 0, tid="br-pm", title="padding과 margin", cw=620)
o.append(br.html())
S = br.s
pa, pb = B["pad-margin"]["p"]
x_, y_, w_, h_ = pa
# margin outline (dashed orange) and padding band (green frame)
o.append(obox(br.X(x_ - 40), br.Y(y_ - 40), min((w_ + 80) * S, 850 + 970 - 10 - br.X(x_ - 40)), (h_ + 80) * S, OR, rise(2), 4, dash=True, r=6))
for (xx, yy, ww, hh) in [(x_, y_, w_, 24), (x_, y_ + h_ - 24, w_, 24), (x_, y_ + 24, 24, h_ - 48), (x_ + w_ - 24, y_ + 24, 24, h_ - 48)]:
    o.append(f'<div{rise(1)} style="position:absolute;left:{br.X(xx):.0f}px;top:{br.Y(yy):.0f}px;width:{ww * S:.0f}px;height:{hh * S:.0f}px;background:rgba(31,138,76,0.35)"></div>')
o.append(dim_v(br.X(x_ + w_ - 12), br.Y(y_), br.Y(y_ + 24), "24px", GR, rise(1), 26, side="l"))
o.append(dim_h(br.X(x_ - 40), br.X(x_), br.Y(y_ + h_ / 2), "40px", OR, rise(2), 20))
o.append(tag(96, 650, "padding: 배경색이 칠해지는 안쪽이에요", GR, 1, 32, lead=False))
o.append(tag(96, 730, "margin: 색이 없는 바깥 빈 자리예요", OR, 2, 32, lead=False))
o.append(spot_off(3))
o.append(caption("두 문단 사이는 40px이에요. 40px 두 개가 더해지지 않아요.", 760, 3, 850, 970))
W("pad-margin", o, "padding과 margin은 둘 다 여백이지만 자리가 달라요. padding은 상자 안쪽이라 배경색이 같이 칠해져요. margin은 상자 바깥이라 색이 없어요. 파란 배경 안쪽에서 글자와 가장자리 사이가 padding 24px, 파란 상자와 옆 상자 사이가 margin 40px이에요. 위아래 문단 사이가 80px이 아니라 40px인 건 오류 파트에서 다시 봐요." + REAL + FONTN)

# ---------- one, two, four values ----------
o = [sec("values")] + head("안쪽 여백과 바깥 여백", "값을 하나, 둘, 넷 쓰면 방향이 달라져요", CSSC)
VC = [".a {", "  padding: 20px;", "}", ".b {", "  padding: 10px 40px;", "}", ".c {", "  padding: 10px 40px 20px 60px;", "}"]
ed = Ed(96, 196, 800, VC, fname="style.css", fs=30, nums=list(range(1, 10)), tid="ed-vals", lh=1.5, folder="profile")
o.append(ed.html())
br = Br(960, 196, 860, 650, "values", "127.0.0.1:3000/values.html", 0, tid="br-vals", title="값 개수", cw=520)
o.append(br.html())
S = br.s
dv = B["values"]["div"]
descs = ["네 방향 모두 20px", "위아래 10px, 좌우 40px", "위 10, 오른쪽 40, 아래 20, 왼쪽 60"]
for i, (bb, d_) in enumerate(zip(dv, descs)):
    xx, yy, ww, hh = br.box(bb, 0)
    o.append(lspot(i + 1, 96, 196, 800, ed.h, ed.ly(i * 3 + 1), 30 * 1.5, ED_BG, BL))
    o.append(tag(xx, yy + hh + 32, d_, BL if i == 0 else (TEAL if i == 1 else MAG), i + 1, 28, lead=False))
o.append(lspot_off(4))
o.append(caption("값이 하나면 모두 같고, 둘이면 위아래와 좌우, 넷이면 시계 방향이에요.", 970, 4, 96, 1728))
W("values", o, "padding과 margin은 값을 몇 개 쓰느냐에 따라 뜻이 달라요. 값 하나면 네 방향 모두 같은 크기예요. 값 둘이면 첫째가 위아래, 둘째가 좌우예요. 값 넷이면 위, 오른쪽, 아래, 왼쪽 순서로 시계 방향이에요. 오른쪽 화면은 세 규칙을 실제로 적용한 거예요. 흰 글자 상자 둘레의 파란 띠가 padding이에요." + REAL + FONTN)

# ---------- clockwise ----------
o = [sec("clockwise")] + head("안쪽 여백과 바깥 여백", "값 넷은 12시 방향부터 시계처럼 읽어요", CSSC)
KC = [BL, OR, TEAL, MAG]
parts_v = ["10px", "40px", "20px", "60px"]
toks = "".join(f'<span{MARK(i + 1)} style="color:{KC[i]};background:{["#E5ECFA", "#F7EEDD", "#E2F2F3", "#F6E7EF"][i]};border-radius:8px;padding:2px 10px;margin-right:12px">{v}</span>' for i, v in enumerate(parts_v))
o.append(p(f"position:absolute;left:96px;top:300px;font-family:{MONO};font-size:42px;font-weight:700;color:{INK};white-space:nowrap", "padding: " + toks + ";"))
SIDE = [("위", "top"), ("오른쪽", "right"), ("아래", "bottom"), ("왼쪽", "left")]
for i, (ko, en) in enumerate(SIDE):
    y = 470 + i * 110
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:96px;top:{y}px;display:flex;flex-direction:row;align-items:center;gap:22px">' + num(i + 1, KC[i], 40)
             + p(f"font-size:38px;font-weight:700;color:{INK};width:150px", ko) + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{KC[i]}", f"padding-{en}: {parts_v[i]}") + '</div>')
cx, cy, cw_, ch_ = 1000, 260, 780, 580
PT, PR, PB, PL = 55, 100, 70, 130
o.append(_rect(cx, cy, cw_, ch_, GR, "#D8EFE3", "", r=14))
o.append(_rect(cx + PL, cy + PT, cw_ - PL - PR, ch_ - PT - PB, BL, "#FFFFFF", "", r=8, bw=3))
o.append(p(f"position:absolute;left:{cx + PL}px;top:{cy + PT + (ch_ - PT - PB) / 2 - 24}px;width:{cw_ - PL - PR}px;text-align:center;font-size:36px;font-weight:700;color:{BL}", "내용"))
pos = [(cx + PL + (cw_ - PL - PR) / 2, cy + PT / 2 - 18), (cx + cw_ - PR / 2, cy + ch_ / 2 - 18), (cx + PL + (cw_ - PL - PR) / 2, cy + ch_ - PB / 2 - 18), (cx + PL / 2, cy + ch_ / 2 - 18)]
for i, ((px_, py_), v) in enumerate(zip(pos, parts_v)):
    o.append(p(f"position:absolute;left:{px_ - 50:.0f}px;top:{py_:.0f}px;width:100px;text-align:center;font-family:{MONO};font-size:32px;font-weight:900;color:{KC[i]}", v, rise(i + 1)))
o.append(p(f"position:absolute;left:{cx}px;top:{cy - 56}px;font-size:30px;font-weight:700;color:{GRAY}", "12시에서 시작해 시계 방향으로 한 바퀴"))
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:930px;display:flex;flex-direction:row;align-items:center;gap:20px">' + chip("padding: 10px 40px;", INK, "#ECEDEF", 30) + p(f"font-size:30px;color:{INK}", "값 둘은 위아래 10px, 좌우 40px예요.") + '</div>')
W("clockwise", o, "값 넷은 시계를 읽듯이 12시 방향의 위에서 시작해요. 위, 오른쪽, 아래, 왼쪽 순서예요. 10px 40px 20px 60px이면 위 10, 오른쪽 40, 아래 20, 왼쪽 60이에요. 값 둘은 위아래와 좌우를 한 번에 정하는 줄임 표기예요. 값 둘을 위아래 10px, 좌우 40px로 읽으면 돼요. margin도 읽는 순서가 똑같아요.")

# ---------- one side ----------
o = [sec("one-side")] + head("안쪽 여백과 바깥 여백", "한 방향만 바꿀 때는 이름 뒤에 방향을 붙여요", CSSC)
GRID = [("padding", GR, "#D8EFE3"), ("border", PUR, "#E4DCF6"), ("margin", OR, "#F7EEDD")]
for r_, (nm, c, bg) in enumerate(GRID):
    y = 220 + r_ * 130
    for c_, d in enumerate(["top", "right", "bottom", "left"]):
        x = 96 + c_ * 432
        o.append(p(f"position:absolute;left:{x}px;top:{y}px;width:400px;font-family:{MONO};font-size:30px;font-weight:700;line-height:1.2;color:{c};background:{bg};border-radius:10px;padding:14px 0;text-align:center", f"{nm}-{d}", rise(r_ + 1) + DELAY(c_ * 60)))
o.append(p(f"position:absolute;left:96px;top:620px;font-size:32px;font-weight:700;color:{INK}", "카드 사이 간격만 주고 싶을 때는 이렇게 써요."))
ed = Ed(96, 690, 700, ["article {", "  margin-bottom: 16px;", "}"], fname="style.css", fs=32, nums=[1, 2, 3], tid="ed-os", lh=1.5, folder="profile", attrs=rise(4))
o.append(ed.html())
cf = B["cafe"]["article"]
bro = Br(850, 620, 970, 360, "cafe", "127.0.0.1:3000/index.html", cf[0][1] + cf[0][3] - 120, tid="br-os", title="카페 하루", cw=900)
o.append(f'<div{rise(4)}>' + bro.html() + '</div>')
gx = bro.X(cf[0][0] + cf[0][2]) + 22
o.append(dim_v(gx, bro.Y(cf[0][1] + cf[0][3]), bro.Y(cf[1][1]), "16px", OR, rise(5), 28))
W("one-side", o, "한 방향만 바꾸고 싶으면 이름 뒤에 방향을 붙여요. margin-top, margin-right, margin-bottom, margin-left처럼요. padding과 border도 같아요. 카페 하루의 메뉴 카드는 아래쪽 바깥 여백만 16px 줬어요. 두 카드 사이가 정확히 16px이에요. 값 넷을 한 줄에 쓰는 것보다 바꾸는 방향이 하나일 때 읽기 쉬워요." + REAL + FONTN)

# ---------- before and after (slider) ----------
def crop_img(name, y0, y1, w, cw=SHOT_W):
    return f'<img src="data:image/png;base64,{crop_b64(name, y0, y1, cw)}" style="position:absolute;left:0;top:0;width:{w}px;display:block">'


CMP_W, CMP_H = 1728, 700
CMP_CSS = round(CMP_H / (CMP_W / SHOT_W))
o = [sec("before-after")] + head("안쪽 여백과 바깥 여백", "padding 한 줄을 넣으면 글자가 가장자리에서 떨어져요", CSSC)
ba1 = Br(96, 196, 840, 690, "profile-s0", PROF_LABEL, 0, tid="br-ba1")
ba2 = Br(984, 196, 840, 690, "profile-s2", PROF_LABEL, 0, tid="br-ba2")
o.append(ba1.html())
o.append(ba2.html())
o.append(label(96, 915, "60에서 끝난 화면", RED, 30))
o.append(label(984, 915, "오늘 규칙 두 개를 넣은 화면", GR, 30, fade(1)))
o.append(f'<div style="position:absolute;left:96px;top:975px;display:flex;flex-direction:row;align-items:center;gap:16px">' + chip("body { margin: 0; }", BL, "#E5ECFA", 28) + chip("header, main, footer { padding: 24px; }", GR, "#D8EFE3", 28) + '</div>')
W("before-after", o, "왼쪽은 60에서 끝난 화면이고 오른쪽은 규칙 두 개를 더한 화면이에요. body의 바깥 여백을 0으로 하고, header, main, footer에 안쪽 여백 24px을 줬어요. 글자가 창 가장자리에서 24px 떨어져서 읽기 편해졌어요." + REAL + FONTN)

# ---------- border ----------
o = [sec("border")] + head("테두리와 카드", "border는 굵기, 모양, 색을 한 줄에 써요", CSSC)
parts_b = [("2px", "굵기", BL, "#E5ECFA"), ("solid", "모양", OR, "#F7EEDD"), ("#2459c9", "색", TEAL, "#E2F2F3")]
toks = "".join(f'<span{MARK(i + 1)} style="color:{c};background:{bg};border-radius:8px;padding:2px 10px;margin-right:12px">{e(v)}</span>' for i, (v, k, c, bg) in enumerate(parts_b))
o.append(p(f"position:absolute;left:96px;top:210px;font-family:{MONO};font-size:54px;font-weight:700;color:{INK};white-space:nowrap", "border: " + toks + ";"))
for i, (v, k, c, bg) in enumerate(parts_b):
    x = 96 + 190 + i * 0
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:{[326, 550, 760][i] - 40}px;top:290px;display:flex;flex-direction:column;align-items:center;gap:6px">' + p(f"font-size:30px;font-weight:700;color:{c}", e("↑ " + k)) + '</div>')
ROW1 = [("solid", "실선", "2px"), ("dashed", "점선", "2px"), ("dotted", "동그란 점", "3px")]
for i, (st, ko, w_) in enumerate(ROW1):
    x = 96 + i * 590
    o.append(f'<div{rise(4)}{DELAY(i * 80)} style="position:absolute;left:{x}px;top:430px;width:540px;height:150px;box-sizing:border-box;border:{w_} {st} {BL};border-radius:0;background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{OR}", st) + p(f"font-size:28px;color:{SUB}", ko) + '</div>')
ROW2 = ["1px", "4px", "10px"]
for i, w_ in enumerate(ROW2):
    x = 96 + i * 590
    o.append(f'<div{rise(5)}{DELAY(i * 80)} style="position:absolute;left:{x}px;top:660px;width:540px;height:150px;box-sizing:border-box;border:{w_} solid {BL};background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{BL}", w_) + p(f"font-size:28px;color:{SUB}", "굵기") + '</div>')
o.append(caption("모양을 빼면 선이 안 보여요. solid, dashed, dotted 세 가지를 먼저 써 봐요.", 900, 5))
W("border", o, "border는 세 가지를 한 줄에 써요. 굵기, 모양, 색이에요. 2px solid #2459c9는 굵기 2px, 실선, 파란색이에요. 모양은 solid가 실선, dashed가 점선, dotted가 동그란 점이에요. 굵기는 숫자와 px를 붙여 써요. 이 장의 상자는 슬라이드에 같은 CSS로 직접 그렸어요.")

# ---------- radius ----------
ME = base64.b64encode(open(os.path.join(HERE, "..", "examples", "profile", "images", "me.png"), "rb").read()).decode()
o = [sec("radius")] + head("테두리와 카드", "border-radius로 모서리를 둥글게 깎아요", CSSC)
RAD = [("0", "0", "기본값, 각진 모서리"), ("24px", "24px", "모서리만 살짝"), ("50%", "50%", "정사각형 사진은 동그라미")]
for i, (v, r, d) in enumerate(RAD):
    x = 96 + i * 590
    o.append(f'<img id="face{i}" src="data:image/png;base64,{ME}"{rise(i + 1)} style="position:absolute;left:{x + 85}px;top:220px;width:370px;height:370px;border-radius:{r};display:block">')
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:{x}px;top:630px;width:540px;display:flex;flex-direction:column;align-items:center;gap:8px">'
             + p(f"font-family:{MONO};font-size:38px;font-weight:700;color:{PUR}", f"border-radius: {v};") + p(f"font-size:28px;color:{SUB}", e(d)) + '</div>')
o.append(grow(4, "face2"))
o.append(caption("가로와 세로가 같은 사진에 50%를 주면 동그란 프로필 사진이 돼요.", 900, 4))
W("radius", o, "border-radius는 모서리를 깎는 속성이에요. 0이면 각진 그대로예요. 24px처럼 px를 쓰면 모서리를 그 크기만큼 둥글게 깎아요. 50%는 가로세로 절반씩 깎는다는 뜻이라서, 정사각형 사진이면 동그라미가 돼요. 프로필 사진 me.png가 400 곱하기 400 정사각형이라 잘 맞아요. 사진은 슬라이드에 같은 CSS로 직접 그렸어요.")

# ---------- card ----------
o = [sec("card")] + head("테두리와 카드", "article에 규칙 다섯 줄이면 카드가 돼요", CSSC)
CARD = ["article {", "  border: 2px solid #c9ced8;", "  border-radius: 12px;", "  background-color: #ffffff;", "  padding: 16px 20px;", "  margin-bottom: 16px;", "}"]
ed = Ed(96, 196, 800, CARD, fname="style.css", fs=30, nums=list(range(1, 8)), tid="ed-card", lh=1.55, folder="profile")
o.append(ed.html())
AR = B["profile-s3"]["article"][0]
bro = Br(940, 196, 880, 700, "profile-s3", PROF_LABEL, AR[1] - 130, tid="br-card")
o.append(bro.html())
S = bro.s
ax_, ay_, aw_, ah_ = bro.box(AR, 0)
bw_, pt_, pl_ = 2 * S, 16 * S, 20 * S
colors = [PUR, PUR, GRAY, GR, OR]
# line 2: border, 3: radius, 4: background, 5: padding, 6: margin-bottom
for k in range(5):
    o.append(lspot(k + 1, 96, 196, 800, ed.h, ed.ly(k + 1), 30 * 1.55, ED_BG, colors[k]))
o.append(obox(ax_, ay_, aw_, ah_, PUR, fade(1), 5, r=int(12 * S)))
o.append(obox(ax_ + 4, ay_ + 4, aw_ - 8, ah_ - 8, PUR, fade(2), 5, r=int(12 * S) - 2))
o.append(f'<div{fade(3)} style="position:absolute;left:{ax_ + bw_:.0f}px;top:{ay_ + bw_:.0f}px;width:{aw_ - 2 * bw_:.0f}px;height:{ah_ - 2 * bw_:.0f}px;border-radius:{int(12 * S)}px;background:rgba(36,89,201,0.10)"></div>')
for (x_, y_, w_, h_) in [(ax_ + bw_, ay_ + bw_, aw_ - 2 * bw_, pt_), (ax_ + bw_, ay_ + ah_ - bw_ - pt_, aw_ - 2 * bw_, pt_), (ax_ + bw_, ay_ + bw_ + pt_, pl_, ah_ - 2 * bw_ - 2 * pt_), (ax_ + aw_ - bw_ - pl_, ay_ + bw_ + pt_, pl_, ah_ - 2 * bw_ - 2 * pt_)]:
    o.append(f'<div{fade(4)} style="position:absolute;left:{x_:.0f}px;top:{y_:.0f}px;width:{w_:.0f}px;height:{h_:.0f}px;background:rgba(31,138,76,0.30)"></div>')
o.append(f'<div{fade(5)} style="position:absolute;left:{ax_:.0f}px;top:{ay_ + ah_:.0f}px;width:{aw_:.0f}px;height:{16 * S:.0f}px;background:rgba(224,178,104,0.55)"></div>')
o.append(tag(96, 720, "border 테두리, border-radius 둥근 모서리", PUR, 1, 30, lead=False))
o.append(tag(96, 780, "background-color 카드 바탕", BL, 3, 30, lead=False))
o.append(tag(96, 840, "padding 글자와 테두리 사이", GR, 4, 30, lead=False))
o.append(tag(96, 900, "margin-bottom 다음 카드와의 간격", OR, 5, 30, lead=False))
o.append(lspot_off(6))
W("card", o, "article 규칙 다섯 줄로 공부 일기가 카드로 바뀌어요. 한 줄씩 짚어 가요. border가 테두리, border-radius가 둥근 모서리, background-color가 카드 바탕이에요. padding으로 글자와 테두리 사이를 띄우고, margin-bottom으로 다음 카드와의 간격을 줘요. 오른쪽에 줄마다 바뀌는 곳을 칠했어요." + REAL + FONTN)

# ---------- width and max-width ----------
o = [sec("width")] + head("크기", "max-width는 상자가 이 크기보다 넓어지지 않게 막아요", CSSC)
b3 = Br(96, 190, 840, 700, "profile-s3", PROF_LABEL, 0, tid="br-w3")
b4 = Br(984, 190, 840, 700, "profile-s4a", PROF_LABEL, 0, tid="br-w4")
o.append(b3.html())
o.append(b4.html())
o.append(label(96, 905, "규칙 없음: 창 폭만큼 넓어져요", SUB, 28))
m4 = B["profile-s4a"]["main"][0]
S = b4.s
o.append(dim_h(b4.X(m4[0]), b4.X(m4[0] + m4[2]), 605, "max-width: 720px", TEAL, rise(1), 28))
o.append(label(984, 905, "max-width: 720px를 준 화면", TEAL, 28, fade(1)))
ed = Ed(96, 950, 600, ["max-width: 720px;"], fname="style.css", fs=30, nums=[8], tid="ed-w", lh=1.3, h=92, folder="profile", attrs=rise(2))
o.append(caption("좁은 창에서는 창 폭을 따라 줄어들어요. 그래서 max-width를 써요.", 975, 2, 96, 1500))
W("width", o, "max-width는 상자가 이 크기보다 넓어지지 않게 막는 속성이에요. 왼쪽은 규칙이 없어서 창 폭만큼 넓어져요. 오른쪽은 header, main, footer에 max-width 720px을 줬어요. 글줄이 너무 길어지면 읽기 힘드니까 한 줄 길이를 제한하는 거예요. width로 720px을 고정하면 좁은 창에서 가로로 스크롤이 생겨서 max-width를 써요. 오른쪽 상자가 왼쪽에 붙어 있는 건 다음 장에서 가운데로 옮겨요." + REAL + FONTN)

# ---------- margin: 0 auto ----------
o = [sec("auto")] + head("크기", "margin: 0 auto는 남는 자리를 양옆에 반반 나눠요", CSSC)
AUTOC = ["header,", "main,", "footer {", "  max-width: 720px;", "  margin: 0 auto;", "}"]
ed = Ed(96, 196, 640, AUTOC, fname="style.css", fs=32, nums=[1, 2, 3, 4, 5, 6], tid="ed-auto", lh=1.55, folder="profile")
o.append(ed.html())
o.append(lspot(1, 96, 196, 640, ed.h, ed.ly(4), 32 * 1.55, ED_BG, TEAL))
o.append(lspot(2, 96, 196, 640, ed.h, ed.ly(5), 32 * 1.55, ED_BG, OR))
bro = Br(800, 190, 1020, 790, "profile-s4", PROF_LABEL, 0, tid="br-auto")
o.append(bro.html())
S = bro.s
m4 = B["profile-s4"]["main"][0]
o.append(f'<div{rise(2)} style="position:absolute;left:{bro.X(0):.0f}px;top:{bro.Y(0):.0f}px;width:{90 * S:.0f}px;height:{790 - 62}px;background:rgba(224,178,104,0.5)"></div>')
o.append(f'<div{rise(2)} style="position:absolute;left:{bro.X(810):.0f}px;top:{bro.Y(0):.0f}px;width:{90 * S:.0f}px;height:{790 - 62}px;background:rgba(224,178,104,0.5)"></div>')
o.append(dim_h(bro.X(0), bro.X(90), 668, "90px", OR, rise(2), 26))
o.append(dim_h(bro.X(810), bro.X(900), 668, "90px", OR, rise(2), 26))
o.append(dim_h(bro.X(90), bro.X(810), 668, "720px", TEAL, rise(1), 26))
o.append(f'<div style="position:absolute;left:96px;top:660px;width:640px;display:flex;flex-direction:column;gap:26px">'
         + f'<div{rise(1)} style="display:flex;flex-direction:row;align-items:center;gap:16px">' + num(1, TEAL, 32) + p(f"font-size:32px;font-weight:700;color:{INK}", "width를 먼저 정해요") + '</div>'
         + f'<div{rise(2)} style="display:flex;flex-direction:row;align-items:center;gap:16px">' + num(2, OR, 32) + p(f"font-size:32px;font-weight:700;color:{INK}", "남는 자리를 양옆에 반반") + '</div></div>')
o.append(spot_off(3))
o.append(caption("창이 900px이면 남는 180px을 90px씩 나눠요. 창 폭이 바뀌어도 알아서 맞춰져요.", 850, 3, 96, 640))
W("auto", o, "margin 값 둘에서 첫째가 위아래, 둘째가 좌우예요. 0 auto는 위아래 0, 좌우 auto라는 뜻이에요. auto는 남는 자리를 알아서 나누라는 값이에요. 창 폭이 900px이고 상자가 720px이면 남는 180px을 양옆에 90px씩 나눠서 상자가 가운데로 와요. 상자의 width나 max-width가 먼저 정해져 있어야 남는 자리가 생겨요." + REAL + FONTN)

# ---------- block and inline ----------
o = [sec("blockinline")] + head("크기", "인라인 태그는 위아래 margin이 안 먹어요", CSSC)
BIC = ["span {", "  margin-top: 40px;", "  margin-left: 40px;", "}", "div {", "  margin-top: 40px;", "  margin-left: 40px;", "}"]
ed = Ed(96, 196, 640, BIC, fname="style.css", fs=28, nums=list(range(1, 9)), tid="ed-bi", lh=1.5, folder="profile")
o.append(ed.html())
bro = Br(800, 196, 1020, 440, "span-margin", "127.0.0.1:3000/inline.html", 0, tid="br-bi", title="span과 margin", cw=620)
o.append(bro.html())
S = bro.s
sp = B["span-margin"]["span"][0]
dv = B["span-margin"]["div"][0]
o.append(box(1, round(bro.X(sp[0]) - 6), round(bro.Y(sp[1]) - 5), round(sp[2] * S + 12), round(sp[3] * S + 10), RED, 5, 10))
o.append(tag(bro.X(sp[0] + sp[2]) + 90, bro.Y(sp[1]) + 18, "margin-top 40px인데 줄이 안 내려가요", RED, 1, 28))
o.append(tag(bro.X(dv[0] + dv[2]) + 30, bro.Y(dv[1]) + 18, "div는 40px 내려가요", GR, 2, 28))
TB = [("", "블록 (p, div, article)", "인라인 (span, a, strong)"), ("width, height", "✓", "✕  (img는 ✓)"), ("margin 위아래", "✓", "✕"), ("margin 좌우", "✓", "✓"), ("padding", "✓", "좌우만 줄이 밀려요")]
for r_, row in enumerate(TB):
    y = 680 + r_ * 62
    for c_, v in enumerate(row):
        x = [800, 1130, 1480][c_]
        wd = [330, 350, 340][c_]
        col = INK if r_ == 0 else ({"✓": GR, "✕": RED}.get(v[0], SUB) if c_ else INK)
        o.append(p(f"position:absolute;left:{x}px;top:{y}px;width:{wd}px;font-size:{26 if r_ else 24}px;font-weight:{700 if (r_ == 0 or c_ == 0) else 400};color:{GRAY if r_ == 0 else col};word-break:keep-all", e(v), rise(3) if r_ else rise(3)))
o.append(caption("59의 블록과 인라인이 여기서 이어져요. 위아래 여백이 필요하면 블록 태그에 줘요.", 800, 3, 96, 640))
W("blockinline", o, "59에서 배운 블록과 인라인이 여기서 이어져요. 블록은 한 줄을 통째로 차지해서 width, height, 위아래 margin이 다 먹어요. 인라인은 글 줄 안에 끼는 상자라서 위아래 margin을 줘도 줄이 안 움직여요. 오른쪽 위 span은 margin-top 40px을 줬는데 같은 줄에 그대로 있고, 아래 div는 40px 내려갔어요. 좌우 margin은 인라인도 먹어요. img는 인라인이지만 56에서 width를 줘 봤듯이 크기는 먹어요." + REAL + FONTN)

# ---------- box-sizing problem ----------
o = [sec("bs-problem")] + head("크기", "width 300px을 줬는데 화면에서는 360px이에요", CSSC)
BSC = ["div {", "  width: 300px;", "  padding: 20px;", "  border: 10px solid #2459c9;", "}"]
ed = Ed(96, 196, 760, BSC, fname="style.css", fs=32, nums=[1, 2, 3, 4, 5], tid="ed-bs", lh=1.55, folder="profile")
o.append(ed.html())
o.append(lspot(1, 96, 196, 760, ed.h, ed.ly(1), 32 * 1.55, ED_BG, BL))
bro = Br(920, 196, 900, 310, "border-box", "127.0.0.1:3000/size.html", 0, tid="br-bs", title="box-sizing", cw=480)
o.append(bro.html())
S = bro.s
d1 = B["border-box"]["div"][0]
o.append(dim_h(bro.X(d1[0]), bro.X(d1[0] + d1[2]), bro.Y(d1[1] + d1[3]) + 20, "", RED, rise(2), 28))
o.append(p(f"position:absolute;left:{bro.X(d1[0] + d1[2]) + 18:.0f}px;top:{bro.Y(d1[1] + d1[3]) + 2:.0f}px;white-space:nowrap;font-family:{MONO};font-size:28px;font-weight:700;color:{RED}", "360px", rise(2)))
# stacked bar: 10 + 20 + 300 + 20 + 10
SEG = [("10", PUR), ("20", GR), ("300", BL), ("20", GR), ("10", PUR)]
bx = 96
for i, (v, c) in enumerate(SEG):
    wv = int(v) * 3.6
    o.append(p(f"position:absolute;left:{bx:.0f}px;top:700px;width:{wv:.0f}px;height:96px;box-sizing:border-box;background:{c};border-right:3px solid #F6F5F1;color:#FFFFFF;font-family:{MONO};font-size:{30 if int(v) > 10 else 22}px;font-weight:700;line-height:96px;text-align:center;white-space:nowrap;overflow:hidden", e(v), rise(3) + DELAY(i * 120)))
    bx += wv
o.append(p(f"position:absolute;left:{bx + 30:.0f}px;top:700px;font-family:{MONO};font-size:56px;font-weight:900;line-height:96px;color:{RED}", "= <span" + COUNT(4) + ">360</span>px", ""))
for nm, c, x, yy in [("border", PUR, 96, 810), ("padding", GR, 96 + 10 * 3.6, 850), ("content", BL, 96 + 30 * 3.6 + 380, 810)]:
    o.append(p(f"position:absolute;left:{x:.0f}px;top:{yy}px;font-family:{MONO};font-size:26px;font-weight:700;color:{c}", nm, rise(3)))
o.append(caption("width는 내용 상자의 가로예요. padding과 border가 바깥에 더해져서 화면 폭이 커져요.", 960, 3))
W("bs-problem", o, "width 300px은 내용 상자의 가로예요. 안쪽 여백과 테두리는 그 바깥에 더해져요. 그래서 왼쪽 테두리 10, 왼쪽 안쪽 여백 20, 내용 300, 오른쪽 안쪽 여백 20, 오른쪽 테두리 10을 모두 더하면 화면에서는 360px이에요. 칸을 300px로 맞춰 놨는데 삐져나오는 이유가 이거예요. 맞추려고 매번 빼고 더하기는 번거로워요." + REAL + FONTN)

# ---------- box-sizing fix ----------
o = [sec("bs-fix")] + head("크기", "box-sizing: border-box를 쓰면 width가 화면 폭이에요", CSSC)
FIXC = ["* {", "  box-sizing: border-box;", "}"]
ed = Ed(96, 196, 760, FIXC, fname="style.css", fs=36, nums=[1, 2, 3], tid="ed-fix", lh=1.55, folder="profile", h=300)
o.append(ed.html())
o.append(lspot(1, 96, 196, 760, 300, ed.ly(1), 36 * 1.55, ED_BG, GR))
bro = Br(920, 196, 900, 520, "border-box", "127.0.0.1:3000/size.html", 0, tid="br-fix", title="box-sizing", cw=480)
o.append(bro.html())
S = bro.s
d1, d2 = B["border-box"]["div"]
o.append(dim_h(bro.X(d1[0]), bro.X(d1[0] + d1[2]), bro.Y(d1[1] + d1[3]) + 18, "", RED, "", 26))
o.append(p(f"position:absolute;left:{bro.X(d1[0] + d1[2]) + 18:.0f}px;top:{bro.Y(d1[1] + d1[3]) + 18 - 18:.0f}px;white-space:nowrap;font-family:{MONO};font-size:26px;font-weight:700;color:{RED}", "360px"))
o.append(dim_h(bro.X(d2[0]), bro.X(d2[0] + d2[2]), bro.Y(d2[1] + d2[3]) + 18, "", GR, rise(2), 26))
o.append(p(f"position:absolute;left:{bro.X(d2[0] + d2[2]) + 18:.0f}px;top:{bro.Y(d2[1] + d2[3]) + 18 - 18:.0f}px;white-space:nowrap;font-family:{MONO};font-size:26px;font-weight:700;color:{GR}", "300px", rise(2)))
o.append(p(f"position:absolute;left:96px;top:560px;font-size:32px;font-weight:700;color:{INK}", "width 300px 안에 다 들어가요"))
CALC = [("content", "300 − 20 − 20 − 10 − 10 = 240", BL), ("padding", "20 + 20", GR), ("border", "10 + 10", PUR)]
for i, (k, v, c) in enumerate(CALC):
    o.append(f'<div{rise(3)}{DELAY(i * 120)} style="position:absolute;left:96px;top:{630 + i * 80}px;display:flex;flex-direction:row;align-items:center;gap:18px">' + chip(k, "#FFFFFF", c, 28) + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", e(v)) + '</div>')
o.append(caption("별표(*)는 모든 태그예요. 이 규칙은 CSS 맨 위에 늘 한 번 넣어 두고 시작해요.", 960, 4))
W("bs-fix", o, "box-sizing을 border-box로 바꾸면 width가 테두리까지 포함한 화면 폭이 돼요. 위의 div는 360px이고 아래 div는 300px이에요. 같은 width 300px인데 계산 방식이 달라서예요. 안쪽 내용은 300에서 안쪽 여백 40과 테두리 20을 뺀 240px이 돼요. 이 규칙은 별표 선택자로 모든 태그에 걸어서 CSS 맨 위에 한 번 넣어 두고 시작해요." + REAL + FONTN)

def fix(left, top, bad, good, order, size=30, w=1728):
    return (f'<div data-build-in="rise order {order}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:{size}px;font-weight:900;color:{RED}", "✕")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};text-decoration:line-through;text-decoration-thickness:3px;white-space:pre", e(bad))
            + arrow(70)
            + p(f"font-size:{size}px;font-weight:900;color:{GR}", "✓")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{INK};background:{GRBG};border:3px solid {GR};border-radius:14px;padding:6px 20px;white-space:pre", e(good)) + '</div>')


# ---------- errors ----------
def errframe(sid, title, code, shot, y1, cw, bw, hh, notes, annot, fix_bad=None, fix_good=None, url="127.0.0.1:3000/box.html", tl="", fs=30, edw=700):
    o = [sec(sid)] + head("자주 나는 오류와 함정", title, RED)
    ed = Ed(96, 196, edw, code, fname="style.css", fs=fs, nums=list(range(1, len(code) + 1)), tid="ed-" + sid, lh=1.5, folder="profile")
    o.append(ed.html())
    br = Br(96 + edw + 60, 196, 1920 - 96 - (96 + edw + 60), hh, shot, url, 0, tid="br-" + sid, title=tl, cw=cw)
    o.append(br.html())
    return o, ed, br


# margin that merges
EC = [".a {", "  margin-bottom: 40px;", "}", ".b {", "  margin-top: 30px;", "}"]
o, ed, br = errframe("e-collapse", "위아래 margin은 더해지지 않고 큰 쪽만 남아요", EC, "collapse", 0, 620, 0, 420, "", None)
S = br.s
ca, cb = B["collapse"]["div"]
gap_y1, gap_y2 = br.Y(ca[1] + ca[3]), br.Y(cb[1])
o.append(f'<div{rise(1)} style="position:absolute;left:{br.X(ca[0]):.0f}px;top:{gap_y1:.0f}px;width:{min(ca[2] * S, 1822 - br.X(ca[0])):.0f}px;height:{gap_y2 - gap_y1:.0f}px;background:rgba(224,178,104,0.55)"></div>')
o.append(dim_v(br.X(ca[0] + 110), gap_y1, gap_y2, "40px", OR, rise(1), 28))
o.append(tag(br.X(ca[0] + 220), (gap_y1 + gap_y2) / 2, "40 + 30 = 70이 아니에요", RED, 2, 30, lead=False))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:660px;width:700px;display:flex;flex-direction:column;gap:20px">'
         + p(f"font-size:30px;font-weight:700;color:{INK}", "간격을 정할 때는 한 쪽에만 줘요")
         + '<div style="display:flex;flex-direction:row;align-items:center;gap:16px">' + chip("margin-bottom", OR, "#F7EEDD", 30) + p(f"font-size:30px;color:{SUB}", "또는") + chip("margin-top", OR, "#F7EEDD", 30) + '</div></div>')
o.append(caption("양쪽 상자의 margin이 만나면 둘 중 큰 값 하나로 합쳐져요. 이름은 margin 겹침이에요.", 960, 3))
W("e-collapse", o, "위 상자의 아래 margin과 아래 상자의 위 margin이 만나면 더해지지 않아요. 큰 쪽 하나만 남아요. 40과 30이니까 70이 아니라 40px이에요. 이걸 margin 겹침이라고 불러요. 헷갈리지 않으려면 간격은 한 방향에만 줘요. 예를 들어 카드마다 margin-bottom만 쓰면 돼요. 가로 방향 margin은 겹치지 않아요." + REAL + FONTN)

# border without solid
EN = [".a {", "  border: 3px #2459c9;", "}", ".b {", "  border: 3px solid #2459c9;", "}"]
o, ed, br = errframe("e-nosolid", "모양(solid)을 빼면 테두리가 안 보여요", EN, "no-solid", 0, 620, 0, 420, "", None, tl="solid 빠짐")
S = br.s
na, nb = B["no-solid"]["p"]
o.append(ring(1, br.X(na[0]) - 6, br.Y(na[1]) - 4, 330 * S, na[3] * S + 8, RED, 5))
o.append(tag(br.X(na[0]) + 380 * S, br.Y(na[1]) + na[3] * S / 2, "선이 없어요", RED, 1, 30))
o.append(fix(96, 660, "border: 3px #2459c9;", "border: 3px solid #2459c9;", 2, 28, 1728))
o.append(caption("오류 메시지는 없어요. 모양 값이 없으면 기본값이 none(선 없음)이라서 굵기를 줘도 안 보여요.", 960, 3))
W("e-nosolid", o, "테두리가 안 보이면 solid를 빼먹었는지 봐요. 굵기와 색만 쓰면 모양이 기본값 none이라 선이 그려지지 않아요. 오류 메시지는 없어요. 화면에서만 알 수 있어서 한 번 겪어 보면 오래 기억나요. border는 굵기, 모양, 색 세 가지를 꼭 같이 쓰는 걸로 외워 둬요." + REAL + FONTN)

# auto without width
EA = [".a {", "  width: 400px;", "  margin: 0 auto;", "}", ".b {", "  margin: 0 auto;", "}"]
o, ed, br = errframe("e-auto", "width가 없으면 margin: 0 auto는 할 일이 없어요", EA, "auto-center", 0, 900, 0, 330, "", None, tl="가운데 놓기", fs=28)
S = br.s
aa, ab = B["auto-center"]["div"]
o.append(obox(br.X(aa[0]) - 4, br.Y(aa[1]) - 4, aa[2] * S + 8, aa[3] * S + 8, GR, fade(1), 5, r=8))
o.append(obox(br.X(ab[0]) + 2, br.Y(ab[1]) - 4, ab[2] * S - 4, ab[3] * S + 8, RED, fade(2), 5, r=8))
o.append(f'<div style="position:absolute;left:96px;top:620px;width:700px;display:flex;flex-direction:column;gap:20px">'
         + f'<div{rise(1)} style="display:flex;flex-direction:row;align-items:center;gap:16px">' + p(f"font-size:30px;font-weight:900;color:{GR}", "✓") + p(f"font-size:30px;font-weight:700;color:{INK}", "width가 있어서 남는 자리가 생겨요") + '</div>'
         + f'<div{rise(2)} style="display:flex;flex-direction:row;align-items:center;gap:16px">' + p(f"font-size:30px;font-weight:900;color:{RED}", "✕") + p(f"font-size:30px;font-weight:700;color:{INK}", "블록은 기본이 창 폭 전체라 남는 자리가 없어요") + '</div></div>')
o.append(caption("고치려면 width나 max-width를 먼저 줘요. 인라인 태그에는 이 방법이 안 맞아요.", 960, 3))
W("e-auto", o, "margin 0 auto가 안 먹는다면 먼저 width가 있는지 봐요. 블록 상자는 기본이 창 폭 전체라서 나눠 가질 남는 자리가 없어요. 위 상자는 width 400px을 줘서 남는 자리가 양옆으로 갈라지고, 아래 상자는 width가 없어서 그대로 꽉 차 있어요. width나 max-width를 먼저 주면 돼요." + REAL + FONTN)

# ---------- real situations ----------
CMP2_H = 700
CMP2_IW = 1100
CMP2_CSS = round(CMP2_H / (CMP2_IW / SHOT_W))


def cmp2_img(name, bg):
    im = crop_img(name, 0, CMP2_CSS, CMP2_IW).replace("left:0;", f"left:{(CMP_W - CMP2_IW) // 2}px;", 1)
    return f'<div style="position:absolute;left:0;top:0;width:{CMP_W}px;height:{CMP2_H}px;background:{bg}">{im}</div>'


o = [sec("x-profile")] + head("실제 상황", "프로필 페이지가 가운데 좁은 칼럼이 됐어요", CSSC)
o.append(compare("cmp2", 96, 196, CMP_W, CMP2_H, cmp2_img("profile-s0", "#fff"), cmp2_img("profile-s6", "#f6f5f1"), 6))
o.append(chip("60 끝 화면", "#FFFFFF", RED, 26).replace('<div ', '<div style="position:absolute;left:96px;top:915px" ', 1) if False else f'<div style="position:absolute;left:96px;top:915px">' + chip("60 끝 화면", RED, "#FFFFFF", 26) + '</div>')
o.append(f'<div style="position:absolute;left:{96 + CMP_W}px;top:915px;transform:translateX(-100%)">' + chip("61 끝 화면", BL, "#FFFFFF", 26) + '</div>')
o.append(f'<div style="position:absolute;left:96px;top:990px;display:flex;flex-direction:row;align-items:center;gap:14px">'
         + chip("max-width: 720px", TEAL, "#E2F2F3", 26) + chip("margin: 0 auto", OR, "#F7EEDD", 26) + chip("padding: 24px", GR, "#D8EFE3", 26) + chip("border-radius: 50%", PUR, "#E4DCF6", 26) + chip("box-sizing", BL, "#E5ECFA", 26) + '</div>')
W("x-profile", o, "수업 과제 프로필 페이지에 오늘 규칙을 모두 넣은 화면이에요. 가운데 막대를 끌어서 60 끝 화면과 비교해 봐요. 최대 폭 720px에 가운데 놓기, 안쪽 여백 24px을 줬고, 머리와 바닥은 배경색과 둥근 모서리로 띠를 만들었어요. 사진은 border-radius 50%로 동그래졌어요. 전체 규칙은 examples/profile/style.css에 있어요. 눌러 보는 장이라 PDF에는 처음 화면만 들어가요." + REAL + FONTN)

# cards for blog and cafe
o = [sec("x-cards")] + head("실제 상황", "article 규칙 하나가 블로그 글과 카페 메뉴에 똑같이 먹어요", CSSC)
cf = B["cafe"]["article"]
bl = Br(96, 190, 880, 730, "cafe", "127.0.0.1:3000/index.html", cf[0][1] - 90, tid="br-cards-cafe", title="카페 하루", cw=900)
o.append(bl.html())
AR6 = B["profile-s6"]["article"][0]
pr_ = Br(1020, 190, 800, 730, "profile-s6", PROF_LABEL, AR6[1] - 130, tid="br-cards-pr")
o.append(pr_.html())
for brx, a in [(bl, cf[0]), (bl, cf[1]), (pr_, AR6)]:
    x_, y_, w_, h_ = brx.box(a, 0)
    o.append(obox(x_, y_, w_, h_, PUR, fade(1), 5, r=int(12 * brx.s)))
o.append(label(96, 935, "카페 하루: 메뉴마다 article", PUR, 28, fade(1)))
o.append(label(1020, 935, "프로필: 공부 일기 article", PUR, 28, fade(1)))
o.append(caption("태그 이름으로 규칙을 걸었더니 article은 몇 개든 같은 카드가 돼요.", 975, 2))
W("x-cards", o, "59에서 article은 떼어 내도 말이 되는 글이라고 했어요. 블로그 글도 카페 메뉴도 article이에요. 그래서 article에 규칙을 한 번 쓰면 모든 article이 같은 카드가 돼요. 왼쪽 카페의 메뉴 두 개와 오른쪽 프로필의 공부 일기가 같은 규칙으로 바뀌었어요. 메뉴가 열 개로 늘어도 규칙은 그대로예요. 카페는 색만 다르게 줬어요." + REAL + FONTN)

# header and footer bands
fl = open(os.path.join(HERE, "stages", "s6.css")).read().rstrip("\n").split("\n")
f6 = fl[fl.index("/* 61-6: 머리와 바닥 띠 */"):]
BAND = csel(f6, "header {") + csel(f6, "footer {") + ["", "header, main, footer {", "  max-width: 720px;", "  margin: 0 auto;", "  padding: 24px;", "}"]
BAND = [l for l in BAND]
o = [sec("x-band")] + head("실제 상황", "header와 footer를 모서리가 둥근 띠로 만들어요", CSSC)
ed = Ed(96, 196, 800, BAND, fname="style.css", fs=28, nums=list(range(1, len(BAND) + 1)), tid="ed-band", lh=1.5, folder="profile")
o.append(ed.html())
hb = B["profile-s6"]["header"][0]
fb = B["profile-s6"]["footer"][0]
b1_ = Br(940, 196, 880, 400, "profile-s6", PROF_LABEL, 0, tid="br-band-h")
o.append(b1_.html())
b2_ = Br(940, 640, 880, 330, "profile-s6", PROF_LABEL, fb[1] - 130, tid="br-band-f")
o.append(b2_.html())
x_, y_, w_, h_ = b1_.box(hb, 0)
o.append(obox(x_, y_, w_, h_ - 2, BL, fade(1), 5, r=int(16 * b1_.s)))
x_, y_, w_, h_ = b2_.box(fb, 0)
o.append(obox(x_, y_, w_, h_, SLATE, fade(2), 5, r=int(16 * b2_.s)))
o.append(label(96, 196 + ed.h + 30, "머리 띠: 60의 배경색에 아래쪽 모서리 둥글게", BL, 28, fade(1)))
o.append(label(96, 196 + ed.h + 80, "바닥 띠: 배경색, 흰 글자, 위쪽 모서리 둥글게", SLATE, 28, fade(2)))
o.append(label(96, 196 + ed.h + 140, "값 넷은 왼쪽 위, 오른쪽 위, 오른쪽 아래, 왼쪽 아래 순서", GRAY, 24, fade(3)))
W("x-band", o, "header는 60에서 준 연한 파란 배경에 padding 24px이 더해져 띠가 돼요. 바닥은 진한 남색 배경에 흰 글자를 새로 줬어요. border-radius도 값 넷을 쓸 수 있어요. 16px이 하나면 네 모서리가 모두 둥글어요. 0 0 16px 16px은 왼쪽 위, 오른쪽 위, 오른쪽 아래, 왼쪽 아래 순서예요. 머리는 아래쪽만, 바닥은 위쪽만 둥글게 했어요." + REAL + FONTN)

# the cafe page
CAFEF = open(os.path.join(HERE, "..", "examples", "cafe-site", "style.css")).read().rstrip("\n").split("\n")
a_ = CAFEF.index("/* 61: 상자 모델 */")
CL = CAFEF[a_ + 1:]
CL = [l for l in CL]
o = [sec("x-cafe")] + head("실제 상황", "카페 하루도 같은 규칙에 색만 바꿨어요", CSSC)
cbr = Br(96, 190, 760, 790, "cafe", "127.0.0.1:3000/index.html", 0, tid="br-cafe", title="카페 하루")
o.append(cbr.html())
CL1 = CL[7:28]
ed = Ed(900, 196, 920, CL1, fname="style.css", fs=22, nums=list(range(8, 8 + len(CL1))), tid="ed-cafe", lh=1.38, folder="cafe-site")
o.append(ed.html())
o.append(label(900, 196 + ed.h + 24, "61 규칙은 프로필과 같고 색 값만 달라요. 전체는 examples/cafe-site/style.css예요.", SUB, 26))
W("x-cafe", o, "마지막 예제는 카페 하루 첫 페이지예요. 프로필에서 쓴 규칙을 그대로 가져오고 색 값만 갈색 계열로 바꿨어요. 상자 규칙은 색과 상관없이 똑같아요. 그래서 한 번 익혀 두면 다른 페이지에도 바로 쓸 수 있어요. 오른쪽은 이 페이지의 style.css 앞부분이에요." + REAL + FONTN)

# ---------- closing ----------
o = [sec("trouble")] + head("정리", "막히면 이 표를 봐요", CSSC)
TR = [("글자가 창 가장자리에 붙어요", "안쪽 여백이 0이에요", "padding: 24px;"), ("width를 줬는데 더 넓어요", "padding과 border가 더해져요", "* { box-sizing: border-box; }"),
      ("span에 margin-top이 안 먹어요", "인라인은 위아래 margin을 무시해요", "블록 태그에 주기"), ("위아래 상자 사이가 생각보다 좁아요", "margin이 겹쳐서 큰 쪽만 남아요", "한 방향에만 주기"),
      ("테두리가 안 보여요", "solid(모양)가 빠졌어요", "border: 2px solid 색;"), ("margin: 0 auto가 안 먹어요", "width나 max-width가 없어요", "max-width: 720px; 먼저")]
for j, h_ in enumerate(["이렇게 보이면", "이래서예요", "이렇게 고쳐요"]):
    o.append(p(f"position:absolute;left:{[96, 700, 1250][j]}px;top:200px;font-size:28px;font-weight:700;color:{GRAY}", h_))
for i, (a, b, c) in enumerate(TR):
    y = 270 + i * 120
    o.append(f'<div{rise(1)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:100px;border-top:2px solid {LINE}"></div>')
    o.append(p(f"position:absolute;left:96px;top:{y + 22}px;width:580px;font-size:30px;font-weight:700;color:{RED};word-break:keep-all", e(a), rise(1) + DELAY(i * 80)))
    o.append(p(f"position:absolute;left:700px;top:{y + 22}px;width:520px;font-size:28px;color:{INK};word-break:keep-all", e(b), rise(1) + DELAY(i * 80)))
    o.append(p(f"position:absolute;left:1250px;top:{y + 22}px;width:570px;font-family:{MONO};font-size:26px;font-weight:700;color:{GR};word-break:keep-all", e(c), rise(1) + DELAY(i * 80)))
W("trouble", o, "막히면 이 표를 봐요. 첫째, 글자가 창에 붙으면 안쪽 여백이 없는 거예요. 둘째, width를 줬는데 넓으면 box-sizing을 border-box로 바꿔요. 셋째, span에 위아래 margin이 안 먹으면 인라인이라서예요. 넷째, 간격이 좁으면 margin이 겹친 거예요. 다섯째, 테두리가 안 보이면 solid를 확인해요. 여섯째, 가운데 놓기가 안 되면 width부터 줘요. 모두 오류 메시지가 없고 화면에서만 알 수 있는 문제예요.")

o = [sec("recap")] + head("정리", "어떤 속성을 언제 쓰는지 한 장에 모았어요", CSSC)
RC = [("padding", GR, "안쪽 여백. 배경색이 칠해져요", "padding: 16px 20px;"), ("margin", OR, "바깥 여백. 색이 없고 겹쳐요", "margin: 0 auto;"),
      ("border", PUR, "굵기, 모양, 색을 한 줄로", "border: 2px solid #c9ced8;"), ("border-radius", PUR, "모서리 깎기. 50%는 동그라미", "border-radius: 12px;"),
      ("max-width", BL, "넓어지지 않는 한계. 좁은 창에서는 줄어들어요", "max-width: 720px;"), ("box-sizing", BL, "width에 padding과 border를 포함해요", "box-sizing: border-box;")]
for i, (k, c, d, ex) in enumerate(RC):
    y = 210 + i * 125
    o.append(f'<div{rise(1)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:105px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;font-family:{MONO};font-size:32px;font-weight:700;color:{c}", e(k))
             + p(f"flex:1;font-size:30px;color:{INK};word-break:keep-all", e(d))
             + p(f"width:620px;font-family:{MONO};font-size:28px;font-weight:700;color:{c};background:{LC['content'][1] if c == BL else (LC['padding'][1] if c == GR else (LC['margin'][1] if c == OR else LC['border'][1]))};border-radius:10px;padding:8px 18px;white-space:nowrap", e(ex)) + '</div>')
o.append(caption("다음 62에서는 이 상자들을 가로로 나란히 놓아요. 세로로 서 있던 메뉴가 한 줄이 돼요.", 975, 2))
W("recap", o, "오늘 쓴 속성을 언제 쓰는지 정리해요. 글자와 가장자리 사이는 padding이고, 상자와 상자 사이는 margin이에요. 선을 그으면 border, 모서리를 깎으면 border-radius예요. 한 줄이 너무 길어지는 걸 막으려면 max-width를 주고, width에 padding과 border를 포함시키려면 box-sizing을 border-box로 해요. 62에서는 이 상자들을 가로로 놓는 법을 배워요.")

o = [sec("cheatsheet")] + head("한 장 요약", "상자 모델 한눈에 보기", CSSC)
o.append(boxes4(96, 190, 760, 740, m=80, b=44, pd=80, fs=26, attrs=lambda k: "",
                content=p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{BL};line-height:1.5;text-align:center", "width<br>max-width")))
o.append(p(f"position:absolute;left:236px;top:209px;font-family:{MONO};font-size:22px;font-weight:700;color:{OR}", "0 auto"))
SHEET = ["/* 모든 태그 */", "* {", "  box-sizing: border-box;", "}", "", "/* 카드 */", "article {", "  border: 2px solid #c9ced8;", "  border-radius: 12px;",
         "  padding: 16px 20px;", "  margin-bottom: 16px;", "}", "", "/* 가운데 칼럼 */", "main {", "  max-width: 720px;", "  margin: 0 auto;", "}"]
ed = Ed(940, 190, 880, SHEET, fname="style.css", fs=25, nums=list(range(1, len(SHEET) + 1)), tid="ed-sheet", lh=1.38, folder="profile", h=740)
o.append(ed.html())
W("cheatsheet", o, "오늘 쓴 규칙을 복사해서 쓸 수 있게 한 장에 모았어요. 새 CSS 파일을 만들면 맨 위에 box-sizing 한 줄을 넣고, 카드 규칙과 가운데 칼럼 규칙을 필요한 태그에 붙여요. 값은 프로필에 맞춰 둔 거라 숫자만 바꿔서 쓰면 돼요. 다음 62에서 flex로 가로 배치를 배워요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "smallest", "map", "layers", "f12", "defaults",
        "pad-margin", "values", "clockwise", "one-side", "before-after",
        "border", "radius", "card",
        "width", "auto", "blockinline", "bs-problem", "bs-fix",
        "e-collapse", "e-nosolid", "e-auto",
        "x-profile", "x-cards", "x-band", "x-cafe", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.update({"intro": {"description": "들어가기", "start": "cover"}, "p1": {"description": "왜 필요한가와 큰 그림", "start": "why"}, "p2": {"description": "안쪽 여백과 바깥 여백", "start": "pad-margin"},
                 "p3": {"description": "테두리와 카드", "start": "border"}, "p4": {"description": "크기", "start": "width"}, "p5": {"description": "오류와 함정", "start": "e-collapse"},
                 "p6": {"description": "실제 상황", "start": "x-profile"}, "end": {"description": "정리", "start": "trouble"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", BL, "왜 필요한가와 큰 그림", "why", "defaults"), ("Archive", OR, "안쪽 여백과 바깥 여백", "pad-margin", "before-after"), ("Code", PUR, "테두리와 카드", "border", "card"),
          ("Book", TEAL, "크기", "width", "bs-fix"), ("Warning", RED, "오류와 함정", "e-collapse", "e-auto"), ("Star", GR, "실제 상황", "x-profile", "x-cafe")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 모든 태그가 상자라는 것과 네 겹 구조를 보고, 2파트에서 padding과 margin을 나눠요. 3파트는 border와 border-radius로 카드를 만들고, 4파트는 크기와 가운데 놓기, box-sizing을 다뤄요. 5파트는 화면만 이상한 오류 세 가지, 6파트는 프로필과 카페 하루 완성이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-01T09:00:00Z"}, "lists": "css", "title": "CSS 2: 박스 모델로 여백과 테두리 주기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
