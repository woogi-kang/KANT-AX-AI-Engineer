"""Generates every slide of the HTML links and images deck (56) and slides/deck.json.

Story: the profile page homework (54, 55) is only text. A link (a href) moves to another page, an image (img src alt)
puts a picture in, and the same menu on every page (href to index.html, about.html, index.html#contact) ties the
pages together. Part 1: why, the big picture (folder, Live Preview server, browser) and the smallest link.
Part 2: the parts of a, addresses (whole address against a file name), the folder tree and ./, ../ (chapter 01),
target="_blank", mailto: and tel:. Part 3: img, alt, width and height, figure and figcaption. Part 4: id and #id,
the same menu on two pages, index.html#contact, a table against 01 and 31. Part 5: wrong folder, 404, letter case,
a space in a file name, a path on my computer, a missing </a>. Part 6: the finished homework, the three pages linked,
the cafe's three pages, the cafe's map and phone links. Then trouble, recap, cheat sheet.

Every browser picture is a real Chromium screenshot of the files in ../example (tools/shoot.js serves them with
tools/lpserver.js at 127.0.0.1:3000 like Live Preview). The tab strip and address bar are drawn around it from the
page's real title and address (tools/shots/shots.json). Prettier 3.10 formatted every example file.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/ read for this deck):
1. one focal object per slide: a browser window, an editor, one code line taken apart or one folder tree (framing.md 1)
2. terms sit on the code token with a leader, not in cards (annotations.md)
3. say it once: the notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. the browser keeps its real chrome, the tab title and address, because the address is the lesson (craft.md, Chrome)
5. values move instead of swapping: the file name in the address changes in place, the click goes through (motion.md)
6. one color per role on every slide: href and the address blue, src and pictures green, id and # orange,
   errors red (craft.md, Color and looks)
7. a comparison changes one thing: with and without width, with and without alt, before and after (teaching.md)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""
import base64, html, io, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(HERE, "shots")
INFO = json.load(open(os.path.join(SHOTS, "shots.json")))
EX = os.path.join(HERE, "..", "example")

SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, BG = "#1D2330", "#4A5262", "#E1DED6", "#F6F5F1"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
BLBG, GRBG, ORBG, REDBG = "#E5EEF8", "#E6F4EC", "#F7EEDD", "#F8E6E6"
HREF, SRC, IDC = BL, GR, OR          # one color per role
K = ["#1E5FA8", "#A0620A", TEAL, "#A23B72", RED, PUR]
REAL = " 브라우저 화면은 예제 파일을 Live Preview와 같은 주소(127.0.0.1:3000)로 띄워 Chromium에서 실제로 찍었어요. 리눅스에서 찍어서 글꼴은 수강생 화면과 달라요."
# VS Code Dark Modern
ED_BG, ED_TAB, ED_LN, ED_TX = "#1F1F1F", "#181818", "#6E7681", "#CCCCCC"
C_TAG, C_ATTR, C_VAL, C_PUN, C_COM = "#569CD6", "#9CDCFE", "#CE9178", "#808080", "#6A9955"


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
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:54px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=956, order=None):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:96px;top:{top}px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def fly(order, src):
    return f' data-build-in="fly order {order}" data-from="{src}"'


def tag(x, y, text, color, order=None, size=28, lead=True, w=None, anim="fade"):
    """A leader label '← text' centred on y. No box."""
    at = f' data-build-in="{anim} order {order}"' if order else ""
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.725:.0f}px;{ws}font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def label(x, y, text, color, size=28, attrs="", mono=False, w=None, align="left", weight=700):
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;{ws}text-align:{align};font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:{weight};line-height:1.35;color:{color}", text if "<" in text else e(text), attrs)


def tw(s, fs):
    """Rough width of a monospace string."""
    return sum(0.92 if ord(ch) > 0x1100 else 0.6 for ch in s) * fs


def svg(inner, attrs=""):
    return f'<svg{attrs} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">{inner}</svg>'


def arrowline(x1, y1, x2, y2, color, width=4, attrs="", dash=None, head_=True, curve=None):
    """A line with an arrow head, drawn as its own svg layer so it can WIPE or fade on its own."""
    mid = f"Q{curve[0]},{curve[1]} " if curve else "L"
    d = f"M{x1:.0f},{y1:.0f} {mid}{x2:.0f},{y2:.0f}"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    import math
    if curve:
        ang = math.atan2(y2 - curve[1], x2 - curve[0])
    else:
        ang = math.atan2(y2 - y1, x2 - x1)
    hl = 18
    hd = ""
    if head_:
        a1, a2 = ang + 2.6, ang - 2.6
        hd = f'<path d="M{x2 + hl * math.cos(a1):.0f},{y2 + hl * math.sin(a1):.0f} L{x2:.0f},{y2:.0f} L{x2 + hl * math.cos(a2):.0f},{y2 + hl * math.sin(a2):.0f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{da}/>{hd}', attrs)


# ---------- HTML code colored like VS Code ----------
TOK = re.compile(r'(<!--.*?-->)|(<!doctype[^>]*>)|(</?)([a-zA-Z0-9]+)|(\s+)([a-zA-Z-]+)(=)("[^"]*")|(\s+)([a-zA-Z-]+)(?=[\s/>])|(/?>)|([^<]+)', re.I)


def hcode(line, marks=None):
    """One line of HTML as colored spans. marks: {substring: extra style} wraps the first match in a span."""
    out, inside = [], False
    for m in TOK.finditer(line):
        if m.group(1):
            out.append(f'<span style="color:{C_COM}">{e(m.group(1))}</span>')
        elif m.group(2):
            out.append(f'<span style="color:{C_PUN}">&lt;</span><span style="color:{C_TAG}">{e(m.group(2)[1:-1])}</span><span style="color:{C_PUN}">&gt;</span>')
        elif m.group(3):
            inside = True
            out.append(f'<span style="color:{C_PUN}">{e(m.group(3))}</span><span style="color:{C_TAG}">{e(m.group(4))}</span>')
        elif m.group(6) and inside:
            out.append(f'{m.group(5)}<span style="color:{C_ATTR}">{e(m.group(6))}</span><span style="color:{ED_TX}">=</span><span style="color:{C_VAL}">{e(m.group(8))}</span>')
        elif m.group(10) and inside:
            out.append(f'{m.group(9)}<span style="color:{C_ATTR}">{e(m.group(10))}</span>')
        elif m.group(11):
            inside = False
            out.append(f'<span style="color:{C_PUN}">{e(m.group(11))}</span>')
        else:
            txt = m.group(0)
            out.append(f'<span style="color:{ED_TX}">{e(txt)}</span>' if not inside else e(txt))
    s = "".join(out)
    for sub, st in (marks or {}).items():
        es = e(sub)
        # mark on the plain text: find it in the colored html by matching on stripped text is hard, so marks
        # name a whole token value such as '"about.html"' that appears escaped as is
        if es in s:
            s = s.replace(es, f'<span style="{st}">{es}</span>', 1)
    return s


def editor(x, y, w, lines, fname, fs=26, tid=None, attrs="", first=1, marks=None, h=None, lh=1.55):
    """A VS Code editor: tab with the file name, line numbers, HTML colored. Line i (0-based) is centred at
    ey(y, i, fs)."""
    idt = f' id="{tid}"' if tid else ""
    LH = fs * lh
    body_h = h - 52 if h else len(lines) * LH + 36
    rows = []
    for i, l in enumerate(lines):
        mk = (marks or {}).get(i)
        rows.append(f'<div style="display:flex;flex-direction:row;height:{LH:.1f}px;align-items:center">'
                    f'<span style="width:{fs * 2.2:.0f}px;flex:none;text-align:right;padding-right:{fs * 0.9:.0f}px;font-family:{MONO};font-size:{fs * 0.85:.0f}px;color:{ED_LN}">{first + i}</span>'
                    f'<span style="font-family:{MONO};font-size:{fs}px;white-space:pre;color:{ED_TX}">{hcode(l, mk) if l else "&#160;"}</span></div>')
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:14px;overflow:hidden;background:{ED_BG};box-shadow:0 12px 32px rgba(29,35,48,0.18)">'
            f'<div style="height:52px;background:{ED_TAB};display:flex;flex-direction:row;align-items:flex-end">'
            f'<p style="height:52px;padding:0 26px;background:{ED_BG};border-top:3px solid #0078D4;font-size:22px;line-height:48px;color:#FFFFFF;font-family:{SANS}">{e(fname)}</p></div>'
            f'<div style="padding:18px 0;height:{body_h:.0f}px;box-sizing:border-box">{"".join(rows)}</div></div>')


def ey(y, i, fs=26, lh=1.55):
    return y + 52 + 18 + fs * lh * (i + 0.5)


def ex(x, col, fs=26):
    """x of column col of the code (after the line numbers)."""
    return x + fs * 2.2 + col * fs * 0.6


def strip(x, y, w, h, line, fs=44, tid=None, attrs="", center=True):
    """One big dark code line, colored like the editor."""
    idt = f' id="{tid}"' if tid else ""
    jc = "center" if center else "flex-start"
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{ED_BG};border-radius:18px;display:flex;align-items:center;justify-content:{jc};padding:0 44px;box-sizing:border-box">'
            f'<p style="font-family:{MONO};font-size:{fs}px;white-space:pre;color:{ED_TX}">{line}</p></div>')


# ---------- browser window around a real screenshot ----------
def b64(name):
    im = Image.open(os.path.join(SHOTS, name + ".png")).convert("RGB").quantize(128, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def bh(w, crop=None):
    return 44 + 52 + w * (crop[1] if crop else 440) / 720


def browser(x, y, w, shot, tid=None, attrs="", url_id=None, url=None, title=None, crop=None):
    """A light Chrome-like window: tab with the page title, address bar, then the real shot scaled to w.
    Total height bh(w). crop=(top px of the 720x440 page, visible height) shows part of the page."""
    info = INFO[shot]
    url = url or info["url"].replace("http://", "")
    title = title or info["title"]
    idt = f' id="{tid}"' if tid else ""
    uid = f' id="{url_id}"' if url_id else ""
    ih = w * 440 / 720
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 12px 32px rgba(29,35,48,0.16);border:1px solid #D5D8DE">'
            f'<div style="height:44px;background:#DFE3EA;display:flex;flex-direction:row;align-items:flex-end;padding-left:18px">'
            f'<p style="height:36px;max-width:{min(w - 40, 360)}px;padding:0 22px;background:#FFFFFF;border-radius:10px 10px 0 0;font-size:19px;line-height:36px;color:{INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{e(title)}</p></div>'
            f'<div style="height:52px;background:#FFFFFF;display:flex;align-items:center;padding:0 16px;border-bottom:1px solid #E3E6EB">'
            f'<p style="flex:1;height:36px;background:#EEF1F5;border-radius:18px;padding:0 20px;font-family:{MONO};font-size:20px;line-height:36px;color:{INK};white-space:nowrap;overflow:hidden"><span{uid}>{e(url)}</span></p></div>'
            + (f'<div style="height:{crop[1] * w / 720:.0f}px;overflow:hidden"><img src="data:image/png;base64,{b64(shot)}" style="display:block;width:{w}px;height:{ih:.0f}px;margin-top:{-crop[0] * w / 720:.0f}px"></div></div>'
               if crop else f'<img src="data:image/png;base64,{b64(shot)}" style="display:block;width:{w}px;height:{ih:.0f}px"></div>'))


def page_xy(x, y, w, px, py):
    """Slide position of a point (px, py) of the 720x440 page inside browser(x, y, w)."""
    k = w / 720
    return x + px * k, y + 96 + py * k


def tree(x, y, items, fs=32, gap=62, attrs_fn=None, tid=None):
    """items: (text, depth, color). Returns html list; row i is centred at y + gap*(i+0.5)."""
    o = []
    for i, (t, d, c) in enumerate(items):
        at = attrs_fn(i) if attrs_fn else ""
        rid = f' id="{tid}{i}"' if tid else ""
        o.append(p(f"position:absolute;left:{x + d * 48}px;top:{y + i * gap}px;height:{gap}px;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:{gap}px;color:{c};white-space:nowrap", e(t), rid + at))
    return o


def chip(x, y, text, color, bg, fs=28, attrs="", mono=True):
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;line-height:1.5;color:{color};background:{bg};border-radius:10px;padding:2px 14px;white-space:nowrap", e(text), attrs)


def note(x, y, w, text, color=SUB, size=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color}", text, attrs)


def rows_table(x, y, widths, header, rows, fs=28, rh=78, hcolor=GRAY, attrs_fn=None, mono_cols=()):
    o = []
    cx = [x]
    for wd in widths[:-1]:
        cx.append(cx[-1] + wd)
    for j, hd in enumerate(header):
        o.append(label(cx[j] + 16, y, hd, hcolor, fs - 4, w=widths[j] - 24))
    o.append(f'<div style="position:absolute;left:{x}px;top:{y + 48}px;width:{sum(widths)}px;height:3px;background:{INK}"></div>')
    for i, r in enumerate(rows):
        at = attrs_fn(i) if attrs_fn else ""
        cells = []
        for j, c in enumerate(r):
            ff = MONO if j in mono_cols else SANS
            cells.append(f'<p style="width:{widths[j] - 24}px;flex:none;padding:0 12px;font-family:{ff};font-size:{fs}px;line-height:1.35;color:{INK}">{c}</p>')
        o.append(f'<div{at} style="position:absolute;left:{x}px;top:{y + 56 + i * rh}px;width:{sum(widths)}px;height:{rh}px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">{"".join(cells)}</div>')
    return o


def code_inline(s, color=INK, bg="#ECEAE4"):
    return f'<span style="font-family:{MONO};font-size:0.92em;color:{color};background:{bg};border-radius:6px;padding:0 8px">{e(s)}</span>'


def read_ex(rel):
    return open(os.path.join(EX, rel)).read().rstrip("\n").split("\n")


# =====================================================================
# cover
# =====================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:{BG};font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#8FB4F0;letter-spacing:2px">KANT AX/AI 엔지니어 트랙 · 보충 학습 자료</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:92px;font-weight:900;line-height:1.14;color:{BG}">링크와 이미지</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4;width:820px">눌러서 다른 페이지로 가고,<br>사진을 넣고, 메뉴로 페이지를 이어요</p>']
cov.append(browser(1040, 250, 760, "final-index", tid="cov-br"))
cov.append(shine(2, "cov-h1"))
W("cover", cov, "54에서 뼈대를, 55에서 글자 태그를 배웠어요. 오늘은 프로필 페이지에 링크와 사진을 넣어요. 링크를 누르면 다른 페이지로 가고, 같은 페이지 안의 다른 자리로도 가요. 끝에는 홈, 소개, 연락처 메뉴로 두 페이지를 이어서 오늘 과제인 프로필 페이지를 완성해요. 오른쪽이 오늘 만들 페이지예요." + REAL, ("intro", "들어가기"))
ORDER.append("toc")

# =====================================================================
# setup
# =====================================================================
o = [sec("setup")] + head("들어가기", "~/profile 폴더에 파일 둘과 폴더 둘을 더해요", INK)
TX = 120
items = [("profile/", 0, INK), ("index.html", 1, GRAY), ("about.html", 1, HREF), ("images/", 1, SRC), ("me.png", 2, SRC), ("blog/", 1, OR), ("first.html", 2, OR)]
o.append(f'<div style="position:absolute;left:96px;top:220px;width:760px;height:560px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px"></div>')
o += tree(TX + 30, 250, items, 36, 70, attrs_fn=lambda i: (fade(1) if i in (2,) else fade(2) if i in (3, 4) else fade(3) if i in (5, 6) else ""))
o.append(tag(TX + 30 + 48 + tw("index.html", 36) + 30, 250 + 70 * 1.5, "54, 55에서 만든 첫 페이지", GRAY, None, 26))
o.append(tag(TX + 30 + 48 + tw("about.html", 36) + 30, 250 + 70 * 2.5, "소개 페이지 (2파트)", HREF, 1, 26))
o.append(tag(TX + 30 + 96 + tw("me.png", 36) + 30, 250 + 70 * 4.5, "얼굴 그림 (3파트)", SRC, 2, 26))
o.append(tag(TX + 30 + 96 + tw("first.html", 36) + 30, 250 + 70 * 6.5, "../ 연습용 글 (2파트)", OR, 3, 26))
# right: how to make them in VS Code
RX = 960
o.append(label(RX, 230, "VS Code 탐색기에서 만들어요", INK, 32))
steps = [("새 파일", "about.html, blog/first.html"), ("새 폴더", "images, blog"), ("끌어 놓기", "그림 파일을 images 폴더에")]
for i, (k_, v_) in enumerate(steps):
    yy = 310 + i * 120
    o.append(f'<div{rise(4)}{DELAY(i * 80)} style="position:absolute;left:{RX}px;top:{yy}px;width:860px;height:96px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + p(f"width:56px;height:56px;flex:none;border-radius:50%;background:{INK};color:#FFFFFF;font-size:30px;font-weight:900;line-height:56px;text-align:center", str(i + 1))
             + p(f"width:170px;flex:none;font-size:32px;font-weight:700;color:{INK}", e(k_)) + p(f"font-family:{MONO};font-size:28px;color:{SUB}", e(v_)) + '</div>')
o.append(note(RX, 690, 860, "그림은 예제 폴더의 me.png를 받아 써도 되고, 내 사진이나 그림을 이름만 me.png로 바꿔 넣어도 돼요.", SUB, 26, fade(5)))
o.append(caption("Live Preview는 54처럼 켜 두고, 주소는 127.0.0.1:3000/index.html이에요.", 956, 6))
W("setup", o, "오늘은 54, 55에서 만든 profile 폴더에 이어서 만들어요. 소개 페이지 about.html, 그림을 담을 images 폴더와 그 안의 me.png, 그리고 ../를 연습할 blog 폴더와 first.html을 더해요. 모두 VS Code 왼쪽 탐색기의 새 파일, 새 폴더 버튼으로 만들어요. 그림 파일은 탐색기의 images 폴더 위로 끌어 놓으면 들어가요. 그림은 레포 56 폴더의 example/profile/images/me.png를 받아 써도 돼요. 이 그림은 실제 사람 사진이 아니라 덱을 위해 그린 얼굴이에요.")

# =====================================================================
# Part 1: why
# =====================================================================
o = [sec("why")] + head("1 · 왜 필요한가", "글자만 있는 페이지는 다른 곳으로 못 가고, 사진도 못 보여 줘요", K[0])
BW = 840
BY = 220
o.append(browser(96, BY, BW, "before", tid="why-b1"))
o.append(browser(1920 - 96 - BW, BY, BW, "final-index", tid="why-b2", attrs=rise(2)))
o.append(label(96, BY + bh(BW) + 22, "55까지: 주소는 글자뿐, 소개로 갈 길도, 사진도 없어요", GRAY, 28))
o.append(label(1920 - 96 - BW, BY + bh(BW) + 22, "오늘 끝: 메뉴, 사진, 누르면 가는 링크", HREF, 28, fade(3)))
_gx, _gy = page_xy(96, BY, BW, 4, 214)
o.append(ring(1, _gx, _gy, 190 * BW / 720, 26 * BW / 720, RED, 5))
o.append(caption("오늘 배울 a와 img 두 태그가 이 셋을 풀어요.", 956, 4))
W("why", o, "55까지 만든 페이지는 글자만 있어요. 연락처에 GitHub 주소를 적어도 그냥 글자라서 눌러도 아무 데도 가지 않아요. 소개 페이지를 따로 만들어도 거기로 갈 방법이 없고, 사진을 넣을 방법도 없어요. 오늘은 a 태그로 링크를, img 태그로 사진을 넣어요. 왼쪽은 55까지의 모습, 오른쪽은 오늘 끝 모습이에요." + REAL, ("p1", "왜 필요한가"))

# ---------- big picture ----------
o = [sec("big")] + head("1 · 왜 필요한가", "링크를 누르면 브라우저가 서버에 새 파일을 달라고 해요", K[0])
# three stations: folder (left), Live Preview server (middle), browser (right)
FX, SX, BX2, BWW = 96, 660, 1300, 524
o.append(f'<div style="position:absolute;left:{FX}px;top:250px;width:440px;height:420px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px"></div>')
o.append(label(FX + 30, 270, "내 컴퓨터의 profile 폴더", GRAY, 26))
o += tree(FX + 40, 320, [("index.html", 0, INK), ("about.html", 0, HREF), ("images/", 0, SRC), ("me.png", 1, SRC)], 34, 72, tid="bf")
o.append(f'<div id="srv" style="position:absolute;left:{SX}px;top:370px;width:360px;height:190px;background:{INK};border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">'
         + p("font-size:32px;font-weight:700;color:#FFFFFF", "Live Preview 서버") + p(f"font-family:{MONO};font-size:26px;color:#9FB7E6", "127.0.0.1:3000") + '</div>')
o.append(browser(BX2, 250, BWW, "min-index", tid="b-big"))
# request and answer paths
o.append(arrowline(BX2 - 24, 420, SX + 384, 430, HREF, 5, fade(1)))
o.append(label(SX + 384, 360, "about.html 주세요", HREF, 26, fade(1), mono=False))
o.append(arrowline(SX - 20, 465, FX + 464, 420, GRAY, 4, fade(2), dash="10 10"))
o.append(label(FX + 470, 300, "폴더에서 찾기", GRAY, 26, fade(2)))
o.append(arrowline(SX + 384, 510, BX2 - 24, 520, GR, 5, fade(3)))
o.append(label(SX + 392, 540, "about.html 내용", GR, 26, fade(3)))
o.append(cursor(1, *page_xy(BX2, 250, BWW, 40, 108)))
o.append(cursor_off(2))
o.append(note(BX2, 250 + bh(BWW) + 24, BWW, "이름 표시줄의 주소가 바뀌는 것이 새 파일을 받았다는 표시예요.", SUB, 26, fade(4)))
o.append(caption("31의 nginx와 같은 일을 VS Code의 Live Preview가 해요.", 956, 4))
W("big", o, "브라우저에서 링크를 누르면 브라우저가 서버에 그 파일을 달라고 해요. 서버는 내 컴퓨터의 profile 폴더에서 about.html을 찾아 내용을 돌려주고, 브라우저는 받은 내용으로 화면을 다시 그려요. 이때 주소창의 주소도 about.html로 바뀌어요. 31에서 nginx가 폴더 속 파일을 내준 것과 같은 일이에요. 오늘은 VS Code의 Live Preview가 127.0.0.1:3000에서 서버 노릇을 해요. 그래서 href에 적는 이름은 폴더 속 파일 이름과 맞아야 해요.")

# ---------- minimal ----------
o = [sec("min")] + head("1 · 왜 필요한가", "a 한 줄이면 눌러서 소개 페이지로 가요", K[0])
mi = read_ex_lines = None
MIN = ["<h1>김하늘</h1>", "<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>", '<p><a href="about.html">소개 보기</a></p>']
o.append(editor(96, 220, 820, MIN, "index.html (body 안)", 26, first=9))
o.append(box(1, 96 + 26 * 2.2 - 8, ey(220, 2) - 24, tw(MIN[2], 26) + 16, 48, HREF, 4))
o.append(tag(96, ey(220, 2) + 90, "더한 줄은 이것 하나예요", HREF, 1, 28, lead=False))
B1X, B1Y, B1W = 1000, 220, 820
o.append(browser(B1X, B1Y, B1W, "min-index", tid="b-min1"))
o.append(cursor(2, *page_xy(B1X, B1Y, B1W, 36, 107)))
o.append(browser(B1X, B1Y, B1W, "min-about", tid="b-min2", attrs=fade(3)))
o.append(cursor_off(3))
for i, (k_, v_) in enumerate([("저장", "Ctrl+S (Mac은 cmd+S)"), ("누르기", "파란 밑줄 글자 '소개 보기'"), ("확인", "주소가 /about.html로 바뀌어요.")]):
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:96px;top:{580 + i * 100}px;width:820px;height:80px;display:flex;flex-direction:row;align-items:center;gap:22px;border-bottom:2px solid {LINE}">'
             + p(f"width:48px;height:48px;flex:none;border-radius:50%;background:{HREF};color:#FFFFFF;font-size:26px;font-weight:900;line-height:48px;text-align:center", str(i + 1))
             + p(f"width:120px;flex:none;font-size:30px;font-weight:700;color:{INK}", k_) + p(f"font-size:28px;color:{SUB}", e(v_)) + '</div>')
o.append(caption("파란 밑줄 글자를 누르면 주소가 about.html로 바뀌고 소개 페이지가 나와요.", 956, 4))
W("min", o, "가장 짧은 링크예요. index.html의 body 안에 a 태그 한 줄을 더했어요. 저장하면 Live Preview 화면에 파란 밑줄 글자 '소개 보기'가 생겨요. 브라우저가 링크 글자를 파란색과 밑줄로 그려요. 누르면 주소가 127.0.0.1:3000/about.html로 바뀌고 소개 페이지가 나와요. 다음 파트에서 이 한 줄을 조각조각 읽어요. 줄 번호 9는 54의 뼈대에서 body가 시작하는 자리예요." + REAL)

# =====================================================================
# Part 2: links
# =====================================================================
o = [sec("a-parts")] + head("2 · 링크 걸기", "a는 여는 태그 안에 갈 곳(href)을 적어요", K[1])
FS = 54
L_ = '<a href="about.html">소개 보기</a>'
pieces = [("&lt;", C_PUN, None), ("a", C_TAG, "t-a"), (" ", ED_TX, None), ("href", C_ATTR, "t-href"), ("=", ED_TX, None), ('"about.html"', C_VAL, "t-val"),
          ("&gt;", C_PUN, None), ("소개 보기", ED_TX, "t-txt"), ("&lt;/", C_PUN, "t-close0"), ("a", C_TAG, "t-close"), ("&gt;", C_PUN, None)]
line = "".join(f'<span{(" id=" + chr(34) + i_ + chr(34)) if i_ else ""} style="color:{c}">{t}</span>' for t, c, i_ in pieces)
SX0, SY0, SW, SH = 96, 360, 1728, 170
o.append(strip(SX0, SY0, SW, SH, line, FS, tid="s-a"))
# measure columns: text widths in mono (Korean counts as 2 columns roughly)
def colw(s):
    return sum(2 if ord(ch) > 0x1100 else 1 for ch in s) * FS * 0.6
total = colw('<a href="about.html">') + 5 * FS * 1.0 + colw("</a>")
x0 = SX0 + (SW - colw('<a href="about.html">') - colw("</a>") - FS * 0.6 * 9) / 2
def at(s):
    return x0 + colw(s)
lab = [  # (x start, x end, text, color, above?, order)
    (at("<"), at("<a"), "태그 이름 a", C_TAG, True, 1),
    (at("<a "), at("<a href"), "속성 이름 href", HREF, False, 2),
    (at('<a href='), at('<a href="about.html"'), "속성 값: 갈 곳", HREF, True, 3),
    (at('<a href="about.html">'), at('<a href="about.html">') + FS * 0.6 * 9, "화면에 보이는 글자", INK, False, 4),
    (at('<a href="about.html">') + FS * 0.6 * 9, at('<a href="about.html">') + FS * 0.6 * 9 + colw("</a>"), "닫는 태그", GRAY, True, 5),
]
for (a_, b_, t_, c_, up, od) in lab:
    mx = (a_ + b_) / 2
    if up:
        o.append(svg(f'<line x1="{mx:.0f}" y1="{SY0 - 10}" x2="{mx:.0f}" y2="{SY0 - 70}" stroke="{c_}" stroke-width="3"/><line x1="{a_:.0f}" y1="{SY0 - 8}" x2="{b_:.0f}" y2="{SY0 - 8}" stroke="{c_}" stroke-width="5" stroke-linecap="round"/>', fade(od)))
        o.append(label(mx - 200, SY0 - 120, t_, c_ if c_ != INK else INK, 30, fade(od), w=400, align="center"))
    else:
        o.append(svg(f'<line x1="{mx:.0f}" y1="{SY0 + SH + 10}" x2="{mx:.0f}" y2="{SY0 + SH + 70}" stroke="{c_ if c_ != INK else GRAY}" stroke-width="3"/><line x1="{a_:.0f}" y1="{SY0 + SH + 8}" x2="{b_:.0f}" y2="{SY0 + SH + 8}" stroke="{c_ if c_ != INK else GRAY}" stroke-width="5" stroke-linecap="round"/>', fade(od)))
        o.append(label(mx - 200, SY0 + SH + 80, t_, c_ if c_ != INK else INK, 30, fade(od), w=400, align="center"))
o.append(p(f"position:absolute;left:96px;top:740px;width:1728px;font-size:32px;line-height:1.5;color:{INK}",
           f'속성은 여는 태그 안에 {code_inline("이름=" + chr(34) + "값" + chr(34))} 모양으로 붙는 설정이에요. 54의 {code_inline("charset=" + chr(34) + "UTF-8" + chr(34))}, {code_inline("lang=" + chr(34) + "ko" + chr(34))}도 속성이었어요.', rise(6)))
o.append(caption("a는 anchor(닻)의 첫 글자, href는 hypertext reference(가리키는 곳)예요.", 956, 7))
W("a-parts", o, "링크 한 줄을 조각으로 나눠 봐요. a는 태그 이름이에요. 여는 태그 안의 href는 속성 이름이고, 따옴표 안의 about.html이 속성 값, 곧 누르면 갈 곳이에요. 여는 태그와 닫는 태그 사이의 '소개 보기'가 화면에 보이는 글자예요. 속성은 여는 태그 안에 이름, 등호, 큰따옴표 값 모양으로 붙는 설정이에요. 54에서 쓴 meta의 charset, html의 lang도 속성이었어요. 등호 양옆에 띄어쓰기는 넣지 않아요. a는 anchor, href는 hypertext reference의 줄임말이에요.")

# ---------- whole address and file name ----------
o = [sec("addr")] + head("2 · 링크 걸기", "주소 전체를 적으면 다른 사이트, 파일 이름만 적으면 같은 폴더예요", K[1])
o.append(strip(96, 220, 1728, 110, hcode('<a href="https://github.com/">GitHub</a>'), 40, center=False))
o.append(label(96, 350, "주소 전체(절대 경로): https://로 시작해요. 어디서 눌러도 같은 곳으로 가요.", INK, 30))
o.append(strip(96, 470, 1728, 110, hcode('<a href="about.html">소개 보기</a>'), 40, center=False))
o.append(label(96, 600, "파일 이름만(상대 경로): 지금 페이지가 있는 폴더에서 찾아요.", INK, 30))
# address computation
AY = 700
o.append(label(96, AY, "지금 주소", GRAY, 26))
o.append(p(f"position:absolute;left:96px;top:{AY + 44}px;font-family:{MONO};font-size:40px;font-weight:700;color:{INK};white-space:nowrap",
           f'127.0.0.1:3000/<span id="fn" data-start="index.html" style="color:{HREF};background:{BLBG};border-radius:8px;padding:0 10px">about.html</span>'))
o.append(text(1, "fn", "about.html"))
o.append(label(820, AY, "about.html을 누르면", GRAY, 26, fade(1)))
o.append(arrowline(760, AY + 72, 1000, AY + 72, HREF, 4, fade(1)))
o.append(note(1030, AY + 40, 790, "마지막 / 뒤의 파일 이름만 about.html로 바뀌어요.", INK, 30, fade(1)))
o.append(caption("내 페이지끼리는 파일 이름, 다른 사이트는 주소 전체를 적어요.", 956, 2))
W("addr", o, "href에는 두 가지를 적을 수 있어요. https://로 시작하는 주소 전체는 절대 경로라고 해요. 어느 페이지에서 눌러도 같은 곳, 여기서는 GitHub으로 가요. 파일 이름만 적으면 상대 경로예요. 브라우저는 지금 주소에서 마지막 / 뒤의 파일 이름만 about.html로 바꿔서 서버에 달라고 해요. 그래서 내 페이지끼리는 파일 이름만 적어요. 나중에 폴더째 GitHub Pages 같은 곳에 올려도 링크가 그대로 맞아요. 01에서 배운 절대 경로와 상대 경로와 같은 생각이에요.")

# ---------- folder tree, ./ ----------
o = [sec("rel")] + head("2 · 링크 걸기", "index.html에서 출발해 폴더 안으로 들어가요", K[1])
T0X, T0Y, G = 150, 240, 84
items = [("profile/", 0, INK), ("index.html", 1, INK), ("about.html", 1, HREF), ("images/", 1, SRC), ("me.png", 2, SRC), ("blog/", 1, OR), ("first.html", 2, OR)]
o.append(f'<div style="position:absolute;left:96px;top:220px;width:660px;height:{len(items) * G + 50}px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px"></div>')
o += tree(T0X, T0Y, items, 36, G, tid="tr")
o.append(chip(T0X + 48 + tw("index.html", 36) + 24, T0Y + G * 1 + 14, "출발", "#FFFFFF", INK, 24, mono=False))
RX = 840
rows = [('"about.html"', HREF, "같은 폴더의 about.html", 1, 2), ('"./about.html"', HREF, "위와 같아요. ./는 지금 폴더", 2, 2),
        ('"images/me.png"', SRC, "images 폴더 안의 me.png", 3, 4), ('"blog/first.html"', OR, "blog 폴더 안의 first.html", 4, 6)]
for i, (v_, c_, d_, od, tgt) in enumerate(rows):
    yy = 250 + i * 150
    o.append(chip(RX, yy, v_, c_, "#FFFFFF", 34, rise(od) + f' id="rv{i}"'))
    o.append(label(RX, yy + 66, d_, INK, 28, rise(od)))
    ty = T0Y + G * (tgt + 0.5)
    tx = T0X + items[tgt][1] * 48 + tw(items[tgt][0], 36) + 20
    o.append(arrowline(RX - 16, yy + 30, tx + 10, ty, c_, 4, WIPE(od), curve=((RX + tx) / 2, (yy + 30 + ty) / 2 - 20)))
o.append(caption("폴더 이름 뒤에 /를 붙이고 파일 이름을 적어요. 01의 cd images와 같은 길이에요.", 956, 5))
W("rel", o, "상대 경로는 지금 페이지가 있는 자리에서 출발해요. index.html은 profile 폴더 바로 안에 있으니, 같은 폴더의 about.html은 이름만 적어요. 앞에 ./를 붙여도 같아요. 점 하나는 01에서 배운 것처럼 지금 폴더라는 뜻이에요. 폴더 안의 파일은 폴더 이름, 슬래시, 파일 이름 순서로 적어요. images/me.png는 images 폴더에 들어가서 me.png를 찾으라는 뜻이에요. Windows 탐색기는 경로를 역슬래시로 보여 주지만, HTML 주소에는 늘 / 슬래시를 써요.")

# ---------- ../ ----------
o = [sec("dotdot")] + head("2 · 링크 걸기", "blog 안에서는 ../로 한 칸 올라가서 찾아요", K[1])
T1X = T0X + 70
o.append(f'<div style="position:absolute;left:96px;top:220px;width:600px;height:{len(items) * G + 50}px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px"></div>')
o += tree(T1X, T0Y, items, 36, G)
o.append(chip(T1X + 96 + tw("first.html", 36) + 20, T0Y + G * 6 + 14, "출발", "#FFFFFF", INK, 24, mono=False))
# up arrow from first.html to profile, in a lane left of the tree
o.append(arrowline(T1X + 96 - 14, T0Y + G * 6.5, T1X - 14, T0Y + G * 0.5, OR, 5, WIPE(1), curve=(T1X - 110, T0Y + G * 3.5)))
o.append(label(108, T0Y + G * 3.1, "../", OR, 34, fade(1), mono=True))
LIN = [l[4:] if l.startswith("    ") else l for l in read_ex("profile/blog/first.html")[7:11]]
o.append(editor(760, 220, 1064, LIN, "blog/first.html", 25, first=8, tid="ed-dd"))
o.append(box(2, ex(760, 0, 25) + tw("<p><a href=", 25) - 4, ey(220, 0, 25) - 22, tw('"../index.html"', 25) + 8, 44, OR, 4))
o.append(box(3, ex(760, 0, 25) + tw("<img src=", 25) - 4, ey(220, 2, 25) - 22, tw('"../images/me.png"', 25) + 8, 44, SRC, 4))
o.append(browser(760, 520, 520, "final-first", tid="b-dd1", attrs=fade(4)))
o.append(browser(1304, 520, 520, "final-first-home", tid="b-dd2", attrs=fade(5)))
o.append(label(1300, 520 + bh(520) + 14, "홈으로를 누른 뒤", GRAY, 24, fade(5)))
o.append(caption("../ 하나가 한 칸 위 폴더예요. 01의 cd ..과 같아요.", 956, 5))
W("dotdot", o, "blog/first.html은 blog 폴더 안에 있어요. 여기서 about.html이라고만 적으면 blog 폴더 안에서 찾아서 없다고 나와요. 한 칸 위 profile 폴더로 올라가야 해요. 점 두 개와 슬래시, ../가 한 칸 위 폴더예요. 01의 cd ..과 같아요. 그래서 홈으로 가는 링크는 ../index.html, 그림은 ../images/me.png로 적어요. img의 src도 href와 같은 규칙으로 찾아요. 아래 왼쪽은 first.html 화면이고, 오른쪽은 홈으로를 누른 뒤 index.html로 돌아온 화면이에요." + REAL)

# ---------- target _blank ----------
o = [sec("blank")] + head("2 · 링크 걸기", 'target="_blank"를 붙이면 새 탭에서 열려요', K[1])
o.append(strip(96, 220, 1728, 120, hcode('<a href="https://github.com/" target="_blank">GitHub</a>', {'target="_blank"': f"background:#3A3A20;border-radius:8px"}), 40, center=False).replace('target</span>', 'target</span>'))


def tabs(x, y, names, active, tid=None, attrs=""):
    idt = f' id="{tid}"' if tid else ""
    o_ = [f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:760px;height:66px;background:#DFE3EA;border-radius:14px 14px 0 0;display:flex;flex-direction:row;align-items:flex-end;gap:6px;padding-left:16px">']
    for i, n in enumerate(names):
        on = i == active
        o_.append(p(f"height:52px;width:230px;padding:0 20px;border-radius:12px 12px 0 0;background:{'#FFFFFF' if on else 'transparent'};font-size:24px;line-height:52px;color:{INK if on else GRAY};white-space:nowrap;overflow:hidden", e(n)))
    o_.append('</div>')
    o_.append(f'<div{attrs} style="position:absolute;left:{x}px;top:{y + 66}px;width:760px;height:200px;background:#FFFFFF;border:1px solid #D5D8DE;border-top:none;border-radius:0 0 14px 14px"></div>')
    return "".join(o_)


LX, RX = 96, 1064
o.append(label(LX, 400, 'target 없이', GRAY, 30))
o.append(tabs(LX, 450, ["김하늘의 프로필"], 0, "tb1"))
o.append(tabs(LX, 450, ["GitHub"], 0, "tb1b", fade(1)))
o.append(label(LX, 740, "지금 탭이 GitHub으로 바뀌어요. 내 페이지는 뒤로 가기로 돌아와요.", INK, 26, fade(1), w=760))
o.append(label(RX, 400, 'target="_blank"', IDC, 30, mono=True))
o.append(tabs(RX, 450, ["김하늘의 프로필"], 0, "tb2"))
o.append(tabs(RX, 450, ["김하늘의 프로필", "GitHub"], 1, "tb2b", fade(2)))
o.append(label(RX, 740, "탭이 하나 더 생겨요. 내 페이지 탭은 그대로 남아요.", INK, 26, fade(2), w=760))
o.append(caption("다른 사이트로 가는 링크에만 붙여요. 내 페이지끼리는 지금 탭에서 열어요.", 956, 3))
W("blank", o, "target 속성은 링크를 어디에서 열지 정해요. 값 _blank는 새 빈 탭이라는 뜻이에요. 앞의 밑줄까지 정확히 적어요. target이 없으면 지금 탭이 GitHub 페이지로 바뀌고, 내 페이지로는 뒤로 가기로 돌아와야 해요. _blank를 붙이면 새 탭이 열리고 내 페이지 탭은 그대로 남아요. 보통 다른 사이트로 가는 링크에 붙여요. 내 페이지끼리 오가는 메뉴에 붙이면 누를 때마다 탭이 늘어나서 불편해요. 탭 그림은 이해를 돕는 그림이에요.")

# ---------- mailto tel ----------
o = [sec("mailto")] + head("2 · 링크 걸기", "mailto:는 메일 쓰기, tel:은 전화 걸기로 이어져요", K[1])
o.append(strip(96, 220, 1728, 110, hcode('<a href="mailto:haneul@example.com">haneul@example.com</a>', {"mailto:": "text-decoration:underline;text-decoration-thickness:4px"}), 38, center=False))
o.append(strip(96, 360, 1728, 110, hcode('<a href="tel:02-123-4567">02-123-4567</a>', {"tel:": "text-decoration:underline;text-decoration-thickness:4px"}), 38, center=False))
# drawn results
CY = 540
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:{CY}px;width:840px;height:340px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px;padding:30px 36px;box-sizing:border-box">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY}", "누르면: 컴퓨터의 메일 앱이 새 편지를 열어요")
         + f'<div style="margin-top:26px;display:flex;flex-direction:column;gap:18px">'
         + f'<p style="font-size:28px;color:{INK};border-bottom:2px solid {LINE};padding-bottom:12px">받는 사람 <span style="font-family:{MONO};color:{HREF};margin-left:20px">haneul@example.com</span></p>'
         + f'<p style="font-size:28px;color:{GRAY};border-bottom:2px solid {LINE};padding-bottom:12px">제목</p>'
         + f'<p style="font-size:28px;color:{GRAY}">내용</p></div></div>')
o.append(f'<div{rise(2)} style="position:absolute;left:984px;top:{CY}px;width:840px;height:340px;background:#FFFFFF;border:2px solid {LINE};border-radius:18px;padding:30px 36px;box-sizing:border-box">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY}", "누르면: 휴대폰은 전화 거는 화면을 열어요")
         + p(f"margin-top:60px;font-family:{MONO};font-size:56px;font-weight:700;color:{INK};text-align:center", "02-123-4567")
         + p(f"margin-top:30px;font-size:26px;color:{SUB};text-align:center", "컴퓨터에서는 전화 앱이 있을 때만 열려요") + '</div>')
o.append(caption("주소 칸에 http 대신 mailto:, tel:을 붙여요. 쌍점 뒤에 메일 주소나 번호를 바로 이어 적어요.", 956, 3))
W("mailto", o, "href에는 웹 주소 말고 다른 것도 적을 수 있어요. mailto: 뒤에 메일 주소를 적으면 누를 때 컴퓨터에 설정된 메일 앱이 받는 사람이 채워진 새 편지를 열어요. tel: 뒤에 번호를 적으면 휴대폰에서 누를 때 전화 거는 화면이 열려요. 쌍점 뒤에 띄어쓰기 없이 바로 이어 적어요. 메일 앱이나 전화 앱이 없는 컴퓨터에서는 눌러도 아무 일이 없을 수 있어요. 그래서 링크 글자에도 주소나 번호를 그대로 보여 주면 좋아요. 아래 두 칸은 열리는 화면을 간단히 그린 그림이에요. 02-123-4567은 지어낸 번호예요.")

# =====================================================================
# Part 3: images
# =====================================================================
o = [sec("img")] + head("3 · 이미지 넣기", "img는 src의 그림을 그 자리에 그려요. 닫는 태그가 없어요", K[2])
IMGL = '<img src="images/me.png" alt="김하늘 얼굴 그림" />'
o.append(strip(96, 220, 1728, 120, hcode(IMGL), 40, tid="s-img"))
FS2 = 40
x0 = 96 + (1728 - (len('<img src="images/me.png" alt="') + 7 * 2 + len('" />')) * FS2 * 0.6) / 2
def cx_(s):
    return x0 + sum(2 if ord(ch) > 0x1100 else 1 for ch in s) * FS2 * 0.6
items_ = [(cx_('<img '), cx_('<img src="images/me.png"'), "src: 그릴 그림 파일 (경로는 href와 같은 규칙)", SRC, 1),
          (cx_('<img src="images/me.png" '), cx_('<img src="images/me.png" alt="김하늘 얼굴 그림"'), "alt: 그림을 설명하는 글", OR, 2),
          (cx_('<img src="images/me.png" alt="김하늘 얼굴 그림" '), cx_(IMGL), "/>: Prettier가 붙인 끝, 없어도 같아요", GRAY, 3)]
for i, (a_, b_, t_, c_, od) in enumerate(items_):
    o.append(svg(f'<line x1="{a_:.0f}" y1="352" x2="{b_:.0f}" y2="352" stroke="{c_}" stroke-width="5" stroke-linecap="round"/>', fade(od)))
o.append(label(96, 400, "src: 그릴 그림 파일. 경로는 href와 같은 규칙이에요.", SRC, 30, fade(1)))
o.append(label(96, 460, "alt: 그림을 설명하는 글. 다음 장에서 봐요.", OR, 30, fade(2)))
o.append(label(96, 520, "<span>" + e("/>: Prettier가 붙인 끝이에요. 없어도 같아요.") + "</span>", GRAY, 30, fade(3)))
o.append(browser(1104, 400, 720, "img-nat", tid="b-img"))
o.append(note(96, 640, 900, "a처럼 감싸는 글자가 없어서 닫는 태그 &lt;/img&gt;를 쓰지 않아요. 54의 meta, 55의 br, hr과 같은 빈 태그예요.", INK, 30, rise(4)))
o.append(caption("width를 안 적으면 그림 파일의 원래 크기(400 × 400)로 그려요.", 956, 5))
W("img", o, "img는 image의 줄임말이에요. src 속성에 적은 그림 파일을 그 자리에 그려요. src는 source, 곧 그림이 있는 곳이에요. 경로는 a의 href와 같은 규칙이라 index.html에서는 images/me.png예요. a처럼 사이에 감쌀 글자가 없어서 닫는 태그를 쓰지 않아요. 54의 meta, 55의 br, hr과 같은 빈 태그예요. 끝의 슬래시는 Prettier가 붙인 모양이고 없어도 같아요. 크기를 정하지 않으면 그림 파일의 원래 크기로 그려요. me.png는 가로세로 400픽셀이라 화면에 크게 나왔어요." + REAL, ("p3", "이미지 넣기"))

# ---------- alt ----------
o = [sec("alt")] + head("3 · 이미지 넣기", "alt는 그림이 안 보일 때 그 자리를 채우는 글이에요", K[2])
o.append(label(96, 220, 'alt="김하늘 얼굴 그림"이 있을 때', OR, 30, mono=False))
CRA = (0, 200)
o.append(browser(96, 270, 820, "err-broken", tid="b-alt1", crop=CRA))
o.append(label(1004, 220, "alt가 없을 때", GRAY, 30))
o.append(browser(1004, 270, 820, "err-noalt", tid="b-alt2", crop=CRA))
p1 = page_xy(96, 270, 820, 4, 97)
o.append(ring(1, p1[0] - 14, p1[1] - 26, 190, 52, OR, 5))
p2 = page_xy(1004, 270, 820, 8, 96)
o.append(ring(2, p2[0] - 18, p2[1] - 26, 52, 52, GRAY, 5))
o.append(note(96, 270 + bh(820, CRA) + 24, 820, "못 찾은 그림 자리에 alt 글이 나와요.", INK, 28, fade(1)))
o.append(note(1004, 270 + bh(820, CRA) + 24, 820, "작은 표시만 남아요. 오류는 나지 않아요.", INK, 28, fade(2)))
o.append(note(96, 720, 1728, "화면 낭독기(페이지 글을 소리로 읽어 주는 프로그램)도 그림 자리에서 alt 글을 읽어요.", SUB, 28, fade(3)))
o.append(caption("alt에는 그림에 무엇이 보이는지 짧게 적어요. 예: 김하늘 얼굴 그림, 카페라테 한 잔", 956, 4))
W("alt", o, "alt는 alternative, 곧 대신하는 글이에요. 두 화면 모두 src를 일부러 틀리게 적어서 그림 파일을 못 찾게 했어요. 왼쪽처럼 alt가 있으면 깨진 그림 표시 옆에 그 글이 나와서 무엇이 있던 자리인지 알 수 있어요. 눈이 불편해 화면 낭독기로 페이지를 듣는 사람에게도 이 글을 읽어 줘요. 오른쪽처럼 alt를 빼도 오류는 나지 않아요. 그래서 빠뜨리기 쉬워요. 59에서 쓰는 W3C 검사기는 alt가 빠진 img를 알려 줘요. alt에는 '사진', '이미지' 같은 말보다 무엇이 보이는지를 적어요." + REAL)

# ---------- width height ----------
o = [sec("width")] + head("3 · 이미지 넣기", "width만 적으면 비율을 지켜 줄이고, 둘 다 적으면 찌그러질 수 있어요", K[2])
cols = [("img-nat", "width 없음", "원래 크기 400 × 400"), ("img-w", 'width="200"', "200 × 200, 비율 그대로"), ("img-wh", 'width="200" height="100"', "200 × 100, 납작해요")]
for i, (s_, h_, d_) in enumerate(cols):
    xx = 96 + i * 588
    o.append(label(xx, 220, h_, SRC if i else GRAY, 28, (fade(i) if i else ""), mono=True))
    o.append(browser(xx, 270, 552, s_, attrs=(fade(i) if i else "")))
    o.append(label(xx, 270 + bh(552) + 18, d_, RED if i == 2 else INK, 28, (fade(i) if i else "")))
o.append(note(96, 820, 1728, "숫자는 화면의 점(픽셀) 수예요. 단위 px는 적지 않아요. 프로필 사진은 width만 적어요.", INK, 30, rise(3)))
o.append(caption('<span style="font-family:' + MONO + '">&lt;img src="images/me.png" alt="김하늘 얼굴 그림" width="200" /&gt;</span>', 956, 4))
W("width", o, "width와 height 속성으로 그림 크기를 정해요. 숫자는 화면의 점, 픽셀 수이고 px 같은 단위는 붙이지 않아요. width만 적으면 브라우저가 높이를 원래 비율에 맞춰 계산해서 200 × 200으로 그려요. width와 height를 둘 다 적으면 적은 대로 늘리거나 줄여서, 비율이 다르면 오른쪽처럼 찌그러져요. 그래서 보통은 width 하나만 적어요. 크기를 더 자세히 다루는 방법은 CSS에서 배워요." + REAL)

# ---------- figure ----------
o = [sec("figure")] + head("3 · 이미지 넣기", "figure는 그림과 설명(figcaption)을 한 묶음으로 둬요", K[2])
FIG = ["<figure>", '  <img src="images/me.png" alt="김하늘 얼굴 그림" width="200" />', "  <figcaption>직접 그린 제 얼굴이에요</figcaption>", "</figure>", "<p>figure 밖의 글이에요.</p>"]
o.append(editor(96, 220, 980, FIG, "fig.html (body 안)", 24, tid="ed-fig"))
o.append(browser(1124, 220, 700, "img-fig", tid="b-fig"))
o.append(box(1, ex(96, 0, 24) - 8, ey(220, 0, 24) - 20, tw(FIG[1], 24) + 16, ey(220, 3, 24) - ey(220, 0, 24) + 40, PUR, 4))
o.append(label(96, 520, "보라 상자: figure가 묶는 범위", PUR, 28, fade(1)))
cp = page_xy(1124, 220, 700, 48, 220)
o.append(ring(2, cp[0] - 14, cp[1] - 22, 200, 40, OR, 5))
o.append(note(96, 600, 980, "figcaption은 figure 안에 하나만 두고, 그림 바로 위나 아래에 적어요.", INK, 30, fade(2)))
o.append(note(96, 690, 980, "브라우저는 figure를 양옆이 조금 들어간 칸으로 그려요. 그림과 설명이 함께 들여 써진 것을 볼 수 있어요.", SUB, 28, fade(3)))
o.append(caption("그림에 설명이 붙을 때만 figure를 써요. 그림만 있을 때는 img 하나면 돼요.", 956, 4))
W("figure", o, "figure는 그림과 그 설명을 한 묶음으로 두는 태그예요. 설명 글은 figcaption에 적어요. figure caption, 그림 설명이라는 뜻이에요. 브라우저는 figure를 양옆이 조금 들어간 칸으로 그려서 그림과 설명이 함께 들여 써져 보여요. 밖의 p는 들여 써지지 않은 것과 비교해 봐요. 그림에 설명을 붙일 때만 figure를 쓰고, 그림만 있을 때는 img 하나로 충분해요." + REAL)

# =====================================================================
# Part 4: menus
# =====================================================================
o = [sec("idjump")] + head("4 · 메뉴 만들기", 'id로 이름을 붙이고 href="#이름"으로 그 자리로 가요', K[3])
o.append(strip(96, 220, 1728, 100, hcode('<h2 id="contact">연락처</h2>'), 38, center=False))
o.append(label(1180, 248, "갈 자리에 이름 붙이기", IDC, 28))
o.append(strip(96, 340, 1728, 100, hcode('<a href="#contact">연락처로</a>'), 38, center=False))
o.append(label(1180, 368, "#이름으로 그 자리 부르기", IDC, 28))
B1X, B1Y, B1W = 96, 480, 760
CR1, CR2 = (0, 220), (130, 220)
o.append(browser(B1X, B1Y, B1W, "final-index", tid="b-id1", crop=CR1))
o.append(browser(1064, B1Y, B1W, "final-contact", tid="b-id2", url_id="u-id2", attrs=fade(1), crop=CR2))
o.append(arrowline(B1X + B1W + 20, B1Y + 200, 1044, B1Y + 200, IDC, 5, fade(1)))
o.append(spot(2, 1064 + 330, B1Y + 50, 400, 44, pad=8))
o.append(spot_off(3))
o.append(note(1064, B1Y + bh(B1W, CR2) + 14, B1W, "주소 끝에 #contact가 붙고, 연락처가 보이는 곳까지 내려가요.", INK, 26, fade(1)))
o.append(caption("id 이름은 한 페이지에 하나만 써요. 띄어쓰기 없이 영어 소문자로 지어요.", 956, 3))
W("idjump", o, "긴 페이지에서 원하는 자리로 바로 가는 방법이에요. 먼저 갈 자리의 태그에 id 속성으로 이름을 붙여요. 여기서는 연락처 제목 h2에 contact라는 이름을 붙였어요. 링크의 href에는 샵 기호 뒤에 그 이름을 적어요. 누르면 주소 끝에 #contact가 붙고, 브라우저가 그 제목이 보이는 곳까지 내려가요. 페이지가 짧아 더 내려갈 곳이 없으면 맨 아래까지만 내려가요. 이 화면도 그래서 연락처 제목이 맨 위가 아니라 가운데쯤에 있어요. id 이름은 한 페이지에서 한 번만 쓰고, 띄어쓰기 없이 짓는 게 안전해요." + REAL, ("p4", "메뉴 만들기"))

# ---------- same menu on two pages ----------
o = [sec("menu")] + head("4 · 메뉴 만들기", "같은 메뉴를 두 페이지 맨 위에 복사해 두면 서로 오가요", K[3])
MENU = read_ex("profile/index.html")[7:11]
MENU = [l[4:] for l in MENU]
o.append(editor(96, 210, 1000, MENU, "index.html과 about.html (body 맨 위)", 26, tid="ed-menu", first=8))
o.append(note(1140, 230, 690, "Prettier가 저장할 때 80칸에 맞춰 줄을 다시 묶어요. 줄이 달라도 화면은 같아요.", SUB, 26))
o.append(browser(96, 490, 840, "final-index", tid="b-m1", crop=(0, 200)))
o.append(browser(984, 490, 840, "final-about", tid="b-m2", crop=(0, 200)))
c1 = page_xy(96, 490, 840, 38, 17)
o.append(cursor(1, *c1))
c2 = page_xy(984, 490, 840, 12, 17)
o.append(cursor(2, *c2))
o.append(cursor_off(3))
o.append(spot(3, 96, 490 + 96, 840, 50, pad=4, dim=0.5))
o.append(spot(4, 984, 490 + 96, 840, 50, pad=4, dim=0.5))
o.append(spot_off(5))
o.append(caption("메뉴 줄은 두 파일에 똑같이 적어요. 어느 페이지에서 눌러도 같은 곳으로 가요.", 956, 5))
W("menu", o, "여러 페이지를 잇는 메뉴는 링크 몇 개를 한 줄에 둔 거예요. 홈은 index.html, 소개는 about.html, 연락처는 index.html#contact로 가요. 이 p 한 줄을 index.html과 about.html 맨 위에 똑같이 복사해 둬요. 그러면 어느 페이지에서든 다른 페이지로 갈 수 있어요. 구분 글자 |는 화면에 보이는 그냥 글자예요. Prettier는 저장할 때 한 줄이 80칸을 넘지 않게 줄을 다시 묶어요. 줄바꿈 자리가 달라도 화면은 같아요. 57에서 이 메뉴를 목록 태그로, 59에서 nav 태그로 감싸요." + REAL)

# ---------- index.html#contact ----------
o = [sec("combo")] + head("4 · 메뉴 만들기", "index.html#contact는 파일과 그 안의 자리를 한 번에 적어요", K[3])
o.append(p(f"position:absolute;left:96px;top:250px;width:1728px;text-align:center;font-family:{MONO};font-size:72px;font-weight:700;white-space:nowrap",
           f'<span{MARK(1)} style="color:{HREF};background:{BLBG};border-radius:10px;padding:0 12px">index.html</span><span{MARK(2)} style="color:{IDC};background:{ORBG};border-radius:10px;padding:0 12px">#contact</span>'))
o.append(label(560, 360, "어느 파일", HREF, 30, fade(1)))
o.append(label(1180, 360, "그 파일의 어느 자리", IDC, 30, fade(2)))
o.append(browser(96, 470, 820, "final-about", tid="b-c1", crop=(0, 210)))
o.append(browser(1004, 470, 820, "final-about-click", tid="b-c2", attrs=fade(4), crop=(130, 210)))
cc = page_xy(96, 470, 820, 83, 17)
o.append(cursor(3, *cc))
o.append(cursor_off(4))
o.append(arrowline(930, 470 + 200, 990, 470 + 200, IDC, 5, fade(4)))
o.append(caption("about.html에서 #contact만 적으면 about.html 안에서 찾아요. 그래서 파일 이름을 앞에 붙여요.", 956, 5))
W("combo", o, "메뉴의 연락처 링크는 index.html#contact예요. 앞부분은 어느 파일, 샵 뒤는 그 파일의 어느 자리예요. about.html에서 이 링크를 누르면 index.html을 받아 와서 연락처 자리까지 내려가요. 만약 #contact만 적으면 브라우저는 지금 페이지인 about.html 안에서 contact를 찾아요. about.html에는 그런 id가 없으니 움직이지 않아요. 그래서 두 페이지에 같이 두는 메뉴에는 파일 이름을 앞에 붙여요." + REAL)

# ---------- compare with 01, 31 ----------
o = [sec("vs")] + head("4 · 메뉴 만들기", "경로는 01의 터미널, 31의 nginx와 같은 규칙이에요", K[3])
hdr = ["하는 일", "01 터미널", "31 nginx", "56 HTML"]
rws = [["같은 폴더의 파일", code_inline("cat about.html"), code_inline("curl localhost/about.html"), code_inline('href="about.html"')],
       ["폴더 안으로", code_inline("cd images"), code_inline("/images/me.png"), code_inline('src="images/me.png"')],
       ["한 칸 위로", code_inline("cd .."), "(주소에서는 쓰지 않았어요)", code_inline('href="../index.html"')],
       ["지금 폴더", code_inline("./"), "", code_inline('href="./about.html"')],
       ["없는 파일", code_inline("No such file or directory"), code_inline("404 Not Found"), "File not found 페이지 (Live Preview)"]]
o += rows_table(96, 230, [280, 480, 470, 498], hdr, rws, 26, 96, attrs_fn=lambda i: rise(1 + i // 2))
o.append(caption("주소의 / 뒤는 서버 폴더 속 파일 이름이에요. 그래서 대소문자와 띄어쓰기까지 맞아야 해요.", 956, 4))
W("vs", o, "오늘 배운 경로는 처음 보는 규칙이 아니에요. 01의 터미널에서 cd images로 폴더에 들어가고 cd ..으로 한 칸 올라간 것과 같아요. 31에서 curl로 nginx에 주소를 보낼 때도 주소의 슬래시 뒤가 폴더 속 파일 이름이었어요. 없는 파일을 달라고 하면 터미널은 No such file or directory, nginx는 404 Not Found를 돌려줬어요. Live Preview는 File not found 페이지를 보여 줘요. 다음 파트에서 볼 오류 대부분이 이 이름이 안 맞아서 생겨요.")

# =====================================================================
# Part 5: errors
# =====================================================================
o = [sec("e-folder")] + head("5 · 오류와 함정", "그림이 깨졌어요: 폴더 이름이 images가 아니라 img예요", K[4])
o.append(strip(96, 220, 1728, 100, hcode('<img src="img/me.png" alt="김하늘 얼굴 그림" width="200" />', {"img/": f"color:#F28B82;text-decoration:underline;text-decoration-thickness:3px"}), 36, center=False))
CRF = (0, 170)
EH = bh(1000, CRF)
o.append(browser(96, 360, 1000, "err-broken", tid="b-ef", crop=CRF))
con = INFO["err-broken"]["logs"]
CX0 = 1136
o.append(f'<div id="console" style="position:absolute;left:{CX0}px;top:360px;width:688px;height:{EH:.0f}px;background:#FFFFFF;border:1px solid #D5D8DE;border-radius:14px;overflow:hidden">'
         + f'<div style="height:48px;background:#F1F3F4;border-bottom:1px solid #D5D8DE;display:flex;align-items:center;padding:0 20px;gap:30px">'
         + p(f"font-size:20px;color:{GRAY}", "Elements") + p(f"font-size:20px;color:{INK};font-weight:700;border-bottom:3px solid #1A73E8;line-height:44px", "Console") + '</div>'
         + f'<div style="background:#FCEBEB;border-bottom:1px solid #F5C6C6;padding:16px 20px">'
         + p(f"font-family:{MONO};font-size:19px;line-height:1.5;color:#C5221F", e("Failed to load resource: the server responded with a status of 404 (Not Found)"))
         + p(f"font-family:{MONO};font-size:20px;line-height:1.5;color:{GRAY};margin-top:6px", e("127.0.0.1:3000/img/me.png")) + '</div></div>')
o.append(label(CX0, 360 + EH + 14, "F12(Mac cmd+option+I) 개발자 도구의 Console 칸", GRAY, 24))
o.append(ring(1, CX0 + 6, 360 + 48 + 16 + 57 + 20, 340, 42, RED, 5))
o.append(note(96, 360 + EH + 70, 1728, f'고치기: 탐색기의 폴더 이름과 같게 {code_inline("images/me.png")}로 적어요.', INK, 30, rise(2)))
o.append(caption("콘솔 둘째 줄의 주소가 브라우저가 찾은 곳이에요. 탐색기의 폴더와 견줘 봐요.", 956, 3))
W("e-folder", o, "그림 자리에 깨진 표시와 alt 글만 나오면 브라우저가 그림 파일을 못 찾은 거예요. 화면에는 오류 글이 없어서, F12를 눌러 개발자 도구의 Console 칸을 봐요. 맥은 cmd, option, I예요. 'Failed to load resource: the server responded with a status of 404 (Not Found)'는 서버가 그런 파일이 없다고 답했다는 뜻이에요. 아래 줄의 주소가 브라우저가 찾은 곳이에요. img/me.png를 찾았는데 실제 폴더는 images예요. src를 images/me.png로 고쳐요. 콘솔 칸은 실제 Chromium이 남긴 메시지를 옮겨 그렸어요." + REAL, ("p5", "오류와 함정"))

# ---------- 404 ----------
o = [sec("e-404")] + head("5 · 오류와 함정", "링크를 눌렀더니 File not found: 파일 이름 오타예요", K[4])
o.append(strip(96, 220, 1728, 100, hcode('<p><a href="abuot.html">소개 보기</a></p>', {"abuot": "color:#F28B82;text-decoration:underline;text-decoration-thickness:3px"}), 36, center=False))
o.append(browser(96, 360, 1000, "err-404", tid="b-404", crop=(0, 190)))
o.append(shake(1, "b-404"))
pp = page_xy(96, 360, 1000, 0, 48)
o.append(underline(2, pp[0] + 80, pp[0] + 780, pp[1] + 6, RED, 5))
o.append(note(1140, 380, 684, "Live Preview가 보여 주는 페이지예요. 따옴표 안 경로를 끝까지 읽으면 abuot.html을 찾았다는 걸 알 수 있어요.", INK, 28, fade(2)))
o.append(note(1140, 600, 684, f'고치기: href를 {code_inline("about.html")}로 고쳐요. 파일 이름은 탐색기에서 복사해 붙이면 오타가 없어요.', INK, 28, rise(3)))
o.append(caption("주소창의 주소와 폴더 속 파일 이름을 한 글자씩 견줘 봐요.", 956, 4))
W("e-404", o, "링크를 눌렀는데 File not found가 나오면 서버가 그 이름의 파일을 못 찾은 거예요. Live Preview가 보여 주는 페이지예요. 'The file ... cannot be found'의 따옴표 안이 서버가 찾은 경로예요. 끝을 보면 about이 아니라 abuot예요. href의 오타를 고쳐요. 파일 이름은 VS Code 탐색기에서 파일을 오른쪽 클릭해 이름을 복사해 붙이면 오타가 안 생겨요. 페이지 글은 Live Preview 0.4.20의 코드에 적힌 문구 그대로예요. 리눅스에서 띄워서 폴더 경로가 /Users/haneul/profile로 나왔어요." + REAL)

# ---------- case ----------
o = [sec("e-case")] + head("5 · 오류와 함정", "Me.png와 me.png는 다른 이름이에요", K[4])
o.append(strip(96, 220, 1728, 100, hcode('<img src="images/Me.png" alt="김하늘 얼굴 그림" width="200" />', {"Me": "color:#F28B82;text-decoration:underline;text-decoration-thickness:3px"}), 36, center=False))
CRC = (0, 200)
o.append(browser(96, 360, 720, "err-case", tid="b-case", crop=CRC))
o.append(label(96, 360 + bh(720, CRC) + 14, "리눅스 서버에서 연 화면", GRAY, 24))
RX = 900
rws = [["Windows, Mac 내 컴퓨터", "보일 수 있어요", "대소문자를 안 가려요"], ["리눅스 서버, GitHub Pages", "깨져요", "대소문자를 가려요"]]
o += rows_table(RX, 380, [370, 200, 354], ["어디서 여나", "Me.png", "까닭"], rws, 24, 100, attrs_fn=lambda i: rise(1 + i))
o.append(note(RX, 650, 944, "내 컴퓨터에서 잘 보이다가 올린 뒤에 깨지는 오류라 찾기 어려워요.", INK, 28, fade(2)))
o.append(note(96, 360 + bh(720, CRC) + 80, 1728, "약속: 파일 이름과 폴더 이름은 모두 영어 소문자로 짓고, src에도 똑같이 적어요.", INK, 30, rise(3)))
o.append(caption("탐색기에 me.png로 보이면 src도 me.png예요.", 956, 4))
W("e-case", o, "파일 이름의 대문자와 소문자는 다른 글자예요. Windows와 Mac은 보통 폴더가 대소문자를 가리지 않아서, 내 컴퓨터의 Live Preview에서는 Me.png라고 적어도 me.png가 보일 수 있어요. 그런데 리눅스 서버나 GitHub Pages에 올리면 대소문자를 가려서 깨져요. 왼쪽은 리눅스에서 연 화면이에요. 내 컴퓨터에서는 멀쩡하다가 올린 뒤에야 보여서 찾기 어려워요. 그래서 처음부터 파일과 폴더 이름을 모두 영어 소문자로 짓는 약속을 해요." + REAL)

# ---------- space ----------
o = [sec("e-space")] + head("5 · 오류와 함정", "띄어 쓴 파일 이름은 주소에서 %20이 돼요", K[4])
o.append(strip(96, 220, 1728, 100, hcode('<img src="images/my photo.png" alt="김하늘 얼굴 그림" width="200" />', {"my photo": "background:#3A3A20;border-radius:6px"}), 36, center=False))
CRS = (0, 240)
o.append(browser(96, 360, 720, "err-space", tid="b-sp1", crop=CRS))
o.append(label(96, 360 + bh(720, CRS) + 14, "그림은 나와요", GR, 26))
o.append(browser(1104, 360, 720, "err-space-open", tid="b-sp2", attrs=fade(1), crop=CRS))
o.append(label(1104, 360 + bh(720, CRS) + 14, "사진 크게 보기를 누른 주소", GRAY, 24, fade(1)))
o.append(zoom(2, 1104 + 16, 360 + 44, 520, 52))
o.append(zoom_off(3))
o.append(arrowline(836, 560, 1084, 560, GRAY, 4, fade(1)))
o.append(note(96, 360 + bh(720, CRS) + 80, 1728, f'띄어쓰기는 주소에서 %20으로 바뀌고, 터미널에서는 따옴표로 감싸야 해요. 이름에는 띄어쓰기 대신 {code_inline("-")}를 써요: {code_inline("my-photo.png")}', INK, 30, rise(4)))
o.append(caption("오류는 아니지만 주소와 명령이 길고 헷갈려져요.", 956, 5))
W("e-space", o, "파일 이름에 띄어쓰기가 있어도 브라우저는 그림을 찾아 줘요. 왼쪽처럼 그림이 나와요. 그런데 그 그림을 열어 보면 주소에 띄어쓰기 대신 %20이 들어가요. 주소에는 띄어쓰기를 쓸 수 없어서 브라우저가 바꿔 적은 거예요. 터미널에서 이 파일을 다룰 때도 따옴표로 감싸야 해요. 오류는 아니지만 헷갈리니, 이름에는 띄어쓰기 대신 붙임표를 써요. 한글 파일 이름도 주소에서는 %EB 같은 글자로 길게 바뀌니 영어로 지어요." + REAL)

# ---------- my computer path ----------
o = [sec("e-cpath")] + head("5 · 오류와 함정", "내 컴퓨터 경로(C:/Users/...)는 서버에서 못 찾아요", K[4])
o.append(strip(96, 220, 1728, 100, hcode('<img src="C:/Users/haneul/Pictures/me.png" alt="김하늘 얼굴 그림" width="200" />', {"C:/Users/haneul/Pictures/": "color:#F28B82;text-decoration:underline;text-decoration-thickness:3px"}), 32, center=False))
o.append(browser(96, 360, 820, "err-cpath", tid="b-cp", crop=(0, 170)))
o.append(f'<div style="position:absolute;left:960px;top:360px;width:864px;height:150px;background:#FCEBEB;border:1px solid #F5C6C6;border-radius:14px;padding:20px 24px;box-sizing:border-box">'
         + p(f"font-size:22px;color:{GRAY}", "Console") + p(f"font-family:{MONO};font-size:22px;line-height:1.5;color:#C5221F;margin-top:8px", e("Failed to load resource: net::ERR_UNKNOWN_URL_SCHEME"))
         + p(f"font-family:{MONO};font-size:22px;line-height:1.5;color:{GRAY}", e("c:/Users/haneul/Pictures/me.png")) + '</div>')
o.append(note(960, 540, 864, "브라우저는 C:를 웹 주소의 맨 앞 이름(https: 같은 자리)으로 읽어서 모르는 주소라고 해요.", INK, 28, fade(1)))
o.append(note(960, 680, 864, f'고치기: 그림을 profile/images 폴더로 복사하고 {code_inline("images/me.png")}로 적어요.', INK, 28, rise(2)))
o.append(caption("페이지에 쓰는 파일은 모두 profile 폴더 안에 둬요. 폴더째 옮겨도 그대로 보여요.", 956, 3))
W("e-cpath", o, "탐색기에서 그림 경로를 복사해 src에 붙이면 C:/Users/... 같은 내 컴퓨터 경로가 들어가요. Live Preview 주소로 연 페이지에서 브라우저는 C:를 https: 같은 주소 종류로 읽어서, 모르는 주소라는 net::ERR_UNKNOWN_URL_SCHEME을 남기고 그림을 못 그려요. 파일을 더블클릭해 연 페이지에서는 보일 때도 있지만, 친구 컴퓨터나 서버에는 그 경로가 없어서 깨져요. 그림은 profile 폴더 안 images로 복사하고 상대 경로로 적어요. 그러면 폴더째 옮기거나 올려도 그대로 보여요. 콘솔 칸은 실제 Chromium 메시지를 옮겨 그렸어요." + REAL)

# ---------- missing </a> ----------
o = [sec("e-close")] + head("5 · 오류와 함정", "&lt;/a&gt;를 빼먹으면 아래 글이 모두 링크가 돼요", K[4])
NC = ["<h1>김하늘</h1>", '<p><a href="about.html">소개 보기</p>', "<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>", "<h2>연락처</h2>", "<p>메일: haneul@example.com</p>"]
o.append(editor(96, 220, 900, NC, "noclose.html (body 안)", 24, tid="ed-nc"))
o.append(box(1, ex(96, 0, 24) + tw('<p><a href="about.html">소개 보기', 24) - 4, ey(220, 1, 24) - 20, tw("</p>", 24) + 8, 40, RED, 4))
o.append(label(96, 520, "<span>" + e("빨간 칸: 여기 있어야 할 </a>가 없어요") + "</span>", RED, 28, fade(1)))
o.append(browser(1040, 220, 784, "err-noclose", tid="b-nc", crop=(0, 270)))
o.append(spot(2, 1040, 220 + 96 + 70, 784, 220, pad=6, dim=0.45))
o.append(spot_off(3))
o.append(note(96, 600, 900, "오류 메시지는 없어요. 브라우저가 닫히지 않은 a를 뒤까지 이어서 그려요.", INK, 28, fade(2)))
o.append(note(96, 710, 900, f'고치기: {code_inline("소개 보기</a></p>")}처럼 a를 먼저 닫고 p를 닫아요. 연 순서의 거꾸로 닫아요.', INK, 28, rise(3)))
o.append(caption("파란 밑줄이 끝없이 이어지면 a를 닫았는지 봐요.", 956, 4))
W("e-close", o, "a의 닫는 태그를 빼먹어도 오류 메시지는 나오지 않아요. 브라우저가 링크가 어디서 끝나는지 몰라서 아래 글과 제목까지 모두 링크로 그려요. 화면 전체가 파란 밑줄이 되면 a를 닫았는지 봐요. 태그는 연 순서의 거꾸로 닫아요. p 안에서 a를 열었으니 a를 먼저 닫고 p를 닫아요. 55에서 본 것처럼 HTML은 틀려도 멈추지 않고 어떻게든 그려서, 화면을 보고 찾아야 해요." + REAL)

# =====================================================================
# Part 6: real situations
# =====================================================================
IDX = read_ex("profile/index.html")
o = [sec("x-profile")] + head("6 · 실제 상황", "과제: 링크, 사진, 메뉴를 넣은 프로필 페이지", K[5])
o.append(editor(96, 200, 1000, IDX[6:25], "index.html (body)", 21, tid="ed-prof", first=7, lh=1.5))
o.append(browser(1124, 200, 700, "final-index", tid="b-prof"))
EDH = 52 + 18 + 19 * 21 * 1.5 + 18
rowsY = lambda i: ey(200, i, 21, 1.5)
marks = [(1, 4, "메뉴", HREF), (7, 4, "사진과 설명", SRC), (12, 3, "다른 페이지로 가는 링크", HREF), (15, 3, "연락처 자리, 메일, 새 탭", IDC)]
for k_, (s_, n_, t_, c_) in enumerate(marks):
    o.append(lspot(k_ + 1, 96, 200 + 52, 1000, EDH - 52, rowsY(s_) - 21 * 0.75, 21 * 1.5 * n_, ED_BG, c_))
    o.append(label(1124, 200 + bh(700) + 20 + k_ * 50, f"{s_ + 7}~{s_ + 6 + n_}번 줄: {t_}" if n_ > 1 else f"{s_ + 7}번 줄: {t_}", c_, 26, fade(k_ + 1)))
o.append(lspot_off(5))
o.append(caption("CSS 없이 태그만으로 만든 과제 모습이에요. 예제 파일은 56 폴더 example/profile에 있어요.", 956, 5))
W("x-profile", o, "오늘 과제인 프로필 페이지의 body 전체예요. 맨 위 8~11번 줄은 두 페이지가 같이 쓰는 메뉴예요. 14~17번 줄은 figure로 묶은 얼굴 그림과 설명이에요. 19번 줄은 소개 페이지로, 21번 줄은 blog 폴더의 첫 글로 가는 링크예요. 22~24번 줄은 id가 붙은 연락처 제목, mailto 메일 링크, 새 탭에서 여는 GitHub 링크예요. CSS 없이 태그만 썼어요. 같은 파일이 레포 56 폴더의 example/profile에 있어요." + REAL, ("p6", "실제 상황"))

# ---------- site map ----------
o = [sec("x-map")] + head("6 · 실제 상황", "세 페이지가 링크로 이어진 모습을 지도로 그려 봐요", K[5])
pos = {"index": (720, 240), "about": (96, 600), "first": (1344, 600)}
BWm = 480
CRm = (0, 280)
o.append(browser(*pos["index"], BWm, "final-index", tid="m-index", crop=CRm))
o.append(browser(*pos["about"], BWm, "final-about", tid="m-about", attrs=rise(1), crop=CRm))
o.append(browser(*pos["first"], BWm, "final-first", tid="m-first", attrs=rise(2), crop=CRm))
o.append(arrowline(720 - 10, 420, 96 + BWm - 40, 590, HREF, 5, WIPE(1), curve=(480, 420)))
o.append(label(380, 380, "about.html", HREF, 26, fade(1), mono=True))
o.append(arrowline(96 + BWm + 10, 760, 720 + 60, 240 + bh(BWm, CRm) + 10, IDC, 5, WIPE(3), curve=(760, 780)))
o.append(label(600, 800, "index.html#contact", IDC, 26, fade(3), mono=True))
o.append(arrowline(720 + BWm + 10, 420, 1344 + 40, 590, OR, 5, WIPE(2), curve=(1440, 420)))
o.append(label(1260, 380, "blog/first.html", OR, 26, fade(2), mono=True))
o.append(arrowline(1344 - 10, 800, 720 + BWm - 60, 240 + bh(BWm, CRm) + 10, OR, 5, WIPE(4), curve=(1180, 800), dash="12 10"))
o.append(label(1080, 830, "../index.html", OR, 26, fade(4), mono=True))
o.append(caption("새 페이지를 만들면 어디서 들어오고 어디로 나가는지 화살표를 먼저 그려 봐요.", 956, 5))
W("x-map", o, "링크가 늘면 어디서 어디로 가는지 헷갈려요. 페이지를 상자로, 링크를 화살표로 그려 보면 빠진 길이 보여요. index.html에서 about.html과 blog/first.html로 가요. about.html의 메뉴는 index.html#contact로 연락처 자리까지 데려가요. first.html은 한 칸 위로 올라가는 ../index.html로 홈에 돌아와요. 들어오는 길만 있고 나가는 길이 없는 페이지가 있으면 메뉴나 홈으로 링크를 더해요." + REAL)

# ---------- cafe three pages ----------
o = [sec("x-cafe")] + head("6 · 실제 상황", "카페 하루: 같은 메뉴로 세 페이지를 이어요", K[5])
CM = read_ex("cafe-site/index.html")[7:11]
CM = [l[4:] for l in CM]
o.append(editor(96, 200, 1100, CM, "~/cafe-site 세 파일 모두 (body 맨 위)", 26, tid="ed-cafe", first=8))
for i, (s_, t_) in enumerate([("cafe-index", "index.html"), ("cafe-menu", "menu.html"), ("cafe-location", "location.html")]):
    xx = 96 + i * 588
    o.append(browser(xx, 460, 552, s_, tid=f"bc{i}", attrs=rise(1 + i) if i else ""))
cm = page_xy(96, 460, 552, 30, 17)
o.append(cursor(2, *cm))
o.append(cursor_off(3))
o.append(note(1240, 220, 584, "가운데는 첫 화면의 메뉴를 눌러 넘어간 화면이에요. 그림 latte.png는 images 폴더에 있어요.", SUB, 26))
o.append(caption("메뉴 줄 하나를 고치면 세 파일 모두 같이 고쳐요. 59까지는 손으로 복사해요.", 956, 4))
W("x-cafe", o, "두 번째 예제는 54부터 쓰는 카페 하루 사이트예요. 홈, 메뉴, 오시는 길 세 페이지 맨 위에 같은 메뉴를 복사해 뒀어요. 첫 화면에서 메뉴를 누르면 menu.html로 넘어가요. 메뉴 페이지에는 figure로 카페라테 그림과 가격을 묶었어요. 메뉴 줄을 고칠 때는 세 파일을 모두 같이 고쳐야 해요. 파일마다 손으로 복사하는 불편은 나중에 웹 프레임워크를 배우면 풀려요. 예제는 레포 56 폴더의 example/cafe-site에 있어요." + REAL)

# ---------- cafe location links ----------
LOC = read_ex("cafe-site/location.html")
o = [sec("x-cafe2")] + head("6 · 실제 상황", "오시는 길: 지도는 새 탭으로, 전화번호는 눌러서 걸어요", K[5])
LL = [l[4:] for l in LOC[13:18]]
o.append(editor(96, 200, 1060, LL, "location.html", 22, tid="ed-loc", first=14))
o.append(browser(1184, 200, 640, "cafe-location", tid="b-loc", crop=(0, 300)))
o.append(box(1, ex(96, 0, 22) + tw("  <a href=", 22) - 4, ey(200, 2, 22) - 20, tw('"https://www.google.com/maps" target="_blank"', 22) + 8, 40, IDC, 4))
o.append(tag(96, 500, "다른 사이트라서 target=\"_blank\"", IDC, 1, 28, lead=False))
o.append(box(2, ex(96, 0, 22) + tw("<p>전화: <a href=", 22) - 4, ey(200, 4, 22) - 20, tw('"tel:02-123-4567"', 22) + 8, 40, HREF, 4))
o.append(tag(96, 560, "손님 휴대폰에서 누르면 바로 전화 걸기", HREF, 2, 28, lead=False))
o.append(note(96, 660, 1060, "Prettier가 지도 링크를 80칸에 맞춰 15~17번 세 줄로 나눴어요.", SUB, 26, fade(3)))
o.append(caption("밖으로 나가는 링크는 새 탭, 안에서 오가는 메뉴는 지금 탭이에요.", 956, 4))
W("x-cafe2", o, "오시는 길 페이지에는 링크 두 개를 더했어요. 지도에서 보기는 다른 사이트로 가는 링크라 target을 _blank로 해서 새 탭에서 열어요. 손님은 지도를 본 뒤 카페 페이지 탭으로 쉽게 돌아와요. 전화번호는 tel: 링크로 걸어서 휴대폰에서 누르면 바로 전화를 걸 수 있어요. 링크 글자에도 번호를 그대로 적어서 컴퓨터에서 볼 때도 번호를 알 수 있어요. Prettier가 지도 링크 줄이 길어서 세 줄로 나눴어요." + REAL)

# =====================================================================
# trouble, recap, cheat sheet
# =====================================================================
o = [sec("trouble")] + head("막힐 때", "막히면 여기부터 봐요", INK)
rws = [["그림 자리에 깨진 표시", "src 경로나 이름이 틀렸어요", "F12 Console의 주소와 탐색기를 견줘요"],
       ["File not found 페이지", "href 파일 이름 오타, 없는 파일", "주소창 주소를 한 글자씩 봐요"],
       ["내 컴퓨터에선 되는데 올리면 깨져요", "대소문자가 달라요", "이름을 모두 소문자로"],
       ["blog 안 페이지에서만 깨져요", "../를 빠뜨렸어요", "../index.html, ../images/..."],
       ["아래 글이 모두 파란 밑줄", "&lt;/a&gt;가 없어요", "a를 닫고 p를 닫아요"],
       ["#contact를 눌러도 안 움직여요", "id가 없거나 다른 파일에 있어요", "id 이름 확인, index.html#contact"],
       ["그림이 찌그러져요", "width와 height를 둘 다 적었어요", "width만 적어요"]]
o += rows_table(96, 200, [560, 560, 608], ["보이는 것", "까닭", "해 볼 것"], rws, 26, 92, attrs_fn=lambda i: STAGGER(1) if i == 0 else "")
W("trouble", o, "오늘 나온 문제를 한곳에 모았어요. 그림이나 링크가 안 될 때는 거의 다 경로와 이름 문제예요. 먼저 F12 개발자 도구의 Console에서 브라우저가 찾은 주소를 보고, VS Code 탐색기의 폴더와 파일 이름을 한 글자씩 견줘 봐요.")

o = [sec("recap")] + head("정리", "언제 무엇을 쓰나요", INK)
rws = [["다른 페이지로 가기", code_inline('<a href="about.html">')], ["다른 사이트를 새 탭으로", code_inline('<a href="https://..." target="_blank">')],
       ["메일, 전화", code_inline('href="mailto:..."') + " " + code_inline('href="tel:..."')], ["그림 넣기", code_inline('<img src="images/me.png" alt="..." width="200" />')],
       ["그림과 설명 묶기", code_inline("<figure>") + " " + code_inline("<figcaption>")], ["같은 페이지의 자리로", code_inline('id="contact"') + " " + code_inline('href="#contact"')],
       ["여러 페이지 메뉴", "같은 링크 줄을 페이지마다 복사"]]
o += rows_table(96, 200, [560, 1168], ["하고 싶은 일", "쓰는 것"], rws, 28, 84, attrs_fn=lambda i: rise(1) if i < 4 else rise(2))
o.append(caption("다음 57에서는 메뉴와 할 줄 아는 것을 목록(ul, li)으로, 시간표를 표(table)로 정리해요.", 956, 3))
W("recap", o, "오늘 배운 태그를 하고 싶은 일로 다시 묶었어요. 링크는 a와 href, 그림은 img와 src, alt, width예요. 경로는 01의 터미널과 같은 규칙이었어요. 다음 57에서는 오늘 만든 메뉴를 목록 태그로 묶고, 할 줄 아는 것과 시간표를 목록과 표로 정리해요.")

o = [sec("cheatsheet")] + head("한 장 요약", "오늘 쓴 태그와 경로", INK)
CH = [("링크", '<a href="about.html">소개 보기</a>', HREF), ("새 탭", '<a href="https://github.com/" target="_blank">GitHub</a>', HREF),
      ("메일, 전화", '<a href="mailto:haneul@example.com">메일</a>  <a href="tel:02-123-4567">전화</a>', HREF),
      ("그림", '<img src="images/me.png" alt="김하늘 얼굴 그림" width="200" />', SRC),
      ("그림과 설명", "<figure> <img ... /> <figcaption>설명</figcaption> </figure>", SRC),
      ("자리로 가기", '<h2 id="contact">연락처</h2>   <a href="index.html#contact">연락처</a>', IDC),
      ("경로", "about.html   ./about.html   images/me.png   ../index.html", INK)]
y = 190
for k_, d_, c_ in CH:
    o.append(f'<div style="position:absolute;left:96px;top:{y}px;width:1728px;height:96px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + p(f"width:220px;flex:none;font-size:28px;font-weight:700;color:{c_}", e(k_)) + p(f"font-family:{MONO};font-size:26px;font-weight:700;line-height:1.5;color:{INK};white-space:pre", e(d_)) + '</div>')
    y += 106
o.append(p(f"position:absolute;left:96px;top:{y + 20}px;width:1728px;font-size:28px;font-weight:700;line-height:1.5;color:{INK}", "파일과 폴더 이름은 영어 소문자, 띄어쓰기 대신 -, 그림은 profile 폴더 안에 둬요."))
W("cheatsheet", o, "오늘 쓴 태그와 경로를 한 장에 모았어요. 과제를 하다 막히면 이 장의 줄을 복사해서 이름만 바꿔 써요.")

# ---------- order and toc ----------
want = ["cover", "toc", "setup", "why", "big", "min",
        "a-parts", "addr", "rel", "dotdot", "blank", "mailto",
        "img", "alt", "width", "figure",
        "idjump", "menu", "combo", "vs",
        "e-folder", "e-404", "e-case", "e-space", "e-cpath", "e-close",
        "x-profile", "x-map", "x-cafe", "x-cafe2", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
SECTIONS.update({"p2": {"description": "링크 걸기", "start": "a-parts"}})
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K[0], "왜 필요한가", "why", "min"), ("Code", K[1], "링크 걸기", "a-parts", "mailto"), ("Archive", K[2], "이미지 넣기", "img", "figure"),
          ("Settings", K[3], "메뉴 만들기", "idjump", "vs"), ("Warning", K[4], "오류와 함정", "e-folder", "e-close"), ("Star", K[5], "실제 상황", "x-profile", "x-cafe2")]
t = [f'<section id="toc" data-transition="fade" style="background:{BG};color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:44px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["setup"]}쪽은 폴더 준비, {page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 링크와 사진이 왜 필요한지와 링크를 누르면 무슨 일이 일어나는지 봐요. 2파트는 a 태그와 경로, 3파트는 img 태그예요. 4파트에서 id와 메뉴로 페이지를 잇고, 5파트는 자주 나는 오류, 6파트는 과제인 프로필 페이지와 카페 사이트를 완성해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T09:00:00Z"}, "lists": "css", "title": "링크와 이미지", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
