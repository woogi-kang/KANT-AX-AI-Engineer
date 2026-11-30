"""Generates every slide of the lists and tables deck (57) and slides/deck.json.

Story: 김하늘's profile page (the class homework, chapters 54 to 59). Lines written with br and spaces don't line up,
so HTML has boxes for them: ul and ol hold li items, table holds tr rows that hold td cells.
Part 1: why (br lines against a list, spaces that collapse against a table) and the big picture (box in a box).
Part 2: ul, ol (numbers count themselves), when to use which, start and reversed, tags inside li, nesting, Prettier
indenting the nest, a comparison with chapter 13's list. Part 3: the smallest table, F12 on a cell (no lines without CSS),
rows and cells against chapter 14's 2D list, th, caption, thead and tbody, colspan, rowspan, counting cells per row,
a comparison with chapter 45's DataFrame (pandas writes the same tags, 참고). Part 4: li outside a list, words straight in
ul, rows with too few and too many cells, words straight in table (moved above it), rowspan and one cell too many.
Part 5: the 56 menu as a list, the profile page (skills and the week's timetable), 카페 하루's price table.
Then trouble, recap, cheat sheet.

Every page on the slides is a file in tools/pages, formatted by Prettier and drawn by Chromium (tools/demo.sh,
tools/demo.log). Screenshots are those files' real rendering; the DevTools box is drawn from the cell's real size
(tools/img/rects.json), since headless Chromium can't film the DevTools panel itself.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/ read for this deck):
1. one focal pair per slide: the editor and the browser it draws, at sizes where the page text reads (framing.md 1, 19)
2. terms sit on the code line as short hints at its end, and leader lines point at the exact cell or bullet measured
   from the real page (annotations.md: attach to what is drawn, never guess)
3. say it once: the notes explain, the slide keeps a caption at most (craft.md, Restraint)
4. the browser window is cropped to the page's content, no empty white band under a short page (craft.md, Restraint)
5. values move: a new li pushes the numbers, scores[1][2] flies into its cell, words fly out of the table (motion.md)
6. one color per role on every slide: list boxes (ul, ol, table) blue, rows (tr) orange, items and cells (li, td) teal,
   heading cells (th) purple, caption and thead/tbody magenta (craft.md, Color and looks)
7. a comparison changes one thing: br against ul, ul against ol, with and without thead (teaching.md)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""
import base64, html, io, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PAGES, IMG = os.path.join(HERE, "pages"), os.path.join(HERE, "img")
RECTS = json.load(open(os.path.join(IMG, "rects.json")))
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD, BG = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF", "#F6F5F1"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
K1, K1BG = "#1E5FA8", "#E5EEF8"
K2, K2BG = "#A0620A", "#F7EEDD"
K3, K3BG = TEAL, "#E2F2F3"
K4, K4BG = "#A23B72", "#F6E7EF"
K5, K5BG = RED, "#F8E6E6"
K6, K6BG = PUR, "#ECE7F8"
GRBG = "#E6F4EC"
# one color per role
CBOX, CROW, CCELL, CTH, CCAP = K1, K2, K3, K6, K4
CBOXB, CROWB, CCELLB, CTHB, CCAPB = K1BG, K2BG, K3BG, K6BG, K4BG
# the same roles on the dark editor
DBOX, DROW, DCELL, DTH, DCAP, DRED, DGR = "#8DB8FF", "#F2C46D", "#8FD8DE", "#C3B1FF", "#F0A6CF", "#F2A0A0", "#9FE0B0"
REAL = " 화면은 실제 HTML 파일을 Chromium으로 열어 찍었어요."
PRET = " 코드는 Prettier가 저장할 때 정리한 모양 그대로예요."
EB1, EB2, EB3, EB4, EB5 = "1. 왜 필요한가", "2. 목록", "3. 표", "4. 오류와 함정", "5. 실제 상황"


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


def sec(sid, transition="fade", bg=BG):
    return f'<section id="{sid}" data-transition="{transition}" style="background:{bg};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">'


def head(eyebrow, title, color):
    return [p(f"position:absolute;left:96px;top:48px;width:1728px;font-size:26px;font-weight:700;color:{color}", e(eyebrow), ' id="eyebrow"'),
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:52px;font-weight:700;line-height:1.25;color:{INK}">{title}</h2>']


def caption(text, top=960, order=None):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:96px;top:{top}px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def fly(order, src):
    return f' data-build-in="fly order {order}" data-from="{src}"'


def label(x, y, text, color, size=28, attrs="", mono=False, w=None):
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.35;color:{color}", e(text), attrs)


def note(x, y, w, text, color=SUB, size=28, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def arrow(w=60, color="#C9CED8", attrs="", style=""):
    return f'<x-shape{attrs} kind="arrow-right" style="width:{w}px;height:30px;flex:none;background:{color};{style}"></x-shape>'


def chip(text, color, bg, fs=26, attrs="", mono=True):
    return p(f"display:inline-block;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.3;color:{color};background:{bg};border-radius:10px;padding:4px 14px;white-space:nowrap", e(text), attrs)


def svgline(x1, y1, x2, y2, color, attrs="", width=3, dot=True, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    c = f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="6" fill="{color}"/>' if dot else ""
    return (f'<svg{attrs} style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;pointer-events:none" viewBox="0 0 1920 1080">'
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{color}" stroke-width="{width}"{d}/>{c}</svg>')


def fix(left, top, bad, good, order, size=30, w=1728):
    return (f'<div data-build-in="rise order {order}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:{size}px;font-weight:900;color:{RED}", "✕")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};text-decoration:line-through;text-decoration-thickness:3px;white-space:pre", e(bad))
            + arrow(70)
            + p(f"font-size:{size}px;font-weight:900;color:{GR}", "✓")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{INK};background:{GRBG};border:3px solid {GR};border-radius:14px;padding:6px 20px;white-space:pre", e(good)) + '</div>')


# ---------- pages ----------
def body(name):
    """The lines inside <body> of a formatted page, dedented, and the file line number of the first one."""
    ls = open(os.path.join(PAGES, name + ".html")).read().split("\n")
    a = ls.index("  <body>") + 1
    b = ls.index("  </body>")
    return [l[4:] for l in ls[a:b]], a + 1


def whole(name):
    return open(os.path.join(PAGES, name + ".html")).read().rstrip("\n").split("\n")


# ---------- the VS Code editor (dark) ----------
EBG, EBAR, ETAB, EGUT = "#1F1F1F", "#181818", "#1F1F1F", "#6E7681"
S_TAG, S_PUN, S_ATT, S_VAL, S_TXT, S_COM = "#569CD6", "#808080", "#9CDCFE", "#CE9178", "#D4D4D4", "#6A9955"


def tw(s, fs):
    """Rendered width of a code string: Hangul is about one em, the rest 0.6 em."""
    return sum(fs * (1.0 if '가' <= ch <= '힣' or ch in "·" else 0.6) for ch in s)


def hl_html(line):
    """VS Code's Dark Modern colors for one line of HTML."""
    out, i = [], 0
    for m in re.finditer(r"<!--.*?-->|<!doctype[^>]*>|</?[a-zA-Z0-9]+|/?>|\s+[a-zA-Z-]+(=\"[^\"]*\")?", line):
        if m.start() > i:
            out.append((line[i:m.start()], S_TXT))
        t = m.group(0)
        if t.startswith("<!--"):
            out.append((t, S_COM))
        elif t.startswith("<!doctype"):
            out.append(("<!", S_PUN)); out.append((t[2:-1], S_TAG)); out.append((">", S_PUN))
        elif t.startswith("<"):
            k = 2 if t.startswith("</") else 1
            out.append((t[:k], S_PUN)); out.append((t[k:], S_TAG))
        elif t in (">", "/>"):
            out.append((t, S_PUN))
        else:
            # attribute: only inside a tag (text between tags stays plain)
            before = line[:m.start()]
            if before.rfind("<") > before.rfind(">"):
                name_, _, val = t.partition("=")
                out.append((name_, S_ATT))
                if val:
                    out.append(("=", S_TXT)); out.append((val, S_VAL))
            else:
                out.append((t, S_TXT))
        i = m.end()
    if i < len(line):
        out.append((line[i:], S_TXT))
    return out


