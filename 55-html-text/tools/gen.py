"""Generates every slide of the HTML text tags deck (55) and slides/deck.json.

Story: 54 left ~/profile/index.html with a comment, <h1>김하늘</h1> and one <p>. Part 1 types plain text into body
and sees it run into one line, then the big picture (tags tell the browser, a screen reader and a search engine
what each piece of text is) and the smallest page. Part 2 is headings and paragraphs: h1 to h6, the outline the
headings make, p, white space collapsing to one space, Prettier rewriting the lines on save while the page stays
the same, br, hr. Part 3 adds meaning inside a line: strong and b, em and i, span (no look of its own), nesting.
Part 4 is blockquote, pre, code, then the characters the browser reads as code (<, &) and the entities, &nbsp;,
and a table against Python strings. Part 5 is errors (a missing </strong>, crossed tags, a misspelt entity,
choosing a heading by its size). Part 6 finishes the homework profile page, a cafe notice and an HTML memo page.

Every editor shows tools/out.json (the file as typed, or as Prettier 3.8.1 saved it), every browser shows the page
tools/demo.js opened in Chromium (tools/img). Element positions on the pictures come from Chromium too (boxes).
Names follow /mnt/project-files/html-chapters/shared-names.md (54): ~/profile, 김하늘, 카페 하루 in ~/cafe-site.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/ read for this deck):
1. one hero per slide: the editor with the code; the browser is the one satellite that shows the result (framing.md 1)
2. labels sit on the code line or the page element with a short leader, not in cards (annotations.md)
3. real words only on what the slide is about; the rest of the file is the real file, not filler (craft.md, Restraint)
4. say it once: the note explains, the slide keeps one caption (craft.md)
5. a change moves: Prettier's rewrite is a morph, headings fly into the outline (motion.md, Changing text)
6. a comparison changes one thing: strong and b, span and no span, p and pre side by side (teaching.md)
7. one color per role: tags blue, the page result on white, Prettier purple, errors red (craft.md, Color)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage (in 55-html-text): python3 tools/gen.py slides
"""
import base64, html, io, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *  # noqa: F401,F403

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".html"):
        os.remove(os.path.join(OUT, f))
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "out.json")))
EXD = D["ex"]

SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
K1, K2, K3, K4, K5, K6 = "#1E5FA8", "#A0620A", TEAL, "#A23B72", RED, PUR
K1BG, K2BG, K3BG, K4BG, K5BG, K6BG = "#E5EEF8", "#F7EEDD", "#E2F2F3", "#F6E7EF", "#F8E6E6", "#ECE7F8"
GRBG = "#E6F4EC"
PRT = "#7B3FB0"   # Prettier
# VS Code Dark Modern
E_BG, E_TAB, E_LN, E_TXT, E_PUN, E_TAG, E_ATT, E_VAL, E_COM, E_ENT = "#1F1F1F", "#181818", "#6E7681", "#CCCCCC", "#808080", "#569CD6", "#9CDCFE", "#CE9178", "#6A9955", "#569CD6"
SHADOW = "0 18px 40px rgba(29,35,48,.16), 0 2px 6px rgba(29,35,48,.08)"
REAL = " 브라우저 화면은 tools/demo.js가 같은 파일을 실제 Chromium으로 열어 찍은 그림이에요. 리눅스에서 찍어서 글꼴이 수강생 화면과 조금 달라요."
SAVED = " 코드는 Prettier 3.8.1로 실제 저장한 모양이에요."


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
    return f'<section id="{sid}" data-transition="{transition}" style="background:{bg};color:{INK};font-family:{SANS};font-variant-ligatures:none;word-break:keep-all;padding:96px;display:flex;flex-direction:column">'


def head(eyebrow, title, color):
    return [p(f"position:absolute;left:96px;top:48px;width:1728px;font-size:26px;font-weight:700;color:{color}", e(eyebrow), ' id="eyebrow"'),
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:54px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=950, order=None):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:96px;top:{top}px;width:1728px;font-size:34px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(o):
    return f' data-build-in="fade order {o}"'


def rise(o):
    return f' data-build-in="rise order {o}"'


def fly(o, src):
    return f' data-build-in="fly order {o}" data-from="{src}"'


def label(x, y, text, color, size=28, attrs="", mono=False, w=None):
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.35;color:{color}", e(text), attrs)


def tag(x, y, text, color, order=None, size=28, lead=True, w=None):
    """A leader label '← text' centred on y."""
    at = fade(order) if order else ""
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.7:.0f}px;{ws}font-size:{size}px;font-weight:700;line-height:1.4;color:{color}", ("← " if lead else "") + e(text), at)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def chip(text, color, bg, fs=28, attrs="", mono=True):
    return p(f"display:inline-block;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.25;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:pre", e(text), attrs)


def tw(s, fs):
    """Width of a monospace string: Hangul falls back to Noto Sans KR at about one em, the rest is 0.6 em."""
    return sum(fs * (1.0 if ('가' <= ch <= '힣' or '㄰' <= ch <= '㆏') else 0.6) for ch in s)


# ---------- the VS Code editor (dark), drawn from the real file ----------
def toks(line, st):
    """Splits one HTML line into (text, color) the way VS Code's Dark Modern colours it. st carries 'in a tag' across lines."""
    out, i, n = [], 0, len(line)
    while i < n:
        if st["tag"]:
            m = re.match(r'\s+', line[i:])
            if m:
                out.append((m.group(), E_TXT)); i += len(m.group()); continue
            if line.startswith("/>", i):
                out.append(("/>", E_PUN)); i += 2; st["tag"] = False; continue
            if line[i] == ">":
                out.append((">", E_PUN)); i += 1; st["tag"] = False; continue
            m = re.match(r'[\w-]+', line[i:])
            if m:
                out.append((m.group(), E_ATT)); i += len(m.group()); continue
            if line[i] == "=":
                out.append(("=", E_TXT)); i += 1; continue
            m = re.match(r'"[^"]*"', line[i:])
            if m:
                out.append((m.group(), E_VAL)); i += len(m.group()); continue
            out.append((line[i], E_TXT)); i += 1; continue
        m = re.match(r'<!--.*?-->', line[i:])
        if m:
            out.append((m.group(), E_COM)); i += len(m.group()); continue
        m = re.match(r'<!(doctype)', line[i:], re.I)
        if m:
            out += [("<!", E_PUN), (m.group(1), E_TAG)]; i += 2 + len(m.group(1)); st["tag"] = True; continue
        m = re.match(r'(</?)([a-zA-Z][a-zA-Z0-9]*)', line[i:])
        if m:
            out += [(m.group(1), E_PUN), (m.group(2), E_TAG)]; i += len(m.group()); st["tag"] = True; continue
        m = re.match(r'&[a-zA-Z#0-9]+;?', line[i:])
        if m:
            out.append((m.group(), E_ENT)); i += len(m.group()); continue
        m = re.match(r'[^<&]+', line[i:])
        if m:
            out.append((m.group(), E_TXT)); i += len(m.group()); continue
        out.append((line[i], E_TXT)); i += 1
    return out


class Ed:
    """Geometry of an editor drawn by editor(): x of a column, y of a line."""
    def __init__(self, x, y, w, h, fs, lines, start):
        self.x, self.y, self.w, self.h, self.fs, self.lines, self.start = x, y, w, h, fs, lines, start
        self.lh = fs * 1.6
        self.cx0 = x + 96
        self.top = y + 56 + 18

    def ly(self, i):
        """Centre y of shown line i (0 = first shown line)."""
        return self.top + i * self.lh + self.lh / 2

    def lt(self, i):
        return self.top + i * self.lh

    def col(self, i, s):
        """x where the substring s starts in shown line i (first match)."""
        return self.cx0 + tw(self.lines[i][:self.lines[i].index(s)], self.fs)

    def sw(self, s):
        return tw(s, self.fs)

    def right(self, i):
        return self.cx0 + tw(self.lines[i], self.fs)


