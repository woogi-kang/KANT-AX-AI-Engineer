"""Generates every slide of the HTML forms deck (58) and slides/deck.json.

Story: the profile page homework (~/profile, owner 김하늘, names from 54) gets a contact page. Part 1: a page that only
shows words, where a form sits (browser, the address with ?name=value, a server program and a database we meet
later), the smallest form. Part 2: one input taken apart, name, placeholder and value, password, email, number,
date, label for/id, Prettier splitting a long input on save. Part 3: checkbox, radio, select and option, textarea.
Part 4: what the browser does when 보내기 is pressed, required, the address read as name=value pairs (GET) and
POST as a picture only, a table against chapters 15, 31, 36, 44 and 56. Part 5: radio names that differ, a label
whose for misses the id, an input without name, a checkbox without value (on), a button outside the form.
Part 6: the finished contact page, the 카페 하루 order form (~/cafe-site) and the order read as a table.

Every browser picture is a real Chromium window (not headless) that tools/demo.sh opens on the pages in
tools/pages at http://127.0.0.1:3000, the address Live Preview uses. tools/shots.js takes the pictures and writes
tools/demo.log (the real addresses and Chrome's check messages) and tools/boxes.json (where each field sits).

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and every file in references/ read for this deck):
1. one focal object per slide: the browser window, one code line taken apart, or one diagram (framing.md 1)
2. terms are labelled on the field or the code token with leader lines and tints, not in cards (annotations.md)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the window or the code grows to fill (craft.md, Restraint)
5. values move instead of swapping: the typed word flies from the field into the address (motion.md)
6. the address is the payoff: it gets its own big strip under the window (craft.md, One number gets to be big)
7. a comparison changes one thing (teaching.md): placeholder and value, before and after Prettier, wrong and fixed
8. one color per role on every slide: each name keeps its color from the code to the address (craft.md, Color)
9. real chrome: the window is a real Chrome window, never redrawn (craft.md, Chrome and devices)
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
IMG = os.path.join(HERE, "img")
PAGES = os.path.join(HERE, "pages")
BOX = json.load(open(os.path.join(HERE, "boxes.json")))
URL, MSG = {}, {}
for line in open(os.path.join(HERE, "demo.log")):
    m = re.match(r"\[(.+?)\] (.*)", line.rstrip("\n"))
    if m:
        if m.group(2).startswith("validationMessage: "):
            MSG[m.group(1)] = m.group(2)[len("validationMessage: "):]
        elif m.group(2).startswith("http"):
            URL[m.group(1)] = m.group(2)

SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
K1, K1BG = "#1E5FA8", "#E5EEF8"
K2, K2BG = "#A0620A", "#F7EEDD"
K3, K3BG = TEAL, "#E2F2F3"
K4, K4BG = "#A23B72", "#F6E7EF"
K5, K5BG = RED, "#F8E6E6"
K6, K6BG = PUR, "#ECE7F8"
GRBG = "#E6F4EC"
DARK = "#252B36"
W_ = "#E6E9EF"
# VS Code Dark Modern, same as chapter 54
EBG, ETAB, ELN = "#1F1F1F", "#181818", "#6E7681"
TAGC, ATTC, VALC, TXTC, PUNC, CMTC = "#569CD6", "#9CDCFE", "#CE9178", "#D4D4D4", "#808080", "#6A9955"
# one color per name, from the code to the address
N1, N2, N3 = "#E8A33D", "#5FB0E8", "#7FD08A"      # on dark
L1, L2, L3 = "#B26A00", "#1E5FA8", "#1F8A4C"      # same names on light
SHOT = " 화면은 리눅스에서 진짜 Chromium 창을 띄워 찍었어요. 글꼴은 나눔고딕이라 Mac, Windows의 Chrome과 글자 모양이 조금 달라요. 주소와 검사 말풍선 글은 실제로 나온 그대로예요."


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
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:54px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=960, order=None):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:96px;top:{top}px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def fly(order, src):
    return f' data-build-in="fly order {order}" data-from="{src}"'


def tw(s, fs):
    return sum(fs * (1.0 if '가' <= ch <= '힣' else 0.6) for ch in s)


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, anim="fade"):
    """A leader label '← text' centred on y. No box."""
    at = f' data-build-in="{anim} order {order}"' if order else ""
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.725:.0f}px;{ws}font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def label(x, y, text, color, size=28, attrs="", mono=False, w=None):
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.35;color:{color}", e(text), attrs)


def arrow(w=60, color="#C9CED8", attrs="", style=""):
    return f'<x-shape{attrs} kind="arrow-right" style="width:{w}px;height:30px;flex:none;background:{color};{style}"></x-shape>'


def harrow(x, y, w, color="#9AA0AB", attrs=""):
    """A plain arrow from (x, y) to the right, w long."""
    return f'<svg{attrs} style="position:absolute;left:{x:.0f}px;top:{y - 16:.0f}px;width:{w}px;height:32px" viewBox="0 0 {w} 32"><rect x="0" y="13" width="{w - 22}" height="6" fill="{color}"/><polygon points="{w - 26},2 {w},16 {w - 26},30" fill="{color}"/></svg>'


def varrow(x, y, h, color="#9AA0AB", attrs=""):
    return f'<svg{attrs} style="position:absolute;left:{x - 16:.0f}px;top:{y:.0f}px;width:32px;height:{h}px" viewBox="0 0 32 {h}"><rect x="13" y="0" width="6" height="{h - 22}" fill="{color}"/><polygon points="2,{h - 26} 30,{h - 26} 16,{h}" fill="{color}"/></svg>'


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def kbd(text, size=30):
    caps = [p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.2;white-space:nowrap;color:{INK};background:#FFFFFF;border:2px solid #C9CED8;border-bottom-width:5px;border-radius:10px;padding:6px 14px", e(k)) for k in text.split("+")]
    plus = p(f"font-size:{size * 0.8:.0f}px;font-weight:700;color:{GRAY}", "+")
    return '<div style="display:flex;flex-direction:row;align-items:center;gap:8px">' + plus.join(caps) + '</div>'


def tint(order, x, y, w, h, color, alpha=0.22):
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = f' data-build-in="fade order {order}"' if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},{alpha});border-bottom:4px solid {color}"></div>'


def fix(left, top, bad, good, order, size=30, w=1728):
    return (f'<div data-build-in="rise order {order}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:{size}px;font-weight:900;color:{RED}", "✕")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};text-decoration:line-through;text-decoration-thickness:3px;white-space:pre", e(bad))
            + arrow(60)
            + p(f"font-size:{size}px;font-weight:900;color:{GR}", "✓")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{INK};background:{GRBG};border:3px solid {GR};border-radius:14px;padding:6px 20px;white-space:pre", e(good)) + '</div>')


# ---------- the editor (VS Code Dark Modern), HTML colored ----------
def hl_html(s, state):
    """Colors one line of HTML. state['tag'] is True while inside a tag that runs over lines."""
    out, i = [], 0
    while i < len(s):
        if s.startswith("<!--", i):
            j = s.find("-->", i)
            j = len(s) if j < 0 else j + 3
            out.append((s[i:j], CMTC)); i = j; continue
        if not state["tag"]:
            m = re.match(r"(</?)([!\w-]+)", s[i:])
            if m:
                out += [(m.group(1), PUNC), (m.group(2), TAGC)]; i += len(m.group(0)); state["tag"] = True; continue
            j = s.find("<", i)
            j = len(s) if j < 0 else j
            if j == i:
                out.append((s[i], TXTC)); i += 1; continue
            out.append((s[i:j], TXTC)); i = j; continue
        m = re.match(r"\s+", s[i:])
        if m:
            out.append((m.group(0), TXTC)); i += len(m.group(0)); continue
        m = re.match(r"/?>", s[i:])
        if m:
            out.append((m.group(0), PUNC)); i += len(m.group(0)); state["tag"] = False; continue
        m = re.match(r'([\w-]+)(=)("[^"]*")', s[i:])
        if m:
            out += [(m.group(1), ATTC), (m.group(2), TXTC), (m.group(3), VALC)]; i += len(m.group(0)); continue
        m = re.match(r"[\w-]+", s[i:])
        if m:
            out.append((m.group(0), ATTC)); i += len(m.group(0)); continue
        out.append((s[i], TXTC)); i += 1
    return "".join(f'<span style="color:{c}">{e(t)}</span>' for t, c in out)


class Ed:
    """Geometry of an editor drawn by editor()."""
    def __init__(self, x, y, w, fs, start, lines, gw):
        self.x, self.y, self.w, self.fs, self.start, self.lines, self.gw = x, y, w, fs, start, lines, gw
        self.lh = fs * 1.5
        self.top0 = y + 54 + 18
        self.h = 54 + 36 + len(lines) * self.lh

    def ly(self, i):
        return self.top0 + i * self.lh + self.lh / 2

    def lt(self, i):
        return self.top0 + i * self.lh

    def cx(self, i, sub, n=0):
        """x where sub starts in line i (n-th occurrence)."""
        s = self.lines[i]
        k = -1
        for _ in range(n + 1):
            k = s.find(sub, k + 1)
            if k < 0:
                raise ValueError(f"{sub!r} not in line {i}: {s!r} / lines: {self.lines}")
        return self.x + self.gw + 24 + tw(s[:k], self.fs)

    def span(self, i, sub, n=0):
        x = self.cx(i, sub, n)
        return x, self.lt(i) + 2, tw(sub, self.fs), self.lh - 4

    def mark(self, order, i, sub, color, n=0, pad=3, alpha=0.30):
        x, y, w, h = self.span(i, sub, n)
        return tint(order, x - pad, y, w + 2 * pad, h, color, alpha)

    def ring(self, order, i, sub, color=RED, n=0):
        """A tight pen box around one piece of code; a loop would cover the lines above and below."""
        x, y, w, h = self.span(i, sub, n)
        return box(order, round(x - 6), round(y - 2), round(w + 12), round(h + 4), color, 4, 6)


def editor(eid, fname, lines, x, y, w, fs=26, start=1, attrs="", h=None):
    longest = max((tw(l, 1) for l in lines), default=0)
    room = w - (58 if fs < 28 else 66) - 24 - 28
    if longest * fs > room:  # shrink the code to fit the editor instead of letting a line run out
        fs = max(18, int(room / longest))
    g = Ed(x, y, w, fs, start, lines, 58 if fs < 28 else 66)
    hh = h or g.h
    st = {"tag": False}
    body = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.5;white-space:pre;color:{TXTC}", hl_html(l, st) if l else "&#160;") for l in lines)
    nums = "".join(p(f"font-family:{MONO};font-size:{fs * 0.8:.0f}px;line-height:{g.lh:.1f}px;text-align:right;color:{ELN}", str(start + i)) for i in range(len(lines)))
    return (f'<div id="{eid}"{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh:.0f}px;background:{EBG};border-radius:16px;overflow:hidden">'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:54px;background:{ETAB}"></div>'
            + p(f"position:absolute;left:0;top:0;height:54px;padding:0 26px;background:{EBG};border-top:3px solid {TAGC};font-family:{MONO};font-size:22px;line-height:50px;color:#FFFFFF;white-space:nowrap", e(fname))
            + f'<div style="position:absolute;left:0;top:72px;width:{g.gw}px">{nums}</div>'
            f'<div style="position:absolute;left:{g.gw + 24}px;top:72px;display:flex;flex-direction:column">{body}</div></div>'), g


def page_lines(shot, fname, a="<form", b="</form>", strip=4):
    """Lines of a page from the first line with a to the first after it with b, with their line numbers."""
    L = open(os.path.join(PAGES, shot, fname)).read().split("\n")
    i = next(k for k, l in enumerate(L) if a in l)
    j = next(k for k in range(i, len(L)) if b in L[k])
    return [l[strip:] for l in L[i:j + 1]], i + 1


# ---------- the browser pictures ----------
def png_b64(name):
    im = Image.open(os.path.join(IMG, name + ".png")).convert("RGB").quantize(256, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode(), im.size


class Shot:
    def __init__(self, name, x, y, w, hcss):
        self.name, self.x, self.y, self.w = name, x, y, w
        self.k = w / 600
        self.h = hcss * self.k
        self.top = BOX[name]["top"]

    def el(self, pred=None, **kw):
        for d in BOX[self.name]["els"]:
            if pred and not pred(d):
                continue
            if all(d.get(k) == v for k, v in kw.items()):
                return (self.x + d["x"] * self.k, self.y + (self.top + d["y"]) * self.k, d["w"] * self.k, d["h"] * self.k)
        raise KeyError((self.name, kw))

    def pt(self, cx, cy):
        return self.x + cx * self.k, self.y + (self.top + cy) * self.k


def shot(name, x, y, w, hcss=None, attrs="", tid=None):
    b, (iw, ih) = png_b64(name)
    hcss = hcss or ih / 2
    S = Shot(name, x, y, w, hcss)
    idt = f' id="{tid}"' if tid else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{S.h:.0f}px;border-radius:14px;overflow:hidden;border:2px solid #CFCBC1;box-shadow:0 18px 40px rgba(29,35,48,0.14);background:#FFFFFF">'
            f'<img src="data:image/png;base64,{b}" style="position:absolute;left:0;top:0;width:{w:.0f}px"></div>'), S


def urlparts(u):
    """'http://127.0.0.1:3000/thanks.html?a=1&b=2' -> ('127.0.0.1:3000/thanks.html', [('a', '1'), ('b', '2')])"""
    u = u.replace("http://", "")
    if "?" not in u:
        return u, []
    base, q = u.split("?", 1)
    return base, [tuple(kv.split("=", 1)) for kv in q.split("&")]


def urlstrip(x, y, w, u, colors, fs=34, attrs="", tid=None, ids=None, base=True, h=None):
    """The address in a dark strip: the page in gray, ? and & in white, each name in its own color."""
    b, kv = urlparts(u)
    sp = []
    if base:
        sp.append(f'<span style="color:#A7AEBB">{e(b.replace("127.0.0.1:3000/", ""))}</span>')
    for k, (n, v) in enumerate(kv):
        c = colors.get(n, "#F2F4F8")
        idt = f' id="{ids[k]}"' if ids and k < len(ids) and ids[k] else ""
        sp.append(f'<span style="color:#FFFFFF">{"?" if k == 0 else "&amp;"}</span><span{idt} style="display:inline-block"><span style="color:{c}">{e(n)}</span><span style="color:#FFFFFF">=</span><span style="color:#F2F4F8">{e(v)}</span></span>')
    idt = f' id="{tid}"' if tid else ""
    hh = f"height:{h}px;" if h else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;{hh}background:{DARK};border-radius:18px;padding:20px 30px;display:flex;align-items:center">'
            + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.45;color:#F2F4F8;white-space:pre-wrap;word-break:break-all", "".join(sp)) + '</div>')


def strip(left, top, w, h, lines, attrs="", pad=48, center=False):
    jc = "center" if center else "flex-start"
    return (f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;background:{DARK};border-radius:22px;padding:0 {pad}px;display:flex;flex-direction:column;justify-content:center;align-items:{jc}">'
            + "".join(lines) + '</div>')


def seg(parts, size=40):
    sp = []
    for pt in parts:
        t, c = pt[0], pt[1]
        a = pt[2] if len(pt) > 2 else ""
        sp.append(f'<span{a} style="display:inline-block;color:{c}">{e(t).replace(" ", "&#160;")}</span>')
    return p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.5;color:{W_};white-space:pre", "".join(sp))


def plain_rows(left, top, w, rows, widths, order0=1, rh=76, head_=None, fs=28, mono_cols=(), colors=None):
    o = []
    y = top
    if head_:
        o.append(f'<div data-build-in="fade order {order0}" style="position:absolute;left:{left}px;top:{y}px;width:{w}px;height:50px;display:flex;flex-direction:row;gap:24px;border-bottom:3px solid {INK}">'
                 + "".join(p(f"width:{cw}px;flex:none;font-size:24px;font-weight:700;color:{GRAY};white-space:nowrap", e(c)) for c, cw in zip(head_, widths)) + '</div>')
        y += 58
    for i, r in enumerate(rows):
        cells_ = ""
        for k, (c, cw) in enumerate(zip(r, widths)):
            col = (colors or {}).get((i, k), INK)
            cells_ += p(f"width:{cw}px;flex:none;font-family:{MONO if k in mono_cols else SANS};font-size:{fs}px;font-weight:700;line-height:1.35;color:{col};white-space:pre-wrap", e(c))
        o.append(f'<div data-build-in="rise order {order0 + i}" style="position:absolute;left:{left}px;top:{y + i * rh}px;width:{w}px;height:{rh}px;display:flex;flex-direction:row;align-items:center;gap:24px;border-bottom:2px solid {LINE}">{cells_}</div>')
    return o


def bubble_tag(S, el, text, color=RED, order=1, dx=0):
    """A short line under a Chrome bubble that repeats its words big enough to read."""
    return label(S.x + dx, S.y + S.h + 22, "말풍선: " + text, color, 28, rise(order))


EB = {1: ("1. 왜 필요한가", K1), 2: ("2. 글자 칸 만들기", K2), 3: ("3. 고르는 칸", K3), 4: ("4. 보내기", K4), 5: ("5. 오류와 함정", K5), 6: ("6. 실제 상황", K6)}


def H(part, title):
    return head(EB[part][0], title, EB[part][1])


# ======================================================================
# cover
# ======================================================================
o = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
     '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">KANT AX/AI 엔지니어 트랙 · 보충 학습 자료</p>',
     f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">HTML 5<br>입력 폼</h1>',
     '<p style="width:820px;font-size:38px;line-height:1.45;color:#BFC6D4">칸을 만들고, 적은 값을<br>주소에 실어 보내요</p>']
s_, S = shot("x-cafe-1", 1010, 150, 760, 470, tid="cov-shot")
o.append(s_)
o.append(urlstrip(1010, 150 + S.h + 30, 760, URL["x-cafe-2"], {"menu": N1, "size": N2, "add": N3, "qty": N1, "day": N2}, fs=26, attrs=rise(2), tid="cov-url", base=False))
o.append(shine(3, "cov-h1"))
W("cover", o, "오늘은 방문자가 값을 적어서 보내는 페이지를 만들어요. 오른쪽은 카페 하루 주문서예요. 메뉴, 크기, 추가, 수량, 날짜를 고르고 주문하기를 누르면 아래처럼 주소 뒤에 고른 값이 붙어요. HTML 다섯 번째 챕터예요." + SHOT, ("intro", "들어가기"))
ORDER.append("toc")

# ======================================================================
# setup
# ======================================================================
o = [sec("setup")] + head("들어가기", "프로필 폴더에 contact.html과 thanks.html을 더해요", K1)
TX = 96
tree = [("profile/", INK, 0, True, None), (".vscode/", GRAY, 1, True, "launch.json (54)"), ("blog/", GRAY, 1, True, "first.html (56)"), ("images/", GRAY, 1, True, "me.png (56)"),
        ("about.html", GRAY, 1, False, "소개 (56)"), ("index.html", GRAY, 1, False, "첫 페이지 (54)"), ("contact.html", K2, 1, False, "오늘: 메시지 보내기"), ("thanks.html", K2, 1, False, "오늘: 잘 받았어요")]
for i, (n_, c_, d, folder, t_) in enumerate(tree):
    y = 230 + i * 78
    at = rise(1 if c_ != K2 else 2) + (DELAY(i * 50) if i else "")
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{TX + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:66px;color:{c_};white-space:nowrap", e(s_), at))
    if t_:
        o.append(tag(TX + d * 56 + tw(s_, 34) + 30, y + 33, t_, K2 if c_ == K2 else GRAY, 1 if c_ != K2 else 2, 26))
NAV = ['<p>', '  <a href="index.html">홈</a> | <a href="about.html">소개</a> |', '  <a href="index.html#contact">연락처</a> |', '  <a href="contact.html">메시지 보내기</a>', '</p>']
ed, G = editor("ed-nav", "about.html", NAV, 980, 236, 844, 24, start=7)
o.append(ed)
o.append(G.mark(3, 3, '<a href="contact.html">메시지 보내기</a>', N1))
o.append(tag(980, G.y + G.h + 40, "56의 메뉴 줄에 링크 하나를 더해요. index.html도 같게", L1, 3, 26, lead=False))
o.append(caption("VS Code로 profile 폴더를 열고, contact.html을 Live Preview로 열어요(54).", 960, 4))
W("setup", o, "54부터 만든 profile 폴더를 그대로 써요. 오늘은 파일 두 개를 더해요. contact.html은 메시지를 적는 페이지, thanks.html은 보낸 다음에 보이는 페이지예요. 56에서 만든 메뉴 줄에는 메시지 보내기 링크를 하나 더해요. index.html과 about.html 두 곳에 같이 더해요. 화면은 54처럼 Live Preview로 열어요. 주소는 127.0.0.1:3000으로 시작해요.")

# ======================================================================
# start: what we build
# ======================================================================
o = [sec("start")] + head("들어가기", "오늘 끝에 만들 메시지 보내기 페이지예요", K1)
s_, S = shot("x-contact-1", 96, 190, 760, 560, tid="st-shot")
o.append(s_)
parts_ = [(dict(id="name"), "글자 칸", "input", L1), (dict(tag="select"), "목록에서 고르기", "select", L2), (dict(tag="label", text="괜찮아요"), "하나만 고르기", "radio", L3),
          (dict(tag="textarea"), "여러 줄 글", "textarea", L1), (dict(tag="button"), "보내기", "button", L2)]
LX = 1060
for i, (q, t_, code, c_) in enumerate(parts_):
    x, y, w, h = S.el(**q)
    cy = y + h / 2
    ly = 430 + i * 100
    o.append(f'<svg{fade(1 + i)} style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible" viewBox="0 0 1920 1080"><polyline points="{x + w + 8:.0f},{cy:.0f} {LX - 70},{cy:.0f} {LX - 20},{ly:.0f}" fill="none" stroke="{c_}" stroke-width="3"/><circle cx="{x + w + 8:.0f}" cy="{cy:.0f}" r="6" fill="{c_}"/></svg>')
    o.append(f'<div{fade(1 + i)} style="position:absolute;left:{LX}px;top:{ly - 26:.0f}px;display:flex;flex-direction:row;align-items:baseline;gap:20px;white-space:nowrap">'
             + p(f"font-size:36px;font-weight:700;line-height:52px;color:{c_}", t_) + p(f"font-family:{MONO};font-size:28px;color:{GRAY}", e(f"<{code}>")) + '</div>')
o.append(caption("칸 다섯 가지를 하나씩 배운 뒤, 6파트에서 이 페이지를 완성해요.", 960, 6))
W("start", o, "오늘 끝에 만들 페이지예요. 이름과 이메일을 적는 글자 칸, 목록에서 고르는 칸, 둘 중 하나만 고르는 칸, 여러 줄을 적는 칸, 보내기 버튼이 있어요. 칸마다 태그가 달라요. 1파트에서 왜 필요한지 보고, 2파트부터 칸을 하나씩 만들어요. 6파트에서 이 페이지를 완성해요." + SHOT)

# ======================================================================
# part 1
# ======================================================================
o = [sec("why")] + H(1, "지금까지 만든 페이지는 읽기만 할 수 있어요")
s_, S = shot("why-about", 96, 210, 860, 330, tid="why-shot")
o.append(s_)
o.append(label(96, 210 + S.h + 26, "56까지: 글, 사진, 링크. 방문자는 읽고 누르기만 해요", SUB, 26, fade(1)))
RX = 1060
o.append(label(RX, 214, "방문자가 무언가 적어서 보내는 곳", INK, 34, fade(2)))
rows = [("Search", "검색창", "찾을 낱말"), ("Key", "로그인", "아이디, 비밀번호"), ("Archive", "주문서", "메뉴, 수량, 날짜"), ("Chat", "문의하기", "이름, 이메일, 메시지")]
for i, (ic, a_, b_) in enumerate(rows):
    y = 300 + i * 132
    o.append(f'<div{rise(3)}{DELAY(i * 80)} style="position:absolute;left:{RX}px;top:{y}px;width:764px;height:112px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             f'<x-icon name="{ic}" style="width:48px;height:48px;color:{K1}"></x-icon>'
             + p(f"width:200px;font-size:36px;font-weight:700;color:{INK}", e(a_)) + p(f"font-size:30px;color:{SUB}", e(b_)) + '</div>')
o.append(caption("이 네 곳은 모두 form 태그로 만들어요. 오늘 배우는 태그예요.", 960, 4))
W("why", o, "지금까지 만든 프로필 페이지는 글과 사진과 링크뿐이에요. 방문자는 읽고 링크를 누를 수만 있어요. 그런데 웹에서 자주 쓰는 화면은 방문자가 무언가를 적어서 보내요. 검색창, 로그인, 주문서, 문의하기가 그래요. 이런 화면은 모두 form 태그와 그 안의 입력 칸으로 만들어요. 56의 mailto 링크는 메일 앱을 열어 줄 뿐이고, 무엇을 어느 칸에 적을지는 정해 줄 수 없어요." + SHOT, ("p1", "왜 필요한가"))

# big picture
o = [sec("big")] + H(1, "폼은 적은 값을 주소에 붙여 다음 페이지로 보내요")
Y0 = 330
boxes_ = [(96, "브라우저", "칸에 적고 보내기", K1, K1BG, False), (560, "주소", "thanks.html?nickname=haneul", K2, K2BG, False),
          (1100, "서버 프로그램", "값을 받아 처리 (31)", GRAY, "#FFFFFF", True), (1500, "데이터베이스", "INSERT (44)", GRAY, "#FFFFFF", True)]
WD = {96: 380, 560: 460, 1100: 330, 1500: 324}
for i, (x, t_, d_, c_, bg, dash) in enumerate(boxes_):
    w = WD[x]
    o.append(f'<div id="bg{i}"{rise(1 if i < 2 else 3)} style="position:absolute;left:{x}px;top:{Y0}px;width:{w}px;height:220px;border-radius:20px;border:4px {"dashed" if dash else "solid"} {c_};background:{bg};display:flex;flex-direction:column;justify-content:center;align-items:center;gap:14px">'
             + p(f"font-size:38px;font-weight:700;color:{INK if not dash else GRAY}", e(t_))
             + p(f"font-family:{MONO if i == 1 else SANS};font-size:{24 if i == 1 else 28}px;font-weight:700;color:{c_};white-space:nowrap", e(d_)) + '</div>')
o.append(f'<svg style="position:absolute;left:0;top:0;width:1920px;height:1080px" viewBox="0 0 1920 1080">'
         f'<path id="big-path" d="M 480 {Y0 + 110} L 556 {Y0 + 110}" stroke="#9AA0AB" stroke-width="6" fill="none"{WIPE(2)}/>'
         f'<path d="M 1024 {Y0 + 110} L 1096 {Y0 + 110}" stroke="#C9CED8" stroke-width="6" stroke-dasharray="12 10" fill="none"{WIPE(3)}/>'
         f'<path d="M 1434 {Y0 + 110} L 1496 {Y0 + 110}" stroke="#C9CED8" stroke-width="6" stroke-dasharray="12 10" fill="none"{WIPE(3)}/></svg>')
o.append(f'<div{PATH(2, "big-path")} style="position:absolute;left:540px;top:{Y0 + 96}px;width:28px;height:28px;border-radius:50%;background:{K2}"></div>')
o.append(f'<div{fade(4)} style="position:absolute;left:76px;top:{Y0 - 40}px;width:968px;height:300px;border-radius:26px;border:3px solid {K1};pointer-events:none"></div>')
o.append(label(96, Y0 - 92, "오늘 만드는 곳", K1, 30, fade(4)))
o.append(label(1100, Y0 - 92, "백엔드 수업에서 만들어요", GRAY, 30, fade(4)))
o.append(label(96, Y0 + 290, "보내기를 누르면 칸마다 '이름=적은 값'이 주소 뒤에 붙어요.", INK, 34, rise(5)))
o.append(label(96, Y0 + 350, "그 주소를 받아서 값을 쓰는 건 서버 프로그램의 일이에요.", SUB, 30, rise(5)))
o.append(caption("오늘은 왼쪽 두 칸까지 해요. 보낸 값은 주소창에서 확인해요.", 960, 6))
W("big", o, "폼이 전체 그림에서 어디에 있는지 봐요. 방문자는 브라우저에서 칸에 값을 적고 보내기를 눌러요. 그러면 브라우저가 칸마다 이름과 적은 값을 짝지어 주소 뒤에 붙이고, 그 주소로 이동해요. 이 주소를 받아서 값을 꺼내 쓰는 건 서버에서 도는 프로그램이에요. 31에서 본 앱 서버가 그런 프로그램이고, 받은 값을 44처럼 데이터베이스에 INSERT할 수도 있어요. 서버 프로그램은 뒤에서 배우고, 오늘은 HTML로 폼을 만들어 주소에 값이 실리는 데까지 해요.", None)

# minimal
o = [sec("min")] + H(1, "가장 작은 폼: 칸 하나, 버튼 하나")
L, st = page_lines("min", "contact.html")
ed, G = editor("ed-min", "contact.html", L, 96, 210, 820, 28, start=st)
o.append(ed)
o.append(G.mark(1, 1, 'name="nickname"', N1))
o.append(G.mark(2, 0, 'action="thanks.html"', N2))
s1, S1 = shot("min-1", 1000, 210, 824, 220, tid="min-s1")
s2, S2 = shot("min-2", 1000, 210 + S1.h + 70, 824, 220, attrs=rise(2), tid="min-s2")
o += [s1, s2]
bx = S1.el(tag="button")
o.append(cursor(2, bx[0] + bx[2] / 2, bx[1] + bx[3] / 2))
o.append(cursor_off(3))
o.append(varrow(1080, 210 + S1.h + 8, 56, attrs=fade(2)))
o.append(label(1110, 210 + S1.h + 14, "보내기를 누르면", GRAY, 26, fade(2)))
o.append(urlstrip(96, 210 + G.h + 40, 820, URL["min-2"], {"nickname": N1}, fs=32, attrs=rise(3), tid="min-url"))
o.append(tag(96, 210 + G.h + 40 + 140, "name이 이름, 적은 글자가 값이 돼요", L1, 3, 28, lead=False))
o.append(caption("보내기를 누르면 action에 적은 thanks.html로 가고, 주소 뒤에 ?nickname=haneul이 붙어요.", 960, 4))
W("min", o, "가장 짧은 폼이에요. form 태그 안에 글자 칸 input 하나와 button 하나를 뒀어요. 칸에 haneul을 적고 보내기를 누르면 action에 적은 thanks.html로 페이지가 바뀌어요. 주소를 보면 thanks.html 뒤에 물음표와 nickname=haneul이 붙었어요. nickname은 input의 name에 적은 이름이고, haneul은 칸에 적은 값이에요. 이 이름과 값의 짝이 폼이 보내는 전부예요." + SHOT)

# ======================================================================
# part 2
# ======================================================================
o = [sec("anat")] + H(2, "input 한 줄을 뜯어 보면: 태그, 칸 종류, 이름")
o.append(strip(96, 230, 1728, 150, [seg([("<", PUNC), ("input", TAGC, ' id="an-tag"'), (" ", TXTC), ("type", ATTC, ' id="an-type"'), ("=", TXTC), ('"text"', VALC), (" ", TXTC), ("name", ATTC, ' id="an-name"'), ("=", TXTC), ('"nickname"', VALC), (" ", TXTC), ("/>", PUNC, ' id="an-end"')], 52)], center=True))
lab = [(270, "태그 이름", "칸 하나를 만들어요", L2, 1), (520, "type: 칸 종류", "text는 글자 한 줄", L1, 2), (930, "name: 보낼 때 이름", "주소에 nickname=로 실려요", L3, 3), (1450, "/> 로 닫아요", "닫는 태그가 따로 없어요", GRAY, 4)]
for x, a_, b_, c_, od in lab:
    o.append(varrow(x + 40, 392, 70, c_, fade(od)))
    o.append(label(x, 476, a_, c_, 32, fade(od)))
    o.append(label(x, 524, b_, SUB, 26, fade(od)))
o.append(label(96, 640, "type만 바꾸면 다른 칸이 돼요", INK, 32, fade(5)))
chips = ["text", "password", "email", "number", "date", "checkbox", "radio"]
o.append(f'<div{STAGGER(5)} style="position:absolute;left:96px;top:706px;width:1728px;display:flex;flex-direction:row;flex-wrap:wrap;gap:18px">'
         + "".join(p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{INK};background:{K2BG};border:3px solid {K2};border-radius:999px;padding:8px 26px", e(c)) for c in chips) + '</div>')
o.append(caption("속성은 이름=\"값\" 짝이고 순서는 상관없어요. 끝의 /는 Prettier가 붙인 모양이에요(54).", 960, 6))
W("anat", o, "input 한 줄을 뜯어 봐요. input은 입력 칸 하나를 만드는 태그예요. type은 칸의 종류예요. text는 글자를 한 줄 적는 칸이에요. name은 값을 보낼 때 붙는 이름이에요. 앞 장의 주소에 nickname=으로 실렸어요. input은 안에 넣을 글이 없어서 닫는 태그가 따로 없어요. 끝의 빗금은 Prettier가 붙인 모양이고, 없어도 같아요. 속성은 이름=값 짝이라 순서를 바꿔 적어도 돼요. type만 바꾸면 비밀번호, 이메일, 숫자, 날짜, 체크, 하나 고르기 칸이 돼요. 이 칸들을 2, 3파트에서 하나씩 봐요.", ("p2", "글자 칸 만들기"))

# name: two boxes
o = [sec("name")] + H(2, "칸마다 name이 달라야 주소에서 구별돼요")
L, st = page_lines("name", "contact.html")
ed, G = editor("ed-name", "contact.html", L, 96, 210, 860, 26, start=st)
o.append(ed)
o.append(G.mark(1, 1, 'name="nickname"', N1))
o.append(G.mark(2, 2, 'name="city"', N2))
s1, S1 = shot("name-1", 1020, 210, 804, 225, tid="name-s1")
o.append(s1)
o.append(urlstrip(96, 640, 1728, URL["name-2"], {"nickname": N1, "city": N2}, fs=40, attrs=rise(3), tid="name-url", ids=["nm-u1", "nm-u2"]))
o.append(label(96, 760, "?로 시작하고, 칸이 여럿이면 &로 이어요", INK, 32, rise(4)))
o.append(label(96, 816, "칸 순서대로 실려요. name이 겹치면 어느 칸 값인지 알 수 없어요", SUB, 28, rise(4)))
o.append(caption("이름=값 짝은 15의 딕셔너리 {\"nickname\": \"haneul\", \"city\": \"seoul\"}와 같은 모양이에요.", 960, 5))
W("name", o, "칸이 두 개면 주소에 짝도 두 개가 실려요. 첫 짝은 물음표 뒤에 오고, 다음 짝은 앰퍼샌드로 이어 붙어요. 칸이 놓인 순서대로 실려요. 서버 프로그램은 이 이름으로 값을 찾아요. 그래서 칸마다 name을 다르게 지어요. 이름과 값의 짝은 15에서 배운 딕셔너리의 키와 값과 같은 모양이에요. 이름은 영어 소문자로 짓는 편이 좋아요. 한글 이름은 주소에서 알아보기 힘든 글자로 바뀌어요(4파트)." + SHOT)

# placeholder and value
o = [sec("ph")] + H(2, "placeholder는 흐린 안내 글, value는 미리 채운 값이에요")
L, st = page_lines("ph", "contact.html")
ed, G = editor("ed-ph", "contact.html", L, 96, 210, 1000, 24, start=st)
o.append(ed)
o.append(G.mark(1, 2, 'placeholder="별명을 적어요"', N1))
o.append(G.mark(2, 4, 'value="seoul"', N2))
s1, S1 = shot("ph-1", 1150, 210, 674, 225, tid="ph-s1")
o.append(s1)
x, y, w, h = S1.el(name="nickname")
o.append(tag(x + w + 16, y + h / 2, "흐린 글", L1, 1, 26))
x, y, w, h = S1.el(name="city")
o.append(tag(x + w + 16, y + h / 2, "진짜 값", L2, 2, 26))
o.append(urlstrip(96, 650, 1728, URL["ph-2"], {"nickname": N1, "city": N2}, fs=40, attrs=rise(3), tid="ph-url"))
o.append(label(96, 770, "아무것도 안 적고 보내기를 눌렀어요. nickname=은 비어 있고 city=seoul은 실렸어요", INK, 30, rise(4)))
o.append(caption("안내는 placeholder, 대부분 고르는 값을 미리 넣어 둘 땐 value를 써요.", 960, 5))
W("ph", o, "두 속성은 칸 안에 글자를 보여 준다는 점이 같아서 헷갈려요. placeholder는 무엇을 적을지 알려 주는 흐린 안내 글이에요. 칸을 눌러 적기 시작하면 사라지고, 보낼 때 실리지 않아요. value는 칸에 미리 들어 있는 진짜 값이에요. 그대로 보내면 그 값이 실려요. 아무것도 적지 않고 보내기를 눌렀더니 nickname은 빈 값, city는 seoul로 실렸어요. 이메일 예시처럼 적는 모양을 알려 줄 땐 placeholder, 대부분 같은 값을 고를 땐 value를 써요." + SHOT)

# password
o = [sec("pw")] + H(2, "password 칸은 점으로 가리지만, 주소에는 그대로 보여요")
L, st = page_lines("pw", "contact.html")
ed, G = editor("ed-pw", "contact.html", L, 96, 210, 820, 26, start=st)
o.append(ed)
o.append(G.mark(1, 2, 'type="password"', N1))
s1, S1 = shot("pw-1", 1000, 210, 824, 260, tid="pw-s1")
o.append(s1)
x, y, w, h = S1.el(name="pw")
o.append(tag(x + w + 16, y + h / 2, "적은 글자가 점으로", L1, 1, 26))
o.append(urlstrip(96, 640, 1728, URL["pw-2"], {"id": N2, "pw": N1}, fs=44, attrs=rise(2), tid="pw-url", ids=[None, "pw-val"]))
o.append(box(3, 96 + 30 + tw("thanks.html?id=haneul&", 44) - 8, 640 + 14, tw("pw=sky1234", 44) + 16, 78, RED, 5))
o.append(label(96, 790, "옆 사람이 화면은 못 봐도 주소창과 방문 기록에는 비밀번호가 남아요", RED, 30, rise(3)))
o.append(caption("그래서 진짜 로그인은 주소에 싣지 않는 POST로 보내요(4파트).", 960, 4))
W("pw", o, "type을 password로 바꾸면 적은 글자가 점으로 보여요. 옆에서 화면을 보는 사람에게 비밀번호를 가려 줘요. 그런데 보내기를 누르면 주소에 pw=sky1234가 그대로 실려요. 주소창과 방문 기록에 비밀번호가 남는 거예요. 지금까지 쓴 보내는 방식이 값을 주소에 싣기 때문이에요. 진짜 로그인 화면은 값을 주소에 싣지 않는 POST 방식으로 보내요. 4파트에서 그림으로 봐요." + SHOT)

# email
o = [sec("email")] + H(2, "email 칸은 @가 없으면 보내기 전에 막아요")
L, st = page_lines("email", "contact.html")
ed, G = editor("ed-email", "contact.html", L, 96, 210, 820, 26, start=st)
o.append(ed)
o.append(G.mark(1, 1, 'type="email"', N1))
s1, S1 = shot("email-1", 1000, 210, 824, 250, tid="email-s1")
o.append(s1)
o.append(ring(1, 1014, 404, 392, 72, RED))  # around the bubble Chrome drew
o.append(label(96, 210 + G.h + 40, "Chrome이 띄운 말풍선", RED, 28, fade(1)))
o.append(label(96, 210 + G.h + 84, MSG["email-1"], INK, 28, fade(1), w=820))
o.append(urlstrip(96, 700, 1728, URL["email-2"], {"email": N1}, fs=40, attrs=rise(2), tid="email-url"))
o.append(label(96, 820, "@를 넣어 고치면 보내져요. 주소에서 @는 %40으로 바뀌어 실려요", INK, 30, rise(3)))
o.append(caption("브라우저가 모양만 검사해요. 진짜 있는 메일 주소인지는 모르고 보내요.", 960, 4))
W("email", o, "type을 email로 바꾸면 브라우저가 이메일 모양인지 검사해요. haneul만 적고 보내기를 누르니 말풍선이 뜨고 페이지가 넘어가지 않았어요. haneul@example.com으로 고치면 보내져요. 주소에서 @는 %40으로 바뀌어 실렸어요. 주소에 그대로 쓸 수 없는 글자는 이렇게 % 뒤 두 글자로 바뀌어요. 브라우저는 모양만 검사해서, 진짜 있는 메일 주소인지는 모르고 보내요." + SHOT)

# number
o = [sec("num")] + H(2, "number 칸은 min, max로 고를 수 있는 범위를 정해요")
L, st = page_lines("numdate", "order.html")
ed, G = editor("ed-num", "~/cafe-site/order.html", L, 96, 210, 960, 24, start=st)
o.append(ed)
o.append(G.mark(1, 1, 'type="number"', N1))
o.append(G.mark(2, 1, 'min="1" max="10"', N2))
s1, S1 = shot("num-1", 1110, 210, 714, 230, tid="num-s1")
o.append(s1)
x, y, w, h = S1.el(name="qty")
o.append(tag(x + w + 14, y + h / 2, "20을 적고 주문하기", L1, 1, 24))
o.append(label(96, 210 + G.h + 40, "Chrome이 띄운 말풍선", RED, 28, fade(2)))
o.append(label(96, 210 + G.h + 84, MSG["num-1"], INK, 32, fade(2)))
o.append(label(96, 210 + G.h + 180, "숫자 말고 다른 글자는 칸에 들어가지 않고, 오른쪽 끝 위아래 화살표로 1씩 바꿔요", SUB, 28, rise(3)))
o.append(caption("수량, 나이, 인원처럼 숫자만 받을 칸에 써요. value=\"1\"로 처음 값을 넣어 뒀어요.", 960, 4))
W("num", o, "카페 하루 주문서로 넘어가요. 폴더는 54부터 쓰는 cafe-site예요. type을 number로 바꾸면 숫자만 들어가는 칸이 돼요. min과 max로 고를 수 있는 가장 작은 값과 가장 큰 값을 정해요. 수량을 1에서 10까지로 정해 두고 20을 적어 주문하기를 누르니 말풍선이 떴어요. 칸 오른쪽 끝의 작은 화살표로 1씩 올리고 내릴 수도 있어요. value는 앞에서처럼 처음에 넣어 둘 값이에요." + SHOT)

# date
o = [sec("date")] + H(2, "date 칸은 달력에서 날을 골라요")
s1, S1 = shot("date-1", 96, 200, 690, 480, tid="date-s1")
o.append(s1)
x, y, w, h = S1.el(name="day")
o.append(spot(1, x - 4, y - 4, w + 8, h + 8 + 330 * S1.k))
o.append(spot_off(2))
o.append(strip(860, 220, 964, 110, [seg([("<", PUNC), ("input", TAGC), (" type", ATTC), ("=", TXTC), ('"date"', VALC), (" name", ATTC), ("=", TXTC), ('"day"', VALC), (" />", PUNC)], 34)]))
o.append(label(860, 380, "고른 날은 이렇게 실려요", INK, 32, fade(2)))
o.append(urlstrip(860, 440, 964, URL["date-2"], {"qty": N2, "day": N1}, fs=34, attrs=rise(2), tid="date-url"))
o.append(label(860, 600, "화면에는 2026. 12. 05.처럼 보여도", SUB, 30, rise(3)))
o.append(label(860, 650, "주소에는 늘 연-월-일(2026-12-05)로 실려요", L1, 30, rise(3)))
o.append(label(860, 730, "36의 DATE 열에 넣는 '2026-12-05'와 같은 모양", SUB, 28, rise(4)))
o.append(caption("달력 모양은 브라우저와 운영체제마다 달라요. 실리는 값의 모양은 같아요.", 960, 5))
W("date", o, "type을 date로 바꾸면 날짜 칸이 돼요. 칸 오른쪽의 달력 단추를 누르면 달력이 열려서 날을 고를 수 있어요. 화면에는 2026. 12. 05.처럼 우리말 차례로 보이지만, 주소에는 늘 연, 월, 일을 빼기표로 이은 2026-12-05로 실려요. 36에서 DATE 열에 넣던 모양과 같아서 서버가 데이터베이스에 넣기 좋아요. 달력의 생김새는 Chrome, Safari, Windows, Mac마다 달라요." + SHOT)

# label
o = [sec("label")] + H(2, "label의 for와 input의 id를 맞추면 글자를 눌러도 칸이 골라져요")
L, st = page_lines("label", "contact.html")
ed, G = editor("ed-label", "contact.html", L, 96, 210, 860, 26, start=st)
o.append(ed)
o.append(G.mark(1, 2, 'for="email"', N1))
o.append(G.mark(1, 3, 'id="email"', N1))
o.append(G.mark(2, 3, 'name="email"', N2))
s0, S0 = shot("label-0", 1020, 210, 804, 230, tid="lb-s0")
s1, S1 = shot("label-1", 1020, 210 + S0.h + 60, 804, 230, attrs=rise(3), tid="lb-s1")
o += [s0, s1]
x, y, w, h = S0.el(tag="label")
o.append(cursor(3, x + w / 2, y + h / 2))
o.append(cursor_off(4))
o.append(label(1050, 210 + S0.h + 12, "'이메일' 글자를 누르면 칸에 커서가 들어가요", GRAY, 26, fade(3)))
o.append(label(96, 210 + G.h + 40, "for = 어느 칸의 이름표인지 (id를 적어요)", L1, 30, fade(2)))
o.append(label(96, 210 + G.h + 90, "id = 페이지에서 하나뿐인 이름 (56의 #id)", L1, 30, fade(2)))
o.append(label(96, 210 + G.h + 140, "name = 보낼 때 붙는 이름 (주소에 실려요)", L2, 30, fade(2)))
o.append(caption("id와 name은 하는 일이 달라요. 같은 글자로 지어도 돼요.", 960, 5))
W("label", o, "칸 앞의 글자를 label 태그로 감싸고 for에 칸의 id를 적어요. 그러면 글자와 칸이 짝이 돼요. 이메일이라는 글자를 누르면 칸에 커서가 들어가요. 작은 체크 칸을 고를 때 특히 편해요. 화면 낭독기도 이 짝을 읽어서 칸의 이름을 알려 줘요. id는 56에서 #id로 이동할 때 쓴 그 id예요. 페이지에서 하나뿐인 이름이에요. name은 보낼 때 붙는 이름이에요. 둘은 하는 일이 달라서 같은 글자로 지어도 돼요." + SHOT)

# prettier
o = [sec("prettier")] + H(2, "속성이 많아 줄이 길면 Prettier가 저장할 때 한 줄에 하나씩 나눠요")
before = ['<p>', '  <label for="email">이메일</label>', '  <input type="email" id="email" name="email" placeholder="haneul@example.com" required />', '</p>']
ed1, G1 = editor("ed-pr0", "contact.html (저장 전)", before, 96, 200, 1728, 24, start=9, attrs=MORPH_FROM())
o.append(ed1)
L, st = page_lines("prettier", "contact.html", "<p>", "</p>", 6)
ed2, G2 = editor("ed-pr1", "contact.html (저장 후)", L, 96, 200 + G1.h + 110, 1100, 24, start=st, attrs=rise(2))
o.append(ed2)
o.append(f'<div{fade(1)} style="position:absolute;left:96px;top:{200 + G1.h + 30}px;display:flex;flex-direction:row;align-items:center;gap:20px">' + kbd("Ctrl+S", 26) + p(f"font-size:26px;color:{GRAY}", "Mac") + kbd("cmd+S", 26) + p(f"font-size:26px;font-weight:700;color:{INK}", "저장하면") + '</div>')
o.append(label(1250, 200 + G1.h + 150, "한 줄이 80칸을 넘으면", INK, 30, fade(3)))
o.append(label(1250, 200 + G1.h + 200, "속성마다 한 줄씩 나눠요", INK, 30, fade(3)))
o.append(label(1250, 200 + G1.h + 270, "뜻은 그대로예요.", SUB, 28, fade(3)))
o.append(label(1250, 200 + G1.h + 314, "줄 끝 /> 하나가 칸의 끝이에요", SUB, 28, fade(3)))
W("prettier", o, "칸에 속성을 여러 개 붙이면 줄이 길어져요. 저장하면 Prettier가 한 줄이 80칸을 넘는 input을 속성마다 한 줄씩 나눠 적어요. 54에서 켠 저장할 때 정리 설정 덕분이에요. 줄만 나뉘었을 뿐 뜻은 같아요. 처음 보면 낯설지만 맨 아래의 빗금과 꺾쇠 하나가 칸의 끝이라고 읽으면 돼요. 아래 장들과 6파트 코드에도 이렇게 나뉜 칸이 나와요. required는 4파트에서 배워요. 저장 후 코드는 Prettier 3.8로 실제로 정리한 결과예요.")

# ======================================================================
# part 3
# ======================================================================
o = [sec("check")] + H(3, "checkbox는 여러 개 고를 수 있어요. 고른 것마다 짝이 하나씩")
L, st = page_lines("check", "contact.html")
ed, G = editor("ed-check", "contact.html", L, 96, 210, 960, 24, start=st)
o.append(ed)
for i in (2, 3, 4):
    o.append(G.mark(1, i, 'name="like"', N1))
o.append(G.mark(2, 2, 'value="ai"', N2))
o.append(G.mark(2, 3, 'value="web"', N2))
o.append(G.mark(2, 4, 'value="data"', N2))
s1, S1 = shot("check-1", 1100, 210, 724, 240, tid="ck-s1")
o.append(s1)
o.append(urlstrip(96, 640, 1728, URL["check-2"], {"like": N1}, fs=44, attrs=rise(3), tid="ck-url"))
o.append(label(96, 770, "같은 name을 셋에 붙이고, 무엇을 골랐는지는 value로 구별해요", INK, 30, rise(4)))
o.append(label(96, 822, "고르지 않은 데이터는 실리지 않아요. label로 감싸면 글자를 눌러도 체크돼요", SUB, 28, rise(4)))
o.append(caption("관심 분야, 추가 재료처럼 여러 개를 고를 수 있을 때 써요.", 960, 5))
W("check", o, "type을 checkbox로 바꾸면 네모 체크 칸이 돼요. 여러 개를 동시에 고를 수 있어요. 같은 질문의 칸에는 같은 name을 붙이고, 무엇을 골랐는지는 value로 구별해요. AI와 웹을 고르고 보내니 like=ai와 like=web이 따로 실렸어요. 고르지 않은 데이터는 아예 실리지 않아요. 여기서는 label 안에 input을 넣어 감쌌어요. 이렇게 감싸면 for와 id 없이도 글자를 눌러 체크할 수 있어요." + SHOT, ("p3", "고르는 칸"))

# radio
o = [sec("radio")] + H(3, "radio는 name이 같은 것끼리 하나만 골라져요")
L, st = page_lines("radio", "order.html")
ed, G = editor("ed-radio", "~/cafe-site/order.html", L, 96, 210, 1040, 24, start=st)
o.append(ed)
for i in (2, 4, 7):
    o.append(G.mark(1, i, 'name="size"', N1))
o.append(G.mark(2, 4, "checked", N2, alpha=0.4))
s0, S0 = shot("radio-0", 1190, 210, 634, 260, tid="rd-s0")
s1, S1 = shot("radio-1", 1190, 210 + S0.h + 50, 634, 260, attrs=rise(3), tid="rd-s1")
o += [s0, s1]
x, y, w, h = S0.el(type="radio", value="medium")
o.append(ring(2, x + 4, y - 2, 48, h + 4, OR, 4))  # radio and its word 보통
x, y, w, h = S1.el(type="radio", value="large")
o.append(cursor(3, x + w / 2, y + h / 2))
o.append(cursor_off(4))
o.append(urlstrip(96, 210 + G.h + 40, 1040, URL["radio-2"], {"size": N1}, fs=36, attrs=rise(4), tid="rd-url"))
o.append(caption("checked는 처음에 골라 둘 칸이에요. 크게를 누르니 보통이 저절로 풀렸어요.", 960, 5))
W("radio", o, "type을 radio로 바꾸면 동그란 칸이 돼요. name이 같은 동그라미끼리는 하나만 골라져요. 크기처럼 답이 하나인 질문에 써요. checked를 붙인 보통이 처음부터 골라져 있어요. 크게를 누르면 보통은 저절로 풀려요. 보내면 고른 하나의 value만 size=large로 실려요. checked는 값이 없는 속성이라 이름만 적어요." + SHOT)

# select
o = [sec("select")] + H(3, "select는 접힌 목록이에요. 보이는 글자와 보내는 value가 달라요")
L, st = page_lines("select", "order.html")
ed, G = editor("ed-select", "~/cafe-site/order.html", L, 96, 210, 1000, 24, start=st)
o.append(ed)
o.append(G.mark(1, 3, 'name="menu"', N1))
o.append(G.mark(2, 5, 'value="latte"', N2))
o.append(G.mark(3, 5, "카페라테", N3))
s1, S1 = shot("select-1", 1150, 210, 674, 300, tid="sl-s1")
o.append(s1)
x, y, w, h = S1.el(tag="select")
o.append(label(x, S1.y + S1.h + 20, "누르면 option이 펼쳐져요", GRAY, 26, fade(1)))
o.append(urlstrip(96, 210 + G.h + 40, 1000, URL["select-3"], {"menu": N1}, fs=36, attrs=rise(4), tid="sl-url"))
o.append(label(96, 210 + G.h + 150, "카페라테를 골라 보냈어요. 화면 글자가 아니라 value가 실려요", INK, 28, rise(4)))
o.append(caption("고를 것이 많아 radio로 늘어놓기엔 자리를 많이 차지할 때 써요.", 960, 5))
W("select", o, "select는 눌러야 펼쳐지는 목록이에요. 그 안에 고를 것을 option으로 하나씩 넣어요. name은 select에 한 번만 붙여요. option 사이의 글자는 화면에 보이는 글자이고, value는 보낼 때 실리는 값이에요. 카페라테를 골라 보냈더니 menu=latte가 실렸어요. 15의 딕셔너리처럼 영어 키로 보내 두면 서버에서 다루기 쉬워요. 아무것도 안 고르면 첫 번째 option이 골라져 있어요." + SHOT)

# textarea
o = [sec("textarea")] + H(3, "textarea는 여러 줄을 적는 칸이에요. 여는 태그와 닫는 태그가 있어요")
L, st = page_lines("textarea", "contact.html")
ed, G = editor("ed-ta", "contact.html", L, 96, 210, 1040, 24, start=st)
o.append(ed)
o.append(G.mark(1, 2, 'rows="4" cols="30"', N2))
o.append(G.mark(2, 2, "></textarea>", N1))
o.append(tag(96 + 30, 210 + G.h + 30, "rows는 보이는 줄 수, cols는 한 줄의 글자 칸 수", L2, 1, 26, lead=False))
s1, S1 = shot("textarea-1", 1190, 210, 634, 330, tid="ta-s1")
o.append(s1)
o.append(urlstrip(96, 600, 1728, URL["textarea-2"], {"msg": N1}, fs=30, attrs=rise(2), tid="ta-url"))
o.append(label(96, 836, "한글은 %로 시작하는 글자로, 줄바꿈은 %0D%0A로, 띄어쓰기는 +로 바뀌어 실려요", INK, 28, rise(3)))
o.append(caption("한 줄로 끝나지 않는 메시지, 요청 사항을 받을 때 써요.", 960, 4))
W("textarea", o, "textarea는 여러 줄을 적는 칸이에요. input과 달리 여는 태그와 닫는 태그가 있어요. 두 태그 사이에 글을 넣어 두면 처음 값이 돼요. 그래서 둘 사이에 띄어쓰기나 줄바꿈도 넣지 않고 바로 붙여 써요. rows는 칸에 보이는 줄 수, cols는 한 줄에 들어가는 글자 칸 수예요. 두 줄을 적어 보냈더니 주소가 길어졌어요. 한글은 %로 시작하는 글자 묶음으로 바뀌고, 줄바꿈은 %0D%0A, 띄어쓰기는 +로 실려요. 서버 프로그램이 받을 때 원래 글자로 되돌려요." + SHOT)

# ======================================================================
# part 4
# ======================================================================
o = [sec("submit")] + H(4, "보내기를 누르면 브라우저가 네 가지를 차례로 해요")
steps = [("검사", "required, email, min, max에 안 맞으면 말풍선을 띄워요"),
         ("모으기", "form 안에서 name이 있는 칸만, 위에서부터 '이름=값'으로 모아요"),
         ("잇기", "짝들을 &로 잇고, 한글과 특수 글자는 %로 바꿔요"),
         ("이동", "action에 적은 주소 뒤에 ?와 함께 붙여 그 주소로 가요")]
for i, (a_, b_) in enumerate(steps):
    y = 220 + i * 128
    o.append(f'<div{rise(1 + i)} data-dim="sub" style="position:absolute;left:96px;top:{y}px;width:1100px;height:112px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             + num(i + 1, K4, 38) + p(f"width:150px;flex:none;font-size:36px;font-weight:700;color:{INK}", e(a_)) + p(f"flex:1;font-size:28px;line-height:1.4;color:{SUB}", e(b_)) + '</div>')
o.append(strip(1250, 220, 574, 240, [seg([("<", PUNC), ("button", TAGC), (">", PUNC)], 36), seg([("  보내기", TXTC)], 36), seg([("</", PUNC), ("button", TAGC), (">", PUNC)], 36)]))
o.append(label(1250, 480, "태그 사이 글자가 버튼 글자", INK, 28, fade(5)))
o.append(label(1250, 528, "form 안의 button은 누르면 보내요", INK, 28, fade(5)))
o.append(urlstrip(96, 770, 1728, URL["name-2"], {"nickname": N1, "city": N2}, fs=36, attrs=rise(4), tid="sub-url"))
o.append(caption("이 순서를 알면 5파트의 오류가 왜 나는지 보여요.", 960, 6))
W("submit", o, "버튼을 누른 뒤 브라우저가 하는 일을 순서대로 봐요. 먼저 칸마다 붙인 규칙을 검사해요. 안 맞는 칸이 있으면 말풍선을 띄우고 멈춰요. 다 맞으면 form 안에서 name이 있는 칸만 위에서부터 이름=값으로 모아요. 모은 짝을 앰퍼샌드로 잇고, 주소에 못 쓰는 글자는 %로 바꿔요. 마지막으로 action에 적은 주소 뒤에 물음표와 함께 붙여서 그 주소로 이동해요. button 태그 사이의 글자는 버튼에 보이는 글자예요. form 안에 둔 button은 누르면 보내기를 해요.", ("p4", "보내기"))

# required
o = [sec("required")] + H(4, "required를 붙인 칸은 비어 있으면 보내지 않아요")
s1, S1 = shot("req-1", 96, 210, 840, 260, tid="rq-s1")
s2, S2 = shot("req-2", 984, 210, 840, 260, attrs=rise(2), tid="rq-s2")
o += [s1, s2]
o.append(label(96, 210 + S1.h + 20, "① 아무것도 안 적고 보내기", GRAY, 26, fade(1)))
o.append(label(96, 210 + S1.h + 62, MSG["req-1"], RED, 30, fade(1)))
o.append(label(984, 210 + S2.h + 20, "② 별명만 적고 보내기", GRAY, 26, fade(2)))
o.append(label(984, 210 + S2.h + 62, MSG["req-2"], RED, 30, fade(2)))
o.append(strip(96, 720, 1728, 100, [seg([("<", PUNC), ("input", TAGC), (" type", ATTC), ("=", TXTC), ('"text"', VALC), (" name", ATTC), ("=", TXTC), ('"nickname"', VALC), (" required", ATTC, ' id="rq-attr"'), (" />", PUNC)], 34)], attrs=fade(3)))
o.append(label(96, 840, "radio는 같은 name 무리 중 하나에만 붙여도 무리 전체를 검사해요", INK, 28, fade(3)))
o.append(urlstrip(96, 886, 1728, URL["req-3"], {"nickname": N1, "reply": N2}, fs=30, attrs=rise(4), tid="rq-url"))
W("required", o, "required는 꼭 채워야 하는 칸에 붙여요. 값이 없는 속성이라 이름만 적어요. 아무것도 안 적고 보내기를 누르니 맨 위의 빈 칸에 말풍선이 떴어요. 별명을 채우고 다시 누르니 이번에는 답장 받을 곳에 말풍선이 떴어요. radio는 같은 name 무리에서 하나에만 required를 붙여도 무리 전체에서 하나를 골랐는지 검사해요. 둘 다 채우면 보내져요. 말풍선 글은 브라우저가 정해서, 영어로 설정한 브라우저에서는 영어로 나와요." + SHOT)

# get: reading the address
o = [sec("get")] + H(4, "method를 안 적으면 get이에요. 값이 주소에 실려요")
L, st = page_lines("get", "contact.html", strip=4)
L = L[:1]
o.append(strip(96, 210, 1728, 100, [seg([("<", PUNC), ("form", TAGC), (" action", ATTC), ("=", TXTC), ('"thanks.html"', VALC), (" method", ATTC, ' id="get-m"'), ("=", TXTC), ('"get"', VALC), (">", PUNC)], 38)]))
o.append(tag(96 + 48 + tw('<form action="thanks.html" method="get">', 38) + 30, 260, "안 적어도 get", L1, 1, 28))
s1, S1 = shot("get-2", 96, 350, 900, 90, tid="get-s1")
o.append(s1)
o.append(label(96, 350 + S1.h + 20, "주소창은 읽기 좋게 한글로 보여 줘요", GRAY, 26, fade(2)))
o.append(label(1050, 350, "실제로 가는 주소", INK, 30, fade(3)))
o.append(urlstrip(1050, 400, 774, URL["get-2"], {"nickname": N1, "city": N2}, fs=28, attrs=rise(3), tid="get-url"))
rows = [("thanks.html", "action에 적은 페이지"), ("?", "여기부터 보낸 값"), ("nickname=%ED%95%98%EB%8A%98", "하늘이 %로 바뀐 모양"), ("&", "다음 짝"), ("city=new+york", "띄어쓰기는 +")]
o += plain_rows(96, 600, 1728, rows, [640, 1000], order0=4, rh=62, fs=28, mono_cols=(0,), colors={(2, 0): L1, (4, 0): L2})
W("get", o, "form의 method는 값을 보내는 방식이에요. 적지 않으면 get이에요. get은 지금까지 본 것처럼 값을 주소 뒤에 붙여 보내요. 별명에 하늘, 사는 곳에 new york을 적어 보냈어요. Chrome 주소창은 읽기 좋게 한글로 보여 주지만, 실제로 서버에 가는 주소는 하늘이 %ED%95%98%EB%8A%98로 바뀐 모양이에요. 띄어쓰기는 +가 됐어요. 주소를 위에서 아래로 읽어 보면 페이지, 물음표, 짝, 앰퍼샌드, 짝이에요. 주소만 있으면 같은 값을 다시 보낼 수 있어서 검색 결과를 친구에게 보내거나 즐겨찾기할 때 편해요." + SHOT)

# post: picture only
o = [sec("post")] + H(4, "post는 값을 주소가 아닌 요청 안쪽에 담아 보내요")
for k, (x, t_, c_, bg) in enumerate([(96, 'method="get"', K2, K2BG), (984, 'method="post"', K4, K4BG)]):
    o.append(label(x, 220, t_, c_, 40, fade(1 + k), mono=True))
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{x}px;top:300px;width:840px;height:330px;border-radius:22px;background:#FFFFFF;border:3px solid {c_}"></div>')
    o.append(p(f"position:absolute;left:{x + 40}px;top:330px;font-size:26px;font-weight:700;color:{GRAY}", "주소", fade(1 + k)))
    u = "thanks.html?pw=sky1234" if k == 0 else "thanks.html"
    o.append(p(f"position:absolute;left:{x + 40}px;top:372px;width:760px;font-family:{MONO};font-size:32px;font-weight:700;color:{INK};background:#EEF0F4;border-radius:12px;padding:12px 20px", e(u), fade(1 + k)))
    o.append(p(f"position:absolute;left:{x + 40}px;top:470px;font-size:26px;font-weight:700;color:{GRAY}", "요청 안쪽", fade(1 + k)))
    b_ = "(비어 있어요)" if k == 0 else "pw=sky1234"
    o.append(p(f"position:absolute;left:{x + 40}px;top:512px;width:760px;font-family:{MONO};font-size:32px;font-weight:700;color:{INK if k else GRAY};background:{bg};border-radius:12px;padding:12px 20px", e(b_), fade(1 + k)))
rows = [("주소창과 방문 기록", "값이 보이고 남아요", "값이 안 보여요"), ("받는 쪽", "파일만 주는 서버도 주소는 받아요", "값을 꺼낼 서버 프로그램이 꼭 있어야 해요"), ("쓰는 곳", "검색창, 목록 거르기", "로그인, 회원 가입, 주문, 글쓰기")]
o += plain_rows(96, 664, 1728, rows, [360, 620, 680], order0=3, rh=70, head_=["", "get", "post"], fs=27)
o.append(caption("post 실습은 서버 프로그램을 배운 뒤에 해요. 오늘은 그림으로만 봐요.", 975, 6))
W("post", o, "method를 post로 바꾸면 값을 주소가 아니라 요청의 안쪽에 담아 보내요. 그래서 주소창과 방문 기록에 비밀번호가 남지 않아요. 로그인, 회원 가입, 주문처럼 무언가를 저장하거나 숨겨야 하는 값은 post로 보내요. 대신 post로 보낸 값은 받는 쪽에서 꺼내 줄 서버 프로그램이 꼭 있어야 해요. Live Preview는 31의 nginx처럼 있는 파일만 보여 주는 서버라서 post 값을 받아 줄 프로그램이 없어요. 그래서 오늘은 그림으로만 보고, 실습은 서버 프로그램을 배운 뒤에 해요. 이 장은 실행 화면이 아니라 설명 그림이에요.")

# vs: earlier chapters
o = [sec("vs")] + H(4, "앞에서 배운 것과 이어 보면")
rows = [("name=값 짝", "15 딕셔너리", '{"menu": "latte", "qty": 2}처럼 키와 값의 짝'),
        ("action으로 다른 페이지로", "56 a href", "링크도 폼도 주소로 이동해요. 폼은 값을 붙여 가요"),
        ("받는 쪽", "31 웹 서버, 앱 서버", "Live Preview와 nginx는 파일만 줘요. 값을 쓰는 건 앱 서버"),
        ("보낸 값 저장하기", "44 INSERT ... %s", "서버 프로그램이 받은 값을 %s 자리에 넣어요"),
        ("날짜 칸의 값", "36 DATE '2026-12-05'", "date 칸도 연-월-일 모양으로 보내요"),
        ("표 모양으로 읽기", "57 table", "6파트에서 주문 주소를 이름, 값 두 칸 표로 읽어요")]
o += plain_rows(96, 220, 1728, rows, [400, 420, 860], order0=1, rh=104, head_=["오늘 배운 것", "앞 챕터", "같은 점"], fs=28, colors={(i, 1): K4 for i in range(6)})
o.append(caption("폼은 HTML과 서버 사이의 입구예요. 앞에서 배운 조각들이 여기서 만나요.", 960, 7))
W("vs", o, "오늘 배운 것을 앞 챕터와 이어 봐요. 주소에 실리는 이름=값 짝은 15의 딕셔너리와 같은 모양이에요. action으로 다른 페이지로 가는 건 56의 링크와 같고, 폼은 값을 붙여 간다는 점이 달라요. 받는 쪽은 31에서 본 것처럼 파일만 주는 웹 서버와 코드를 실행하는 앱 서버가 있어요. 앱 서버는 받은 값을 44처럼 INSERT의 %s 자리에 넣어 저장해요. date 칸이 보내는 모양은 36의 DATE 값과 같아요. 6파트에서는 주문 주소를 57에서 배운 표 모양으로 읽어 봐요.")

# ======================================================================
# part 5
# ======================================================================
def err_slide(sid, title, shotname, page, fname, bad_line, bad_sub, good_bad, good, notes, hcss=230, extra=None, section=None, mark_sub=None, rng=("<form", "</form>", 4), why=""):
    o = [sec(sid)] + H(5, title)
    L, st = page_lines(page, fname, *rng)
    ed, G = editor(f"ed-{sid}", fname, L, 96, 210, 960, 24, start=st)
    o.append(ed)
    for (li, sub, n) in (bad_sub if isinstance(bad_sub, list) else [(bad_line, bad_sub, 0)]):
        o.append(G.ring(1, li, sub, RED, n))
    s1, S1 = shot(shotname, 1110, 210, 714, hcss, tid=f"{sid}-s")
    o.append(s1)
    if extra:
        o += extra(S1, G)
    o.append(fix(96, 700, good_bad, good, 3, size=28))
    o.append(label(96, 800, why, INK, 30, rise(4)))
    W(sid, o, notes + SHOT, section)


err_slide("e-radio", "radio name이 다르면 둘 다 골라져요", "e-radio", "e-radio", "order.html", 3, [(2, 'name="size"', 0), (3, 'name="cup"', 0)],
          'name="cup"', 'name="size"',
          "radio는 name이 같은 것끼리 한 무리예요. 크게 칸의 name을 cup으로 잘못 적었더니 작게와 크게가 다른 무리가 돼서 둘 다 골라졌어요. 오류 메시지는 나오지 않아요. 보내면 size=small과 cup=large가 같이 실려요. 같은 질문의 radio는 name을 똑같이 맞춰요.", 250,
          extra=lambda S, G: [label(1110, S.y + S.h + 24, "작게와 크게가 동시에 골라졌어요", RED, 28, fade(2))], section=("p5", "오류와 함정"), why="name이 다르면 다른 무리라서 무리마다 하나씩 골라져요")
err_slide("e-label", "for와 id가 다르면 글자를 눌러도 칸이 안 골라져요", "e-label", "e-label", "contact.html", 2, [(2, 'for="mail"', 0), (3, 'id="email"', 0)],
          'for="mail"', 'for="email"',
          "label의 for에 mail, input의 id에 email을 적었어요. 글자 하나 차이지만 짝을 못 찾아서, 이메일 글자를 눌러도 칸에 커서가 들어가지 않아요. 오류 메시지가 없으니 직접 눌러 봐야 알아요. for에는 칸의 id를 글자 그대로 적어요. name이 아니라 id라는 점도 헷갈리기 쉬워요.", 230,
          extra=lambda S, G: [cursor(2, *(lambda b: (b[0] + b[2] / 2, b[1] + b[3] / 2))(S.el(tag="label"))), cursor_off(3), label(1110, S.y + S.h + 24, "눌러도 칸에 커서가 안 들어가요", RED, 28, fade(2))], why="for에는 칸의 id를 글자 그대로 적어야 짝을 찾아요")
err_slide("e-name", "name이 없는 칸은 주소에 실리지 않아요", "e-name-1", "e-name", "contact.html", 1, [(1, '<input type="text" />', 0)],
          '<input type="text" />', '<input type="text" name="nickname" />',
          "별명 칸에 name을 빼먹었어요. 칸에 haneul을 적고 보냈는데 주소에는 city=seoul만 실렸어요. 브라우저는 name이 있는 칸만 모으기 때문이에요. 화면에서는 멀쩡해 보여서 찾기 어려워요. 보낸 뒤 주소에 칸마다 짝이 다 있는지 확인해요.", 225,
          extra=lambda S, G: [urlstrip(1110, S.y + S.h + 30, 714, URL["e-name-2"], {"city": N2}, fs=30, attrs=rise(2)), label(1110, S.y + S.h + 136, "haneul은 어디에도 없어요", RED, 28, fade(2))], why="브라우저는 name이 있는 칸만 모아서 주소에 실어요")
err_slide("e-value", "checkbox에 value가 없으면 무엇을 골랐든 on이 실려요", "e-value", "e-value", "contact.html", 2, [(2, '<input type="checkbox" name="like" />', 0), (3, '<input type="checkbox" name="like" />', 0)],
          'name="like" />', 'name="like" value="ai" />',
          "checkbox에 value를 빼먹었어요. AI를 골라 보냈는데 주소에는 like=on이 실렸어요. value가 없으면 브라우저가 켜졌다는 뜻으로 on을 넣어요. 웹을 골라도 똑같이 on이라서 무엇을 골랐는지 알 수 없어요. radio도 같아요. 고르는 칸에는 value를 꼭 붙여요.", 200,
          extra=lambda S, G: [urlstrip(1110, 470, 714, URL["e-value"], {"like": N1}, fs=34, attrs=rise(2)), label(1110, 580, "AI를 골랐는데 on", RED, 28, fade(2))], why="value가 없으면 브라우저가 켜졌다는 뜻으로 on을 실어요")
err_slide("e-outside", "form 밖의 button은 눌러도 아무 일이 없어요", "e-outside", "e-outside", "contact.html", 2, [(2, "<button>보내기</button>", 0)],
          "</form> <button>", "<button>...</button> </form>",
          "button을 form의 닫는 태그 뒤에 뒀어요. 칸에 haneul을 적고 보내기를 눌렀는데 주소가 그대로예요. 오류 메시지도 없어요. form 밖의 button은 어느 폼을 보낼지 몰라서 아무 일도 하지 않아요. Prettier가 form을 한 줄로 접어서 더 눈에 안 띄어요. button은 닫는 form 태그 앞에 둬요.", 200,
          extra=lambda S, G: [label(1110, S.y + S.h + 24, "누른 뒤에도 주소가 contact.html 그대로예요", RED, 28, fade(2))], rng=("<body", "</body>", 2), why="form 밖의 button은 어느 폼을 보낼지 몰라요")

# ======================================================================
# part 6
# ======================================================================
o = [sec("x-contact")] + H(6, "프로필에 메시지 보내기 페이지를 완성해요")
s1, S1 = shot("x-contact-1", 96, 196, 640, 535, tid="xc-s1")
o.append(s1)
used = [("label + input text, required", dict(id="name")), ("label + input email, placeholder", dict(id="email")), ("label + select, option 셋", dict(tag="select")),
        ("radio 둘, checked", dict(tag="label", text="괜찮아요")), ("label + textarea", dict(tag="textarea")), ("button", dict(tag="button"))]
for i, (t_, q) in enumerate(used):
    x, y, w, h = S1.el(**q)
    o.append(f'<svg{fade(1)}{DELAY(i * 60)} style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible" viewBox="0 0 1920 1080"><line x1="{x + w + 8:.0f}" y1="{y + h / 2:.0f}" x2="900" y2="{y + h / 2:.0f}" stroke="#C9CED8" stroke-width="2" stroke-dasharray="6 6"/></svg>')
    o.append(label(910, y + h / 2 - 18, t_, K6, 26, fade(1) + DELAY(i * 60), mono=False))
o.append(urlstrip(96, 800, 1728, URL["x-contact-2"], {"name": N1, "email": N2, "topic": N3, "reply": N1, "msg": N2}, fs=24, attrs=rise(2), tid="xc-url"))
o.append(caption("오늘 배운 칸을 모두 썼어요. 코드는 README의 실습 6에 있어요.", 975, 3))
W("x-contact", o, "프로필 페이지의 메시지 보내기를 완성했어요. 맨 위는 56의 메뉴 줄이에요. 이름과 이메일은 label과 input으로 만들고 required를 붙였어요. 이메일에는 적는 모양을 placeholder로 보여 줘요. 무엇에 대한 이야기인지는 select로, 답장을 받을지는 radio 둘로 골라요. 하고 싶은 말은 textarea예요. 박지수라는 방문자가 채워서 보내니 주소에 다섯 짝이 순서대로 실렸어요. 전체 코드는 챕터 README의 실습 6에 있어요." + SHOT, ("p6", "실제 상황"))

o = [sec("x-cafe")] + H(6, "카페 하루 주문서: 날짜를 빼먹으면 막고, 다 채우면 주문이 실려요")
s0, S0 = shot("x-cafe-req", 96, 196, 820, 450, tid="xf-s0")
s1, S1 = shot("x-cafe-1", 1004, 196, 820, 450, attrs=rise(2), tid="xf-s1")
o += [s0, s1]
o.append(label(96, 200 + S0.h + 16, "① 그냥 주문하기: " + MSG["x-cafe-req"], RED, 26, fade(1)))
o.append(label(1004, 200 + S1.h + 16, "② 라테, 크게, 샷, 2잔, 12월 5일", GRAY, 26, fade(2)))
o.append(urlstrip(96, 200 + S0.h + 80, 1728, URL["x-cafe-2"], {"menu": N1, "size": N2, "add": N3, "qty": N1, "day": N2}, fs=32, attrs=rise(3), tid="xf-url"))
W("x-cafe", o, "카페 하루에 주문서 페이지를 만들었어요. 메뉴는 select, 크기는 radio, 추가는 checkbox, 수량은 number, 찾으러 갈 날은 date예요. 날짜에만 required를 붙였어요. 아무것도 안 고르고 주문하기를 누르면 날짜 칸에 말풍선이 떠요. 메뉴, 크기, 수량은 처음 값이 있어서 비지 않아요. 라테, 크게, 샷 추가, 두 잔, 12월 5일을 고르고 주문하니 주소에 주문 내용이 실렸어요." + SHOT)

o = [sec("x-read")] + H(6, "서버 프로그램은 주문 주소를 이름과 값 두 칸으로 읽어요")
o.append(urlstrip(96, 210, 1728, URL["x-cafe-2"], {"menu": N1, "size": N2, "add": N3, "qty": N1, "day": N2}, fs=34, tid="xr-url"))
b_, kv = urlparts(URL["x-cafe-2"])
rows = [(n, v) for n, v in kv]
o += plain_rows(96, 370, 760, rows, [260, 440], order0=1, rh=72, head_=["name", "value"], fs=32, mono_cols=(0, 1))
o.append(label(960, 380, "실리지 않은 것", INK, 32, fade(2)))
o.append(label(960, 440, "· 고르지 않은 시럽(add=syrup)", SUB, 28, fade(2)))
o.append(label(960, 490, "· 고르지 않은 보통(size=regular)", SUB, 28, fade(2)))
o.append(label(960, 580, "15의 딕셔너리로 적으면", INK, 32, fade(3)))
o.append(strip(960, 640, 864, 200, [seg([('{"menu": "latte", "size": "large",', W_)], 28), seg([(' "add": "shot", "qty": "2",', W_)], 28), seg([(' "day": "2026-12-05"}', W_)], 28)], attrs=fade(3)))
o.append(caption("qty도 글자 \"2\"로 와요. 숫자로 바꾸는 일은 서버 프로그램이 해요(12의 int()).", 960, 4))
W("x-read", o, "주문 주소를 서버 프로그램 입장에서 읽어 봐요. 물음표 뒤를 앰퍼샌드로 자르면 이름과 값의 짝 다섯 개가 나와요. 57에서 배운 표처럼 이름과 값 두 칸으로 적을 수 있어요. 고르지 않은 시럽과, 크게를 골라서 풀린 보통은 아예 실리지 않았어요. 15의 딕셔너리로 적으면 오른쪽과 같아요. 주소로 온 값은 모두 글자라서 수량 2도 글자예요. 서버 프로그램이 12에서 배운 int()처럼 숫자로 바꿔 쓰고, 44처럼 데이터베이스에 INSERT해요. 이 표는 데모 기록의 실제 주소를 나눠 적은 거예요.")

# ======================================================================
# closing
# ======================================================================
o = [sec("trouble")] + head("정리", "막히면 주소부터 봐요. 칸마다 짝이 다 있나요?", RED)
TBL = [("주소에 어떤 칸의 값이 없어요", "그 칸에 name이 없어요", 'name="nickname"'),
       ("radio가 두 개 골라져요", "name이 서로 달라요", '같은 name="size"'),
       ("checkbox 값이 on으로 와요", "value가 없어요", 'value="ai"'),
       ("글자를 눌러도 칸이 안 골라져요", "for와 id 글자가 달라요", 'for="email" id="email"'),
       ("보내기를 눌러도 그대로예요", "button이 form 밖이거나 말풍선을 놓쳤어요", "</form> 앞에 button")]
for i, (q, a_, cmd) in enumerate(TBL):
    o.append(f'<div data-build-in="rise order {i + 1}" style="position:absolute;left:96px;top:{206 + i * 128}px;width:1728px;height:128px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:4px">' + p(f"font-size:30px;font-weight:700;color:{RED};white-space:nowrap", e(q)) + p(f"font-size:26px;color:{INK}", e(a_)) + '</div>'
             + p(f"width:560px;flex:none;font-family:{MONO};font-size:26px;font-weight:700;color:{GR};white-space:pre", '✓ ' + e(cmd)) + '</div>')
o.append(caption("폼 오류는 메시지가 안 나와요. 보내고 나서 주소를 짝마다 읽어 봐요.", 900))
W("trouble", o, "폼은 잘못 적어도 오류 메시지가 거의 나오지 않아요. 그래서 보내고 나서 주소를 읽는 습관이 가장 좋은 검사예요. 값이 빠졌으면 그 칸의 name을, radio가 둘 골라지면 name이 같은지를, on이 오면 value를 봐요. 글자를 눌러도 칸이 안 골라지면 for와 id를 글자 그대로 맞춰요. 눌러도 아무 일이 없으면 button이 form 안에 있는지, 화면 어딘가에 말풍선이 떴는지 봐요.", ("trouble", "정리"))

o = [sec("recap")] + head("정리", "폼을 만드는 다섯 단계", K1)
STEPS = [("form으로 감싸기", '<form action="thanks.html">', "action은 보낼 곳, method는 기본 get", K1),
         ("칸 만들기", '<input type="text" name="nickname" />', "type으로 종류, name으로 이름", K2),
         ("고르는 칸", "checkbox · radio · select · textarea", "고르는 칸에는 value", K3),
         ("이름표와 규칙", '<label for="id"> · required · min max', "label은 id와 짝", K4),
         ("보내고 주소 읽기", "?name=value&name=value", "칸마다 짝이 다 있는지", K6)]
for i, (h_, code, d, c_) in enumerate(STEPS):
    y = 206 + i * 140
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:124px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + num(i + 1, c_, 40) + p(f"width:300px;flex:none;font-size:34px;font-weight:700;color:{INK}", e(h_))
             + p(f"flex:1;font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:pre", e(code))
             + p(f"width:470px;flex:none;font-size:26px;color:{SUB}", e(d)) + '</div>')
o.append(caption("다음 챕터: div와 header, nav, main, footer로 프로필 페이지를 완성해요(59).", 950, 6))
W("recap", o, "오늘 배운 순서를 정리해요. form으로 감싸고 action에 보낼 페이지를 적어요. 칸은 input의 type으로 종류를 고르고, name으로 보낼 이름을 붙여요. 고르는 칸은 checkbox, radio, select, 여러 줄은 textarea이고, 고르는 칸에는 value를 붙여요. label은 for와 id로 칸과 짝을 짓고, required와 min, max로 규칙을 정해요. 보낸 뒤에는 주소를 읽어 칸마다 짝이 있는지 확인해요. 다음 챕터에서는 의미 있는 태그로 프로필 페이지를 완성해요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:60px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 폼 태그</h2>']
CHS = [('<form action="thanks.html" method="get">', "보낼 곳과 방식. 안의 칸을 모아 보내요"),
       ('<input type="text" name="nickname" placeholder="별명" />', "글자 한 줄. 다른 칸은 type만 바꿔요"),
       ('<input type="number" name="qty" min="1" max="10" value="1" />', "숫자 범위와 처음 값"),
       ('<label for="email">이메일</label> <input id="email" ... />', "글자를 눌러도 칸이 골라져요"),
       ('<label><input type="checkbox" name="like" value="ai" /> AI</label>', "여러 개 고르기. 같은 name, 다른 value"),
       ('<input type="radio" name="size" value="large" checked />', "하나만 고르기. checked는 처음 고른 칸"),
       ('<select name="menu"><option value="latte">카페라테</option></select>', "목록. 보이는 글자와 value가 달라요"),
       ('<textarea name="msg" rows="4"></textarea>', "여러 줄. 닫는 태그가 있어요"),
       ('<button>보내기</button>  · required', "form 안에서 누르면 보내요 · 비면 막아요")]
y = 170
for k, d in CHS:
    o.append(f'<div style="position:absolute;left:96px;top:{y}px;width:1728px;height:84px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:1080px;flex:none;font-family:{MONO};font-size:22px;font-weight:700;color:{INK};white-space:pre", e(k)) + p(f"flex:1;font-size:24px;color:{SUB}", e(d)) + '</div>')
    y += 88
W("cheatsheet", o, "오늘 쓴 태그를 한 장에 모았어요. 칸을 만들 때는 type, name, 고르는 칸이면 value를 먼저 떠올려요. 보낸 뒤에는 주소를 읽어요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "start", "why", "big", "min",
        "anat", "name", "ph", "pw", "email", "num", "date", "label", "prettier",
        "check", "radio", "select", "textarea",
        "submit", "required", "get", "post", "vs",
        "e-radio", "e-label", "e-name", "e-value", "e-outside",
        "x-contact", "x-cafe", "x-read", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "min"), ("Code", K2, "글자 칸 만들기", "anat", "prettier"), ("Check", K3, "고르는 칸", "check", "textarea"),
          ("PaperPlane", K4, "보내기", "submit", "vs"), ("Warning", K5, "오류와 함정", "e-radio", "e-outside"), ("Star", K6, "실제 상황", "x-contact", "x-read")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:44px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}–{page["start"]}쪽은 폴더 준비와 오늘 만들 페이지, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 왜 폼이 필요한지와 가장 작은 폼을 보고, 2파트에서 글자를 적는 칸을 하나씩 만들어요. 3파트는 고르는 칸, 4파트는 보내기를 누른 뒤 일어나는 일과 주소 읽기예요. 5파트는 오류 메시지 없이 틀리는 함정 다섯 가지, 6파트는 프로필의 메시지 보내기와 카페 주문서예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T09:00:00Z"}, "lists": "css", "title": "HTML 5 (입력 폼)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