class Ed:
    """The editor box. x, y, w, h on the slide; line(i) is the centre y of code line i; cx(i, s) the x where text s starts."""
    def __init__(self, eid, left, top, w, lines, fs=28, tab="practice.html", start=8, h=None, attrs="", marks=None, hide=None, extra_lines=None, nums=None):
        self.id, self.l, self.t, self.w, self.fs, self.lines = eid, left, top, w, fs, lines
        self.lh = round(fs * 1.5)
        self.bar, self.pad = 56, 20
        self.gw = int(fs * 0.62 * len(str(start + len(lines))) + 40)
        self.h = h or int(self.bar + self.pad * 2 + len(lines) * self.lh)
        self.code_x = left + self.gw + 20
        marks = marks or {}
        o = [f'<div id="{eid}"{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{self.h}px;background:{EBG};border-radius:16px;overflow:hidden">']
        o.append(f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{self.bar}px;background:{EBAR};border-bottom:1px solid #2B2B2B"></div>')
        o.append(f'<div style="position:absolute;left:0;top:0;height:{self.bar}px;background:{ETAB};border-top:3px solid #0078D4;padding:0 28px;display:flex;align-items:center;gap:12px">'
                 + p(f"font-family:{SANS};font-size:22px;font-weight:700;color:#E37933", "&lt;/&gt;") + p(f"font-family:{SANS};font-size:24px;color:#FFFFFF;white-space:nowrap", e(tab)) + '</div>')
        nums = "".join(p(f"position:absolute;right:16px;top:{self.pad + k * self.lh:.0f}px;font-family:{SANS};font-size:{fs * 0.82:.0f}px;line-height:{self.lh:.0f}px;color:{EGUT};font-variant-numeric:tabular-nums", str(nums[k]) if nums else str(start + k)) for k in range(len(lines)))
        o.append(f'<div style="position:absolute;left:0;top:{self.bar}px;width:{self.gw}px;height:{self.h - self.bar}px">{nums}</div>')
        code = []
        for k, l in enumerate(lines):
            spans = "".join(f'<span style="color:{c}">{e(t)}</span>' for t, c in hl_html(l)) if l else "&#160;"
            at = marks.get(k, "")
            code.append(p(f"font-family:{MONO};font-size:{fs}px;line-height:{self.lh:.0f}px;white-space:pre;color:{S_TXT}", spans, at))
        o.append(f'<div style="position:absolute;left:{self.gw + 4}px;top:{self.bar}px;width:{w - self.gw - 8}px;height:{self.h - self.bar}px;box-sizing:border-box;background:{EBG};padding:{self.pad}px 0 0 16px;display:flex;flex-direction:column">{"".join(code)}</div>')
        o.append('</div>')
        self.html = "".join(o)

    def line(self, i):
        return self.t + self.bar + self.pad + i * self.lh + self.lh / 2

    def ltop(self, i):
        return self.t + self.bar + self.pad + i * self.lh

    def cx(self, i, prefix=""):
        return self.code_x + tw(prefix, self.fs)

    def end(self, i):
        return self.code_x + tw(self.lines[i], self.fs)

    def hint(self, i, text, color, order=None, gap=28, size=None, x=None):
        """A short hint at the end of code line i, on the dark editor (annotations.md: on the token, not in a card)."""
        size = size or max(20, int(self.fs * 0.82))
        at = fade(order) + DELAY(120) if order else ""
        xx = x if x is not None else self.end(i) + gap
        return p(f"position:absolute;left:{xx:.0f}px;top:{self.line(i) - size * 0.7:.0f}px;font-family:{SANS};font-size:{size}px;font-weight:700;line-height:1.4;color:{color};white-space:nowrap", "← " + e(text), at)

    def tint(self, i, n, color, order=None, prefix="", length=None):
        """A see-through band over lines i..i+n-1, from where prefix ends (the code line's own indent)."""
        mid = bool(prefix.strip())
        if not mid and i < len(self.lines) and self.lines[i].strip():
            prefix = self.lines[i][:len(self.lines[i]) - len(self.lines[i].lstrip())]  # start at the line's own indent
        x0 = self.cx(i, prefix) - (2 if mid else 6)
        x1 = (self.code_x + tw(length, self.fs) + (2 if mid else 8)) if length else self.l + self.w - 20
        c = color.lstrip("#")
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
        at = fade(order) if order else ""
        return f'<div{at} style="position:absolute;left:{x0:.0f}px;top:{self.ltop(i) + 2:.0f}px;width:{x1 - x0:.0f}px;height:{n * self.lh - 4:.0f}px;border-radius:6px;background:rgba({r},{g},{b},0.22);' + ('' if mid else f'border-left:4px solid {color}') + '"></div>'

    def lspot(self, order, i, n=1):
        return lspot(order, self.l, self.t + self.bar, self.w, self.h - self.bar, self.ltop(i), n * self.lh, bg=EBG, bar=DBOX)


def editor_for(name, eid, left, top, w, fs=None, maxh=700, tab="practice.html", attrs="", marks=None, lines=None, start=None, fold=None):
    """fold=(a, n, text): show body lines a..a+n-1 as one folded line (no line number), the way VS Code folds a block."""
    ls, st = body(name)
    if lines is not None:
        ls = lines
    if start is not None:
        st = start
    nums = None
    if fold:
        a, n, t_ = fold
        nums = [st + k for k in range(a)] + [""] + [st + k for k in range(a + n, len(ls))]
        ls = ls[:a] + [t_] + ls[a + n:]
    if fs is None:
        fs = min(30, int((maxh - 96) / (len(ls) * 1.5)))
    return Ed(eid, left, top, w, ls, fs, tab=tab, start=st, attrs=attrs, marks=marks, nums=nums)


# ---------- the browser ----------
BBAR = 58


def content_w(name, pad=18, minw=240):
    r = RECTS[name]
    return max(minw, int(max(x["x"] + x["w"] for x in r) + pad)) if r else minw


def crop_png(name, cw, ch=None):
    im = Image.open(os.path.join(IMG, name + ".png"))
    W0, H0 = im.size
    ch = ch or H0 / 2
    im = im.crop((0, 0, min(W0, int(cw * 2)), min(H0, int(ch * 2)))).convert("RGB").quantize(64, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode(), im.size[0] / 2, im.size[1] / 2


class Br:
    """A quiet browser window showing a real screenshot at scale s (slide px per CSS px), cropped to the content.
    X(x), Y(y) turn CSS px on the page into slide px. rect(text) finds a measured element."""
    def __init__(self, bid, name, left, top, s=2.0, url="127.0.0.1:3000/practice.html", cw=None, ch=None, attrs="", minw=240, w=None, img_attrs="", pad_b=0):
        self.id, self.name, self.l, self.t, self.s = bid, name, left, top, s
        cw = cw or content_w(name, minw=minw)
        b, iw, ih = crop_png(name, cw, ch)
        self.iw, self.ih = iw * s, ih * s
        self.w = w or max(self.iw + 2, 420)
        self.h = BBAR + self.ih + 2 + pad_b
        o = [f'<div id="{bid}"{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{self.w:.0f}px;height:{self.h:.0f}px;background:#FFFFFF;border-radius:16px;border:1px solid #D5D8DE;box-shadow:0 18px 40px rgba(29,35,48,0.10);overflow:hidden">',
             f'<div style="position:absolute;left:0;top:0;width:100%;height:{BBAR}px;background:#EEF0F3;border-bottom:1px solid #D5D8DE"></div>',
             ''.join(f'<div style="position:absolute;left:{22 + k * 26}px;top:{BBAR / 2 - 8:.0f}px;width:16px;height:16px;border-radius:50%;background:#C9CED8"></div>' for k in range(3)),
             p(f"position:absolute;left:{110}px;top:{BBAR / 2 - 18:.0f}px;width:{self.w - 140:.0f}px;height:36px;border-radius:18px;background:#FFFFFF;font-size:21px;line-height:36px;text-align:center;color:{SUB};white-space:nowrap;overflow:hidden", e(url)),
             f'<img{img_attrs} src="data:image/png;base64,{b}" style="position:absolute;left:0;top:{BBAR}px;width:{self.iw:.0f}px;height:{self.ih:.0f}px">',
             '</div>']
        self.html = "".join(o)

    def X(self, x):
        return self.l + 1 + x * self.s

    def Y(self, y):
        return self.t + 1 + BBAR + y * self.s

    def rect(self, text, tag=None, k=0):
        hits = [r for r in RECTS[self.name] if r["text"] == text and (tag is None or r["tag"] == tag)]
        if not hits:
            hits = [r for r in RECTS[self.name] if r["text"].startswith(text) and (tag is None or r["tag"] == tag)]
        if len(hits) <= k:
            raise KeyError(f"{self.name}: {text!r} {tag} not measured")
        r = hits[k]
        return self.X(r["x"]), self.Y(r["y"]), r["w"] * self.s, r["h"] * self.s

    def size(self, text, tag=None):
        r = [r for r in RECTS[self.name] if r["text"] == text and (tag is None or r["tag"] == tag)][0]
        return f'{round(r["w"], 2):g} × {round(r["h"], 2):g}'

    def spot(self, order, text, tag=None, k=0, pad=10, dim=None):
        x, y, w, h = self.rect(text, tag, k)
        return spot(order, x, y, w, h, pad=pad, dim=dim)


def numbox(br, first, last, order, color=None):
    """An outline around the list numbers (the marker column left of the li text) from item first to item last."""
    x, y, w, h = br.rect(first, "li")
    x3, y3, w3, h3 = br.rect(last, "li")
    c = (color or OR).lstrip("#")
    rgb = ",".join(str(int(c[k:k + 2], 16)) for k in (0, 2, 4))
    return p(f"position:absolute;left:{x - 30 * br.s:.0f}px;top:{y - 4:.0f}px;width:{30 * br.s - 2:.0f}px;height:{y3 + h3 - y + 8:.0f}px;border-radius:10px;background:rgba({rgb},0.20)", "", fade(order))


def grid(left, top, rows, cw=170, rh=74, fs=28, attrs="", ids=None, colors=None, gap=6):
    """A drawn table: rows = [[(text, colspan, rowspan, kind), ...], ...]. kind: th, td, empty, extra, hole.
    Cells are placed like the browser does: rowspan cells take room in the rows below."""
    taken = set()
    o = []
    for r, row in enumerate(rows):
        c = 0
        for k, cell in enumerate(row):
            text, cs, rs, kind = (cell + (1, 1, "td"))[:4] if isinstance(cell, tuple) and len(cell) < 4 else cell
            while (r, c) in taken:
                c += 1
            for dr in range(rs):
                for dc in range(cs):
                    taken.add((r + dr, c + dc))
            x, y = left + c * (cw + gap), top + r * (rh + gap)
            w, h = cs * cw + (cs - 1) * gap, rs * rh + (rs - 1) * gap
            col, bg = {"th": (CTH, CTHB), "td": (CCELL, CCELLB), "extra": (RED, K5BG), "hole": ("#B4B9C3", CARD), "span": (CBOX, CBOXB)}[kind]
            dashed = "dashed" if kind == "hole" else "solid"
            idt = f' id="{ids[(r, k)]}"' if ids and (r, k) in ids else ""
            at = (attrs or {}).get((r, k), "") if isinstance(attrs, dict) else ""
            o.append(p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:12px;border:3px {dashed} {col};background:{bg};font-size:{fs}px;font-weight:{900 if kind == 'th' else 700};"
                       f"line-height:{h - 6}px;text-align:center;color:{INK if kind != 'hole' else '#9AA0AB'};white-space:nowrap", e(text), idt + at))
            c += cs
    return "".join(o)


def gx(left, c, cw=170, gap=6):
    return left + c * (cw + gap)


def gy(top, r, rh=74, gap=6):
    return top + r * (rh + gap)


def devbox(x, y, w, h, tag_, size, order, above=False):
    """Chrome DevTools' hover: a blue box on the element and a small card with its tag and size (drawn from the real size)."""
    tip_y = y - 74 if above else y + h + 14
    return (f'<div{fade(order)} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:rgba(111,168,220,0.66)"></div>'
            + f'<div{fade(order)} style="position:absolute;left:{x:.0f}px;top:{tip_y:.0f}px;height:56px;background:#FFFFFF;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,0.25);padding:0 18px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:#881280", e(tag_)) + p(f"font-family:{SANS};font-size:24px;color:{INK};white-space:nowrap", e(size)) + '</div>')


# =====================================================================
# cover
# =====================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">KANT AX/AI 엔지니어 트랙 · 보충 학습 자료</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:84px;font-weight:900;line-height:1.16;color:#F6F5F1;width:820px">HTML 4<br>목록과 표</h1>',
       '<p style="font-size:36px;line-height:1.5;color:#BFC6D4;width:820px">줄줄이 쓰던 글을<br>목록 상자와 표 칸에 담아요</p>']
cb = Br("cov-br", "x-profile", 1060, 100, s=1.3, url="127.0.0.1:3000/index.html", cw=330, minw=330)
cov.append(cb.html)
cov.append(shine(2, "cov-h1"))
W("cover", cov, "오늘은 목록과 표를 만들어요. 54부터 만들고 있는 김하늘의 프로필 페이지에 할 줄 아는 것 목록과 이번 주 시간표를 넣어요. 오른쪽이 오늘 끝에 완성할 페이지예요. 아직 CSS를 배우지 않아서 꾸밈 없이 브라우저가 그려 주는 기본 모양 그대로예요." + REAL, ("intro", "들어가기"))
ORDER.append("toc")

# =====================================================================
# setup
# =====================================================================
o = [sec("setup")] + head("들어가기", "profile 폴더에 연습 파일 practice.html을 하나 더 만들어요", K1)
TX, TY = 96, 240
tree = [("profile/", INK, 0, "56까지 만든 폴더"), (".vscode/", GRAY, 1, None), ("images/", GRAY, 1, None), ("index.html", GRAY, 1, "프로필 첫 페이지"), ("about.html", GRAY, 1, None), ("practice.html", K1, 1, "오늘 연습 파일")]
o.append(f'<div style="position:absolute;left:{TX}px;top:{TY}px;width:700px;height:520px;background:#FFFFFF;border:1px solid {LINE};border-radius:16px"></div>')
o.append(label(TX + 36, TY + 30, "VS Code 탐색기", GRAY, 24))
for i, (n_, c_, d, t_) in enumerate(tree):
    y = TY + 92 + i * 66
    at = rise(1) if n_ == "practice.html" else ""
    o.append(p(f"position:absolute;left:{TX + 40 + d * 44}px;top:{y}px;font-family:{MONO};font-size:30px;font-weight:700;color:{c_};white-space:nowrap", e(n_), at + (' id="t-new"' if n_ == "practice.html" else "")))
    if t_:
        o.append(label(TX + 400, y + 3, t_, K1 if n_ == "practice.html" else GRAY, 24, at))
STEPS = [("practice.html 만들기", "탐색기에서 새 파일, 이름은 practice.html"), ("54의 뼈대 붙이기", "! 대신 54에서 만든 뼈대를 복사해요"), ("저장하고 Live Preview 열기", "저장하면 Prettier가 줄을 맞춰요")]
for i, (h_, d_) in enumerate(STEPS):
    y = TY + 10 + i * 170
    o.append(f'<div{rise(1 + i)}{DIM("st")} style="position:absolute;left:880px;top:{y}px;width:944px;height:150px;display:flex;flex-direction:row;align-items:flex-start;gap:28px">'
             + num(i + 1, K1, 40) + '<div style="display:flex;flex-direction:column;gap:8px">' + p(f"font-size:38px;font-weight:700;color:{INK}", e(h_)) + p(f"font-size:28px;color:{SUB}", e(d_)) + '</div></div>')
o.append(note(880, TY + 520, 944, "주소는 <b>127.0.0.1:3000/practice.html</b>이에요. 오늘 연습 화면은 모두 이 파일에서 찍었어요.", SUB, 28, fade(3)))
o.append(caption("슬라이드의 코드는 body 안쪽만 보여 줘요. 줄 번호는 실제 파일의 줄 번호예요.", 900, 4))
W("setup", o, "54에서 만든 profile 폴더를 VS Code로 열어요. index.html은 실제 상황 파트에서 고치고, 그 전까지는 practice.html에서 연습해요. 뼈대는 54에서 만든 index.html의 head까지 그대로 복사해 오면 돼요. 저장하면 Prettier가 들여쓰기를 맞추고, Live Preview가 바로 다시 그려 줘요. 슬라이드의 코드 칸은 body 안쪽만 보여 줘요. 1번부터 7번 줄까지는 54에서 만든 뼈대라서 줄 번호가 8번부터 시작해요.")

# =====================================================================
# part 1: why
# =====================================================================
o = [sec("why")] + head(EB1, "br로 줄만 바꾸면 그냥 글 세 줄이에요", K1)
ea = editor_for("why-br", "ed-a", 96, 200, 820, fs=28)
eb = editor_for("why-ul", "ed-b", 96, 200 + Br("t", "why-br", 0, 0, s=1.6, cw=260).h + 32, 820, fs=28)
ba = Br("br-a", "why-br", 1000, 200, s=1.6, cw=260)
bb = Br("br-b", "why-ul", 1000, ba.t + ba.h + 32, s=1.6, cw=260, attrs=rise(2))
o += [ea.html, ba.html]
o.append(f'<div{rise(2)}>{eb.html}</div>')
o.append(bb.html)
x, y, w, h = ba.rect("파이썬", "p")
o.append(label(ba.l + ba.w + 30, y + h / 2 - 20, "점도 들여쓰기도 없어요", RED, 28, fade(1)))
o.append(ring(1, x - 4, y, 110, h))
l0, l2 = [r for r in RECTS["why-ul"] if r["tag"] == "li"][0::2]
o.append(label(bb.l + bb.w + 30, bb.Y(l0["y"] + 24) - 20, "점과 들여쓰기가 붙어요", GR, 28, fade(3)))
o.append(box(3, bb.X(19), bb.Y(l0["y"]) - 6, bb.X(l0["x"]) - bb.X(19) - 6, (l2["y"] + l2["h"] - l0["y"]) * 1.6 + 12, GR, 4, 8))
o.append(caption("목록이라는 걸 브라우저에게 알려 주는 태그가 ul과 li예요.", 960, 3))
W("why", o, "55에서 배운 br로 줄을 바꾸면 글이 세 줄로 나뉘기는 해요. 하지만 브라우저는 이 세 줄을 문단 하나로 봐요. 점도 들여쓰기도 없어요. 아래처럼 ul과 li로 쓰면 브라우저가 목록인 줄 알고 줄마다 점을 찍고 안쪽으로 들여 써 줘요. 화면 낭독기 같은 프로그램도 항목이 세 개인 목록이라고 읽어 줘요. 화면 낭독기는 59에서 다시 봐요." + REAL)

o = [sec("why2")] + head(EB1, "띄어쓰기로 칸을 맞추면 브라우저가 한 칸으로 줄여요", K1)
RAW = ["<h2>이번 주 시간표</h2>", "<p>요일      1교시      2교시<br>", "월요일    파이썬     SQL<br>", "화요일    Docker     파이썬</p>"]
ea = editor_for("why-space", "ed-a", 96, 200, 860, fs=28, lines=RAW)
o.append(ea.html)
o.append(ea.tint(1, 3, DRED, 1, prefix="", length=RAW[1]))
ba = Br("br-a", "why-space", 96, ea.t + ea.h + 40, s=1.6, cw=260, attrs=rise(2))
o.append(ba.html)
x, y, w, h = ba.rect("요일 1교시 2교시", "p")
o.append(label(ba.l + ba.w + 30, y + h / 2 - 20, "띄어쓰기가 한 칸씩만 남아요", RED, 28, fade(2)))
bt = Br("br-t", "why-table", 1180, 200, s=1.6, cw=230, attrs=rise(3))
o.append(bt.html)
o.append(label(bt.l, bt.t + bt.h + 24, "table로 쓰면 칸이 줄을 맞춰요", GR, 28, fade(3)))
o.append(label(96, 860, "위 코드는 저장하기 전 모양이에요. 저장하면 Prettier도 띄어쓰기를 한 칸으로 줄여요.", GRAY, 24))
o.append(caption("칸을 맞춰야 하는 글은 table로 칸마다 담아요.", 960, 3))
W("why2", o, "55에서 엔터와 여러 칸 띄어쓰기는 브라우저가 한 칸으로 줄인다고 했어요. 그래서 띄어쓰기로 시간표 칸을 맞추면 화면에서는 칸이 모두 어긋나요. 왼쪽 코드는 저장하기 전 모양이에요. 저장하면 Prettier도 여러 칸 띄어쓰기를 한 칸으로 줄여서, 코드에서도 칸이 사라져요. 오른쪽처럼 table로 칸마다 담으면 같은 줄의 칸은 같은 폭으로 줄을 맞춰 서요. table 안의 tr, th, td는 3파트에서 하나씩 배워요." + REAL)

o = [sec("big")] + head(EB1, "목록도 표도 상자 안에 상자를 넣는 모양이에요", K1)
# list picture
LX, LY = 120, 250
o.append(f'<div{rise(1)} style="position:absolute;left:{LX}px;top:{LY}px;width:700px;height:560px;border:4px solid {CBOX};background:{CBOXB};border-radius:22px"></div>')
o.append(label(LX + 30, LY + 20, "ul  목록 상자", CBOX, 34, rise(1), mono=True))
for i, t_ in enumerate(["파이썬", "SQL", "Docker"]):
    o.append(p(f"position:absolute;left:{LX + 40}px;top:{LY + 110 + i * 140}px;width:620px;height:110px;border:3px solid {CCELL};background:#FFFFFF;border-radius:16px;font-size:34px;font-weight:700;line-height:104px;padding-left:120px;color:{INK}", e(t_), rise(2) + DELAY(i * 120)))
    o.append(label(LX + 66, LY + 110 + i * 140 + 32, "li", CCELL, 34, rise(2) + DELAY(i * 120), mono=True))
# table picture
TX0, TY0 = 960, 250
o.append(f'<div{rise(3)} style="position:absolute;left:{TX0}px;top:{TY0}px;width:840px;height:560px;border:4px solid {CBOX};background:{CBOXB};border-radius:22px"></div>')
o.append(label(TX0 + 30, TY0 + 20, "table  표 상자", CBOX, 34, rise(3), mono=True))
for r in range(3):
    o.append(f'<div{rise(4)}{DELAY(r * 120)} style="position:absolute;left:{TX0 + 40}px;top:{TY0 + 110 + r * 140}px;width:760px;height:110px;border:3px solid {CROW};background:{CROWB};border-radius:16px"></div>')
    o.append(label(TX0 + 60, TY0 + 110 + r * 140 + 32, "tr", CROW, 34, rise(4) + DELAY(r * 120), mono=True))
    for c in range(3):
        o.append(p(f"position:absolute;left:{TX0 + 150 + c * 214}px;top:{TY0 + 124 + r * 140}px;width:196px;height:82px;border:3px solid {CCELL};background:#FFFFFF;border-radius:12px;font-family:{MONO};font-size:28px;font-weight:700;line-height:76px;text-align:center;color:{CCELL}", "td", rise(5) + DELAY(r * 120 + c * 60)))
o.append(caption("ul 안에 li, table 안에 tr, tr 안에 td예요. 바깥 상자부터 열고 안쪽 상자부터 닫아요.", 900, 6))
W("big", o, "오늘 배울 태그는 모두 상자 안에 상자를 넣는 모양이에요. 목록은 바깥 상자 ul 안에 항목 상자 li를 하나씩 넣어요. 표는 바깥 상자 table 안에 줄 상자 tr을 넣고, 줄 상자 안에 칸 상자 td를 넣어요. 28에서 들여쓰기를 상자 안의 상자로 읽었던 것과 같아요. 그래서 코드도 바깥 상자가 먼저 열리고 안쪽 상자가 먼저 닫혀요. 색은 덱 끝까지 같아요. 바깥 상자는 파랑, 줄은 주황, 항목과 칸은 청록이에요.")

# =====================================================================
# part 2: lists
# =====================================================================
o = [sec("ul")] + head(EB2, "ul 상자 안에 li를 하나씩 넣으면 점이 찍혀요", CBOX)
ed = editor_for("ul", "ed", 96, 230, 880, fs=34)
br = Br("br", "ul", 1100, 230, s=2.2, cw=200)
o += [ed.html, br.html]
o.append(ed.tint(0, 1, DBOX, 1, length="<ul>"))
o.append(ed.tint(4, 1, DBOX, 1, length="</ul>"))
o.append(ed.hint(0, "목록 상자 열기", DBOX, 1))
o.append(ed.hint(4, "닫기", DBOX, 1))
for k in range(3):
    o.append(ed.tint(1 + k, 1, DCELL, 2, prefix="  ", length="  " + ed.lines[1 + k].strip()))
o.append(label(ed.l, ed.t + ed.h + 28, "li 하나가 화면의 항목 하나예요", TEAL, 30, fade(3)))
for k, t_ in enumerate(["파이썬", "SQL", "Docker"]):
    x, y, w, h = br.rect(t_, "li")
    o.append(link(3, ed.end(1 + k) + 14, ed.line(1 + k), x - 50, y + h / 2, CCELL, 4))
o.append(caption("ul은 unordered list(순서 없는 목록), li는 list item(목록 항목)의 줄임말이에요.", 960, 3))
W("ul", o, "가장 작은 목록이에요. ul로 목록 상자를 열고, 항목마다 li를 하나씩 넣고, ul을 닫아요. 브라우저는 li마다 줄을 바꾸고 앞에 검은 점을 찍어요. 점의 모양과 들여쓰기는 브라우저가 기본으로 정해요. 점을 바꾸거나 없애는 건 CSS에서 해요. li를 하나 더 넣으면 점도 하나 더 생겨요." + REAL + PRET)

# ol morph from ul
o = [sec("ol")] + head(EB2, "ul을 ol로 바꾸면 점 대신 번호가 붙어요", CBOX)
ul_l, _ = body("ul")
ol_l, ol_st = body("ol")
ed = editor_for("ol", "ed", 96, 230, 880, fs=30)
br = Br("br", "ol", 1100, 230, s=1.9, cw=320, attrs=rise(2))
o += [ed.html, br.html]
o.append(ed.tint(1, 1, DBOX, 1, length="<ol>"))
o.append(ed.tint(5, 1, DBOX, 1, length="</ol>"))
o.append(ed.hint(1, "ordered list, 순서 있는 목록", DBOX, 1))
o.append(numbox(br, "VS Code에서 profile 폴더 열기", "Live Preview로 보기", 3))
o.append(label(br.l, br.t + br.h + 30, "번호는 적지 않아도 1부터 붙어요", OR, 30, fade(3)))
o.append(caption("일의 순서처럼 순서가 뜻을 가지면 ol을 써요.", 960, 4))
W("ol", o, "ul의 u를 o로 바꾼 ol은 ordered list, 순서 있는 목록이에요. li는 그대로예요. 코드에는 번호를 하나도 적지 않았는데 브라우저가 1, 2, 3을 붙여 줘요. 프로필 페이지를 만드는 순서처럼 순서가 바뀌면 뜻이 달라지는 목록에 써요." + REAL)

o = [sec("ol-insert")] + head(EB2, "중간에 한 줄을 넣으면 뒤 번호가 저절로 밀려요", CBOX)
ed = editor_for("ol-insert", "ed", 96, 230, 880, fs=30, marks={3: MARK(1)})
o.append(ed.html)
o.append(ed.tint(3, 1, DGR, 1, prefix="  ", length=ed.lines[3]))
o.append(ed.hint(3, "새로 넣은 줄", DGR, 1))
b0 = Br("br0", "ol", 1100, 230, s=1.9, cw=320)
b1 = Br("br1", "ol-insert", 1100, 230, s=1.9, cw=320, attrs=fade(2))
o += [b0.html, b1.html]
x, y, w, h = b1.rect("index.html 만들기", "li")
o.append(box(3, x - 29 * b1.s - 6, y - 5, tw("index.html 만들기", 16 * b1.s) + 29 * b1.s + 24, h + 6, GR, 4, 8))
o.append(numbox(b1, "index.html 저장하기", "Live Preview로 보기", 4))
o.append(label(b1.l, b1.t + b1.h + 30, "3, 4는 브라우저가 다시 센 번호예요", OR, 30, fade(4)))
o.append(caption("번호를 손으로 적었다면 뒤 번호를 모두 고쳐야 했어요.", 960, 5))
W("ol-insert", o, "목록 가운데에 index.html 만들기를 한 줄 넣었어요. 저장하면 화면의 번호가 1, 2, 3, 4로 다시 매겨져요. 원래 2번과 3번이던 줄이 3번과 4번이 됐어요. 번호를 글자로 직접 적었다면 뒤쪽 번호를 모두 손으로 고쳐야 했을 거예요. ol은 번호를 브라우저가 세어 줘서 줄을 넣고 빼기 쉬워요." + REAL)

o = [sec("ul-or-ol")] + head(EB2, "순서를 바꿔도 뜻이 같으면 ul, 달라지면 ol이에요", CBOX)
br = Br("br", "ul-ol", 96, 220, s=1.65, cw=260)
o.append(br.html)
xa, ya, wa, ha = br.rect("준비물", "h2")
xb, yb, wb, hb = br.rect("라면 끓이기", "h2")
RX = 760
o.append(p(f"position:absolute;left:{RX}px;top:{ya - 6:.0f}px;font-size:40px;font-weight:700;color:{INK}", "준비물을 섞으면?", rise(1)))
o.append(note(RX, ya + 60, 1060, "충전기, 물병, 노트북 순서로 챙겨도 똑같아요. 그래서 <b style='font-family:" + MONO + "'>ul</b>이에요.", INK, 32, rise(1)))
o.append(p(f"position:absolute;left:{RX}px;top:{yb - 6:.0f}px;font-size:40px;font-weight:700;color:{INK}", "라면 순서를 섞으면?", rise(2)))
o.append(note(RX, yb + 60, 1060, "면부터 4분 끓이고 물을 붓는 라면은 없어요. 순서가 곧 뜻이라서 <b style='font-family:" + MONO + "'>ol</b>이에요.", INK, 32, rise(2)))
for k_, tg in enumerate(["ul", "ol"]):
    r_ = [r for r in RECTS["ul-ol"] if r["tag"] == tg][0]
    o.append(box(k_ + 1, br.X(r_["x"]) - 6, br.Y(r_["y"]) - 6, 230 * 1.65, r_["h"] * 1.65 + 12, CBOX, 4, 10))
o.append(caption("메뉴, 할 줄 아는 것, 준비물은 ul이에요. 만드는 방법, 순위, 길 안내는 ol이에요.", 960, 3))
W("ul-or-ol", o, "ul과 ol을 고르는 기준은 하나예요. 항목 순서를 섞어 봐요. 준비물은 어떤 순서로 챙겨도 뜻이 같으니 ul이에요. 라면 끓이는 방법은 순서를 바꾸면 라면이 안 돼요. 순서가 뜻을 가지니 ol이에요. 모양 때문에 고르지 않고 뜻으로 골라요. 점이 싫어서 ol을 쓰는 게 아니에요." + REAL)

o = [sec("ol-attr")] + head(EB2, "start는 시작 번호, reversed는 거꾸로 세기예요", CBOX)
ed = editor_for("ol-start", "ed", 96, 220, 900, fs=26)
br = Br("br", "ol-start", 1120, 220, s=1.65, cw=250)
o += [ed.html, br.html]
k1 = ed.lines.index('<ol start="4">')
k2 = ed.lines.index("<ol reversed>")
o.append(underline(1, ed.cx(k1, "<ol "), ed.cx(k1, '<ol start="4"'), ed.line(k1) + 22, OR, 5))
o.append(ed.hint(k1, "4부터 세요", DROW, 1))
o.append(underline(3, ed.cx(k2, "<ol "), ed.cx(k2, "<ol reversed"), ed.line(k2) + 22, OR, 5))
o.append(ed.hint(k2, "3, 2, 1로 세요", DROW, 3))
o.append(numbox(br, "목록 만들기", "표 만들기", 2))
o.append(numbox(br, "인사이드 아웃", "업", 4))
o.append(caption("앞 목록에 이어 번호를 매기거나, 순위를 3위부터 발표할 때 써요.", 960, 5))
W("ol-attr", o, "ol 여는 태그에 속성을 붙이면 번호 세는 법이 바뀌어요. 56에서 a의 href, img의 src처럼 여는 태그 안에 이름과 값을 적었던 것과 같아요. start는 시작 번호예요. 4주차 할 일이 앞 목록에 이어지면 start에 4를 적어요. reversed는 값 없이 이름만 적고, 번호를 거꾸로 세요. 좋아하는 영화를 3위부터 발표하는 목록이에요." + REAL)

o = [sec("li-tags")] + head(EB2, "li 안에는 55, 56에서 배운 태그를 그대로 넣어요", CBOX)
ed = editor_for("li-tags", "ed", 96, 230, 1000, fs=28)
br = Br("br", "li-tags", 1200, 230, s=1.9, cw=210)
o += [ed.html, br.html]
o.append(ed.tint(1, 1, DTH, 1, prefix="  <li>", length="  <li><strong>파이썬</strong>"))
o.append(ed.tint(2, 1, DTH, 1, prefix="  <li>", length="  <li><strong>SQL</strong>"))
o.append(ed.tint(3, 1, DBOX, 2, prefix="  <li>", length='  <li><a href="about.html">더 자세한 소개</a>'))
x, y, w, h = br.rect("파이썬", "strong")
o.append(box(1, x - 6, y - 4, w + 12, h + 8, PUR, 4, 6))
x, y, w, h = br.rect("더 자세한 소개", "a")
o.append(box(2, x - 6, y - 4, w + 12, h + 8, BL, 4, 6))
o.append(label(br.l, br.t + br.h + 30, "굵은 글자(55)와 링크(56)가 항목 안에", INK, 28, fade(2)))
o.append(caption("li는 항목 상자일 뿐이라 안에 무엇이든 담을 수 있어요.", 960, 3))
W("li-tags", o, "li 안에는 글자만이 아니라 55에서 배운 strong, 56에서 배운 a 링크도 넣을 수 있어요. 첫 두 항목은 과목 이름만 strong으로 굵게 했어요. 셋째 항목은 about.html로 가는 링크예요. 링크를 li에 담는 모양은 실제 상황 파트에서 메뉴를 만들 때 다시 써요." + REAL)

o = [sec("nested")] + head(EB2, "li 안에 ul을 하나 더 넣으면 목록 안의 목록이에요", CBOX)
ed = editor_for("nested", "ed", 96, 210, 860, fs=24, maxh=760)
br = Br("br", "nested", 1080, 210, s=1.9, cw=230)
o += [ed.html, br.html]
i0 = 1
LONG = "      <li>scikit-learn</li>"
o.append(ed.tint(2, 7, DCELL, 1, prefix="  ", length=LONG))
o.append(ed.hint(2, "바깥 li 열기", DCELL, 1, x=ed.code_x + tw(LONG, ed.fs) + 36))
o.append(ed.hint(8, "바깥 li 닫기", DCELL, 1, x=ed.code_x + tw(LONG, ed.fs) + 36))
o.append(ed.tint(4, 4, DBOX, 2, prefix="    ", length=LONG))
o.append(ed.hint(4, "안쪽 ul은 li 안에", DBOX, 2, x=ed.code_x + tw(LONG, ed.fs) + 36))
x, y, w, h = br.rect("pandas", "li")
x2, y2, w2, h2 = br.rect("scikit-learn", "li")
o.append(box(2, x - 26 * br.s, y - 4, 26 * br.s + tw("scikit-learn", 16 * br.s) * 0.95 + 16, y2 + h2 - y + 8, BL, 4, 8))
o.append(label(br.l, br.t + br.h + 30, "안쪽 목록은 점이 빈 동그라미 ○로 바뀌어요", INK, 28, fade(3)))
o.append(caption("안쪽 ul은 li와 li 사이가 아니라 바깥 li 안에 넣어요.", 960, 4))
W("nested", o, "파이썬 밑에 pandas와 scikit-learn을 세부 항목으로 달았어요. 안쪽 ul은 파이썬 li를 닫기 전에 넣어요. 그래서 파이썬 li가 10번 줄에서 열려 16번 줄에서 닫혀요. 브라우저는 안쪽 목록을 한 번 더 들여 쓰고 점을 빈 동그라미로 바꿔요. 한 단계 더 넣으면 네모 점이 돼요. 안쪽 ul을 li 바깥, 두 li 사이에 넣는 실수는 오류와 함정 파트에서 봐요." + REAL + PRET)

o = [sec("prettier")] + head(EB2, "저장하면 Prettier가 상자마다 두 칸씩 들여 써 줘요", CBOX)
mb = open(os.path.join(HERE, "messy-before.html")).read().rstrip("\n").split("\n")
ma = whole("messy")
e1 = Ed("ed1", 96, 230, 760, mb, 30, tab="practice.html", start=1)
e2 = Ed("ed2", 1000, 230, 824, ma, 30, tab="practice.html", start=1, attrs=rise(2))
o += [e1.html, e2.html]
o.append(label(96, 190, "저장 전, 들여쓰기 없이 친 코드", GRAY, 26))
o.append(label(1000, 190, "Ctrl+S (Mac은 cmd+S) 뒤", GR, 26, rise(2)))
o.append(keys(1, 560, 760, "Ctrl+S"))
# depth bars on the formatted code
for (i, n, d, c) in [(0, 10, 0, DBOX), (1, 7, 1, DCELL), (3, 4, 2, DBOX), (4, 1, 3, DCELL), (5, 1, 3, DCELL)]:
    x0 = e2.cx(i, "  " * d) - 10
    o.append(f'<div{fade(3)}{DELAY(d * 120)} style="position:absolute;left:{x0:.0f}px;top:{e2.ltop(i) + 6:.0f}px;width:4px;height:{n * e2.lh - 12:.0f}px;background:{c};border-radius:2px"></div>')
o.append(caption("들여쓰기만 봐도 어느 상자 안에 있는지 보여요. 28에서 본 상자 안의 상자예요.", 960, 4))
W("prettier", o, "왼쪽처럼 들여쓰기 없이 쳐도 브라우저 화면은 똑같아요. 하지만 사람이 읽기는 어려워요. 저장하면 54에서 켠 Prettier가 상자 한 단계마다 띄어쓰기 두 칸씩 들여 써 줘요. 파이썬처럼 글자와 안쪽 ul이 같이 있는 li는 글자를 한 줄 아래로 내려요. 오른쪽 세로 선은 같은 상자에 든 줄이에요. 파이썬의 들여쓰기는 문법이라 틀리면 오류가 났지만, HTML의 들여쓰기는 읽기 좋게 하려는 것뿐이에요." + " 오른쪽 코드는 왼쪽 파일에 Prettier를 실제로 돌린 결과예요.")

o = [sec("vs13")] + head(EB2, "13의 리스트와 ul은 담는 방법만 달라요", CBOX)
PY = [("skills = [", "#D4D4D4"), ('    "파이썬",', S_VAL), ('    "SQL",', S_VAL), ('    "Docker",', S_VAL), ("]", "#D4D4D4")]
pl = "".join(p(f"font-family:{MONO};font-size:34px;line-height:52px;white-space:pre;color:{c}", e(t)) for t, c in PY)
o.append(label(96, 210, "파이썬 리스트 (13)", GRAY, 28))
o.append(f'<div style="position:absolute;left:96px;top:260px;width:780px;height:330px;background:{EBG};border-radius:16px;padding:40px 44px;display:flex;flex-direction:column">{pl}</div>')
ed = editor_for("ul", "ed", 1000, 260, 824, fs=34)
o.append(label(1000, 210, "HTML 목록 (오늘)", GRAY, 28))
o.append(ed.html)
ROWS = [("목록 전체", "[ ]", "<ul> … </ul>"), ("항목 하나", '"파이썬",', "<li>파이썬</li>"), ("두 번째 꺼내기", "skills[1]", "번호로 꺼내지 않고 화면에 그려요"), ("순서 있는 목록", "리스트는 늘 순서가 있어요", "<ol>을 써요")]
for i, (a, b, c) in enumerate(ROWS):
    y = 650 + i * 72
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:72px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;flex:none;font-size:28px;font-weight:700;color:{SUB}", e(a))
             + p(f"width:580px;flex:none;font-family:{MONO if b[0] in '[\"s' else SANS};font-size:28px;font-weight:700;color:{INK};white-space:pre", e(b))
             + p(f"flex:1;font-family:{MONO if c.startswith('<') else SANS};font-size:28px;font-weight:700;color:{CCELL};white-space:pre", e(c)) + '</div>')