def editor(x, y, w, fname, lines, start, fs=26, h=None, dirty=False, attrs="", tid=None, ws=None, extra_line=None):
    """lines: the shown lines of the real file, start: line number of the first one. ws: {line index: order}
    to show spaces inside text as orange dots (VS Code's render whitespace)."""
    lh = fs * 1.6
    hh = h or int(56 + 18 + len(lines) * lh + 22)
    g = Ed(x, y, w, hh, fs, lines, start)
    idt = f' id="{tid}"' if tid else ""
    o = [f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:{E_BG};border-radius:16px;overflow:hidden;box-shadow:{SHADOW}">']
    dot = f'<span style="color:#FFFFFF;margin-left:14px">●</span>' if dirty else f'<span style="color:#9DA5B4;margin-left:14px">×</span>'
    o.append(f'<div style="height:56px;background:{E_TAB};display:flex;flex-direction:row;align-items:stretch">'
             f'<div style="background:{E_BG};border-top:2px solid #0078D4;padding:0 24px;display:flex;align-items:center;font-family:{SANS};font-size:22px;color:#FFFFFF;white-space:nowrap">'
             f'<span style="font-family:{MONO};font-size:20px;font-weight:700;color:#E37933;margin-right:12px">&lt;/&gt;</span>{e(fname)}{dot}</div></div>')
    st = {"tag": False}
    rows = []
    for i, l in enumerate(lines):
        parts = []
        lead = len(l) - len(l.lstrip(" "))
        k = 0
        for t, c in toks(l, st):
            if ws and i in ws and c == E_TXT:
                seg = []
                for ch_i, ch in enumerate(t):
                    if ch == " " and k + ch_i >= lead:
                        seg.append(f'<span{MARK(ws[i])} style="color:{OR};font-weight:700">·</span>')
                    else:
                        seg.append(e(ch))
                parts.append(f'<span style="color:{c}">{"".join(seg)}</span>')
            else:
                parts.append(f'<span style="color:{c}">{e(t).replace(" ", "&#160;")}</span>')
            k += len(t)
        rows.append(f'<div style="height:{lh:.1f}px;display:flex;flex-direction:row;align-items:center">'
                    f'<span style="width:62px;flex:none;text-align:right;font-family:{MONO};font-size:{fs * 0.85:.0f}px;color:{E_LN}">{start + i}</span>'
                    f'<span style="width:34px;flex:none"></span>'
                    f'<span style="font-family:{MONO};font-size:{fs}px;white-space:pre">{"".join(parts) or "&#160;"}</span></div>')
    o.append(f'<div style="position:absolute;left:0;top:{56 + 18}px;width:{w}px">' + "".join(rows) + '</div>')
    o.append('</div>')
    return "".join(o), g


def body_of(text):
    """The lines from <body> to </body> of a file and the line number of <body>."""
    ls = text.rstrip("\n").split("\n")
    a = next(i for i, l in enumerate(ls) if l.strip() == "<body>")
    b = next(i for i, l in enumerate(ls) if l.strip() == "</body>")
    return ls[a:b + 1], a + 1


def src(eid, saved=True):
    r = EXD[eid]
    return r["fmt"] if (saved and r.get("fmt")) else r["raw"]


# ---------- the browser (Live Preview), with the real Chromium picture ----------
IMG = os.path.join(HERE, "img")


def png_b64(name):
    from PIL import Image
    im = Image.open(os.path.join(IMG, name + ".png")).convert("RGB").quantize(64, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


class Br:
    def __init__(self, x, y, w, s, eid):
        self.x, self.y, self.w, self.s, self.eid = x, y, w, s, eid
        self.top = y + 64

    def X(self, cx):
        return self.x + cx * self.s

    def Y(self, cy):
        return self.top + cy * self.s

    def box(self, k):
        """Slide box (x, y, w, h) of the k-th element Chromium found in the body."""
        t, x, y, w, h, _ = EXD[self.eid]["boxes"][k]
        return self.X(x), self.Y(y), w * self.s, h * self.s


def browser(x, y, w, eid, path="index.html", attrs="", tid=None, crop=None, hmin=None):
    """Live Preview's browser: a quiet bar with the address, then the page as Chromium drew it (560 CSS px wide)."""
    s = w / 560
    hc = crop or EXD[eid]["height"]
    ih = hc * s
    hh = max(int(64 + ih), hmin or 0)
    g = Br(x, y, w, s, eid)
    g.h = hh
    idt = f' id="{tid}"' if tid else ""
    b = png_b64(eid)
    return (f'<div{idt}{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{hh}px;background:#FFFFFF;border-radius:16px;overflow:hidden;box-shadow:{SHADOW}">'
            f'<div style="height:64px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 20px">'
            '<span style="width:14px;height:14px;border-radius:7px;background:#F28B82"></span><span style="width:14px;height:14px;border-radius:7px;background:#F2C46D"></span><span style="width:14px;height:14px;border-radius:7px;background:#7FD18B"></span>'
            f'<span style="margin-left:16px;flex:1;height:40px;border-radius:20px;background:#FFFFFF;border:1px solid #DADCE0;display:flex;align-items:center;padding:0 18px;font-family:{SANS};font-size:21px;color:#3C4043;white-space:nowrap">127.0.0.1:3000/{e(path)}</span></div>'
            f'<div style="position:absolute;left:0;top:64px;width:{w}px;height:{hh - 64}px;overflow:hidden"><img src="data:image/png;base64,{b}" style="display:block;width:{w}px"></div></div>'), g


def arrow_svg(x1, y1, x2, y2, color="#9AA0AB", width=4, attrs=""):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - 18 * math.cos(a - 0.45), y2 - 18 * math.sin(a - 0.45)
    hx2, hy2 = x2 - 18 * math.cos(a + 0.45), y2 - 18 * math.sin(a + 0.45)
    return (f'<svg{attrs} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">'
            f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
            f'<path d="M{hx1:.0f},{hy1:.0f} L{x2:.0f},{y2:.0f} L{hx2:.0f},{hy2:.0f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def tint(order, x, y, w, h, color, alpha=0.22):
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = fade(order) if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},{alpha});border-bottom:4px solid {color}"></div>'


def note(x, y, w, text, color=SUB, size=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color}", text, attrs)


def errbox(x, y, w, lines, fs=22, attrs="", tid=None):
    """Prettier's message as the terminal prints it (red [error] lines)."""
    idt = f' id="{tid}"' if tid else ""
    rows = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.5;white-space:pre;color:{'#FF9C94' if k == 0 else '#C9CED8'}", e(l) if l else "&#160;") for k, l in enumerate(lines))
    return f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;background:#1E222A;border-radius:16px;padding:22px 30px;overflow:hidden">{rows}</div>'


def prettier_msg(eid, width=None):
    """The first line of Prettier's error, split where the sentence ends, and the line with the caret."""
    t = EXD[eid]["error"].split("\n")
    first = t[0].replace("[error] ", "")
    msg = first.split(": ", 1)[1]
    caret = [l.replace("[error] ", "") for l in t[1:] if "^" in l]
    marked = [l.replace("[error] ", "") for l in t[1:] if l.startswith("[error] >")]
    return msg, marked[0] if marked else "", caret[0] if caret else ""


EB1, EB2, EB3, EB4, EB5, EB6 = "1. 왜 필요한가", "2. 제목과 문단", "3. 글자에 뜻 더하기", "4. 인용, 코드, 특수 문자", "5. 오류와 함정", "6. 실제 상황"
EX, EY, EW = 96, 214, 960          # editor
BX, BY, BW = 1104, 214, 720        # browser


def pair(eid, saved=True, path="index.html", fname=None, fs=26, ew=EW, bw=BW, bx=BX, ws=None, dirty=False, ey=EY, by=None, crop=None, eattrs="", battrs=""):
    """The usual slide: the editor with the file's body on the left, the browser on the right."""
    lines, start = body_of(src(eid, saved))
    ed, g = editor(EX, ey, ew, fname or path, lines, start, fs, ws=ws, dirty=dirty, tid="ed-" + eid, attrs=eattrs)
    br, b = browser(bx, by or ey, bw, eid, path, tid="br-" + eid, crop=crop, attrs=battrs)
    return ed, g, br, b


# ======================================================================
# cover
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;word-break:keep-all;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">KANT AX/AI 엔지니어 트랙 · 보충 학습 자료</p>',
       f'<p style="font-size:34px;font-weight:700;color:#9DB8E8">HTML 2</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:92px;font-weight:900;line-height:1.14;color:#F6F5F1">글자 태그</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">제목, 문단, 강조, 인용, 코드.<br>글자마다 무엇인지 알려 줘요</p>']
cb, cg = browser(1100, 150, 640, "x-profile", "index.html", tid="cov-br")
cov.append(cb)
cov.append(p(f"position:absolute;left:1100px;top:{150 + cg.h + 26:.0f}px;width:640px;font-size:26px;line-height:1.5;color:#BFC6D4", "오늘 끝에서 완성하는 김하늘의 프로필 페이지예요."))
cov[-2] = cov[-2].replace("<div id=\"cov-br\"", "<div id=\"cov-br\"" + rise(1), 1)
W("cover", cov, "54에서 만든 프로필 페이지에 글을 채워요. 오늘은 글자에 붙이는 태그를 배워요. 큰 제목, 작은 제목, 문단, 강조, 인용, 코드를 HTML로 어떻게 적는지 봐요. 오른쪽은 오늘 마지막에 완성하는 김하늘의 프로필 페이지예요. 수업 과제인 HTML 태그만 쓴 프로필 페이지와 같은 모양이에요." + REAL, ("intro", "들어가기"))
ORDER.append("toc")

# setup
o = [sec("setup")] + head("들어가기", "54의 ~/profile 폴더를 그대로 열고, Live Preview를 켜 둬요", K1)
lines, start = body_of(src("min"))
TREE = [("profile/", INK, 0, True, None), (".vscode/", GRAY, 1, True, "54의 launch.json"), ("index.html", BL, 1, False, "오늘 채울 프로필"), ("practice.html", BL, 1, False, "오늘 새로 만드는 연습 파일")]
o.append(label(96, 220, "폴더 모양", INK, 30))
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 290 + i * 80
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), rise(1) if i == 3 else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, BL if c_ == BL else GRAY, 1 if i == 3 else None, 26))
STEPS = [("VS Code에서 폴더 열기로 ~/profile을 열어요", "54"), ("index.html을 열고 Live Preview를 켜요", "54"), ("저장하면 Prettier가 줄을 정리해요", "54")]
for i, (t_, c_) in enumerate(STEPS):
    y = 660 + i * 84
    o.append(f'<div{rise(2)}{DELAY(i * 80)} style="position:absolute;left:96px;top:{y}px;width:900px;height:70px;display:flex;flex-direction:row;align-items:center;gap:22px">'
             + num(i + 1, K1, 34) + p(f"font-size:30px;font-weight:700;color:{INK}", e(t_)) + '</div>')
ed, g = editor(1000, 214, 824, "index.html", lines, start, 22, tid="ed-setup")
o.append(ed)
o.append(tag(1000 + 96 + g.sw(lines[2]) + 30, g.ly(2), "54에서 쓴 큰 제목", "#9DB8E8", None, 24))
o.append(note(1000, 214 + g.h + 30, 824, "54가 끝난 모양이에요. 새로 설치할 확장은 없어요. Live Preview 주소는 127.0.0.1:3000이에요.", SUB, 26))
W("setup", o, "54에서 만든 profile 폴더를 VS Code의 폴더 열기로 그대로 열어요. index.html에는 54에서 쓴 주석, 큰 제목 h1, 글 한 줄 p가 들어 있어요. 오늘은 이 파일에 글을 채우고, 태그를 따로 시험해 볼 practice.html을 하나 더 만들어요. Live Preview는 54처럼 켜 두면 고칠 때마다 오른쪽 화면이 바뀌어요. 저장할 때 Prettier가 줄을 정리하는 설정도 54에서 켰어요." + SAVED)

# ======================================================================
# part 1
o = [sec("why")] + head(EB1, "태그 없이 글만 쓰면 엔터를 쳐도 한 줄로 붙어요", K1)
lines, start = body_of(src("why", False))
ed, g = editor(EX, EY, EW, "index.html", lines, start, 28, dirty=True, tid="ed-why")
br, b = browser(BX, EY, BW, "why", crop=72)
o += [ed, br]
for i in (2, 3, 4):
    o.append(p(f"position:absolute;left:{g.right(i) + 14:.0f}px;top:{g.ly(i) - 18:.0f}px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", "⏎", fade(1) + DELAY((i - 2) * 120)))
o.append(label(EX, EY + g.h + 30, "엔터 3번, 줄 3개", OR, 30, fade(1)))
bx_, by_, bw_, bh_ = b.box(0) if EXD["why"]["boxes"] else (b.X(8), b.Y(8), 540 * b.s, 40 * b.s)
o.append(box(2, BX + 4, b.Y(4), BW - 8, 64, RED, 5, 10))
o.append(label(BX, b.y + b.h + 30, "화면에는 한 줄로 이어져요", RED, 30, fade(2)))
o.append(note(BX, b.y + b.h + 86, BW, "이름도 인사도 같은 크기예요. 어디가 제목인지 브라우저는 몰라요.", SUB, 26, fade(3)))
o.append(caption("브라우저는 엔터가 아니라 태그를 보고 줄을 나눠요.", 950, 4))
W("why", o, "태그 없이 글만 쓰면 브라우저는 엔터를 무시하고 한 줄로 이어 붙여요. 54에서 쓴 h1과 p를 지우고 이름, 인사, 배우는 것을 엔터로 나눠 세 줄로 적어 봤어요. 오른쪽 Live Preview에는 세 줄이 한 줄로 이어져 나와요. 이름도 인사도 같은 크기라 어디가 제목인지도 알 수 없어요. 브라우저는 엔터를 줄바꿈으로 보지 않고 태그를 보고 줄을 나눠요. 그래서 글마다 무엇인지 알려 주는 태그가 필요해요. 탭의 흰 점은 아직 저장하지 않았다는 표시예요. Live Preview는 저장하기 전에도 고친 내용을 바로 보여 줘요." + REAL, ("p1", "왜 필요한가"))

o = [sec("big")] + head(EB1, "태그는 글마다 붙이는 이름표예요. 브라우저와 다른 프로그램이 읽어요", K1)
CODEX = 96
o.append(f'<div id="bg-code" style="position:absolute;left:{CODEX}px;top:300px;width:600px;height:330px;background:{E_BG};border-radius:18px;padding:34px 40px;box-shadow:{SHADOW}">'
         + p(f"font-family:{MONO};font-size:34px;line-height:1.7;white-space:pre", f'<span style="color:{E_PUN}">&lt;</span><span style="color:{E_TAG}">h1</span><span style="color:{E_PUN}">&gt;</span><span style="color:{E_TXT}">김하늘</span><span style="color:{E_PUN}">&lt;/</span><span style="color:{E_TAG}">h1</span><span style="color:{E_PUN}">&gt;</span>')
         + p(f"font-family:{MONO};font-size:34px;line-height:1.7;white-space:pre", f'<span style="color:{E_PUN}">&lt;</span><span style="color:{E_TAG}">p</span><span style="color:{E_PUN}">&gt;</span><span style="color:{E_TXT}">안녕하세요.</span><span style="color:{E_PUN}">&lt;/</span><span style="color:{E_TAG}">p</span><span style="color:{E_PUN}">&gt;</span>')
         + p(f"font-family:{MONO};font-size:34px;line-height:1.7;white-space:pre", f'<span style="color:{E_PUN}">&lt;</span><span style="color:{E_TAG}">strong</span><span style="color:{E_PUN}">&gt;</span><span style="color:{E_TXT}">꼭</span><span style="color:{E_PUN}">&lt;/</span><span style="color:{E_TAG}">strong</span><span style="color:{E_PUN}">&gt;</span>')
         + '</div>')