W("vs13", o, "13에서 배운 리스트와 비교해 봐요. 대괄호가 ul 상자, 쉼표로 나눈 값 하나가 li 하나예요. 다른 점도 있어요. 파이썬 리스트는 skills[1]처럼 번호로 값을 꺼내 계산에 써요. HTML 목록은 값을 꺼내 쓰지 않고 화면에 그리기만 해요. 그리고 파이썬 리스트는 늘 순서가 있지만, HTML은 순서에 뜻이 있을 때만 ol을 골라요.")

# =====================================================================
# part 3: tables
# =====================================================================
o = [sec("table")] + head(EB3, "table 안에 tr로 줄을, tr 안에 td로 칸을 만들어요", CBOX)
ed = editor_for("table-min", "ed", 96, 210, 860, fs=28, maxh=760)
br = Br("br", "table-min", 1080, 210, s=2.4, cw=170)
o += [ed.html, br.html]
o.append(ed.tint(0, 1, DBOX, 1, length="<table>"))
o.append(ed.tint(9, 1, DBOX, 1, length="</table>"))
o.append(ed.hint(0, "표 상자", DBOX, 1))
o.append(ed.tint(1, 4, DROW, 2, prefix="  ", length="    <td>Docker</td>"))
o.append(ed.tint(5, 4, DROW, 2, prefix="  ", length="    <td>Docker</td>"))
o.append(ed.hint(1, "tr 줄 하나 (table row)", DROW, 2))
o.append(ed.hint(2, "td 칸 하나 (table data)", DCELL, 3))
for k, t_ in enumerate(["월요일", "파이썬"]):
    x, y, w, h = br.rect(t_, "td")
    o.append(box(3, x - 4, y - 4, w + 8, h + 8, TEAL, 4, 6))
o.append(label(br.l, br.t + br.h + 30, "선은 없어요. 칸만 줄을 맞춰 서요", INK, 30, fade(4)))
o.append(caption("줄 두 개에 칸이 두 개씩, 2줄 2칸 표예요.", 960, 4))
W("table", o, "가장 작은 표예요. table로 표 상자를 열고, tr로 줄을 하나 열어요. 그 줄 안에 td로 칸을 하나씩 넣어요. 줄이 두 개, 줄마다 칸이 두 개라서 2줄 2칸 표가 돼요. 브라우저 화면에는 선이 하나도 없어요. 표에 선을 긋는 건 CSS가 하는 일이라서, 지금은 칸끼리 줄만 맞춰 서요. 칸이 정말 있는지는 다음 장에서 F12로 확인해요." + REAL + PRET)

o = [sec("f12")] + head(EB3, "선이 없어도 F12로 칸에 마우스를 올리면 칸이 보여요", CBOX)
br = Br("br", "table-3x3", 96, 210, s=3.0, cw=190, pad_b=70)
o.append(br.html)
x, y, w, h = br.rect("파이썬", "td")
o.append(cursor(1, x + w * 0.7, y + h * 0.7))
o.append(devbox(x, y, w, h, "td", br.size("파이썬", "td"), 2, above=True))
x2, y2, w2, h2 = br.rect("Docker", "td")
o.append(cursor(3, x2 + w2 * 0.7, y2 + h2 * 0.7))
o.append(devbox(x2, y2, w2, h2, "td", br.size("Docker", "td"), 3))
o.append(cursor_off(4))
RX = 820
o.append(p(f"position:absolute;left:{RX}px;top:240px;width:1000px;font-size:38px;font-weight:700;color:{INK}", "해 보기", rise(1)))
for i, t_ in enumerate(["Live Preview 창을 브라우저로 열고 F12 (Mac은 cmd+option+I)", "개발자 도구 왼쪽 위 화살표 아이콘 누르기", "표의 글자 위에 마우스 올리기"]):
    o.append(f'<div{rise(1)}{DELAY(i * 100)} style="position:absolute;left:{RX}px;top:{320 + i * 110}px;width:1000px;display:flex;flex-direction:row;align-items:flex-start;gap:22px">' + num(i + 1, K1, 30) + p(f"font-size:30px;line-height:1.45;color:{INK};word-break:keep-all", e(t_)) + '</div>')