o.append(label(CODEX, 250, "내가 쓴 글과 태그", SUB, 28))
for k, (t_, c_) in enumerate([("제목이에요", K1), ("문단이에요", K2), ("중요해요", K3)]):
    o.append(chip(t_, c_, "#FFFFFF", 26, f' style="position:absolute;left:{CODEX + 610}px;top:{348 + k * 58}px"', mono=False).replace('<p style="display:inline-block;', f'<p{fade(1)}{DELAY(k * 120)} style="position:absolute;left:{CODEX + 630}px;top:{336 + k * 58}px;display:inline-block;border:2px solid {c_};', 1))
READERS = [("브라우저", "화면에 크고 굵게, 문단은 띄어서", BL, "Globe"), ("화면 낭독기", "눈이 불편한 사람에게 '제목, 김하늘'로 읽어 줘요", GR, "Chat"), ("검색 엔진", "제목을 보고 페이지가 무엇에 관한지 알아요", OR, "Search")]
RX, RW = 1240, 584
for k, (n_, d_, c_, ic) in enumerate(READERS):
    y = 250 + k * 210
    o.append(f'<div id="rd{k}"{rise(2 + k)} style="position:absolute;left:{RX}px;top:{y}px;width:{RW}px;height:170px;background:#FFFFFF;border:3px solid {c_};border-radius:18px;padding:22px 28px;display:flex;flex-direction:row;gap:22px;align-items:center">'
             f'<x-icon name="{ic}" style="width:56px;height:56px;flex:none;color:{c_}"></x-icon><div style="display:flex;flex-direction:column;gap:6px">'
             + p(f"font-size:34px;font-weight:700;color:{c_}", e(n_)) + p(f"font-size:26px;line-height:1.4;color:{SUB}", e(d_)) + '</div></div>')
paths = []
for k in range(3):
    y2 = 250 + k * 210 + 85
    pid = f"bgp{k}"
    paths.append(f'<path id="{pid}" d="M{CODEX + 900},465 C{CODEX + 1000},465 {RX - 120},{y2} {RX - 8},{y2}" fill="none" stroke="#C9CED8" stroke-width="4" stroke-dasharray="10 9"/>')
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">{"".join(paths)}</svg>')
for k in range(3):
    y2 = 250 + k * 210 + 85
    o.append(f'<div{PATH(2 + k, f"bgp{k}")} style="position:absolute;left:{RX - 26}px;top:{y2 - 12}px;width:24px;height:24px;border-radius:12px;background:{READERS[k][2]}"></div>')
o.append(caption("크기를 정하는 게 아니라 무엇인지 알려 주는 거예요. 모양은 브라우저가 정해요.", 950, 5))
W("big", o, "태그는 글마다 붙이는 이름표예요. 이 글은 제목, 이 글은 문단, 이 낱말은 중요하다고 알려 줘요. 이 이름표를 읽는 프로그램은 브라우저만이 아니에요. 브라우저는 제목을 크고 굵게, 문단은 띄어서 보여 줘요. 화면 낭독기는 눈이 불편한 사람에게 '제목, 김하늘'처럼 소리로 읽어 줘요. 검색 엔진은 제목을 보고 이 페이지가 무엇에 관한 것인지 알아요. 그래서 태그는 크기나 굵기가 아니라 뜻을 보고 골라요. 모양을 바꾸는 방법(CSS)은 HTML 챕터 뒤에 따로 배워요.")

o = [sec("min")] + head(EB1, "가장 작은 예: h1 하나, p 둘이면 제목과 문단이 생겨요", K1)
ed, g, br, b = pair("min", fs=28)
o += [ed, br]
L = g.lines
for i, k, c_, t_ in [(2, 0, K1, "h1: 제목"), (3, 1, K2, "p: 문단"), (4, 2, K2, "p: 문단")]:
    bx1, by1, bw1, bh1 = b.box(k)
    o.append(link(1 + (i > 2), g.right(i) + 12, g.ly(i), bx1 - 6, by1 + bh1 / 2, K1 if i == 2 else K2, 4))
for i, t_, c_, oo in [(2, "여는 태그, 글, 닫는 태그", K1, 1), (3, "p를 두 번 쓰면 문단 두 개", K2, 2)]:
    o.append(tag(EX + 30, EY + g.h + 40 + (oo - 1) * 50, t_, c_, oo, 28, lead=False))
o.append(caption("닫는 태그에는 / 가 붙어요. 여는 태그와 닫는 태그 사이의 글이 그 태그의 내용이에요.", 950, 3))
W("min", o, "가장 작은 예부터 봐요. 54에서 쓴 h1과 p 아래에 p를 하나 더 넣었어요. h1 안의 김하늘은 큰 제목이 되고, p 두 개는 문단 두 개가 돼요. 문단과 문단 사이는 저절로 조금 띄어져요. 여는 태그와 닫는 태그 사이에 글을 넣는 모양은 앞으로 배울 모든 글자 태그가 같아요. 닫는 태그는 슬래시가 붙은 모양이에요. 연결선은 코드 한 줄이 화면의 어디가 됐는지 이어 준 거예요." + SAVED + REAL)

# ======================================================================
# part 2
o = [sec("heads")] + head(EB2, "제목은 h1부터 h6까지 여섯 단계예요. 숫자가 작을수록 큰 제목이에요", K2)
ed, g, br, b = pair("heads", path="practice.html", fs=28)
o += [ed, br]
for k in range(6):
    bx1, by1, bw1, bh1 = b.box(k)
    o.append(label(BX + BW - 250, by1 + bh1 / 2 - 18, ["가장 큰 제목", "큰 제목", "중간 제목", "작은 제목", "", ""][k], K2, 24, fade(1) + DELAY(k * 80)) if k < 4 else "")
o.append(tag(g.right(1) + 24, g.ly(1), "h1: 페이지에 하나", K2, 2, 26))
o.append(tag(g.right(2) + 24, g.ly(2), "h2: 큰 덩어리", K2, 2, 26))
o.append(tag(g.right(3) + 24, g.ly(3), "h3: 그 안의 작은 덩어리", K2, 2, 26))
bx5, by5, _, _ = b.box(4)
bx6, by6, bw6, bh6 = b.box(5)
o.append(zoom(3, BX + 10, by5 - 10, 360, by6 + bh6 - by5 + 30))
o.append(zoom_off(4))
o.append(caption("h5, h6은 글 한 줄보다 작게 보여도 제목이에요. 보통 h3까지 써요.", 950, 4))
W("heads", o, "제목 태그는 h1부터 h6까지 여섯 개예요. h는 heading, 제목이라는 뜻이에요. 숫자가 작을수록 큰 제목이라 h1이 가장 크고 h6이 가장 작아요. 맨 아래 p와 비교하면 h5와 h6은 오히려 글 한 줄보다 작아 보여요. 그래도 굵게 나오고, 브라우저는 제목으로 알아요. h1은 페이지의 이름이라 한 페이지에 하나만 써요. 그 아래 큰 덩어리는 h2, h2 안의 작은 덩어리는 h3으로 써요. 프로필 페이지 정도면 h3까지면 충분해요. 연습은 practice.html에서 해요." + SAVED + REAL, ("p2", "제목과 문단"))