o.append(note(RX, 680, 1000, "파란 칸이 td 하나예요. 작은 카드의 숫자는 칸의 가로 × 세로(px)예요. 파이썬과 Docker처럼 같은 세로줄의 칸은 폭이 같아요.", SUB, 28, fade(4)))
o.append(caption("표 모양이 이상할 때 칸이 몇 개인지 F12로 세어 봐요.", 960, 5))
W("f12", o, "54에서 써 본 개발자 도구로 칸을 확인해요. F12로 열고 왼쪽 위 화살표 아이콘을 누른 뒤 표 글자 위에 마우스를 올려요. 올린 칸이 파랗게 칠해지고, 작은 카드에 td와 칸 크기가 나와요. 선이 없어도 칸은 있어요. 같은 세로줄에 있는 칸은 가장 긴 글자에 맞춰 폭이 같아져요. 그래서 2교시와 SQL과 파이썬이 같은 줄에 서요. 파란 칸과 작은 카드는 Chromium이 잰 실제 칸 크기로 덧그렸어요." + REAL)

o = [sec("vs14")] + head(EB3, "14의 2차원 리스트처럼 줄 번호, 칸 번호로 읽어요", CBOX)
PY = ['week = [', '    ["요일", "1교시", "2교시"],', '    ["월요일", "파이썬", "SQL"],', '    ["화요일", "Docker", "파이썬"],', ']', '', 'week[1][2]   # SQL']
pl = "".join(p(f"font-family:{MONO};font-size:28px;line-height:44px;white-space:pre;color:{S_COM if l.startswith('week[1]') and False else '#D4D4D4'}",
               (e(l).replace("# SQL", f'<span style="color:{S_COM}"># SQL</span>') if l else "&#160;"), ' id="py-q"' if l.startswith("week[1][2]") else "") for l in PY)
o.append(label(96, 210, "파이썬 2차원 리스트 (14)", GRAY, 28))
o.append(f'<div style="position:absolute;left:96px;top:256px;width:820px;height:420px;background:{EBG};border-radius:16px;padding:36px 40px;display:flex;flex-direction:column">{pl}</div>')
GL, GT = 1060, 256
cells = [[("요일", 1, 1, "td"), ("1교시", 1, 1, "td"), ("2교시", 1, 1, "td")], [("월요일", 1, 1, "td"), ("파이썬", 1, 1, "td"), ("SQL", 1, 1, "td")], [("화요일", 1, 1, "td"), ("Docker", 1, 1, "td"), ("파이썬", 1, 1, "td")]]
o.append(label(GL, 210, "같은 표를 table로", GRAY, 28))
for r in range(3):
    o.append(f'<div{fade(1)}{DELAY(r * 100)} style="position:absolute;left:{GL - 14}px;top:{gy(GT, r) - 8}px;width:{3 * 176 + 22}px;height:{74 + 16}px;border:3px solid {CROW};border-radius:14px;background:{CROWB}"></div>')
    o.append(label(GL + 3 * 176 + 30, gy(GT, r) + 18, f"tr {r}번 줄", CROW, 26, fade(1) + DELAY(r * 100)))
o.append(grid(GL, GT, cells, cw=170, ids={(1, 2): "g-sql"}))
o.append(label(GL + 2 * 176, GT - 0 + 3 * 80 + 14, "td 2번 칸", CCELL, 26, fade(2)))
o.append(f'<div{fly(3, "py-q")} style="position:absolute;left:{gx(GL, 2) - 6}px;top:{gy(GT, 1) - 6}px;width:182px;height:86px;border:5px solid {OR};border-radius:14px"></div>')
o.append(note(96, 720, 1728, "week[1]이 tr 1번 줄, 그 안의 [2]가 td 2번 칸이에요. 줄 안에 칸을 넣는 순서가 같아요.", INK, 32, rise(3)))
o.append(caption("파이썬은 0번부터 세요. HTML 코드에는 번호가 없고, 적은 순서대로 칸이 서요.", 960, 4))
W("vs14", o, "14의 2차원 리스트와 같은 모양이에요. 바깥 리스트 안에 줄 리스트가 있고, 줄 리스트 안에 값이 있어요. table 안에 tr이 있고 tr 안에 td가 있는 것과 같아요. week[1][2]는 1번 줄의 2번 칸이라 SQL이에요. HTML에는 이런 번호를 적지 않아요. 코드에 적은 순서대로 위에서 아래로 줄이 서고, 왼쪽에서 오른쪽으로 칸이 서요.")

o = [sec("th")] + head(EB3, "제목 칸은 td 대신 th로 쓰면 굵게, 가운데로 서요", CTH)
ed = editor_for("table-th", "ed", 96, 210, 820, fs=21, maxh=740)
b0 = Br("b0", "table-3x3", 1040, 230, s=2.4, cw=190)
b1 = Br("b1", "table-th", 1040, b0.t + b0.h + 56, s=2.4, cw=190, attrs=rise(2))
o += [ed.html, b0.html, b1.html]
o.append(label(1040, 190, "모두 td", GRAY, 24))
o.append(label(1040, b1.t - 40, "제목 칸만 th", CTH, 24, rise(2)))
for i, l in enumerate(ed.lines):
    if "<th>" in l:
        o.append(ed.tint(i, 1, DTH, 1, prefix="    ", length=l))
o.append(ed.hint(2, "th: table header, 제목 칸", DTH, 1))
o.append(caption("첫 줄은 열의 제목, 줄마다 첫 칸은 그 줄의 제목이라 th예요.", 960, 3))
W("th", o, "제목 칸은 td 대신 th로 써요. th는 table header, 표의 제목 칸이에요. 첫 줄의 요일, 1교시, 2교시는 아래 칸이 무엇인지 알려 주는 열 제목이에요. 줄마다 첫 칸의 월요일, 화요일은 그 줄의 제목이에요. 브라우저는 th를 굵게, 칸 가운데에 그려요. 화면 낭독기는 칸을 읽을 때 th를 같이 읽어 줘서, 파이썬을 월요일 1교시 파이썬으로 읽어요." + REAL)

o = [sec("caption")] + head(EB3, "caption은 표의 제목이에요. table 바로 안 첫 줄에 써요", CCAP)
ed = editor_for("table-caption", "ed", 96, 210, 820, fs=20, maxh=760)
br = Br("br", "table-caption", 1040, 230, s=2.4, cw=190)
o += [ed.html, br.html]
o.append(ed.tint(1, 3, DCAP, 1, prefix="  ", length="  </caption>"))
o.append(ed.hint(2, "표 이름", DCAP, 1))
x, y, w, h = br.rect("이번 주 시간표", "caption")
o.append(box(2, x - 6, y - 6, w + 12, h + 12, K4, 4, 8))
o.append(label(br.l, br.t + br.h + 30, "표 위 가운데에 서요", K4, 30, fade(2)))
o.append(caption("caption은 table을 연 바로 다음, 첫 tr보다 먼저 와요.", 960, 3))
W("caption", o, "caption은 표의 이름을 적는 태그예요. table을 연 바로 다음 줄, 첫 tr보다 먼저 적어요. 브라우저는 표 위 가운데에 caption을 그려요. h2로 제목을 따로 쓸 수도 있지만, caption은 이 표의 이름이라고 표와 한 상자로 묶어 줘요. Prettier가 caption 안의 글자를 따로 한 줄로 내려 적었어요." + REAL + PRET)

o = [sec("thead")] + head(EB3, "thead와 tbody는 줄을 제목 구역과 본문 구역으로 묶어요", CCAP)
_tl, _ = body("table-thead")
_a = [i for i, l in enumerate(_tl) if "화요일" in l][0] - 1
ed = editor_for("table-thead", "ed", 96, 196, 820, fs=21, fold=(_a, 5, "    ⋯"))
b1 = Br("b1", "table-thead", 1040, 230, s=2.4, cw=190, attrs=rise(3))
o += [ed.html, b1.html]
o.append(label(ed.cx(_a, "    ⋯") + 40, ed.line(_a) - 16, "화요일 줄(5줄)은 접었어요", EGUT, 22))
it = ed.lines.index("  <thead>")
ib = ed.lines.index("  <tbody>")
ibe = ed.lines.index("  </tbody>")
o.append(ed.tint(it, ib - it, DCAP, 1, prefix="  ", length="      <th>2교시</th>"))
o.append(ed.hint(it, "thead: 제목 줄 구역", DCAP, 1))
o.append(ed.tint(ib, ibe - ib + 1, DGR, 2, prefix="  ", length="      <th>월요일</th>"))
o.append(ed.hint(ib, "tbody: 본문 줄 구역", DGR, 2))
o.append(label(1040, b1.t + b1.h + 26, "앞 장(caption)과 화면이 같아요", INK, 30, fade(3)))
o.append(caption("모양은 그대로이고, 어느 줄이 제목 줄인지 구역 이름을 붙여 둔 거예요.", 960, 4))
W("thead", o, "thead는 제목 줄을, tbody는 본문 줄을 묶는 구역 상자예요. tr 바깥, table 안쪽에 넣어요. 앞 장의 화면과 비교해 보면 똑같아요. 모양이 아니라 어디가 제목 구역인지 이름을 붙여 둔 거예요. 긴 표를 인쇄하면 쪽마다 thead 줄을 다시 찍어 주고, 화면 낭독기도 이 구역으로 표를 읽어요. 45의 DataFrame도 이 두 구역으로 표를 그려요. 덱 뒤쪽 비교 장에서 봐요." + REAL)

o = [sec("colspan")] + head(EB3, "colspan은 칸을 옆으로 합쳐요. 합친 만큼 td를 적게 써요", CBOX)
ed = editor_for("colspan", "ed", 96, 196, 820, fs=21, maxh=780)
br = Br("br", "colspan", 1000, 210, s=2.2, cw=180, pad_b=60)
o += [ed.html, br.html]
ic = [i for i, l in enumerate(ed.lines) if "colspan" in l][0]
o.append(ed.tint(ic, 1, DBOX, 1, prefix="    ", length=ed.lines[ic]))
o.append(ed.hint(ic, "두 칸 차지", DBOX, 1))
x, y, w, h = br.rect("팀 프로젝트", "td")
o.append(devbox(x, y, w, h, "td", br.size("팀 프로젝트", "td"), 2))
GL, GT = 1000, 640
cells = [[("요일", 1, 1, "th"), ("1교시", 1, 1, "th"), ("2교시", 1, 1, "th")], [("월요일", 1, 1, "th"), ("파이썬", 1, 1, "td"), ("SQL", 1, 1, "td")], [("수요일", 1, 1, "th"), ("팀 프로젝트", 2, 1, "span")]]
o.append(f'<div{rise(3)}>' + grid(GL, GT, cells, cw=170, rh=64, fs=26) + '</div>')
o.append(label(GL + 3 * 176 + 24, gy(GT, 2, 64) + 14, "칸 2개 자리", CBOX, 26, rise(3)))
o.append(caption("수요일 줄은 th 1개와 td 1개뿐이지만, 차지한 칸은 1 + 2 = 3칸이에요.", 960, 4))
W("colspan", o, "수요일은 1교시와 2교시 모두 팀 프로젝트예요. 이럴 때 td에 colspan을 적으면 칸이 옆으로 합쳐져요. colspan에 2를 적으면 두 칸 자리를 차지해요. 합친 만큼 td는 하나만 써요. 수요일 줄의 태그는 th 하나와 td 하나지만, 차지한 칸은 1 더하기 2로 3칸이라 다른 줄과 같아요. F12로 보면 팀 프로젝트 칸이 두 칸 폭이에요." + REAL)

o = [sec("rowspan")] + head(EB3, "rowspan은 칸을 아래로 합쳐요. 아래 줄에서 그 칸을 빼요", CBOX)
ed = editor_for("rowspan", "ed", 96, 196, 820, fs=21, maxh=780)
br = Br("br", "rowspan", 1000, 210, s=2.2, cw=180)
o += [ed.html, br.html]
ir = [i for i, l in enumerate(ed.lines) if "rowspan" in l][0]
o.append(ed.tint(ir, 1, DBOX, 1, prefix="    ", length=ed.lines[ir]))
o.append(ed.hint(ir, "두 줄 차지", DBOX, 1))
i2 = [i for i, l in enumerate(ed.lines) if "2교시" in l][0]
o.append(ed.tint(i2 + 1, 1, DCELL, 3, prefix="    ", length=ed.lines[i2 + 1]))
o.append(ed.hint(i2 + 1, "월요일 칸은 이미 찼어요", DCELL, 3))
GL, GT = 1000, 640
cells = [[("교시", 1, 1, "th"), ("월요일", 1, 1, "th"), ("화요일", 1, 1, "th")], [("1교시", 1, 1, "th"), ("파이썬", 1, 2, "span"), ("SQL", 1, 1, "td")], [("2교시", 1, 1, "th"), ("Docker", 1, 1, "td")]]
o.append(f'<div{rise(2)}>' + grid(GL, GT, cells, cw=170, rh=64, fs=26) + '</div>')
o.append(label(GL + 3 * 176 + 24, gy(GT, 1, 64) + 50, "아래 줄까지", CBOX, 26, rise(2)))
o.append(caption("2교시 줄은 th 1개와 td 1개만 적어요. 비어 있는 자리를 브라우저가 알아서 건너뛰어요.", 960, 4))
W("rowspan", o, "월요일은 1교시부터 2교시까지 파이썬을 두 시간 연달아 들어요. 이번엔 칸을 아래로 합쳐요. td에 rowspan을 적고 2를 적으면 그 칸이 아래 줄까지 내려가요. 그래서 2교시 줄에서는 월요일 칸을 적지 않아요. 2교시 줄에는 th 하나와 화요일의 Docker 하나만 써요. 브라우저가 이미 찬 자리를 건너뛰고 Docker를 화요일 자리에 놓아요." + REAL)

o = [sec("count")] + head(EB3, "줄마다 차지한 칸 수를 세면 표가 맞는지 알 수 있어요", CBOX)
GL, GT = 160, 260
cells = [[("교시", 1, 1, "th"), ("월요일", 1, 1, "th"), ("화요일", 1, 1, "th"), ("수요일", 1, 1, "th")],
         [("1교시", 1, 1, "th"), ("HTML", 1, 2, "span"), ("SQL", 1, 1, "td"), ("팀 프로젝트", 1, 2, "span")],
         [("2교시", 1, 1, "th"), ("파이썬", 1, 1, "td")],
         [("점심", 1, 1, "th"), ("12:00 ~ 13:00", 3, 1, "span")]]
o.append(grid(GL, GT, cells, cw=200, rh=110, fs=30, gap=8))
CNT = [("th 4", "1 + 1 + 1 + 1 = 4"), ("th 1 + td 3", "1 + 1 + 1 + 1 = 4"), ("th 1 + td 1", "1 + 1 + (위에서 내려온 2칸) = 4"), ("th 1 + td 1", "1 + 3 = 4")]
for r, (tags, sum_) in enumerate(CNT):
    y = gy(GT, r, 110, 8) + 30
    o.append(p(f"position:absolute;left:1060px;top:{y}px;width:760px;font-size:30px;font-weight:700;color:{INK};white-space:nowrap", f'<span style="color:{GRAY}">{e(tags)}</span>   {e(sum_)}', rise(1 + r)))
o.append(p(f"position:absolute;left:{gx(GL, 1, 200, 8) + 6}px;top:{gy(GT, 2, 110, 8) + 6}px;width:188px;height:98px;border-radius:10px;background:repeating-linear-gradient(45deg, rgba(30,95,168,0.10) 0 10px, transparent 10px 20px)", "", fade(3)))
o.append(caption("모든 줄이 4칸이면 표가 맞아요. 한 줄이라도 다르면 칸이 비거나 튀어나와요.", 960, 5))
W("count", o, "rowspan과 colspan이 섞이면 칸을 어떻게 세야 할지 헷갈려요. 줄마다 차지한 칸 수를 세요. 첫 줄은 th가 4개라 4칸이에요. 1교시 줄은 th 하나와 td 셋이라 4칸이에요. 2교시 줄은 태그가 둘뿐이지만, 위에서 HTML과 팀 프로젝트가 내려와 두 칸을 차지했어요. 그래서 1 더하기 1 더하기 2로 4칸이에요. 점심 줄은 colspan 3이라 1 더하기 3으로 4칸이에요. 이 표는 실제 상황 파트의 시간표예요.")

o = [sec("vs36")] + head(EB3, "36에서 psql이 보여 준 표와 같은 모양이에요", CBOX)
plog = open(os.path.join(HERE, "psql.log")).read().split("\n")
pa = plog.index("kant_shop=# SELECT * FROM week;")
P_LINES = plog[pa:pa + 6]


def hw(s):
    # psql counts a Hangul letter as two columns, so each one gets a 1.2 em box (two mono columns)
    return "".join(f'<span style="display:inline-block;width:1.2em">{c}</span>' if "가" <= c <= "힣" else e(c) for c in s)


TL, TT, TLH = 96, 256, 50
pc = "".join(p(f"font-family:{MONO};font-size:30px;line-height:{TLH}px;white-space:pre;color:{'#9CDCFE' if i == 0 else '#D4D4D4'}", hw(l)) for i, l in enumerate(P_LINES))
o.append(label(TL, 206, "psql 결과 (36)", GRAY, 28))
o.append(f'<div style="position:absolute;left:{TL}px;top:{TT}px;width:820px;height:{6 * TLH + 64}px;background:{EBG};border-radius:16px;padding:32px 40px;box-sizing:border-box">{pc}</div>')
br = Br("br", "table-th", 1060, 256, s=2.4, cw=190)
o.append(label(1060, 206, "HTML 표 (오늘)", GRAY, 28))
o.append(br.html)
ly = lambda i: TT + 32 + i * TLH
o.append(box(1, TL + 24, ly(1) - 2, 520, TLH + 4, CTH, 4, 8))
xs, ys, ws, hs = br.rect("요일", "th")
xe, _, we, _ = br.rect("2교시", "th")
o.append(box(1, xs - 10, ys - 3, xe + we - xs + 20, hs + 4, CTH, 4, 8))
o.append(box(2, TL + 24, ly(3) - 2, 520, 2 * TLH + 4, CROW, 4, 8))
xm, ym, _, hm = br.rect("월요일", "th")
xd, yd, wd, hd = br.rect("파이썬", "td")
_, yh, _, hh = br.rect("화요일", "th")
o.append(box(2, xm - 10, ym + 5, xe + we - xm + 20, yh + hh - ym, CROW, 4, 8))
o.append(underline(3, TL + 34, TL + 220, ly(5) + TLH - 6, OR))
ROWS = [("열 제목 줄", "day | period1 | period2", "첫 tr의 th"), ("값이 든 줄", "줄 하나에 값 셋", "tr 하나에 칸 셋"), ("줄 수", "(2 rows)", "tr 두 개를 적었어요"), ("선", "빼기(-)와 막대(|)로 그어요", "선 없이 칸만 줄을 맞춰요")]
for i, (a, b, c) in enumerate(ROWS):
    y = 680 + i * 64
    o.append(f'<div{rise(4)}{DELAY(i * 90)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:64px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">'
             + p(f"width:260px;flex:none;font-size:28px;font-weight:700;color:{SUB}", e(a))
             + p(f"width:640px;flex:none;font-family:{MONO if b[0] in 'd(' else SANS};font-size:28px;font-weight:700;color:{INK};white-space:pre", e(b))
             + p(f"flex:1;font-size:28px;font-weight:700;color:{CCELL};white-space:pre", e(c)) + '</div>')
o.append(caption("psql은 데이터베이스의 표를 글자로 찍고, HTML은 같은 모양을 브라우저가 그려요.", 960, 5))
W("vs36", o, "36에서 psql로 SELECT를 치면 이런 표가 나왔어요. 같은 시간표를 week 표에 넣고 SELECT로 꺼냈어요. 맨 위 열 이름 줄이 HTML의 첫 tr, th 칸이에요. 그 아래 값이 든 줄 하나가 tr 하나, 세로 막대로 나눈 값 하나가 칸 하나예요. 맨 아래 2 rows는 줄이 두 개라는 뜻이고, HTML에서는 tr을 두 번 적은 것과 같아요. psql은 빼기 기호와 세로 막대로 선을 그었지만, 브라우저의 표는 선 없이 칸만 줄을 맞춰요. psql의 열 이름은 영어라서 HTML 쪽 제목과 글자가 달라요. psql 출력은 tools/psql.sh로 PostgreSQL 16에서 실제로 실행한 결과예요. 수업의 postgres:18에서도 SELECT 결과는 같은 모양이에요.")

o = [sec("vs45")] + head(EB3, "45의 DataFrame도 화면에는 table로 그려져요", CBOX)
log = open(os.path.join(HERE, "demo.log")).read().split("\n")
a = log.index("$ python3 tools/frame.py") + 1
df_lines = log[a:a + 3]
html_lines = log[a + 3:a + 3 + 21]
o.append(label(96, 200, "print(week) 결과", GRAY, 26))
o.append(p(f"position:absolute;left:96px;top:246px;width:700px;font-family:{MONO};font-size:30px;line-height:1.5;white-space:pre;color:{INK};background:#FFFFFF;border:1px solid {LINE};border-radius:14px;padding:24px 30px", "<br>".join(e(l) for l in df_lines)))
o.append(p(f"position:absolute;left:96px;top:470px;width:700px;font-size:28px;line-height:1.5;color:{SUB};word-break:keep-all", "VS Code 노트북은 셀 마지막 줄의 DataFrame을 이 HTML로 바꿔 그려요. 줄무늬와 굵은 제목은 노트북의 CSS예요.", fade(2)))
o.append(p(f"position:absolute;left:96px;top:620px;font-size:26px;font-weight:700;color:{K4};background:{K4BG};border-radius:999px;padding:6px 20px", "참고, 읽기만", fade(2)))
hl_ = Ed("ed", 880, 196, 944, html_lines, 20, tab="week.to_html() 결과", start=1, attrs=rise(1))
o.append(hl_.html)
for i, l in enumerate(html_lines):
    s_ = l.strip()
    if s_ in ("<thead>", "<tbody>"):
        o.append(hl_.hint(i, s_[1:-1], DCAP, 2))
    if s_.startswith("<th>월요일") or s_.startswith("<th>화요일"):
        o.append(hl_.hint(i, "줄 제목 th", DTH, 3))
o.append(caption("thead, tbody, th, td까지 오늘 배운 태그 그대로예요. 다른 점은 pandas가 대신 써 준다는 것뿐이에요.", 960, 4))
W("vs45", o, "45에서 노트북에 DataFrame을 띄우면 줄무늬 표가 나왔어요. 그 표도 사실 HTML table이에요. pandas의 to_html로 같은 시간표를 HTML로 바꿔 봤어요. thead 안에 열 제목 줄, tbody 안에 본문 줄이 있고, 줄 제목인 월요일과 화요일은 th예요. 오늘 배운 모양과 같아요. 맨 위 border 속성과 style은 pandas가 붙인 꾸밈이라 오늘은 쓰지 않아요. to_html은 45에서 배우지 않은 메서드라 읽기만 해요. 출력은 pandas 3.0.5로 실제로 실행한 결과예요.")