o = [sec("outline")] + head(EB2, "제목 숫자는 차례예요. h2 아래 h3, 책의 장과 절처럼 이어져요", K2)
lines, start = body_of(src("outline"))
ed, g = editor(EX, EY, 860, "index.html", lines, start, 25, tid="ed-ol")
o.append(ed)
TX0, TY0 = 1060, 250
OL = D["outline"]
o.append(label(TX0, 214, "브라우저가 읽은 제목 차례", SUB, 26))
idx_lines = [i for i, l in enumerate(lines) if re.search(r"<h\d>", l)]
for k, (tg, txt) in enumerate(OL):
    lvl = int(tg[1])
    x = TX0 + (lvl - 1) * 70
    y = TY0 + 30 + k * 104
    c_ = {1: K1, 2: K2, 3: K3}[lvl]
    o.append(f'<div id="ol{k}"{rise(1 + (lvl > 1) + (lvl > 2))} style="position:absolute;left:{x}px;top:{y}px;height:78px;display:flex;flex-direction:row;align-items:center;gap:16px;padding:0 24px;background:#FFFFFF;border:3px solid {c_};border-radius:14px">'
             + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:{c_}", tg.lower()) + p(f"font-size:32px;font-weight:700;color:{INK};white-space:nowrap", e(txt)) + '</div>')
    if lvl > 1:
        o.append(f'<div{fade(1 + (lvl > 1) + (lvl > 2))} style="position:absolute;left:{x - 40}px;top:{y - 30}px;width:32px;height:69px;border-left:3px solid #C9CED8;border-bottom:3px solid #C9CED8;border-bottom-left-radius:10px"></div>')
    li = idx_lines[k]
    o.append(tint(1 + (lvl > 1) + (lvl > 2), g.col(li, "<") - 6, g.lt(li) + 2, g.sw(lines[li].strip()) + 12, g.lh - 4, c_, 0.18))
o.append(caption("크기가 마음에 안 든다고 숫자를 건너뛰지 않아요. 크기는 나중에 CSS로 바꿔요.", 950, 4))
W("outline", o, "제목 숫자는 크기가 아니라 차례예요. 책의 목차처럼 h1이 책 제목, h2가 장, h3이 절이에요. 프로필 페이지에 배우고 있는 것과 좋아하는 것을 h2로, 배우고 있는 것 아래 파이썬과 HTML을 h3으로 넣었어요. 오른쪽은 이 페이지의 제목을 브라우저가 읽은 차례 그대로 그린 그림이에요. 화면 낭독기를 쓰는 사람은 이 차례로 페이지를 훑어요. 그래서 h2 다음에 바로 h4를 쓰는 것처럼 숫자를 건너뛰지 않아요. 글자 크기가 마음에 안 들면 CSS로 바꿔요. CSS는 HTML 챕터 뒤에 배워요." + SAVED + " 차례 그림은 Chromium이 페이지에서 찾은 h1~h6을 순서대로 옮긴 거예요.")

o = [sec("paras")] + head(EB2, "p는 문단이에요. 문단과 문단 사이는 브라우저가 띄워 줘요", K2)
ed, g, br, b = pair("paras", path="practice.html", fs=24, crop=140)
o += [ed, br]
bx1, by1, bw1, bh1 = b.box(0)
bx2, by2, bw2, bh2 = b.box(1)
o.append(spot(1, BX + 10, by1 + bh1 - 2, BW - 20, by2 - by1 - bh1 + 4, pad=4, r=8, dim=0.45))
o.append(label(BX, b.y + b.h + 40, "빈 줄 하나만큼 저절로 띄어져요", K2, 30, fade(1)))
o.append(spot_off(2))
o.append(note(BX, b.y + b.h + 96, BW, "p는 paragraph(문단)의 앞 글자예요. 문단 하나는 몇 줄이 되어도 p 하나예요.", SUB, 26, fade(2)))
o.append(caption("한 문단이 끝나면 &lt;/p&gt;로 닫고 다음 &lt;p&gt;를 열어요.", 950, 3))
W("paras", o, "p는 문단이에요. paragraph의 앞 글자예요. p를 세 번 쓰면 문단 세 개가 위아래로 놓이고, 사이가 저절로 조금 띄어져요. 이 간격은 엔터로 만든 게 아니라 브라우저가 문단마다 넣어 주는 거예요. 문단 하나가 길어서 화면에서 여러 줄로 접혀도 p는 하나예요. 생각 하나가 끝나면 p를 닫고 다음 p를 열어요." + SAVED + REAL)

o = [sec("ws")] + head(EB2, "엔터와 여러 칸 띄어쓰기는 화면에서 모두 한 칸이 돼요", K2)
lines, start = body_of(src("ws", False))
ed, g = editor(EX, EY, EW, "practice.html", lines, start, 28, dirty=True, ws={1: 1, 2: 1, 3: 1, 4: 1, 5: 1}, tid="ed-ws")
br, b = browser(BX, EY, BW, "ws", "practice.html", crop=100)
o += [ed, br]
for i in (1, 2, 3, 4):
    o.append(p(f"position:absolute;left:{g.right(i) + 12:.0f}px;top:{g.ly(i) - 18:.0f}px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", "⏎", fade(1)))
o.append(label(EX, EY + g.h + 26, "주황 점이 띄어쓰기, ⏎가 엔터예요", OR, 26, fade(1)))
o.append(box(2, BX + 14, b.Y(10), 470 * b.s, 40, RED, 5, 10))
o.append(label(BX, b.y + b.h + 40, "엔터도, 칸 다섯 개도 한 칸이에요", RED, 30, fade(2)))
o.append(note(BX, b.y + b.h + 96, BW, "빈 줄 하나를 넣어도 문단이 나뉘지 않아요. 문단은 p로 나눠요.", SUB, 26, fade(3)))
o.append(caption("HTML에서 띄어쓰기는 몇 번을 쳐도 한 칸이에요. 줄은 태그로 나눠요.", 950, 4))
W("ws", o, "HTML에서는 엔터, 빈 줄, 여러 칸 띄어쓰기가 화면에서 모두 띄어쓰기 한 칸이 돼요. 편집기의 주황 점은 띄어쓰기를 보이게 칠한 거예요. 다섯 칸을 띄우고 엔터와 빈 줄까지 넣었지만 오른쪽 화면은 한 줄로 이어지고 칸도 하나씩이에요. 그래서 줄을 나누려면 p나 뒤에서 배울 br을 써요. 칸을 여러 개 띄우는 방법은 4파트의 &nbsp;에서 봐요. 앞의 들여쓰기 칸은 코드를 읽기 좋게 하려는 칸이라 점으로 칠하지 않았어요." + REAL)

o = [sec("fmt")] + head(EB2, "저장하면 Prettier가 줄을 다시 짜요. 화면은 그대로예요", K2)
raw_lines, start = body_of(src("fmt", False))
fmt_lines, _ = body_of(src("fmt"))
ed1, g1 = editor(EX, EY, EW, "index.html", raw_lines, start, 28, dirty=True, tid="ed-fmt1", attrs=MORPH_FROM())
o.append(ed1)
# the saved file, drawn as a morph over the typed one
lh = 28 * 1.6
rows = []
for i, l in enumerate(fmt_lines):
    st = {"tag": False}
    parts = "".join(f'<span style="color:{c}">{e(t).replace(" ", "&#160;")}</span>' for t, c in toks(l, st))
    rows.append(tok(f"l{i}", f'<span style="display:inline-block;width:62px;text-align:right;font-family:{MONO};font-size:24px;color:{E_LN}">{start + i}</span><span style="display:inline-block;width:34px"></span>{parts}', f"display:block;height:{lh:.1f}px;line-height:{lh:.1f}px;font-family:{MONO};font-size:28px;white-space:pre"))
o.append(f'<div id="ed-fmt2"{MORPH(2, "ed-fmt1")} style="position:absolute;left:{EX}px;top:{EY}px;width:{EW}px;height:{g1.h}px;background:{E_BG};border-radius:16px;overflow:hidden;box-shadow:{SHADOW}">'
         f'<div style="height:56px;background:{E_TAB};display:flex"><div style="background:{E_BG};border-top:2px solid #0078D4;padding:0 24px;display:flex;align-items:center;font-size:22px;color:#FFFFFF"><span style="font-family:{MONO};font-size:20px;font-weight:700;color:#E37933;margin-right:12px">&lt;/&gt;</span>index.html<span style="color:#9DA5B4;margin-left:14px">×</span></div></div>'
         f'<div style="position:absolute;left:0;top:{56 + 18}px">{"".join(rows)}</div></div>')
o.append(keys(1, EX + 330, EY + g1.h + 30, "Ctrl+S"))
o.append(label(EX, EY + g1.h + 44, "저장 (Mac은 cmd+S)", SUB, 26, fade(1)))
br, b = browser(BX, EY, BW, "fmt", crop=125)
o.append(br)
o.append(label(BX, b.y + b.h + 40, "저장 전에도, 저장 뒤에도 같은 화면", K2, 30, fade(3)))
o.append(note(BX, b.y + b.h + 96, BW, "Prettier는 사람이 읽기 좋게 줄과 칸을 맞출 뿐이에요. 한 칸으로 줄어드는 띄어쓰기라 화면은 안 바뀌어요.", SUB, 26, fade(3)))
o.append(caption("한 줄에 몰아 써도 저장하면 태그마다 한 줄로 정리돼요.", 950, 4))
W("fmt", o, "54에서 저장할 때 Prettier가 정리하도록 켜 뒀어요. h1과 p를 한 줄에 붙여 쓰고, 띄어쓰기를 여러 번 넣고, 문장 중간에서 엔터를 쳤어요. Ctrl+S로 저장하면 Prettier가 태그마다 한 줄로 나누고 여러 칸을 한 칸으로 줄이고 문장도 한 줄로 이어 줘요. 화면은 저장하기 전과 똑같아요. 앞 장에서 본 것처럼 띄어쓰기와 엔터는 어차피 한 칸이라서, Prettier가 바꿔도 화면이 달라지지 않아요. 저장했는데 줄이 정리되지 않으면 코드 어딘가가 고장 났다는 신호예요. 5파트에서 봐요." + SAVED + REAL)

o = [sec("br")] + head(EB2, "br은 문단은 그대로 두고 줄만 바꿔요", K2)
ed, g, br, b = pair("br", fs=22, crop=170)
o += [ed, br]
o.append(lspot(1, EX, EY + 56, EW, g.h - 56, g.lt(2), g.lh, E_BG, K2))
o.append(lspot(2, EX, EY + 56, EW, g.h - 56, g.lt(3), g.lh, E_BG, K2))
o.append(lspot_off(3))
bx1, by1, bw1, bh1 = b.box(1)
bx2, by2, bw2, bh2 = b.box(2)
o.append(box(1, BX + 4, by1 - 6, BW - 8, bh1 + 12, GRAY, 3, 8))
o.append(box(2, BX + 4, by2 - 6, BW - 8, bh2 + 12, K2, 4, 8))
o.append(label(BX, b.y + b.h + 30, "위: br 없이 한 줄에 이어져요", GRAY, 28, fade(1)))
o.append(label(BX, b.y + b.h + 80, "아래: br에서 줄이 바뀌어요", K2, 28, fade(2)))
ci = g.lines[3].index("<br />")
o.append(tint(3, g.cx0 + g.sw(g.lines[3][:ci]) - 3, g.lt(3) + 2, g.sw("<br />") + 6, g.lh - 4, K2))
o.append(note(EX, EY + g.h + 30, EW, "br은 닫는 태그가 없어요. 넣을 글이 없으니까요. Prettier는 &lt;br&gt;을 &lt;br /&gt;로 적어요. 둘은 같아요.", SUB, 26, fade(3)))
o.append(caption("주소, 연락처처럼 한 덩어리 안에서 줄만 바꿀 때 br을 써요.", 950, 4))
W("br", o, "br은 줄만 바꿔요. break의 앞 글자예요. 연락처 두 줄을 p 하나에 이어 쓰면 한 줄로 붙어요. 중간에 br을 넣으면 같은 문단 안에서 줄이 바뀌어요. 문단 사이처럼 띄어지지 않고 바로 다음 줄이에요. 주소나 연락처처럼 한 덩어리지만 줄을 나눠야 할 때 써요. br에는 넣을 글이 없어서 닫는 태그가 없어요. 이런 태그를 빈 태그라고 해요. 54의 meta도 빈 태그예요. 저장하면 Prettier가 br 뒤에 공백과 슬래시를 붙여 br 슬래시 모양으로 바꾸는데, 브라우저에서는 똑같아요." + SAVED + REAL)

o = [sec("hr")] + head(EB2, "hr은 이야기가 바뀌는 곳에 가로줄을 그어요", K2)
ed, g, br, b = pair("hr", fs=26, crop=240)
o += [ed, br]
hx, hy, hw, hh = b.box(2)
o.append(f'<div{WIPE(1)} style="position:absolute;left:{hx:.0f}px;top:{hy - 8:.0f}px;width:{hw:.0f}px;height:{hh + 16:.0f}px;border-radius:8px;background:rgba(160,98,10,0.25)"></div>')
o.append(tag(BX + BW + 0 - 230, hy - 40, "", K2, None, 1) if False else "")
o.append(label(BX, b.y + b.h + 40, "자기소개와 연락처 사이의 가로줄", K2, 30, fade(1)))
o.append(tint(1, g.cx0 + g.sw("    ") - 3, g.lt(3) + 2, g.sw("<hr />") + 6, g.lh - 4, K2))
o.append(tag(g.right(3) + 24, g.ly(3), "hr도 빈 태그예요", K2, 1, 26))
o.append(note(BX, b.y + b.h + 96, BW, "hr은 horizontal rule(가로줄)이에요. 줄을 긋는 장식이 아니라 '여기서 주제가 바뀌어요'라는 뜻이에요.", SUB, 26, fade(2)))
o.append(caption("빈 칸을 만들려고 hr이나 br을 여러 번 쓰지 않아요.", 950, 3))
W("hr", o, "hr은 가로줄을 그어요. horizontal rule의 앞 글자예요. 인사말과 연락처 사이에 넣었더니 화면에 회색 줄이 생겼어요. br처럼 닫는 태그가 없는 빈 태그예요. 뜻은 '여기서 이야기가 바뀌어요'예요. 그래서 꾸미려고 여러 번 긋거나, 빈 칸을 만들려고 br을 여러 번 쓰지 않아요. 간격은 나중에 CSS로 맞춰요." + SAVED + REAL)

# ======================================================================
# part 3
o = [sec("strong")] + head(EB3, "strong과 b는 둘 다 굵게 보여요. 중요하다는 뜻은 strong만 있어요", K3)
ed, g, br, b = pair("strong", path="practice.html", fs=28, crop=110)
o += [ed, br]
for k, (row, w_) in enumerate([(0, "매일 30분"), (1, "매일 30분")]):
    bx1, by1, bw1, bh1 = b.box(2 * k + 1)
    o.append(underline(1 + k, bx1, bx1 + bw1, by1 + bh1 + 4, K3 if k == 0 else GRAY, 5))
LK = {t: v for t, v in D["looks"]}
o.append(tag(BX + 300, b.box(1)[1] + b.box(1)[3] / 2, f"굵기 {LK['STRONG']} · 중요해요", K3, 1, 24))
o.append(tag(BX + 300, b.box(3)[1] + b.box(3)[3] / 2, f"굵기 {LK['B']} · 굵게만", GRAY, 2, 24))
rows = [("strong", "중요해요", "꼭 지켜야 할 날짜, 경고", K3), ("b", "눈에 띄게만", "뜻 없이 굵게 보일 낱말", GRAY)]
for k, (t_, m_, u_, c_) in enumerate(rows):
    y = EY + g.h + 50 + k * 86
    o.append(f'<div{rise(3)}{DELAY(k * 100)} style="position:absolute;left:{EX}px;top:{y}px;width:1728px;height:76px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + chip(t_, c_, "#FFFFFF", 28).replace('display:inline-block;', f'display:inline-block;width:160px;text-align:center;border:2px solid {c_};') + p(f"width:300px;font-size:30px;font-weight:700;color:{INK}", e(m_)) + p(f"font-size:28px;color:{SUB}", "예: " + e(u_)) + '</div>')
o.append(caption("고를 땐 뜻부터 생각해요. 중요하면 strong이에요.", 950, 4))
W("strong", o, "strong과 b는 화면에서 똑같이 굵게 보여요. 오른쪽 위아래 줄이 같은 모양이에요. Chromium에 물어봐도 둘 다 굵기 700이에요. 다른 점은 뜻이에요. strong은 '이건 중요해요'라는 뜻이라 화면 낭독기가 힘을 줘서 읽을 수 있어요. b는 bold, 뜻 없이 굵게만 보여요. 꼭 지켜야 할 날짜나 경고처럼 중요한 낱말에는 strong을 써요. 그냥 눈에 띄게만 하고 싶을 때 b를 써요. 헷갈리면 strong을 고르면 돼요." + SAVED + REAL + " 굵기 700은 Chromium의 getComputedStyle 값이에요.", ("p3", "글자에 뜻 더하기"))

o = [sec("em")] + head(EB3, "em은 힘줘서 읽는 말, i는 책 제목처럼 다른 말이에요. 둘 다 기울어요", K3)
ed, g, br, b = pair("em", path="practice.html", fs=28, crop=110)
o += [ed, br]
for k in range(2):
    bx1, by1, bw1, bh1 = b.box(2 * k + 1)
    o.append(underline(1 + k, bx1, bx1 + bw1, by1 + bh1 + 4, K3 if k == 0 else GRAY, 5))
o.append(tag(BX + 430, b.box(1)[1] + b.box(1)[3] / 2, "em: 힘줘서", K3, 1, 24))
o.append(tag(BX + 430, b.box(3)[1] + b.box(3)[3] / 2, "i: 책 제목, 외국어", GRAY, 2, 24))
o.append(note(EX, EY + g.h + 50, 1728, "저는 <strong style=\"color:#0F7C86\">파이썬</strong>이 제일 좋아요. (다른 언어 말고 파이썬이요)", INK, 32, fade(3)))
o.append(note(EX, EY + g.h + 110, 1728, "한글은 기울이면 읽기 어려워서 em을 쓸 일이 영어보다 적어요. 중요한 말은 strong이 더 잘 보여요.", SUB, 26, fade(3)))
o.append(caption("em은 emphasis(강조), i는 italic(기울임)의 앞 글자예요.", 950, 4))
W("em", o, "em과 i는 둘 다 글자를 기울여요. em은 emphasis, 말로 할 때 힘줘서 읽는 낱말이에요. 저는 파이썬이 제일 좋아요에서 다른 언어 말고 파이썬이라고 힘주는 느낌이에요. i는 italic, 책 제목이나 외국어처럼 둘레의 글과 종류가 다른 말에 써요. Chromium에서는 둘 다 italic으로 기울어요. 한글은 기울이면 읽기 어려워서 em을 쓸 일이 영어보다 적어요. 정말 중요하면 strong이 더 잘 보여요." + SAVED + REAL)

o = [sec("span")] + head(EB3, "span은 모양도 뜻도 없는 상자예요. 글 일부에 이름만 붙여 둬요", K3)
ed, g, br, b = pair("span", path="practice.html", fs=28, crop=110)
o += [ed, br]
ci = g.lines[2].index("<span>")
o.append(tint(1, g.cx0 + g.sw(g.lines[2][:ci]) - 3, g.lt(2) + 2, g.sw("<span>맑음</span>") + 6, g.lh - 4, K3))
bx1, by1, bw1, bh1 = b.box(0)
bx2, by2, bw2, bh2 = b.box(1)
o.append(box(2, BX + 4, by1 - 6, BW - 8, by2 + bh2 - by1 + 12, K3, 4, 10))
o.append(label(BX, b.y + b.h + 40, "두 줄이 똑같아요", K3, 30, fade(2)))
o.append(note(BX, b.y + b.h + 96, BW, "span만으로는 아무것도 안 바뀌어요. 59에서 이름(class)을 붙이고, CSS에서 색을 칠할 때 써요.", SUB, 26, fade(3)))
o.append(note(EX, EY + g.h + 40, EW, "strong, em은 뜻이 있어서 모양이 바뀌어요. span은 뜻이 없어서 아무 모양도 없어요.", SUB, 26, fade(3)))
o.append(caption("지금은 '아무 일도 안 하는 태그도 있다'만 알아 둬요.", 950, 4))
W("span", o, "span은 모양도 뜻도 없는 태그예요. 오늘의 기분 맑음을 span으로 감싸도 화면은 감싸지 않은 줄과 똑같아요. strong과 em은 뜻이 있어서 굵거나 기울어지지만, span은 뜻이 없어서 아무 모양도 없어요. 그럼 왜 쓸까요. 글 한 부분에만 따로 이름을 붙여 두려고 써요. 59에서 class라는 이름을 붙이는 법을 배우고, HTML 다음에 배울 CSS에서 그 이름으로 색을 칠해요. 지금은 아무 일도 안 하는 태그도 있다는 것만 알아 두면 돼요." + SAVED + REAL)

o = [sec("nest")] + head(EB3, "태그 안에 태그를 넣을 땐 안쪽부터 닫아요", K3)
ed, g, br, b = pair("nest", path="practice.html", fs=24, crop=60)
o += [ed, br]
NY = int(EY + g.h + 90)
L_ = '<p>과제는 <strong>꼭 <em>금요일</em>까지</strong> 내요.</p>'
o.append(label(EX, NY - 50, "상자 안의 상자로 읽어요 (28의 들여쓰기 그림과 같아요)", SUB, 26))
o.append(f'<div id="nb-p"{rise(1)} style="position:absolute;left:{EX}px;top:{NY}px;width:1728px;height:280px;border:4px solid {K2};border-radius:22px;background:{K2BG}"></div>')
o.append(label(EX + 20, NY + 12, "p", K2, 28, rise(1), mono=True))
o.append(f'<div id="nb-s"{rise(2)} style="position:absolute;left:{EX + 360}px;top:{NY + 60}px;width:1000px;height:180px;border:4px solid {K3};border-radius:18px;background:{K3BG}"></div>')
o.append(label(EX + 380, NY + 70, "strong", K3, 28, rise(2), mono=True))
o.append(f'<div id="nb-e"{rise(3)} style="position:absolute;left:{EX + 560}px;top:{NY + 120}px;width:330px;height:90px;border:4px solid {K1};border-radius:14px;background:{K1BG}"></div>')
o.append(label(EX + 580, NY + 124, "em", K1, 24, rise(3), mono=True))
for x, t_, o_ in [(EX + 60, "과제는", 1), (EX + 400, "꼭", 2), (EX + 640, "금요일", 3), (EX + 940, "까지", 2), (EX + 1420, "내요.", 1)]:
    o.append(label(x, NY + 150 if o_ == 3 else (NY + 150 if o_ == 2 else NY + 150), t_, INK, 40, rise(o_)))
o.append(caption("열 때와 거꾸로 닫아요. em을 먼저 닫고, strong, p 순서예요.", 950, 4))
W("nest", o, "태그 안에 태그를 넣을 수 있어요. 문단 p 안에 중요한 말 strong이 있고, 그 안에 힘줘서 읽는 금요일 em이 있어요. 화면에서 꼭 금요일까지는 굵고, 금요일은 굵으면서 기울어요. 28에서 들여쓰기를 상자 안의 상자로 읽은 것처럼 태그도 상자 안의 상자예요. 상자는 안쪽부터 닫아요. em을 먼저 닫고, 다음에 strong, 마지막에 p를 닫아요. 닫는 순서가 엇갈리면 어떻게 되는지는 5파트에서 봐요." + SAVED + REAL)

# ======================================================================
# part 4
o = [sec("quote")] + head(EB4, "blockquote는 다른 사람의 말을 따로 떼어 들여 써요", K4)
ed, g, br, b = pair("quote", fs=28, crop=150)
o += [ed, br]
qx, qy, qw, qh = b.box(1)
o.append(spot(1, qx - 4, qy - 6, qw, qh + 12, pad=8, r=8, dim=0.45))
o.append(f'<div{fade(1)} style="position:absolute;left:{BX + 8 * b.s:.0f}px;top:{qy + qh / 2 - 2:.0f}px;width:{qx - BX - 8 * b.s - 8:.0f}px;height:4px;background:{K4}"></div>')
o.append(spot_off(2))
o.append(label(BX, b.y + b.h + 40, "양쪽이 40px씩 안으로 들어가요", K4, 30, fade(2)))
o.append(tag(g.right(3) + 24, g.ly(3), "인용 글도 p로", K4, 2, 26))
o.append(note(BX, b.y + b.h + 96, BW, "따옴표를 그려 주지는 않아요. 누구의 말인지는 글로 적어요.", SUB, 26, fade(3)))
o.append(caption("좋아하는 말, 책의 한 구절처럼 남의 글을 옮길 때 써요.", 950, 4))
W("quote", o, "blockquote는 다른 사람의 말이나 책의 한 구절을 따로 떼어 보여 줘요. block quote, 덩어리 인용이라는 뜻이에요. 좋아하는 말 천 리 길도 한 걸음부터를 blockquote로 감쌌어요. 화면에서 왼쪽과 오른쪽이 안으로 들어가서 다른 글과 구별돼요. Chromium이 잰 값으로 양쪽 40px씩이에요. 인용한 글도 문단이라 안에 p를 넣어요. 따옴표를 저절로 그려 주지는 않아요." + SAVED + REAL)

o = [sec("pre")] + head(EB4, "pre 안에서는 띄어쓰기와 엔터가 친 그대로 나와요", K4)
lines, start = body_of(src("pre", False))
ed, g = editor(EX, EY, EW, "practice.html", lines, start, 28, dirty=True, tid="ed-pre")
br, b = browser(BX, EY, BW, "pre", "practice.html", crop=130)
o += [ed, br]
o.append(lspot(1, EX, EY + 56, EW, g.h - 56, g.lt(1), g.lh * 3, E_BG, K2))
px1, py1, pw1, ph1 = b.box(0)
o.append(tag(BX + 330 * b.s, py1 + ph1 / 2, "p: 한 줄로", K2, 1, 24))
o.append(lspot(2, EX, EY + 56, EW, g.h - 56, g.lt(4), g.lh * 3, E_BG, K4))
px2, py2, pw2, ph2 = b.box(1)
o.append(ring(2, BX + 8 * b.s, py2, 190 * b.s, ph2, K4, 5))
o.append(lspot_off(3))
o.append(label(BX, b.y + b.h + 40, "pre: 칸과 줄을 그대로, 고정폭 글꼴로", K4, 30, fade(2)))
o.append(note(EX, EY + g.h + 30, EW, "저장하면 Prettier가 &lt;/pre 와 &gt; 를 두 줄로 나눠 적어요. 칸을 건드리지 않으려는 모양이라 그대로 둬요.", SUB, 26, fade(3)))
o.append(caption("pre는 preformatted, 미리 맞춰 둔 글이에요. 2파트의 한 칸 규칙이 안 통해요.", 950, 4))
W("pre", o, "pre 안에서는 띄어쓰기와 엔터가 친 그대로 나와요. preformatted, 미리 모양을 맞춰 둔 글이라는 뜻이에요. 같은 시 세 줄을 위에는 p로, 아래에는 pre로 적었어요. p는 2파트에서 본 것처럼 한 줄로 이어지지만, pre는 줄과 들여쓴 칸이 그대로 남아요. 글꼴도 글자 너비가 같은 고정폭 글꼴로 바뀌어요. pre 안의 줄은 앞에 칸을 넣지 않고 맨 왼쪽부터 적었어요. 넣은 칸이 화면에 그대로 나오니까요. 저장하면 Prettier가 닫는 태그를 두 줄로 나눠 적는데, pre 안의 칸을 건드리지 않으려는 모양이라 고장이 아니에요. 편집기는 저장하기 전 모양이에요." + REAL)

o = [sec("code")] + head(EB4, "code는 코드 조각이에요. 여러 줄 코드는 pre 안에 code를 넣어요", K4)
ed, g, br, b = pair("code", path="practice.html", fs=22, crop=110)
o += [ed, br]
L2 = g.lines[1]
ci = L2.index("<code>")
o.append(tint(1, g.cx0 + g.sw(L2[:ci]) - 3, g.lt(1) + 2, g.sw("<code>uv run main.py</code>") + 6, g.lh - 4, K4))
cx1, cy1, cw1, ch1 = b.box(1)
o.append(tint(1, cx1 - 4, cy1 - 4, cw1 + 8, ch1 + 8, K4))
o.append(tint(2, g.cx0 + g.sw("    ") - 3, g.lt(2) + 2, g.sw("<pre><code>") + 6, g.lh - 4, BL))
px, py, pw, ph = b.box(2)
o.append(tint(2, px - 4, py - 4, 190 * b.s + 8, ph + 8, BL))
o.append(label(EX, EY + g.h + 30, "한 줄 안의 코드: code", K4, 30, fade(1)))
o.append(label(EX, EY + g.h + 80, "여러 줄 코드: pre 안에 code", BL, 30, fade(2)))
o.append(note(BX, b.y + b.h + 40, BW, "고정폭 글꼴로 바뀌어서 명령과 코드가 글과 구별돼요. 색을 입히는 일은 HTML이 하지 않아요.", SUB, 26, fade(3)))
o.append(caption("명령, 파일 이름, 코드처럼 그대로 쳐야 하는 글을 code로 감싸요.", 950, 4))
W("code", o, "code는 코드 조각이라는 뜻이에요. 문장 안의 uv run main.py를 code로 감싸면 고정폭 글꼴로 바뀌어서 그대로 쳐야 하는 글이라는 게 보여요. 같은 색끼리 짝을 맞춰 보면 편집기의 code가 화면의 고정폭 글자가 됐어요. 파이썬 코드 여러 줄처럼 줄과 칸을 지켜야 하는 코드는 앞 장의 pre 안에 code를 넣어요. pre는 칸과 줄을, code는 이게 코드라는 뜻을 맡아요. 편집기처럼 색을 입혀 주지는 않아요." + SAVED + REAL)

o = [sec("lt")] + head(EB4, "글에 &lt;h1&gt;을 그대로 쓰면 브라우저가 진짜 태그로 읽어요", K4)
lines, start = body_of(src("lt", False))
ed, g = editor(EX, EY, EW, "practice.html", lines, start, 28, tid="ed-lt")
br, b = browser(BX, EY, BW, "lt", "practice.html", crop=225, tid="br-lt")
o += [ed, br]
ci = g.lines[1].index("<h1>")
o.append(ring(1, g.cx0 + g.sw(g.lines[1][:ci]), g.lt(1) + 4, g.sw("<h1>"), g.lh - 8, RED, 5))
o.append(shake(2, "br-lt"))
hx, hy, hw, hh = b.box(1)
o.append(box(2, BX + 12, hy - 6, BW - 24, hh + 12, RED, 5, 10))
o.append(tag(BX + 300 * b.s, hy + hh / 2, "h1 제목이 됐어요", RED, 2, 26))
dom = [l.strip() for l in D["ltDom"].split("\n") if l.strip()][:3]
o.append(label(EX, EY + g.h + 30, "브라우저가 읽은 모양 (개발자 도구 Elements)", SUB, 24, fade(3)))
o.append(errbox(EX, EY + g.h + 76, EW, dom, 22, fade(3)).replace("#FF9C94", "#C9CED8"))
o.append(caption("&lt;는 '태그가 시작돼요'라는 표시예요. 글로 보이려면 바꿔 적어야 해요.", 950, 4))
W("lt", o, "글에 꺾쇠를 그대로 쓰면 브라우저가 태그로 읽어요. 큰 제목은 h1으로 써요라는 설명을 적었더니 h1 뒤의 글이 진짜 큰 제목이 됐어요. 꺾쇠와 h1은 화면에서 사라졌어요. 아래 칸은 브라우저가 이 글을 읽고 만든 모양이에요. p를 닫고 h1을 새로 열었어요. 꺾쇠 왼쪽은 HTML에게 '여기서 태그가 시작돼요'라는 표시라서, 글로 보이게 하려면 다른 모양으로 바꿔 적어야 해요. 다음 장에서 봐요. 이 파일은 Prettier도 정리하지 못해요. 저장해도 줄이 그대로예요." + REAL + " 아래 칸은 Chromium이 만든 body의 innerHTML 앞부분이에요.")

o = [sec("ent")] + head(EB4, "&amp;lt; 처럼 &amp;와 ;로 감싼 이름을 쓰면 그 글자가 보여요", K4)
ed, g, br, b = pair("ent", path="practice.html", fs=26, crop=130)
o += [ed, br]
ENT = [("&lt;", "<", "less than (보다 작다)"), ("&gt;", ">", "greater than (보다 크다)"), ("&amp;", "&", "ampersand"), ("&nbsp;", "(띄어쓰기)", "줄이 안 바뀌는 칸, 다음 장"), ("&copy;", "©", "copyright")]
TY = EY + max(g.h, b.h) + 40
o.append(f'<div{fade(1)} style="position:absolute;left:{EX}px;top:{TY}px;width:1728px;height:46px;display:flex;flex-direction:row;gap:30px;border-bottom:3px solid {INK}">'
         + p(f"width:260px;font-size:24px;font-weight:700;color:{GRAY}", "적는 글") + p(f"width:260px;font-size:24px;font-weight:700;color:{GRAY}", "화면") + p(f"font-size:24px;font-weight:700;color:{GRAY}", "이름 뜻") + '</div>')
for k, (a, r_, m) in enumerate(ENT):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{EX}px;top:{TY + 52 + k * 56}px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:260px;font-family:{MONO};font-size:28px;font-weight:700;color:{K4}", e(a)) + p(f"width:260px;font-family:{MONO if len(r_) == 1 else SANS};font-size:28px;font-weight:700;color:{INK}", e(r_)) + p(f"font-size:26px;color:{SUB}", e(m)) + '</div>')
W("ent", o, "꺾쇠나 앰퍼샌드처럼 HTML이 표시로 쓰는 글자는 이름으로 바꿔 적어요. 앰퍼샌드로 시작해서 세미콜론으로 끝나요. 앰퍼샌드 lt 세미콜론을 쓰면 화면에 꺾쇠 왼쪽이 나와요. lt는 less than, 보다 작다예요. gt는 꺾쇠 오른쪽, amp는 앰퍼샌드 자기 자신이에요. 앰퍼샌드도 이름의 시작 표시라서 그대로 쓰면 헷갈릴 수 있어요. copy는 저작권 표시예요. nbsp는 다음 장에서 봐요. 이렇게 이름으로 적는 글자를 문자 참조, 흔히 엔티티라고 불러요." + SAVED + REAL)

o = [sec("nbsp")] + head(EB4, "칸을 여러 개 띄우려면 &amp;nbsp;를 그 수만큼 써요", K4)
raw_lines, start = body_of(src("nbsp", False))
ed, g = editor(EX, EY, EW, "practice.html", raw_lines, start, 22, dirty=True, ws={1: 1}, tid="ed-nb")
br, b = browser(BX, EY, BW, "nbsp", "practice.html", crop=110)
o += [ed, br]
n1 = b.box(0)
n2 = b.box(1)
o.append(tag(BX + 150 * b.s, n1[1] + n1[3] / 2, "띄어쓰기 6번이 한 칸", GRAY, 1, 24))
o.append(tag(BX + 210 * b.s, n2[1] + n2[3] / 2, "&nbsp; 6개가 6칸", K4, 2, 24))
o.append(pulse(2, "br-nbsp"))
fmt_lines, _ = body_of(src("nbsp"))
o.append(label(EX, EY + g.h + 30, "저장하면 Prettier가 바꾼 줄", PRT, 26, fade(3)))
o.append(errbox(EX, EY + g.h + 76, EW, [fmt_lines[1].strip()], 24, fade(3)).replace("#FF9C94", "#E6E9EF"))
o.append(note(BX, b.y + b.h + 40, BW, "nbsp는 non-breaking space, 줄이 안 바뀌는 칸이에요. '4,500 원'처럼 붙어 있어야 할 말 사이에도 써요.", SUB, 26, fade(3)))
o.append(caption("칸 맞추기는 &amp;nbsp;로 조금만 해요. 간격을 크게 바꾸는 건 CSS 몫이에요.", 950, 4))
W("nbsp", o, "띄어쓰기를 여러 번 쳐도 한 칸이었어요. 칸을 정말 여러 개 띄우고 싶으면 앰퍼샌드 nbsp 세미콜론을 그 수만큼 써요. 위 줄은 띄어쓰기 여섯 번이라 한 칸, 아래 줄은 nbsp 여섯 개라 여섯 칸이에요. 저장하면 Prettier도 위 줄의 여섯 칸을 한 칸으로 줄여 버려요. 어차피 화면에서 한 칸이니까요. nbsp는 non-breaking space, 그 자리에서 줄이 바뀌지 않는 칸이라 숫자와 단위처럼 붙어 있어야 할 말 사이에도 써요. 간격을 크게 맞추는 일은 나중에 CSS로 해요." + REAL)

o = [sec("cmp")] + head(EB4, "파이썬 글자와 비교해요. HTML은 줄과 칸을 태그로 정해요", K4)
CMP = [("줄 바꾸기", 'print("a\\nb")의 \\n (13)', "<br> 또는 새 <p>"),
       ("여러 칸", '"a     b" 그대로 나와요', "&nbsp; 를 칸 수만큼"),
       ("들여쓰기", "뜻이 있어요 (28, 틀리면 IndentationError)", "읽기 좋게만, 화면엔 안 나와요"),
       ("특별한 글자", '\\" 처럼 역슬래시로 (13)', "&lt; &amp; 처럼 이름으로"),
       ("친 그대로 보이기", "print는 늘 그대로", "<pre> 안에서만"),
       ("틀렸을 때", "오류 메시지가 나와요", "오류 없이 화면이 이상해져요 (5파트)")]
o.append(f'<div{fade(1)} style="position:absolute;left:96px;top:210px;width:1728px;height:56px;display:flex;flex-direction:row;gap:30px;border-bottom:3px solid {INK}">'
         + p(f"width:300px;font-size:26px;font-weight:700;color:{GRAY}", "") + p(f"width:640px;font-size:26px;font-weight:700;color:{GR}", "파이썬 문자열 (12~28)") + p(f"font-size:26px;font-weight:700;color:{BL}", "HTML (오늘)") + '</div>')
for k, (a, py_, h_) in enumerate(CMP):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:96px;top:{274 + k * 104}px;width:1728px;height:104px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:300px;font-size:32px;font-weight:700;color:{INK}", e(a)) + p(f"width:640px;font-size:28px;color:{SUB};font-family:{SANS};white-space:pre", e(py_)) + p(f"font-size:28px;font-weight:700;color:{INK}", e(h_)) + '</div>')
o.append(caption("파이썬은 쓴 글자를 그대로 찍고, HTML은 태그를 보고 화면을 그려요.", 950, 7))
W("cmp", o, "13에서 배운 파이썬 문자열과 비교해 봐요. 파이썬은 따옴표 안에 쓴 글자를 그대로 찍어요. 칸을 다섯 개 띄우면 다섯 칸이 나오고 줄바꿈은 역슬래시 n으로 넣어요. HTML은 엔터와 칸을 한 칸으로 줄이고, 줄은 br이나 p로 나눠요. 들여쓰기도 달라요. 파이썬에서는 28에서 본 것처럼 들여쓰기가 틀리면 오류가 나지만, HTML의 들여쓰기는 사람이 읽기 좋으라고 하는 거예요. 가장 큰 차이는 틀렸을 때예요. 파이썬은 오류 메시지를 보여 주지만 HTML은 오류 없이 화면이 이상해져요. 다음 파트에서 그런 경우를 모아 봐요.")

# ======================================================================
# part 5
def err_slide(sid, eid, title, notes, fix_text, extra=None, sec_=None, crop=None, path="practice.html"):
    o = [sec(sid)] + head(EB5, title, RED)
    lines, start = body_of(src(eid, False))
    ed, g = editor(EX, EY, EW, path, lines, start, 26, tid="ed-" + sid)
    br, b = browser(BX, EY, BW, eid, path, crop=crop, tid="br-" + sid)
    o += [ed, br]
    msg, marked, caret = prettier_msg(eid)
    yy = EY + max(g.h, b.h) + 40
    o.append(label(EX, yy, "저장하면 Prettier가 정리를 못 하고 이유를 남겨요", PRT, 24, fade(2)))
    o.append(errbox(EX, yy + 44, 1728, [msg.split(" It may")[0].split(" - use")[0], marked, caret], 22, fade(2), tid="eb-" + sid))
    if extra:
        o += extra(g, b)
    o.append(p(f"position:absolute;left:96px;top:950px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{GR}", "✓ " + fix_text, rise(4)))
    W(sid, o, notes, sec_)


def ex_close(g, b):
    o = []
    for k in (2, 3):
        x, y, w, h = b.box(k + 1 if k == 2 else k + 1)
    rows = [b.box(i) for i, t in enumerate(EXD["e-close"]["boxes"]) if t[0] == "p"]
    o.append(box(1, BX + 12, rows[1][1] - 6, BW - 24, rows[2][1] + rows[2][3] - rows[1][1] + 12, RED, 5, 10))
    o.append(tag(BX + 300 * b.s, rows[1][1] + rows[1][3] / 2, "여기도 굵어졌어요", RED, 1, 24))
    ci = g.lines[2].index("</p>")
    o.append(ring(1, g.cx0 + g.sw(g.lines[2][:ci]), g.lt(2) + 4, g.sw("</p>"), g.lh - 8, RED, 5))
    o.append(tag(g.right(2) + 30, g.ly(2), "</strong>이 없어요", RED, 1, 24))
    return o


err_slide("e-close", "e-close", "닫는 태그를 빠뜨리면 오류 없이 뒤의 글까지 바뀌어요",
          "닫는 태그를 빠뜨려도 HTML은 오류를 보여 주지 않아요. 시험은 금요일에서 strong을 열고 닫지 않았어요. 화면을 보면 금요일만이 아니라 아래 두 문단까지 굵어졌어요. 브라우저가 strong이 아직 열려 있다고 보고 뒤의 글에도 계속 적용한 거예요. 이런 실수는 화면을 봐야만 알 수 있어요. 대신 저장할 때 단서가 있어요. Prettier가 정리하지 못하고 Unexpected closing tag p, 예상하지 못한 닫는 p라고 남겨요. 저장했는데 줄이 그대로면 Prettier가 남긴 이유를 읽어요. VS Code에서는 오른쪽 아래 상태 표시줄의 Prettier를 누르면 출력 창에 같은 문장이 보여요." + REAL + " 아래 칸은 같은 Prettier 3.8.1을 터미널에서 실행한 [error] 줄이에요.",
          "금요일 뒤에 &lt;/strong&gt;을 넣고 다시 저장해요. 줄이 정리되면 고친 거예요.", ex_close, ("p5", "오류와 함정"), crop=190)


def ex_order(g, b):
    o = []
    ci = g.lines[1].index("</strong>")
    o.append(ring(1, g.cx0 + g.sw(g.lines[1][:ci]), g.lt(1) + 4, g.sw("</strong></em>"), g.lh - 8, RED, 5))
    o.append(label(BX, b.y + b.h + 30, "화면은 멀쩡해 보여요", GRAY, 28, fade(1)))
    o.append(shake(3, "eb-e-order"))
    return o


err_slide("e-order", "e-order", "닫는 순서가 엇갈리면 화면은 멀쩡해도 Prettier가 멈춰요",
          "닫는 순서가 엇갈려도 화면은 멀쩡해 보여요. strong을 열고 em을 열었으면 em을 먼저 닫아야 하는데 strong을 먼저 닫았어요. 브라우저는 알아서 고쳐서 보여 주기 때문에 화면에서는 틀린 걸 알기 어려워요. 저장하면 Prettier가 Unexpected closing tag strong이라고 남기고 정리를 멈춰요. 3파트의 상자 그림처럼 안쪽 em부터 닫으면 돼요." + REAL + " 아래 칸은 같은 Prettier 3.8.1을 터미널에서 실행한 [error] 줄이에요.",
          "&lt;/em&gt;&lt;/strong&gt; 순서로, 안쪽부터 닫아요.", ex_order, crop=60)


def ex_ent(g, b):
    o = []
    ci = g.lines[1].index("&nsbp;")
    o.append(ring(1, g.cx0 + g.sw(g.lines[1][:ci]), g.lt(1) + 4, g.sw("&nsbp;"), g.lh - 8, RED, 5))
    x, y, w, h = b.box(0)
    o.append(box(1, x - 6, y - 6, 400 * b.s, h + 12, RED, 5, 10))
    o.append(label(BX, b.y + b.h + 30, "이름을 몰라서 글자 그대로 보여요", RED, 28, fade(1)))
    return o


err_slide("e-ent", "e-ent", "엔티티 이름을 틀리면 &amp;nsbp; 가 글자 그대로 보여요",
          "엔티티 이름에 오타가 나면 브라우저는 무슨 글자인지 몰라서 적은 글자를 그대로 보여 줘요. nbsp를 nsbp로 잘못 적었더니 화면에 앰퍼샌드 nsbp 세미콜론이 세 번 그대로 나왔어요. Prettier는 Unknown entity nsbp, 모르는 이름이라고 알려 줘요. 오타를 고쳐서 nbsp로 적으면 돼요." + REAL + " 아래 칸은 같은 Prettier 3.8.1을 터미널에서 실행한 [error] 줄이에요.",
          "&amp;nbsp; 로 고쳐요. n, b, s, p 순서예요.", ex_ent, crop=60)

o = [sec("e-head")] + head(EB5, "크기 때문에 h4를 고르면 화면은 괜찮아도 차례가 끊겨요", RED)
l1, s1 = body_of(src("e-head"))
ed, g = editor(EX, EY, 860, "index.html", l1, s1, 26, tid="ed-eh")
o.append(ed)
br1, b1 = browser(1000, EY, 400, "e-head", crop=175)
br2, b2 = browser(1424, EY, 400, "e-head2", crop=184, attrs=rise(3))
o += [br1, br2]
ci = l1[2].index("<h4>")
o.append(tint(1, g.cx0 + g.sw(l1[2][:ci]) - 4, g.lt(2) + 2, g.sw(l1[2].strip()) + 8, g.lh - 4, RED))
o.append(label(1000, EY + b1.h + 20, "h4: 작아서 골랐어요", RED, 24, fade(1)))
o.append(label(1424, EY + b2.h + 20, "h2: 차례대로", GR, 24, fade(3)))
TY = 640
for k, (t_, items) in enumerate([("h4를 쓴 차례", [("h1", "김하늘", 0), ("h4", "배우고 있는 것", 3)]), ("h2를 쓴 차례", [("h1", "김하늘", 0), ("h2", "배우고 있는 것", 1)])]):
    x0 = 96 + k * 880
    c_ = RED if k == 0 else GR
    o.append(label(x0, TY, t_, c_, 26, fade(2 + k)))
    for j, (tg, tx, lv) in enumerate(items):
        o.append(f'<div{rise(2 + k)} style="position:absolute;left:{x0 + lv * 70}px;top:{TY + 50 + j * 84}px;height:66px;display:flex;align-items:center;gap:14px;padding:0 20px;background:#FFFFFF;border:3px solid {c_ if j else "#9AA0AB"};border-radius:12px">'
                 + p(f"font-family:{MONO};font-size:22px;font-weight:700;color:{c_ if j else GRAY}", tg) + p(f"font-size:28px;font-weight:700;color:{INK};white-space:nowrap", tx) + '</div>')
    if k == 0:
        o.append(label(x0 + 70, TY + 50 + 84 + 76, "h2, h3 자리가 비어 있어요", RED, 24, fade(2)))
o.append(p(f"position:absolute;left:96px;top:950px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{GR}", "✓ 숫자는 차례대로 고르고, 크기는 CSS를 배운 뒤에 바꿔요.", rise(4)))
W("e-head", o, "제목 크기가 너무 크다고 h2 대신 h4를 고르는 실수가 많아요. 화면은 괜찮아 보이고 오류도 Prettier 메시지도 없어요. 하지만 차례를 그려 보면 h1 다음에 h2와 h3을 건너뛰고 h4가 와요. 화면 낭독기로 페이지를 훑는 사람에게는 중간이 빠진 목차처럼 들려요. 그래서 숫자는 차례대로 고르고, 크기가 마음에 안 들면 CSS를 배운 뒤에 바꿔요." + SAVED + REAL)

# ======================================================================
# part 6
o = [sec("x-profile")] + head(EB6, "수업 과제: 오늘 배운 태그로 프로필 페이지를 채워요", K6)
lines, start = body_of(src("x-profile"))
ed, g = editor(EX, 196, 1000, "index.html", lines, start, 22, tid="ed-xp")
br, b = browser(1130, 196, 694, "x-profile", crop=505)
o += [ed, br]
TAGS = [("h1", K2), ("strong", K3), ("hr", K2), ("h2", K2), ("em", K3), ("blockquote", K4), ("br", K2), ("&copy;", K4)]
seen = set()
oo = 1
for i, l in enumerate(lines):
    for t_, c_ in TAGS:
        key = "<" + t_ if not t_.startswith("&") else t_
        if key in l and t_ not in seen:
            seen.add(t_)
            ci = l.index(key)
            o.append(tint(min(oo, 4), g.cx0 + g.sw(l[:ci]) - 3, g.lt(i) + 2, g.sw(key + (">" if not t_.startswith("&") and t_ not in ("hr", "br") else "")) + 6, g.lh - 4, c_))
            oo += 1 if oo < 4 and len(seen) % 2 == 0 else 0
o.append(note(EX, 196 + g.h + 24, 1000, "제목 h1, h2 · 문단 p · 강조 strong, em · 줄 br · 가로줄 hr · 인용 blockquote · 저작권 &amp;copy;", SUB, 24, fade(4)))
W("x-profile", o, "오늘 배운 태그로 수업 과제인 프로필 페이지를 채워요. 이름은 h1, 배우고 있는 것과 좋아하는 말과 연락처는 h2로 나눴어요. 인사말에서 AI 엔지니어는 strong으로, 오늘은 em으로 힘줬어요. 좋아하는 말은 blockquote, 연락처 두 줄은 br로 나눴고, 맨 아래 저작권 표시는 앰퍼샌드 copy예요. 자기소개와 본문 사이, 본문과 맨 아래 사이에는 hr을 그었어요. CSS 없이 HTML 태그만 썼어요. 56에서 링크와 사진을 더해요." + SAVED + REAL, ("p6", "실제 상황"))

o = [sec("x-cafe")] + head(EB6, "카페 하루 공지: 쉬는 날은 strong, 영업 시간은 br로 나눠요", K6)
lines, start = body_of(src("x-cafe"))
ed, g = editor(EX, 196, 1000, "index.html", lines, start, 22, tid="ed-xc")
br, b = browser(1130, 196, 694, "x-cafe", crop=466)
o += [ed, br]
bxs = EXD["x-cafe"]["boxes"]
for k, t in enumerate(bxs):
    if t[0] == "strong":
        x, y, w, h = b.box(k)
        o.append(spot(1, x - 4, y - 4, w + 8, h + 8, pad=8, r=8, dim=0.45))
    if t[0] == "p" and t[5].startswith("<겨울"):
        x, y, w, h = b.box(k)
        o.append(spot(2, x - 4, y - 4, 260 * b.s, h + 8, pad=8, r=8, dim=0.45))
o.append(spot_off(3))
for i, l in enumerate(lines):
    if "&lt;겨울" in l:
        o.append(tag(g.right(i) + 20, g.ly(i), "&lt; &gt;로 꺾쇠를 글자로", K4, 2, 22))
    if "<strong>" in l:
        o.append(tag(g.right(i) + 20, g.ly(i), "쉬는 날", K3, 1, 22))
o.append(note(EX, 196 + g.h + 24, 1000, "카페 폴더는 ~/cafe-site예요. 31의 ~/cafe(nginx)와는 다른 폴더예요.", SUB, 24, fade(3)))
W("x-cafe", o, "두 번째 예제는 카페 하루의 12월 공지예요. 카페 폴더 cafe-site의 index.html이에요. 크리스마스에 쉬는 날은 strong으로 힘줬고, 평일과 주말 영업 시간은 한 문단 안에서 br로 줄을 나눴어요. 메뉴 두 줄도 br이에요. 겨울 한정은 꺾쇠로 감싸 보이고 싶어서 앰퍼샌드 lt와 gt로 적었어요. 그냥 꺾쇠를 쓰면 4파트에서 본 것처럼 태그로 읽혀서 사라져요. 맨 아래는 hr과 저작권 표시예요." + SAVED + REAL)

o = [sec("x-memo")] + head(EB6, "HTML 메모 페이지: 태그를 설명하는 글은 &amp;lt;로 적어요", K6)
lines, start = body_of(src("x-memo"))
ed, g = editor(EX, 196, 1080, "memo.html", lines, start, 22, tid="ed-xm")
br, b = browser(1210, 196, 614, "x-memo", "memo.html", crop=329)
o += [ed, br]
bxs = EXD["x-memo"]["boxes"]
for i, l in enumerate(lines):
    if "<pre><code>" in l:
        k = next(j for j, t in enumerate(bxs) if t[0] == "pre")
        x, y, w, h = b.box(k)
        o.append(link(1, g.right(i) + 10, g.ly(i), x - 6, y + h / 2, K4, 4))
    if l.strip().startswith("<p><code>&amp;lt;"):
        k = max(j for j, t in enumerate(bxs) if t[0] == "p")
        x, y, w, h = b.box(k)
        o.append(link(2, min(g.right(i), 1150) + 10, g.ly(i), x - 6, y + h / 2, OR, 4))
o.append(note(EX, 196 + g.h + 24, 1080, "&amp;amp;lt; 는 두 번 바꾼 모양이에요. &amp;amp;가 &amp;가 되고, 뒤의 lt;는 글자 그대로 남아서 화면에 &amp;lt; 가 보여요.", SUB, 24, fade(3)))
W("x-memo", o, "세 번째는 오늘 배운 태그를 정리하는 메모 페이지 memo.html이에요. 태그를 설명하려면 꺾쇠를 글자로 보여야 해서 모두 앰퍼샌드 lt와 gt로 적었어요. 코드 두 줄은 pre 안에 code를 넣어서 줄과 칸을 지켰어요. 맨 아래 줄은 엔티티 자체를 보여 주는 문장이에요. 앰퍼샌드 amp 다음에 lt를 적으면 앰퍼샌드 amp가 앰퍼샌드 한 글자가 되고 lt 세미콜론은 그대로 남아서, 화면에 앰퍼샌드 lt 세미콜론이 보여요." + SAVED + REAL)

# ======================================================================
# closing
o = [sec("trouble")] + head("정리", "막히면 화면, 저장한 뒤의 줄, Prettier 메시지 순서로 봐요", RED)
TBL = [("엔터를 쳤는데 줄이 안 바뀌어요", "HTML은 엔터를 한 칸으로 봐요", "<p> 또는 <br>"),
       ("뒤의 글까지 전부 굵어졌어요", "닫는 태그가 빠졌어요", "</strong> 넣기"),
       ("저장해도 줄이 정리되지 않아요", "Prettier가 오류를 찾았어요", "상태 표시줄 Prettier 누르기"),
       ("Unexpected closing tag ...", "닫는 순서가 엇갈렸어요", "안쪽 태그부터 닫기"),
       ("<h1> 이라고 쓴 글이 사라졌어요", "꺾쇠를 태그로 읽었어요", "&lt;h1&gt;"),
       ("&nsbp; 가 그대로 보여요", "엔티티 이름 오타", "&nbsp;")]
for i, (q, a_, cmd) in enumerate(TBL):
    o.append(f'<div{rise(i + 1)} style="position:absolute;left:96px;top:{200 + i * 118}px;width:1728px;height:118px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:4px">' + p(f"{'font-family:' + MONO + ';' if q.isascii() else ''}font-size:26px;font-weight:700;color:{RED}", e(q)) + p(f"font-size:26px;color:{INK}", e(a_)) + '</div>'
             + p(f"width:520px;flex:none;font-family:{MONO};font-size:26px;font-weight:700;color:{GR};white-space:pre", '✓ ' + e(cmd)) + '</div>')
W("trouble", o, "막히면 먼저 화면에서 이상한 곳을 찾고, 저장한 뒤 줄이 정리됐는지 봐요. 줄이 그대로면 Prettier가 이유를 남겼어요. 엔터가 안 먹히면 p나 br을 써요. 뒤의 글까지 바뀌었으면 닫는 태그가 빠졌어요. Unexpected closing tag는 닫는 순서가 엇갈린 거예요. 꺾쇠를 쓴 글이 사라졌으면 앰퍼샌드 lt로 바꿔 적어요. 엔티티가 글자 그대로 보이면 이름 오타예요.", ("trouble", "정리"))

o = [sec("recap")] + head("정리", "글자 태그는 뜻을 보고 골라요", K1)
REC = [("제목", "<h1> ~ <h6>", "페이지 이름은 h1 하나, 덩어리마다 h2, h3", K2),
       ("문단과 줄", "<p>  <br>  <hr>", "생각 하나는 p, 줄만 바꿀 땐 br, 주제가 바뀌면 hr", K2),
       ("글자에 뜻", "<strong>  <em>  <b>  <i>  <span>", "중요하면 strong, 힘줘 읽으면 em, span은 이름만", K3),
       ("인용과 코드", "<blockquote>  <pre>  <code>", "남의 말, 친 그대로, 코드 조각", K4),
       ("특수 문자", "&lt;  &gt;  &amp;  &nbsp;  &copy;", "태그로 읽히는 글자와 여러 칸", K4)]
for i, (h_, code, d, c_) in enumerate(REC):
    y = 200 + i * 136
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:122px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + num(i + 1, c_, 40) + p(f"width:230px;flex:none;font-size:34px;font-weight:700;color:{INK}", e(h_))
             + p(f"width:620px;flex:none;font-family:{MONO};font-size:28px;font-weight:700;color:{c_};white-space:pre", e(code))
             + p(f"flex:1;font-size:27px;color:{SUB}", e(d)) + '</div>')
o.append(caption("다음 56: 링크(a href)로 페이지를 잇고 프로필 사진(img)을 넣어요.", 950, 6))
W("recap", o, "오늘 배운 태그를 다섯 묶음으로 정리해요. 제목은 h1부터 h6까지 차례대로, 문단은 p, 줄만 바꿀 땐 br, 주제가 바뀌면 hr이에요. 중요한 말은 strong, 힘줘 읽는 말은 em이고, span은 이름만 붙이는 상자예요. 남의 말은 blockquote, 친 그대로 보일 글은 pre, 코드 조각은 code예요. 꺾쇠와 앰퍼샌드처럼 태그로 읽히는 글자는 엔티티로 적어요. 다음 56에서는 링크로 페이지를 잇고 프로필 사진을 넣어요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;word-break:keep-all;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 오늘의 태그</h2>']
CHS = [("제목과 문단", "<h1>김하늘</h1>\n<h2>배우고 있는 것</h2>\n<p>안녕하세요.</p>", K2),
       ("줄과 가로줄 (빈 태그)", "<p>이메일: haneul@example.com<br />깃허브: github.com/haneul</p>\n<hr />", K2),
       ("글자에 뜻", "<p><strong>매일 30분</strong>씩, <em>파이썬</em>이 좋아요. <span>맑음</span></p>", K3),
       ("인용과 코드", "<blockquote><p>천 리 길도 한 걸음부터.</p></blockquote>\n<p><code>uv run main.py</code></p>\n<pre><code>print(\"안녕하세요\")</code></pre>", K4),
       ("특수 문자", "&lt;h1&gt;  카페 &amp; 베이커리  이름:&nbsp;&nbsp;김하늘  &copy; 2026", K4)]
y = 180
for k, d, c in CHS:
    n_ = d.count("\n") + 1
    hgt = 52 + n_ * 38
    o.append(f'<div style="position:absolute;left:96px;top:{y}px;width:1728px;height:{hgt}px;display:flex;flex-direction:column;justify-content:center;gap:4px;border-bottom:2px solid {LINE}">'
             + p(f"font-size:26px;font-weight:700;color:{c}", e(k)) + p(f"font-family:{MONO};font-size:26px;font-weight:700;line-height:1.45;color:{INK};white-space:pre", e(d)) + '</div>')
    y += hgt + 14
o.append(p(f"position:absolute;left:96px;top:{y + 16}px;width:1728px;font-size:30px;font-weight:700;line-height:1.5;color:{INK}", "엔터와 여러 칸은 한 칸이에요. 줄은 태그로, 칸은 &amp;nbsp;로 정해요."))
W("cheatsheet", o, "오늘 쓴 태그를 한 장에 모았어요. 제목과 문단, 빈 태그 br과 hr, 글자에 뜻을 더하는 strong과 em과 span, 인용과 코드, 특수 문자예요. 과제를 할 때 이 장을 옆에 띄워 두고 써요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "big", "min",
        "heads", "outline", "paras", "ws", "fmt", "br", "hr",
        "strong", "em", "span", "nest",
        "quote", "pre", "code", "lt", "ent", "nbsp", "cmp",
        "e-close", "e-order", "e-ent", "e-head",
        "x-profile", "x-cafe", "x-memo", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS["p4"] = {"description": "인용, 코드, 특수 문자", "start": "quote"}
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "min"), ("Book", K2, "제목과 문단", "heads", "hr"), ("Star", K3, "글자에 뜻 더하기", "strong", "nest"),
          ("Code", K4, "인용, 코드, 특수 문자", "quote", "cmp"), ("Warning", K5, "오류와 함정", "e-close", "e-head"), ("Home", K6, "실제 상황", "x-profile", "x-memo")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b_) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:44px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b_]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 폴더 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 태그 없이 쓴 글이 한 줄로 붙는 걸 보고 태그가 하는 일을 봐요. 2파트는 제목과 문단, 띄어쓰기 규칙과 Prettier, br과 hr이에요. 3파트는 strong, em, span으로 글자에 뜻을 더해요. 4파트는 인용, pre와 code, 꺾쇠와 엔티티예요. 5파트는 자주 하는 실수, 6파트는 프로필 과제와 카페 공지, 메모 페이지예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T10:00:00Z"}, "lists": "css", "title": "HTML 2: 글자 태그", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