# =====================================================================
# part 4: errors
# =====================================================================
o = [sec("e-li")] + head(EB4, "ul 없이 li만 쓰면 점이 사라져요", RED)
ed = editor_for("e-li", "ed", 96, 220, 860, fs=30)
br = Br("br", "e-li", 1080, 220, s=2.0, cw=220)
o += [ed.html, br.html]
o.append(ed.tint(1, 3, DRED, 1, length="<li>Docker</li>"))
o.append(ed.hint(2, "ul 상자가 없어요", DRED, 1))
x, y, w, h = br.rect("파이썬", "li")
o.append(ring(2, x - 4, y, 130, 3 * h))
o.append(label(br.l, br.t + br.h + 26, "오류 메시지 없이 글자만 세 줄", RED, 28, fade(2)))
o.append(fix(96, 820, "<li>파이썬</li> …", "<ul> <li>파이썬</li> … </ul>", 3, 28))
o.append(caption("브라우저는 틀려도 오류를 띄우지 않아요. 화면을 보고 알아채야 해요.", 960, 4))
W("e-li", o, "li를 ul 없이 쓰면 화면에 점도 들여쓰기도 없어요. 사실 점은 그려졌지만 들여쓰기가 없어서 화면 왼쪽 밖에 걸려 안 보여요. 브라우저는 오류를 띄우지 않고 최대한 그려 줘요. 그래서 실수를 알아채기 어려워요. li는 늘 ul이나 ol 상자 안에 넣어요." + REAL)

o = [sec("e-ultext")] + head(EB4, "ul 바로 안에 글자를 쓰면 그 글자만 점이 없어요", RED)
ed = editor_for("e-ultext", "ed", 96, 220, 860, fs=30)
br = Br("br", "e-ultext", 1080, 220, s=2.0, cw=200)
o += [ed.html, br.html]
o.append(ed.tint(1, 1, DRED, 1, prefix="  ", length="  파이썬"))
o.append(ed.hint(1, "li 없이 글자만", DRED, 1))
r_ = [r for r in RECTS["e-ultext"] if r["tag"] == "ul"][0]
o.append(ring(2, br.X(r_["x"]) + 60, br.Y(r_["y"]) - 4, 120, 40))
o.append(fix(96, 820, "파이썬", "<li>파이썬</li>", 3, 30))
o.append(caption("ul과 ol 바로 안에는 li만 넣어요. 글자, p, 안쪽 ul은 모두 li 안에 넣어요.", 960, 3))
W("e-ultext", o, "ul 바로 안에 li 없이 글자를 쓰면, 그 글자는 들여 써지기는 해도 점이 붙지 않아요. 목록 항목이 아니라서예요. ul과 ol 바로 안에 올 수 있는 건 li뿐이에요. 글자도, 문단도, 안쪽 목록도 모두 li 안에 넣어요. 안쪽 목록을 두 li 사이에 넣는 실수도 같은 이유로 틀린 코드예요." + REAL)

o = [sec("e-short")] + head(EB4, "줄마다 칸 수가 다르면 칸이 비거나 튀어나와요", RED)
ed = editor_for("e-short", "ed", 96, 196, 820, fs=21, maxh=780)
br = Br("br", "e-short", 1000, 210, s=2.4, cw=230)
o += [ed.html, br.html]
iw = [i for i, l in enumerate(ed.lines) if "월요일" in l][0]
o.append(ed.hint(iw, "2칸뿐", DRED, 1))
ix = [i for i, l in enumerate(ed.lines) if "SQL" in l][0]
o.append(ed.tint(ix, 1, DRED, 2, prefix="    ", length=ed.lines[ix]))
o.append(ed.hint(ix, "4번째 칸", DRED, 2))
x, y, w, h = br.rect("파이썬", "td", 0)
x2, y2, w2, h2 = br.rect("2교시", "th")
o.append(p(f"position:absolute;left:{x2:.0f}px;top:{y:.0f}px;width:{w2:.0f}px;height:{h:.0f}px;border:3px dashed {RED};border-radius:6px", "", fade(1)))
o.append(label(br.l + br.w + 28, y + h / 2 - 18, "← 빈자리", RED, 26, fade(1)))
x, y, w, h = br.rect("SQL", "td")
o.append(box(2, x - 6, y - 6, w + 12, h + 12, RED, 4, 6))
o.append(label(br.l + br.w + 28, y + h / 2 - 18, "← 제목 없는 칸", RED, 26, fade(2)))
o.append(caption("줄마다 칸 수를 세어 봐요. 제목 줄이 3칸이면 모든 줄이 3칸이어야 해요.", 960, 3))
W("e-short", o, "제목 줄은 3칸인데 월요일 줄은 2칸, 화요일 줄은 4칸이에요. 브라우저는 오류를 내지 않아요. 월요일 줄의 남는 자리는 빈칸으로 두고, 화요일 줄의 넷째 칸은 제목 없는 칸으로 오른쪽에 붙여요. 표 모양이 이상하면 앞에서 본 것처럼 줄마다 칸 수를 세요. F12로 칸을 확인해도 돼요." + REAL)

o = [sec("e-tabletext")] + head(EB4, "table 안, td 밖에 쓴 글자는 표 위로 튀어나가요", RED)
ed = editor_for("e-tabletext", "ed", 96, 196, 820, fs=22, maxh=780)
br = Br("br", "e-tabletext", 1000, 230, s=2.4, cw=200)
o += [ed.html, br.html]
it_ = [i for i, l in enumerate(ed.lines) if "쉬어요" in l][0]
o.append(f'<div id="src-txt" style="position:absolute;left:{ed.cx(it_, "  ") - 4:.0f}px;top:{ed.ltop(it_):.0f}px;width:{tw("이번 주는 쉬어요", ed.fs) + 8:.0f}px;height:{ed.lh:.0f}px"></div>')
o.append(ed.tint(it_, 1, DRED, 1, prefix="  ", length=ed.lines[it_]))
o.append(ed.hint(it_, "tr도 td도 아닌 곳", DRED, 1))
x, y, w, h = br.rect("이번 주는 쉬어요", "text")
o.append(f'<div{fly(2, "src-txt")} style="position:absolute;left:{x - 6:.0f}px;top:{y - 4:.0f}px;width:{w + 12:.0f}px;height:{h + 8:.0f}px;border:4px solid {RED};border-radius:8px"></div>')
o.append(label(br.l + br.w + 24, y + 6, "표보다 먼저 그려져요", RED, 28, fade(3)))
o.append(fix(96, 830, "이번 주는 쉬어요", "<caption>이번 주는 쉬어요</caption>", 4, 28))
W("e-tabletext", o, "table 안에서 글자는 td, th, caption 안에만 쓸 수 있어요. tr과 tr 사이에 글자를 쓰면, 브라우저가 그 글자를 표 밖으로 꺼내 표 위에 그려요. 코드에서는 둘째 줄 앞에 있는데 화면에서는 맨 위에 있어서 당황하기 쉬워요. 표에 대한 설명이면 caption에, 칸의 내용이면 td에 넣어요." + REAL)

o = [sec("e-rowspan")] + head(EB4, "rowspan 아래 줄에 칸을 또 적으면 한 칸씩 밀려요", RED)
ed = editor_for("e-rowspan", "ed", 96, 196, 820, fs=21, maxh=780)
br = Br("br", "e-rowspan", 1000, 210, s=2.4, cw=230)
o += [ed.html, br.html]
i2 = [i for i, l in enumerate(ed.lines) if "2교시" in l][0]
o.append(ed.tint(i2 + 1, 1, DRED, 1, prefix="    ", length=ed.lines[i2 + 1]))
o.append(ed.hint(i2 + 1, "위에서 내려온 칸과 겹쳐요", DRED, 1))
x, y, w, h = br.rect("Docker", "td")
o.append(box(2, x - 6, y - 6, w + 12, h + 12, RED, 4, 6))
o.append(label(br.l, br.t + br.h + 26, "Docker가 표 밖 넷째 칸으로 밀렸어요", RED, 28, fade(2)))
o.append(shake(3, "br"))
o.append(fix(96, 870, "<td>파이썬</td> <td>Docker</td>", "<td>Docker</td>", 4, 28))
W("e-rowspan", o, "위 줄에서 rowspan으로 내려온 칸이 있는데, 아래 줄에 그 칸을 또 적은 경우예요. 월요일 자리는 이미 위에서 내려온 파이썬이 차지했어요. 그래서 새로 적은 파이썬은 화요일 자리로, Docker는 표 밖 넷째 자리로 밀려요. rowspan을 쓴 다음 줄은 그 칸을 빼고 적어요." + REAL)

# =====================================================================
# part 5: real situations
# =====================================================================
o = [sec("x-menu")] + head(EB5, "56에서 | 로 나눈 메뉴를 ul로 묶어요", K6)
def _h1b(n):
    r_ = [r for r in RECTS[n] if r["tag"] == "h1"][0]
    return r_["y"] + r_["h"] + 14
eo = editor_for("x-menu-old", "e0", 96, 210, 900, fs=20, tab="index.html", lines=body("x-menu-old")[0][:4])
en = editor_for("x-menu-new", "e1", 96, 520, 900, fs=20, tab="index.html", lines=body("x-menu-new")[0][:5], attrs=rise(2))
b0 = Br("b0", "x-menu-old", 1080, 210, s=1.6, url="127.0.0.1:3000/index.html", cw=330, ch=_h1b("x-menu-old"))
b1 = Br("b1", "x-menu-new", 1080, 520, s=1.6, url="127.0.0.1:3000/index.html", cw=330, ch=_h1b("x-menu-new"), attrs=rise(2))
o += [eo.html, b0.html, en.html, b1.html]
o.append(label(96, 172, "56 끝 모양", GRAY, 24))
o.append(label(96, 482, "57에서 고친 모양", K6, 24, rise(2)))
for i in range(1, 4):
    o.append(en.tint(i, 1, DCELL, 3, prefix="  ", length=en.lines[i]))
o.append(label(96, en.t + en.h + 24, "링크 하나를 li 하나에 담아요", TEAL, 28, fade(3)))
o.append(caption("구분 글자 | 가 없어도 항목이 나뉘어요. 가로로 한 줄에 놓는 건 CSS에서 해요.", 960, 4))
W("x-menu", o, "56에서 프로필 페이지 맨 위에 메뉴를 만들었어요. 링크 셋을 p 하나에 넣고 세로 막대로 나눴어요. 메뉴는 링크를 모은 목록이라서 ul과 li로 묶는 게 뜻에 맞아요. 링크마다 li에 넣고, 세로 막대는 지워요. 화면은 세로로 점이 붙은 목록이 돼요. 메뉴를 가로로 한 줄에 놓는 건 CSS에서 하고, 59에서는 이 ul을 메뉴라는 뜻의 nav 태그로 한 번 더 감싸요. 순서가 뜻을 갖지 않으니 ol이 아니라 ul이에요." + REAL)

o = [sec("x-profile")] + head(EB5, "프로필에 할 줄 아는 것과 이번 주 시간표를 넣어요", K6)
pl, pst = body("x-profile")
k0 = pl.index("<h2>할 줄 아는 것</h2>")
k1 = pl.index("<h2>이번 주 시간표</h2>")
ed = Ed("ed", 96, 200, 860, pl[k0:k1], 21, tab="index.html", start=pst + k0)
br = Br("br", "x-profile", 1080, 196, s=1.24, url="127.0.0.1:3000/index.html", cw=330, ch=620, w=744)
o += [ed.html, br.html]
o.append(ed.tint(1, len(pl[k0:k1]) - 1, DBOX, 1, length="      <li>scikit-learn</li>"))
o.append(ed.hint(2, "목록 안의 목록", DBOX, 1, x=ed.end(4) + 30))
xh, yh, wh, hh = br.rect("할 줄 아는 것", "h2")
xt, yt, wt, ht = br.rect("이번 주 시간표", "h2")
o.append(spot(1, br.l + 4, yh - 8, br.w - 8, yt - yh, pad=4, dim=0.45))
o.append(spot(2, br.l + 4, yt - 8, br.w - 8, br.t + br.h - yt + 4, pad=4, dim=0.45))
o.append(label(96, 200 + ed.h + 30, "시간표 코드는 다음 장에서 봐요", INK, 28, fade(2)))
o.append(spot_off(3))
o.append(caption("목록 두 개, 표 하나를 더해 54부터 만든 프로필이 한 페이지가 됐어요.", 960, 3))
W("x-profile", o, "이제 index.html을 고쳐요. 자기소개 아래에 할 줄 아는 것 목록을 넣었어요. 파이썬 밑에는 중첩 목록으로 pandas와 scikit-learn을 달았어요. 그 아래에는 이번 주 시간표를 표로 넣었어요. 시간표 코드는 길어서 다음 장에서 칸을 세면서 봐요. 사진과 연락처 같은 56의 내용은 화면을 줄이려고 이 캡처에서 뺐어요." + REAL)

o = [sec("x-week")] + head(EB5, "시간표 코드: rowspan 두 번, colspan 한 번이에요", K6)
k2 = pl.index("<table>")
tl = pl[k2:]
_c0 = tl.index("  <caption>")
_c1 = tl.index("  </thead>")
_nums = [pst + k2 + k for k in range(_c0)] + [""] + [pst + k2 + k for k in range(_c1 + 1, len(tl))]
tl = tl[:_c0] + ["  ⋯"] + tl[_c1 + 1:]
ed = Ed("ed", 96, 196, 860, tl, 22, tab="index.html", nums=_nums)
o.append(ed.html)
o.append(label(ed.cx(_c0, "  ⋯") + 40, ed.line(_c0) - 16, "caption과 thead(11줄)는 접었어요", EGUT, 22))
for i, l in enumerate(tl):
    if "rowspan" in l or "colspan" in l:
        o.append(ed.tint(i, 1, DBOX, 1, prefix="        ", length=l))
GL, GT = 1060, 300
cells = [[("교시", 1, 1, "th"), ("월", 1, 1, "th"), ("화", 1, 1, "th"), ("수", 1, 1, "th")],
         [("1교시", 1, 1, "th"), ("HTML", 1, 2, "span"), ("SQL", 1, 1, "td"), ("팀 프로젝트", 1, 2, "span")],
         [("2교시", 1, 1, "th"), ("파이썬", 1, 1, "td")],
         [("점심", 1, 1, "th"), ("12:00 ~ 13:00", 3, 1, "span")]]
o.append(f'<div{rise(2)}>' + grid(GL, GT, cells, cw=180, rh=96, fs=26) + '</div>')
o.append(label(GL, GT - 56, "11월 마지막 주 (caption)", K4, 26, rise(2)))
o.append(label(GL, gy(GT, 4, 96) + 20, "thead에 제목 줄, tbody에 본문 줄 셋", INK, 28, rise(3)))
o.append(caption("줄마다 4칸인지 세어 보면 rowspan 아래 줄에서 빼먹을 칸이 보여요.", 960, 4))
W("x-week", o, "시간표의 실제 코드예요. caption에 11월 마지막 주, thead에 요일 제목 줄, tbody에 본문 줄 셋을 넣었어요. 월요일 HTML과 수요일 팀 프로젝트는 rowspan 2로 두 시간을 차지해요. 그래서 2교시 줄에는 화요일 파이썬 하나만 적어요. 점심 줄은 colspan 3으로 세 요일 칸을 하나로 합쳤어요. 앞에서 줄마다 4칸씩 셌던 그 표예요." + REAL + PRET)

o = [sec("x-cafe")] + head(EB5, "카페 하루 메뉴판: 분류는 rowspan, 주문 방법은 ol이에요", K6)
cl, cst = body("x-cafe")
kt = cl.index("<table>")
ke = cl.index("</table>")
kb = cl.index("  <tbody>")
ed = Ed("ed", 96, 196, 860, cl[kb:ke], 20, tab="menu.html", start=cst + kb)
br = Br("br", "x-cafe", 1080, 196, s=1.45, url="127.0.0.1:3000/menu.html", cw=330, w=700)
o += [ed.html, br.html]
for i, l in enumerate(ed.lines):
    if "rowspan" in l:
        o.append(ed.tint(i, 1, DTH, 1, prefix="        ", length=l))
o.append(ed.hint([i for i, l in enumerate(ed.lines) if "rowspan" in l][0], "분류 칸이 두 줄", DTH, 1))
x, y, w, h = br.rect("커피", "th")
o.append(box(2, x - 4, y - 4, w + 8, h + 8, PUR, 4, 6))
x, y, w, h = br.rect("차", "th")
o.append(box(2, x - 4, y - 4, w + 8, h + 8, PUR, 4, 6))
xo, yo, wo, ho = br.rect("카운터에서 메뉴 고르기", "li")
o.append(box(3, xo - 30 * br.s, yo - 6, 30 * br.s + tw("벨이 울리면 픽업대에서 받기", 16 * br.s) + 20, 3 * ho + 12, OR, 4, 8))
o.append(label(96, 196 + ed.h + 24, "caption과 thead는 앞 장 시간표와 같은 모양이라 뺐어요", GRAY, 24))
o.append(caption("같은 분류의 여러 줄은 rowspan, 차례대로 하는 일은 ol이에요.", 960, 4))
W("x-cafe", o, "카페 하루의 menu.html에 가격표를 넣었어요. 분류가 같은 메뉴가 두 개씩 있어서, 분류 칸을 th로 쓰고 rowspan 2로 두 줄을 합쳤어요. 둘째 메뉴 줄에는 분류 칸을 적지 않아요. 표 아래 주문하는 방법은 순서대로 해야 하는 일이라 ol로 적었어요. 메뉴 이름과 가격은 15의 딕셔너리 예제와 같은 값이에요." + REAL)

# =====================================================================
# closing
# =====================================================================
o = [sec("trouble")] + head("정리", "목록과 표는 오류 없이 이상하게 그려져요. 모양부터 봐요", RED)
TBL = [("점과 들여쓰기가 없어요", "li를 ul, ol 밖에 썼어요", "<ul> 안에 <li>"),
       ("한 줄만 점이 없어요", "ul 바로 안에 글자를 썼어요", "<li>로 감싸기"),
       ("칸이 비거나 오른쪽에 튀어나와요", "줄마다 칸 수가 달라요", "줄마다 칸 수 세기"),
       ("글자가 표 위에 혼자 있어요", "td 밖, tr 사이에 글자를 썼어요", "<caption>이나 <td>에"),
       ("칸이 한 칸씩 밀렸어요", "rowspan 아래 줄에 칸을 또 썼어요", "아래 줄에서 그 칸 빼기"),
       ("표에 선이 없어요", "원래 없어요. 선은 CSS가 그려요", "F12로 칸 확인")]
for i, (q, a_, cmd) in enumerate(TBL):
    o.append(f'<div data-build-in="rise order {i + 1}" style="position:absolute;left:96px;top:{190 + i * 120}px;width:1728px;height:120px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + p(f"width:560px;flex:none;font-size:30px;font-weight:700;color:{RED}", e(q)) + p(f"flex:1;font-size:28px;color:{INK}", e(a_))
             + p(f"width:460px;flex:none;font-family:{MONO};font-size:26px;font-weight:700;color:{GR};white-space:pre", '✓ ' + e(cmd)) + '</div>')
W("trouble", o, "목록과 표는 틀려도 오류 메시지가 없어요. 브라우저가 최대한 그려 주기 때문이에요. 그래서 화면 모양을 보고 원인을 찾아요. 점이 없으면 li가 상자 밖에 있는지 봐요. 칸이 비거나 튀어나오면 줄마다 칸 수를 세요. 표 위에 글자가 혼자 있으면 td 밖에 쓴 글자예요. 칸이 밀리면 rowspan 아래 줄을 봐요. 선이 없는 건 정상이에요.", ("trouble", "정리"))

o = [sec("recap")] + head("정리", "무엇을 담을지에 따라 태그를 골라요", K1)
STEPS = [("순서가 없는 항목", "<ul> <li>", "할 줄 아는 것, 메뉴 링크, 준비물", CBOX),
         ("순서가 뜻인 항목", "<ol> <li>  start reversed", "만드는 순서, 주문 방법, 순위", CBOX),
         ("항목 아래 세부 항목", "<li>글자 <ul>…</ul></li>", "파이썬 밑의 pandas", CCELL),
         ("줄과 칸이 맞아야 하는 내용", "<table> <tr> <td>", "시간표, 가격표", CROW),
         ("제목 칸, 표 이름, 구역", "<th>  <caption>  <thead> <tbody>", "요일 줄, 11월 마지막 주", CTH),
         ("칸 합치기", "colspan 옆으로  rowspan 아래로", "점심, 두 시간 연속 수업", CCAP)]
for i, (h_, code, d, c_) in enumerate(STEPS):
    y = 190 + i * 120
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:110px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:10px;height:60px;flex:none;border-radius:5px;background:{c_}", "") + p(f"width:470px;flex:none;font-size:32px;font-weight:700;color:{INK}", e(h_))
             + p(f"width:640px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:pre", e(code))
             + p(f"flex:1;font-size:26px;color:{SUB}", e(d)) + '</div>')
o.append(caption("다음 챕터 58에서는 이름과 연락처를 받는 입력 폼을 만들어요.", 940, 7))
W("recap", o, "오늘 배운 태그를 무엇을 담는지로 정리해요. 순서가 없는 항목은 ul, 순서가 뜻을 가지면 ol이에요. 세부 항목은 li 안에 목록을 하나 더 넣어요. 줄과 칸을 맞춰야 하면 table, tr, td예요. 제목 칸은 th, 표 이름은 caption, 구역은 thead와 tbody예요. 칸을 합칠 땐 colspan과 rowspan을 쓰고, 줄마다 칸 수를 세어 확인해요. 다음 58에서는 방문자에게 이름과 연락처를 받는 입력 폼을 만들어요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:{BG};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:60px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 오늘의 태그</h2>']
CH1 = ["<ul>", "  <li>파이썬", "    <ul>", "      <li>pandas</li>", "    </ul>", "  </li>", "  <li>SQL</li>", "</ul>", "", "<ol>", "  <li>메뉴 고르기</li>", "  <li>진동벨 받기</li>", "</ol>"]
CH2 = ["<table>", "  <caption>시간표</caption>", "  <thead>", "    <tr>", "      <th>교시</th>", "      <th>월요일</th>", "    </tr>", "  </thead>", "  <tbody>", "    <tr>", "      <th>1교시</th>",
       '      <td rowspan="2">파이썬</td>', "    </tr>", "    <tr>", "      <th>2교시</th>", "    </tr>", "  </tbody>", "</table>"]
c1 = Ed("c1", 96, 180, 700, CH1, 24, tab="목록", start=1)
c2 = Ed("c2", 860, 180, 964, CH2, 21, tab="표", start=1)
o += [c1.html, c2.html]
o.append(p(f"position:absolute;left:96px;top:{180 + c1.h + 40}px;width:700px;font-size:28px;line-height:1.5;color:{INK};word-break:keep-all", "ul, ol 바로 안에는 li만 와요. 줄마다 차지한 칸 수가 같아야 해요."))
W("cheatsheet", o, "오늘 쓴 태그를 한 장에 모았어요. 왼쪽은 목록이에요. 중첩 목록은 li 안에 넣고, ol에는 start나 reversed를 붙일 수 있어요. 오른쪽은 표예요. caption, thead, tbody, tr, th, td 순서와 rowspan을 쓴 다음 줄에서 칸을 빼는 모양을 같이 적었어요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "why2", "big",
        "ul", "ol", "ol-insert", "ul-or-ol", "ol-attr", "li-tags", "nested", "prettier", "vs13",
        "table", "f12", "vs14", "th", "caption", "thead", "colspan", "rowspan", "count", "vs36", "vs45",
        "e-li", "e-ultext", "e-short", "e-tabletext", "e-rowspan",
        "x-menu", "x-profile", "x-week", "x-cafe", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.update({"p1": {"description": "왜 필요한가", "start": "why"}, "p2": {"description": "목록", "start": "ul"}, "p3": {"description": "표", "start": "table"},
                 "p4": {"description": "오류와 함정", "start": "e-li"}, "p5": {"description": "실제 상황", "start": "x-menu"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "big"), ("Activity", K2, "목록 ul, ol, li", "ul", "vs13"), ("Tool", K3, "표 table, tr, td", "table", "vs45"),
          ("Warning", K5, "오류와 함정", "e-li", "e-rowspan"), ("Star", K6, "실제 상황", "x-menu", "x-cafe")]
t = [f'<section id="toc" data-transition="fade" style="background:{BG};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:42px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 연습 파일 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 br과 띄어쓰기로는 목록과 표가 안 되는 이유를 보고, 2파트에서 ul, ol, li로 목록을 만들어요. 3파트는 table, tr, td로 표를 만들고 th, caption, thead, colspan, rowspan을 하나씩 더해요. 4파트는 오류 없이 이상하게 그려지는 다섯 가지 실수, 5파트는 프로필과 카페 페이지에 목록과 표를 넣는 실제 상황이에요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T09:00:00Z"}, "lists": "css", "title": "HTML 4: 목록과 표", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
