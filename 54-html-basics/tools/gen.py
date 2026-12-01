"""Generates every slide of the HTML 1 deck (54, 웹 페이지의 뼈대) and slides/deck.json.

Story: the first web class. Part 1: a memo opened in the browser stays plain text, the same words with tags become a
heading and a paragraph (real Chromium shots); the big picture of editor, Live Preview server and browser (31's web
server); the smallest page, one h1 line. Part 2: the tools of the class. The ~/profile folder opened in VS Code, the
Live Preview and Prettier extensions, the preview panel, Format On Save and the default formatter, Prettier tidying a
messy file (real Prettier 3.10.1 output), why the class launch.json exists (file://, the panel, F5 in real Chrome),
making .vscode/launch.json, every field, ${relativeFile} as the open file changes, the F5 flow. Part 3: the skeleton.
Tags and elements, attributes and the empty meta element, Emmet's ! and Prettier, the skeleton as boxes in boxes
(28), head and body (title is the tab name), meta charset, comments, indentation the browser ignores (two identical
shots), DevTools (F12) and page source (a real view-source shot). Part 4: against 28's indentation, 15's dict
(JSON) and 31's nginx. Part 5: charset missing (real windows-1252 shot), a missing closing tag (real shot and the
real DOM), an unsaved tab, F5 before the server runs, the folder not opened, two formatters. Part 6: the profile
homework page and the 카페 하루 page. Then trouble, recap, cheat sheet.
Real outputs: tools/demo.sh (Prettier, kept in tools/demo.log) and tools/shots.js (Chromium pictures in tools/img,
facts in info.json). VS Code windows, the Live Preview panel, DevTools and Chrome's error page are drawn, and each
slide's notes say so.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and every file in references/ read for this deck):
1. one focal object per slide: an editor window, a browser window, one tag taken apart or one diagram (framing.md 1)
2. terms are labelled on the code token with leader lines and tints, not in cards (annotations.md)
3. say it once: the speaker notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: the editor or the browser grows to fill; the payoff gets the room (craft.md, Restraint)
5. values move instead of swapping: the messy file morphs into Prettier's output, ${relativeFile} turns into the
   file name, the saved file travels to the server and the browser (motion.md, Changing text and values)
6. one big thing per slide: the page in the browser is the payoff, the code is the cause (craft.md)
7. a comparison changes one thing (teaching.md, Making a comparison): memo and tags, flat and indented, with and
   without charset, file:// and http://127.0.0.1:3000
8. one color per role on every slide: tag blue, attribute orange, content green, comment gray, the Live Preview
   server teal, Chrome purple (craft.md, Color and looks)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
Usage: python3 tools/gen.py slides
"""

import base64, math
import html, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
JP = "#B8560F"          # Jupyter, same as chapters 09 and 10
SEL = "#2F7DE1"         # selected cell bar, like VS Code's focus color
K1, K1BG = "#1E5FA8", "#E5EEF8"
K2, K2BG = "#A0620A", "#F7EEDD"
K3, K3BG = TEAL, "#E2F2F3"
K4, K4BG = "#A23B72", "#F6E7EF"
K5, K5BG = RED, "#F8E6E6"
K6, K6BG = PUR, "#ECE7F8"
GRBG = "#E6F4EC"
REAL = " 출력은 실제로 실행한 결과예요."
IMGN = " 그래프는 리눅스 커널이 그려서 맑은 고딕 대신 나눔고딕으로 나왔어요."
CV, CF, CI, CK = "#B8E8BE", "#8FD8DE", "#F2A0A0", "#E3B877"   # value, for, if, key colors on dark strips
LV, LF, LI = GR, TEAL, RED                                     # same parts on light ground
W_ = "#E6E9EF"
DARK = "#252B36"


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
            f'<h2 id="title" style="position:absolute;left:96px;top:92px;width:1728px;font-size:56px;font-weight:700;line-height:1.2;color:{INK}">{title}</h2>']


def caption(text, top=950, order=None):
    at = f' data-build-in="rise order {order}"' if order else ' data-build-in="rise"'
    return p(f"position:absolute;left:96px;top:{top}px;width:1728px;font-size:34px;font-weight:700;line-height:1.4;color:{INK}", text, ' id="caption"' + at)


def num(i, color, size=40):
    return p(f"width:{size + 16}px;height:{size + 16}px;flex:none;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.6:.0f}px;font-weight:900;line-height:{size + 16}px;text-align:center", str(i))


def kbd(text, size=30):
    caps = [p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.2;white-space:nowrap;color:{INK};background:#FFFFFF;border:2px solid #C9CED8;border-bottom-width:5px;border-radius:10px;padding:6px 14px", e(k)) for k in text.split("+")]
    plus = p(f"font-size:{size * 0.8:.0f}px;font-weight:700;color:{GRAY}", "+")
    return '<div style="display:flex;flex-direction:row;align-items:center;gap:8px">' + plus.join(caps) + '</div>'


def arrow(w=60, color="#C9CED8", attrs="", style=""):
    return f'<x-shape{attrs} kind="arrow-right" style="width:{w}px;height:30px;flex:none;background:{color};{style}"></x-shape>'


def tf(v, size=28):
    c, bg = (GR, GRBG) if v == "True" else (RED, K5BG)
    return p(f"display:inline-block;font-family:{MONO};font-size:{size}px;font-weight:700;color:{c};background:{bg};border-radius:10px;padding:2px 14px;white-space:nowrap", v)


# ---------- notebook cell, drawn at CFS[0] px ----------
CFS = [30]
HL = {"run": "rgba(31,138,76,0.16)", "skip": "rgba(106,113,128,0.20)", "err": "rgba(163,49,49,0.14)", "mark": "rgba(36,89,201,0.14)"}
HLT = {"run": GR, "skip": GRAY, "err": RED, "mark": BL}


def LH():
    return CFS[0] * 1.45


def cell(c, left, top, w, sel=None, attrs=""):
    """c: dict(id, lines, n, out, err). Same look as chapters 12-22, code at CFS[0] px."""
    fs, lines, n = CFS[0], c.get("lines", [""]), c.get("n")
    chosen = sel == c["id"]
    o = [f'<div id="{c["id"]}"{attrs or c.get("attrs", "")} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:column;gap:10px">']
    bar = f'<div style="width:7px;flex:none;border-radius:4px;background:{SEL if chosen else "transparent"}"></div>'
    gutter = p(f"width:58px;flex:none;font-family:{MONO};font-size:22px;color:{GRAY};text-align:right;padding-top:12px", f"[{n}]" if n else "[ ]")
    txt = "".join(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.45;white-space:pre;color:{INK}", e(l) if l else "&#160;") for l in lines)
    tg = p(f"position:absolute;right:14px;bottom:8px;font-size:18px;color:{GRAY}", "Python")
    bx = f'<div style="flex:1;position:relative;background:#FFFFFF;border:2px solid {LINE};border-radius:10px;padding:8px 18px 8px;display:flex;flex-direction:column">{txt}{tg}</div>'
    o.append(f'<div style="display:flex;flex-direction:row;gap:10px;align-items:stretch">{bar}{gutter}{bx}</div>')
    if c.get("out"):
        col = lambda i, l: RED if (c.get("err") and re.match(r"[A-Za-z]+(Error|Interrupt)", l)) or i in c.get("red", ()) else INK
        o.append("".join(p(f"margin-left:85px;padding:0 20px;font-family:{MONO};font-size:{fs}px;line-height:1.45;white-space:pre;color:{col(i, l)}", e(l) if l else "&#160;") for i, l in enumerate(c["out"])))
    o.append('</div>')
    return o


def hl(left, top, w, i, n=1, kind="run", order=1, tag=None):
    """Tints code lines i..i+n-1 of a cell drawn by cell(c, left, top, w). tag: a word at the right end of the tint."""
    y = top + 10 + i * LH()
    at = f' data-build-in="fade order {order}"' if order else ""
    t = p(f"position:absolute;right:110px;top:0;font-size:22px;font-weight:700;line-height:{LH():.0f}px;color:{HLT[kind]}", e(tag)) if tag else ""
    return f'<div{at} style="position:absolute;left:{left + 87}px;top:{y:.0f}px;width:{w - 89}px;height:{n * LH():.0f}px;background:{HL[kind]};border-radius:6px">{t}</div>'


def ly(top, i):
    """Centre y of code line i in a cell drawn at top."""
    return top + 10 + i * LH() + LH() / 2


def oy(top, n, j):
    """Centre y of output line j in a cell with n code lines."""
    return top + 20 + n * LH() + 10 + j * (LH() + 10) + LH() / 2


def tw(s, fs=None):
    """Rendered width of a code string: Hangul is about one em, the rest 0.6 em."""
    fs = fs or CFS[0]
    return sum(fs * (1.0 if '가' <= ch <= '힣' else 0.6) for ch in s)


def cx(left, s, out=False):
    """x where character s starts in a cell at left (code or output line)."""
    return left + (87 + 18 if not out else 85 + 20) + tw(s)


def tx(left, lines, gap=36, out=False):
    """x just right of the longest of the given lines inside a cell at left."""
    return int(max(cx(left, l, out) for l in lines) + gap)


def tag(x, y, text, color, order=None, size=30, lead=True, anim="fade", w=None):
    """A leader label: '← text' centred on y. No box."""
    at = f' data-build-in="{anim} order {order}"' if order else ""
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    return p(f"position:absolute;left:{x:.0f}px;top:{y - size * 0.725:.0f}px;{ws}font-size:{size}px;font-weight:700;line-height:1.45;color:{color}", ("← " if lead else "") + e(text), at)


def fix(left, top, bad, good, order, size=32, w=1728):
    """The wrong line struck through, an arrow, the right line."""
    return (f'<div data-build-in="rise order {order}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:{size}px;font-weight:900;color:{RED}", "✕")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{RED};text-decoration:line-through;text-decoration-thickness:3px;white-space:pre", e(bad))
            + arrow(70)
            + p(f"font-size:{size}px;font-weight:900;color:{GR}", "✓")
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;color:{INK};background:{GRBG};border:3px solid {GR};border-radius:14px;padding:6px 20px;white-space:pre", e(good)) + '</div>')


def plain_rows(left, top, w, rows, widths, order0=1, rh=76, head_=None, fs=30, mono_cols=(), hi=None, ids=None):
    """A light table: gray header over a dark rule, rows split by thin rules, no boxes.
    hi: (row, color) to give one row a tinted fill. ids: element id per row."""
    o = []
    y = top
    if head_:
        o.append(f'<div data-build-in="fade order {order0}" style="position:absolute;left:{left}px;top:{y}px;width:{w}px;height:50px;display:flex;flex-direction:row;gap:20px;border-bottom:3px solid {INK}">'
                 + "".join(p(f"width:{cw}px;flex:none;font-family:{MONO if (k in mono_cols and c.isascii()) else SANS};font-size:24px;font-weight:700;color:{GRAY};white-space:nowrap", e(c)) for k, (c, cw) in enumerate(zip(head_, widths))) + '</div>')
        y += 58
    for i, r in enumerate(rows):
        cells_ = ""
        for k, (c, cw) in enumerate(zip(r, widths)):
            if c in ("True", "False"):
                cells_ += f'<div style="width:{cw}px;flex:none">{tf(c, fs - 2)}</div>'
            else:
                cells_ += p(f"width:{cw}px;flex:none;font-family:{MONO if k in mono_cols else SANS};font-size:{fs}px;font-weight:700;color:{INK};white-space:pre", e(c))
        idt = f' id="{ids[i]}"' if ids else ""
        o.append(f'<div{idt} data-build-in="rise order {order0 + i}" style="position:absolute;left:{left}px;top:{y + i * rh}px;width:{w}px;height:{rh}px;display:flex;flex-direction:row;align-items:center;gap:20px;border-bottom:2px solid {LINE}">{cells_}</div>')
    return o


# ---------- dark code strips ----------
def seg(parts, size=40):
    """Spans in one line: parts = [(text, color), ...] or (text, color, attrs) for a piece that animates on its own."""
    sp = []
    for pt in parts:
        t, c = pt[0], pt[1]
        a = pt[2] if len(pt) > 2 else ""
        sp.append(f'<span{a} style="display:inline-block;color:{c}">{e(t).replace(" ", "&#160;")}</span>')
    return p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.5;color:{W_};white-space:pre", "".join(sp))


def strip(left, top, w, h, lines, attrs="", pad=48, center=False):
    jc = "center" if center else "flex-start"
    return (f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;background:{DARK};border-radius:22px;padding:0 {pad}px;display:flex;flex-direction:column;justify-content:center;align-items:{jc}">'
            + "".join(lines) + '</div>')


def boxes(items, left, top, w=170, h=90, color=GRAY, bg="#F1F0EC", on=True, fs=32, gap=12, ids=None, attrs=None, struck=()):
    """Values in a row of boxes. ids and attrs: one per box (for fly)."""
    o = []
    for i, it in enumerate(items):
        idt = f' id="{ids[i]}"' if ids else ""
        at = attrs[i] if attrs else ""
        st = i in struck
        o.append(p(f"position:absolute;left:{left + i * (w + gap)}px;top:{top}px;width:{w}px;height:{h}px;border-radius:14px;border:3px {'dashed' if st else 'solid'} {('#C9CED8' if st else color) if on else LINE};"
                   f"background:{CARD if st else (bg if on else CARD)};font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:{h - 6}px;text-align:center;color:{'#B4B9C3' if st else INK};white-space:pre{';text-decoration:line-through' if st else ''}", e(it), idt + at))
    return o


def chip(text, color, bg, fs=32, attrs=""):
    return p(f"display:inline-block;font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:1.2;color:{INK};background:{bg};border:3px solid {color};border-radius:999px;padding:6px 22px;white-space:pre", e(text), attrs)


def lockers(pairs, left, top, w=260, h=170, color=K1, bg=K1BG, attrs="", fs=36, kfs=26, gap=14):
    """A dictionary as lockers: key on the door band, value inside (same picture as chapter 15)."""
    o = [f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;display:flex;flex-direction:row;gap:{gap}px">']
    for k, v in pairs:
        o.append(f'<div style="width:{w}px;height:{h}px;flex:none;border-radius:14px;border:3px solid {color};background:{bg};display:flex;flex-direction:column;overflow:hidden">'
                 + p(f"height:{kfs + 26}px;flex:none;background:{color};color:#FFFFFF;font-family:{MONO};font-size:{kfs}px;font-weight:700;line-height:{kfs + 26}px;text-align:center;white-space:pre", e(k))
                 + '<div style="flex:1;display:flex;align-items:center;justify-content:center">' + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;color:{INK};white-space:pre", e(v)) + '</div></div>')
    o.append('</div>')
    return "".join(o)




def fly(order, src, extra=""):
    return f' data-build-in="fly order {order}" data-from="{src}"{extra}'


def fade(order):
    return f' data-build-in="fade order {order}"'


def rise(order):
    return f' data-build-in="rise order {order}"'


def label(x, y, text, color, size=28, attrs="", mono=False):
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.3;color:{color};white-space:nowrap", e(text), attrs)


def reading(x, y, text, color, order, size=32):
    """One plain line that says how to read an error. No box."""
    return p(f"position:absolute;left:{x}px;top:{y}px;width:1728px;font-size:{size}px;font-weight:700;line-height:1.4;color:{color}", e(text), rise(order))





def cbot(top, n):
    """y just under the code box of a cell with n code lines drawn at top."""
    return top + 20 + n * LH()


def df(tid, left, top, cols, rows, widths, fs=26, rh=46, idx=None, iw=64, attrs="", row_attrs=None, cs=None, head_attrs=""):
    """A DataFrame as VS Code's notebook shows it: bold header and index, right aligned cells, striped rows.
    rows: list of tuples. idx: row labels (default 0..). cs: {(i, j): extra style}. row_attrs: {i: attrs}."""
    idx = idx if idx is not None else list(range(len(rows)))
    W_t = iw + sum(widths) + 24
    o = [f'<div id="{tid}"{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{W_t}px;display:flex;flex-direction:column">']
    hd_ = p(f"width:{iw}px;flex:none", "&#160;") + "".join(p(f"width:{w}px;flex:none;padding-right:12px;text-align:right;font-size:{fs}px;font-weight:700;color:{INK};white-space:nowrap", e(c)) for c, w in zip(cols, widths))
    o.append(f'<div{head_attrs} style="height:{rh}px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid #BFC4CE">{hd_}</div>')
    for i, r in enumerate(rows):
        bg = TB if i % 2 == 0 else "transparent"
        cells_ = p(f"width:{iw}px;flex:none;padding-right:12px;text-align:right;font-size:{fs}px;font-weight:700;color:{INK}", e(str(idx[i])))
        for j, (v, w) in enumerate(zip(r, widths)):
            extra = (cs or {}).get((i, j), "")
            cells_ += p(f"width:{w}px;flex:none;padding-right:12px;text-align:right;font-size:{fs}px;font-variant-numeric:tabular-nums;color:{INK};white-space:nowrap;{extra}", e(str(v)))
        ra = (row_attrs or {}).get(i, "")
        o.append(f'<div id="{tid}-r{i}"{ra} style="height:{rh}px;display:flex;flex-direction:row;align-items:center;background:{bg}">{cells_}</div>')
    o.append('</div>')
    return "".join(o)


def dfx(left, iw, widths, j):
    """Left x of column j (0 = first data column, -1 = index) in a table drawn at left."""
    return left + (0 if j < 0 else iw + sum(widths[:j]))


def dfy(top, rh, i):
    """Top y of data row i (header is row -1)."""
    return top + rh * (i + 1) + 2


def term(left, top, w, lines, fs=24, attrs="", tid=None):
    """A terminal: ('$', cmd) lines in white after a green $, ('o', text) output lines in gray."""
    idt = f' id="{tid}"' if tid else ""
    o = [f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;background:#1E222A;border-radius:18px;padding:26px 34px;display:flex;flex-direction:column">']
    for k, t in lines:
        if k == "$":
            o.append(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.55;white-space:pre;color:#F2F4F8;font-weight:700", f'<span style="color:#7EE2A0">$ </span>{e(t)}'))
        else:
            o.append(p(f"font-family:{MONO};font-size:{fs}px;line-height:1.55;white-space:pre;color:#A7AEBB", e(t) if t else "&#160;"))
    o.append('</div>')
    return "".join(o)


def tline(top, i, fs=24):
    """Centre y of line i in term() drawn at top."""
    return top + 26 + fs * 1.55 * (i + 0.5)


def catchip(c, fs=24, attrs=""):
    col, bg = CATC[c]
    return p(f"display:inline-block;font-size:{fs}px;font-weight:700;color:{col};background:{bg};border-radius:8px;padding:0 10px;white-space:nowrap", e(c), attrs)


def vbox(x, y, w, h, text, color, bg, fs=30, attrs="", dashed=False):
    return p(f"position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;border-radius:12px;border:3px {'dashed' if dashed else 'solid'} {color};background:{bg};"
             f"font-family:{MONO};font-size:{fs}px;font-weight:700;line-height:{h - 6}px;text-align:center;color:{INK};white-space:pre", e(text), attrs)


def tint(order, x, y, w, h, color):
    """A see-through color band over a code token (no border, so it never covers neighbor characters)."""
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = f' data-build-in="fade order {order}"' if order else ""
    return f'<div{at} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:6px;background:rgba({r},{g},{b},0.18);border-bottom:4px solid {color}"></div>'



# ---------- this deck ----------
TB = "#F4F5F7"   # striped row, like VS Code's notebook table
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
def mono(left, top, lines, fs=24, lh=1.4, color=INK, attrs="", w=None, tid=None, weight=400):
    """Plain output text (VS Code prints it under the cell). Line i is centred at top + fs*lh*(i + 0.5)."""
    idt = f' id="{tid}"' if tid else ""
    ws = f"width:{w}px;" if w else ""
    body = "<br>".join(e(l) if l else "&#160;" for l in lines)
    return f'<p{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;{ws}font-family:{MONO};font-size:{fs}px;font-weight:{weight};line-height:{lh};white-space:pre;color:{color}">{body}</p>'


def my(top, i, fs=24, lh=1.4):
    return top + fs * lh * (i + 0.5)


def png_b64(name):
    """Kernel figures as 256-colour PNGs: the slides look the same and the HTML gets much smaller."""
    import io
    from PIL import Image
    im = Image.open(os.path.join(IMG, name)).convert("RGB").quantize(256, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def img(left, top, w, name, attrs="", tid=None, border=True):
    b = png_b64(name)
    idt = f' id="{tid}"' if tid else ""
    bd = f"border:2px solid {LINE};border-radius:12px;" if border else ""
    return f'<img{idt}{attrs} src="data:image/png;base64,{b}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;{bd}background:#FFFFFF">'


def bar(x, y, w, h, color, attrs="", r=8):
    return f'<div{attrs} style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{max(w, 0):.0f}px;height:{h:.0f}px;border-radius:{r}px;background:{color}"></div>'


def nan_style():
    return f"color:{RED};font-weight:700;background:{K5BG};border-radius:6px"

def strip_code(left, top, w, h, parts, size=40, attrs=""):
    """One dark code line made of pieces: parts = [(text, color, id or None), ...]."""
    sp = []
    for t, c, i in parts:
        idt = f' id="{i}"' if i else ""
        sp.append(f'<span{idt} style="display:inline-block;color:{c}">{e(t).replace(" ", "&#160;")}</span>')
    line = p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.5;color:{W_};white-space:pre", "".join(sp))
    return strip(left, top, w, h, [line], attrs)


def dots_svg(left, top, w, h, pts, color, r=6, attrs="", opacity=0.55, tid=None):
    """Points in a box: pts are (x, y) between 0 and 1, y up."""
    idt = f' id="{tid}"' if tid else ""
    c = "".join(f'<circle cx="{x * w:.1f}" cy="{(1 - y) * h:.1f}" r="{r}" fill="{color}" fill-opacity="{opacity}"/>' for x, y in pts)
    return f'<svg{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;overflow:visible" viewBox="0 0 {w} {h}">{c}</svg>'


def frame(left, top, w, h, attrs=""):
    """Thin axes lines (left and bottom) for small drawn charts."""
    return (f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-left:3px solid #9AA0AB;border-bottom:3px solid #9AA0AB"></div>')


def note(x, y, w, text, color=SUB, size=26, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;line-height:1.5;color:{color};word-break:keep-all", text, attrs)


class Plot:
    """A drawn chart: data (x, y) to slide pixels inside a box. Axes are a thin left and bottom line."""
    def __init__(self, left, top, w, h, xr, yr):
        self.l, self.t, self.w, self.h, self.xr, self.yr = left, top, w, h, xr, yr

    def X(self, x):
        return self.l + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, y):
        return self.t + self.h - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def svg(self, inner, attrs="", tid=None):
        idt = f' id="{tid}"' if tid else ""
        return f'<svg{idt}{attrs} style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;pointer-events:none" viewBox="0 0 1920 1080">{inner}</svg>'

    def axes(self, xlabel, ylabel, ticks_x=(), ticks_y=(), fs=22):
        o = [frame(self.l, self.t, self.w, self.h)]
        for v in ticks_x:
            o.append(p(f"position:absolute;left:{self.X(v) - 40:.0f}px;top:{self.t + self.h + 10}px;width:80px;text-align:center;font-size:{fs}px;color:{GRAY}", e(str(v))))
        for v in ticks_y:
            o.append(p(f"position:absolute;left:{self.l - 130}px;top:{self.Y(v) - fs * 0.7:.0f}px;width:116px;text-align:right;font-size:{fs}px;color:{GRAY}", e(f"{v:,}")))
        o.append(p(f"position:absolute;left:{self.l + self.w - 300}px;top:{self.t + self.h + 10 + (fs + 14 if ticks_x else 0)}px;width:300px;text-align:right;font-size:{fs + 2}px;font-weight:700;color:{SUB}", e(xlabel)))
        o.append(p(f"position:absolute;left:{self.l + 14}px;top:{self.t - 8}px;font-size:{fs + 2}px;font-weight:700;color:{SUB}", e(ylabel)))
        return o

    def dots(self, xs, ys, color=K1, r=7, op=0.5):
        return "".join(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="{color}" fill-opacity="{op}"/>' for x, y in zip(xs, ys))

    def line(self, w, b, color, width=5, dash=""):
        x0, x1 = self.xr
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<line x1="{self.X(x0):.1f}" y1="{self.Y(w * x0 + b):.1f}" x2="{self.X(x1):.1f}" y2="{self.Y(w * x1 + b):.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{d}/>'




def lead_down(order, x, y1, y2, color, text, size=28, w=None, anchor="left"):
    """A fine leader from a code token (x, y1) down to its label at y2 (annotations.md: thin line, a dot at the end)."""
    svg = (f'<svg{fade(order)} style="position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;pointer-events:none" viewBox="0 0 1920 1080">'
           f'<line x1="{x:.0f}" y1="{y1:.0f}" x2="{x:.0f}" y2="{y2 - 8:.0f}" stroke="{color}" stroke-width="3"/><circle cx="{x:.0f}" cy="{y1:.0f}" r="6" fill="{color}"/></svg>')
    ws = f"width:{w}px;white-space:normal;" if w else "white-space:nowrap;"
    lx = x - 4 if anchor == "left" else x - (w or 0) / 2
    lab = p(f"position:absolute;left:{lx:.0f}px;top:{y2:.0f}px;{ws}font-size:{size}px;font-weight:700;line-height:1.35;color:{color}", e(text), fade(order) + DELAY(150))
    return svg + lab


def bigval(x, y, text, color, size=120, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;font-size:{size}px;font-weight:900;line-height:1;color:{color};font-variant-numeric:tabular-nums;white-space:nowrap", e(text), attrs)


def flowbox(x, y, w, h, text, color, bg, fs=30, attrs="", mono_=True, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return p(f"position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;border:3px solid {color};background:{bg};font-family:{MONO if mono_ else SANS};font-size:{fs}px;font-weight:700;line-height:{h - 6}px;text-align:center;color:{INK};white-space:nowrap", e(text), idt + attrs)



# ---------- this deck (54) ----------
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, "..")
def tw(s, fs=None):
    """Rendered width of a code string in JetBrains Mono with Noto Sans KR for Hangul (measured: 0.92 em and 0.6 em)."""
    fs = fs or CFS[0]
    return sum(fs * (0.92 if ('가' <= ch <= '힣' or 'ㄱ' <= ch <= 'ㆎ') else 0.6) for ch in s)


TAGC, ATTC, CONC, COMC = BL, OR, GR, GRAY          # tag, attribute, content, comment: the same on every slide
SRV, SRVB, CHR, CHRB = TEAL, K3BG, PUR, K6BG        # Live Preview server, Chrome
EB1, EB2, EB3, EB4, EB5, EB6 = "1. 왜 필요한가", "2. 도구 준비", "3. HTML 뼈대", "4. 앞에서 배운 것과 비교", "5. 오류와 함정", "6. 실제 상황"
SHOT = " 브라우저 화면은 실제 Chromium으로 찍었고, 창 틀과 주소 막대는 그림으로 그렸어요."
DRAW = " VS Code 화면은 실제 화면을 보고 간단히 그린 그림이에요."
PRET = " Prettier 결과는 실제로 실행한 결과예요."


def rd(path):
    with open(os.path.join(CH, path), encoding="utf-8") as f:
        return f.read().rstrip("\n").split("\n")


PROFILE = rd("examples/profile/index.html")
CAFE = rd("examples/cafe-site/index.html")
LAUNCH = rd("examples/profile/.vscode/launch.json")
EMMET = [l.rstrip() for l in rd("tools/pages/emmet.html")]
MESSY = rd("tools/pages/messy.html")
FLAT = rd("tools/pages/flat.html")
UNCL = rd("tools/pages/unclosed.html")
NOCH = rd("tools/pages/nocharset.html")
LOG = open(os.path.join(HERE, "demo.log"), encoding="utf-8").read()


def after(name):
    """Prettier's real output for a file in demo.log."""
    blk = LOG.split(f"$ npx prettier {name}\n")[1]
    return blk.split("\n\n")[0].rstrip("\n").split("\n")


EMMET_P, MESSY_P = after("emmet.html"), after("messy.html")
assert MESSY_P == PROFILE, "the tidied messy file should be the profile page"

# ---------- VS Code dark editor ----------
VBG, VBAR, VLN = "#1E1E1E", "#252526", "#858585"
SX = {"tag": "#569CD6", "br": "#808080", "attr": "#9CDCFE", "val": "#CE9178", "txt": "#D4D4D4", "com": "#6A9955",
      "key": "#9CDCFE", "num": "#B5CEA8", "pun": "#D4D4D4", "kw": "#C586C0", "fn": "#DCDCAA"}


def tok_html(line):
    out, i, n = [], 0, len(line)
    while i < n:
        if line.startswith("<!--", i):
            j = line.find("-->", i)
            j = n if j < 0 else j + 3
            out.append((line[i:j], "com")); i = j
        elif line[i] == "<":
            m = re.match(r"(</?|<!)([A-Za-z][\w-]*)", line[i:])
            if not m:
                out.append(("<", "txt")); i += 1; continue
            out.append((m.group(1), "br")); out.append((m.group(2), "tag")); i += m.end()
            while i < n and line[i] != ">":
                c = line[i]
                if c == '"':
                    j = line.find('"', i + 1) + 1 or n
                    out.append((line[i:j], "val")); i = j
                elif c in " =":
                    out.append((c, "txt")); i += 1
                elif c == "/":
                    out.append(("/", "br")); i += 1
                else:
                    m2 = re.match(r"[^\s=>/\"]+", line[i:])
                    out.append((m2.group(0), "attr")); i += m2.end()
            if i < n:
                out.append((">", "br")); i += 1
        else:
            j = line.find("<", i)
            j = n if j < 0 else j
            out.append((line[i:j], "txt")); i = j
    return out


def tok_json(line):
    out = []
    for m in re.finditer(r'("(?:[^"\\]|\\.)*")(\s*:)?|(-?\d+(?:\.\d+)?)|(true|false|null)|(\s+)|(.)', line):
        if m.group(1):
            out.append((m.group(1), "key" if m.group(2) else "val"))
            if m.group(2):
                out.append((m.group(2), "pun"))
        elif m.group(3):
            out.append((m.group(3), "num"))
        elif m.group(4):
            out.append((m.group(4), "tag"))
        else:
            out.append((m.group(0), "pun"))
    return out


PYKW = {"def", "return", "if", "else", "for", "in", "True", "False", "None", "class", "print"}


def tok_py(line):
    out = []
    for m in re.finditer(r'(#.*$)|("[^"]*")|(\d+)|([A-Za-z_]\w*)|(\s+)|(.)', line):
        if m.group(1):
            out.append((m.group(1), "com"))
        elif m.group(2):
            out.append((m.group(2), "val"))
        elif m.group(3):
            out.append((m.group(3), "num"))
        elif m.group(4):
            w = m.group(4)
            out.append((w, "kw" if w in ("def", "return", "if", "else", "for", "in") else ("fn" if w == "print" else ("tag" if w in ("True", "False", "None") else "attr"))))
        else:
            out.append((m.group(0), "pun"))
    return out


TOK = {"html": tok_html, "json": tok_json, "py": tok_py, "txt": lambda l: [(l, "txt")]}
VTH = 54   # tab bar height


def vline_html(l, lang, spans=None):
    """One code line as colored spans. spans: {k: attrs} adds attributes (id, MARK) to the k-th piece."""
    pieces = TOK[lang](l)
    o = []
    for k, (t_, kind) in enumerate(pieces):
        a = (spans or {}).get(k, "")
        o.append(f'<span{a} style="color:{SX[kind]}">{e(t_)}</span>')
    return "".join(o) if l else "&#160;"


def vsc(left, top, w, lines, fname, lang="html", fs=26, dirty=False, attrs="", tid=None, h=None, spans=None, start=1, tabs=None, nums=True):
    """A VS Code editor window (dark): tab bar with the file name (● when not saved), line numbers, colored code.
    Line numbers are divs, so the player's copy button copies only the code."""
    idt = f' id="{tid}"' if tid else ""
    lh = fs * 1.5
    tab_list = tabs or [fname]
    tb = ""
    for k, tn in enumerate(tab_list):
        on = k == 0
        mark = "●" if (dirty and on) else "×"
        tb += (f'<div style="height:{VTH}px;display:flex;flex-direction:row;align-items:center;gap:14px;padding:0 22px;background:{VBG if on else "#2D2D2D"};border-top:3px solid {"#3794FF" if on else "transparent"}">'
               + p(f"font-size:22px;color:{'#FFFFFF' if on else '#9DA1A6'};white-space:nowrap", e(tn))
               + p(f"font-size:{24 if mark == '●' else 22}px;color:{'#FFFFFF' if mark == '●' else '#9DA1A6'}", mark) + '</div>')
    o = [f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;display:flex;flex-direction:column;border-radius:16px;overflow:hidden;box-shadow:0 10px 30px rgba(20,24,32,0.18)">',
         f'<div style="height:{VTH}px;background:{VBAR};display:flex;flex-direction:row">{tb}</div>']
    hs = f"height:{h - VTH}px;" if h else ""
    rows = []
    for i, l in enumerate(lines):
        nm = f'<div style="width:46px;flex:none;font-family:{MONO};font-size:{fs * 0.8:.0f}px;line-height:{lh:.0f}px;color:{VLN};text-align:right">{start + i}</div>' if nums else ""
        rows.append(f'<div style="display:flex;flex-direction:row;gap:22px">{nm}'
                    + p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;white-space:pre;color:{SX['txt']}", vline_html(l, lang, (spans or {}).get(i))) + '</div>')
    o.append(f'<div style="{hs}background:{VBG};padding:16px 24px 16px 16px;display:flex;flex-direction:column">' + "".join(rows) + '</div>')
    o.append('</div>')
    return "".join(o)


def vy(top, i, fs=26):
    """Centre y of code line i in vsc() drawn at top."""
    return top + VTH + 16 + fs * 1.5 * (i + 0.5)


def vx(left, s, fs=26, nums=True):
    """x where text s ends (start of the next character) on a line of vsc() drawn at left."""
    return left + 16 + (46 + 22 if nums else 0) + tw(s, fs)


def vband(order, left, top, w, i, n=1, fs=26, color=BL, attrs_kind="fade"):
    """A see-through band over code lines i..i+n-1 of vsc()."""
    y = top + VTH + 16 + fs * 1.5 * i
    c = color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    at = f' data-build-in="{attrs_kind} order {order}"' if order else ""
    return f'<div{at} style="position:absolute;left:{left + 6}px;top:{y:.0f}px;width:{w - 12}px;height:{fs * 1.5 * n:.0f}px;background:rgba({r},{g},{b},0.28);border-left:6px solid {color}"></div>'


def vtint(order, left, top, i, pre, s, color, fs=26):
    """Tints the piece s that follows pre on line i of vsc()."""
    x = vx(left, pre, fs)
    return tint(order, x - 3, vy(top, i, fs) - fs * 0.75, tw(s, fs) + 6, fs * 1.5, color)


# ---------- browser window (drawn frame, real page inside) ----------
SHOT_W = 1680   # shots.js: 560 css px at deviceScaleFactor 3


def shot_uri(name, crop_css=None):
    import io
    im = Image.open(os.path.join(IMG, name)).convert("RGB")
    if crop_css:
        im = im.crop((0, 0, im.size[0], int(crop_css * 3)))
    im = im.quantize(256, dither=Image.Dither.NONE)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def chrome(left, top, w, title, url, shot=None, crop_css=150, attrs="", tid=None, inner=None, body_h=None, url_color=None, bid=None):
    """A Chrome window: tab with the page title, address bar, and the real Chromium shot (or inner HTML) below."""
    idt = f' id="{tid}"' if tid else ""
    k = w / SHOT_W
    bh = body_h or (crop_css * 3 * k if shot else 300)
    tab = (f'<div style="position:absolute;left:18px;top:10px;width:{min(440, w - 140)}px;height:42px;background:#FFFFFF;border-radius:12px 12px 0 0;line-height:1.2;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 16px">'
           + f'<div style="width:20px;height:20px;flex:none;border-radius:50%;background:#C9CED8"></div>'
           + p(f"flex:1;font-size:20px;line-height:1.2;color:{INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis", e(title), ' class="ctab"') + p("font-size:18px;line-height:1.2;color:#6A7180", "×") + '</div>')
    dots = "".join(f'<div style="width:14px;height:14px;border-radius:50%;background:{c}"></div>' for c in ("#E5605A", "#E9B23F", "#5FC04C"))
    bar = (f'<div style="height:52px;background:#DEE1E6;position:relative">'
           + f'<div style="position:absolute;right:22px;top:19px;display:flex;flex-direction:row;gap:9px">{dots}</div>{tab}</div>'
           + f'<div style="height:60px;background:#FFFFFF;display:flex;flex-direction:row;align-items:center;gap:16px;padding:0 18px;border-bottom:2px solid #E3E5E8">'
           + p("font-size:24px;color:#6A7180", "←&#160;&#160;→&#160;&#160;↻")
           + f'<div style="flex:1;height:44px;border-radius:22px;background:#F1F3F4;display:flex;align-items:center;padding:0 20px">'
           + p(f"font-size:22px;line-height:1.2;color:{url_color or INK};white-space:nowrap", e(url), ' class="curl"') + '</div></div>')
    if shot:
        body = f'<img src="data:image/png;base64,{shot_uri(shot, crop_css)}" style="display:block;width:{w}px">'
    else:
        body = inner or ""
    bidt = f' id="{bid}"' if bid else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;border-radius:16px;overflow:hidden;background:#FFFFFF;border:2px solid #C9CED8;box-shadow:0 10px 30px rgba(20,24,32,0.14)">'
            + bar + f'<div{bidt} style="position:relative;width:{w}px;height:{bh:.0f}px;overflow:hidden;background:#FFFFFF">{body}</div></div>')


CHROME_TOP = 52 + 62   # frame height above the page


def explorer(left, top, w, items, title="PROFILE", attrs="", tid=None, h=None, fs=26):
    """VS Code's explorer panel: items = (name, depth, folder, color or None, attrs)."""
    idt = f' id="{tid}"' if tid else ""
    hs = f"height:{h}px;" if h else ""
    o = [f'<div{idt}{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;{hs}background:{VBAR};border-radius:16px;padding:18px 0;display:flex;flex-direction:column;box-shadow:0 10px 30px rgba(20,24,32,0.18)">',
         p(f"padding:0 24px 10px;font-size:20px;font-weight:700;letter-spacing:1px;color:#BBBBBB", "EXPLORER"),
         p(f"padding:0 24px 8px;font-size:22px;font-weight:700;color:#CCCCCC", "⌄ " + e(title))]
    for it in items:
        n_, d, folder, c, a = (list(it) + [None, ""])[:5]
        o.append(p(f"padding-left:{40 + d * 30}px;font-size:{fs}px;line-height:{fs * 1.7:.0f}px;color:{c or '#CCCCCC'};white-space:nowrap", ("⌄ " if folder else "&#160;&#160;") + e(n_), a or ""))
    o.append('</div>')
    return "".join(o)


def ey(top, k, fs=26):
    """Centre y of explorer item k."""
    return top + 18 + 20 * 1.45 + 10 + 22 * 1.45 + 8 + fs * 1.7 * (k + 0.5)


def chips(x, y, items, gap=14, attrs=""):
    """A row of colored words."""
    return f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;display:flex;flex-direction:row;gap:{gap}px;align-items:center">' + "".join(items) + '</div>'


def word(text, color, bg, fs=28, mono_=False, attrs=""):
    return p(f"display:inline-block;{'font-family:' + MONO + ';' if mono_ else ''}font-size:{fs}px;font-weight:700;line-height:1.3;color:{color};background:{bg};border-radius:10px;padding:4px 16px;white-space:nowrap", e(text), attrs)


def cmdrow(x, y, label_, win, mac, color=INK, attrs=""):
    """A shortcut with Windows and Mac keys side by side."""
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;display:flex;flex-direction:row;align-items:center;gap:22px">'
            + p(f"font-size:28px;font-weight:700;color:{color};white-space:nowrap", e(label_))
            + p(f"font-size:22px;color:{GRAY}", "Windows") + kbd(win, 26) + p(f"font-size:22px;color:{GRAY}", "Mac") + kbd(mac, 26) + '</div>')


def vbtn(text, color="#FFFFFF", bg="#0E639C", fs=22, attrs=""):
    return p(f"display:inline-block;font-size:{fs}px;font-weight:700;color:{color};background:{bg};border-radius:6px;padding:4px 16px;white-space:nowrap", e(text), attrs)


# ---------- cover ----------
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 54</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">웹 페이지의<br>뼈대 만들기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">HTML 태그로 제목과 문단을 적고,<br>VS Code에서 바로 띄워 봐요</p>']
cov.append(chrome(1020, 330, 780, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 130, tid="cov-win"))
cov.append(p(f"position:absolute;left:1020px;top:{330 + CHROME_TOP + 130 * 3 * 780 / SHOT_W + 40:.0f}px;width:780px;font-size:26px;line-height:1.5;color:#BFC6D4", "오늘 만들 프로필 페이지의 첫 화면이에요."))
cov.append(shine(2, "cov-h1"))
W("cover", cov, "오늘부터 웹 페이지를 만들어요. 첫날은 페이지의 뼈대를 세워요. HTML은 글자에 태그를 붙여서 어디가 제목이고 어디가 문단인지 브라우저에게 알려 주는 언어예요. 수업에서 쓰는 VS Code 확장 Live Preview와 Prettier, 그리고 수업에서 받은 launch.json 파일을 왜 쓰는지도 같이 봐요. 오늘 과제는 HTML 태그만으로 간단한 프로필 페이지를 만드는 거예요. 오른쪽이 오늘 덱 끝에서 만들 첫 화면이에요." + SHOT, ("intro", "들어가기"))
ORDER.append("toc")

# ---------- part 1 ----------
o = [sec("why")] + head(EB1, "같은 글자도 태그를 붙이면 제목과 문단이 돼요", K1)
MEMO = ["김하늘", "안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요."]
TAGS = ["<h1>김하늘</h1>", "<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>"]
o.append(vsc(96, 200, 840, MEMO, "memo.txt", "txt", 24))
o.append(vsc(984, 200, 840, TAGS, "index.html", "html", 24, spans={0: {0: MARK(1), 1: MARK(1), 3: MARK(1), 4: MARK(1)}, 1: {0: MARK(1), 1: MARK(1), 3: MARK(1), 4: MARK(1)}}))
for k, pre, s in [(0, "", "<h1>"), (0, "<h1>김하늘", "</h1>"), (1, "", "<p>"), (1, "<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.", "</p>")]:
    o.append(vtint(1, 984, 200, k, pre, s, TAGC, 24))
o.append(label(984, 200 + VTH + 32 + 2 * 36 + 20, "태그를 붙였어요", TAGC, 28, fade(1)))
o.append(chrome(96, 470, 840, "memo.txt", "127.0.0.1:3000/memo.txt", "memo.png", 150, tid="w-memo"))
o.append(chrome(984, 470, 840, "127.0.0.1:3000/index.html", "127.0.0.1:3000/index.html", "tags.png", 150, tid="w-tags", attrs=rise(2)))
o.append(box(3, 984 + 6, 470 + CHROME_TOP + 10, 220, 62, TAGC, 5, 10))
o.append(label(984 + 250, 470 + CHROME_TOP + 26, "← 크고 굵은 제목", TAGC, 28, fade(3)))
o.append(label(96, 470 + CHROME_TOP + 250, "글자를 그대로 보여 줘요", GRAY, 28))
o.append(caption("브라우저는 태그를 읽고 어디가 제목이고 어디가 문단인지 알아요.", 950, 4))
W("why", o, "왼쪽은 메모장 글을 txt 파일로 저장해서 브라우저로 연 화면이에요. 적은 글자를 그대로 보여 줄 뿐이에요. 오른쪽은 같은 글자에 h1과 p 태그만 붙였어요. 브라우저가 태그를 읽고 김하늘은 크고 굵은 제목으로, 그 아래 줄은 문단으로 보여 줘요. 바뀐 건 태그 하나뿐이에요. 이렇게 글자에 표시를 붙여 구조를 알려 주는 언어가 HTML이에요. 탭 이름이 주소로 나오는 건 페이지 제목을 아직 안 적어서예요. 3파트에서 적어요." + SHOT, ("p1", "왜 필요한가"))

o = [sec("big")] + head(EB1, "VS Code에서 저장하면 Live Preview 서버가 브라우저로 보내요", K1)
NODES = [("VS Code", "index.html을 고쳐요", "#3794FF", "#E5F0FD"), ("~/profile 폴더", "저장된 index.html", INK, "#FFFFFF"),
         ("Live Preview 서버", "127.0.0.1:3000", SRV, SRVB), ("브라우저", "받은 HTML을 그려요", CHR, CHRB)]
NXS = [96 + k * 462 for k in range(4)]
for k, (h_, s_, c_, bg) in enumerate(NODES):
    at = rise(k) if k else ""
    o.append(f'<div{at} style="position:absolute;left:{NXS[k]}px;top:260px;width:340px;height:190px;border-radius:20px;border:4px solid {c_};background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">'
             + p(f"font-size:36px;font-weight:900;color:{c_ if c_ != INK else INK};white-space:nowrap", e(h_))
             + p(f"font-family:{MONO if k == 2 else SANS};font-size:26px;font-weight:700;color:{SUB};white-space:nowrap", e(s_)) + '</div>')
ARW = [("저장", "Ctrl+S"), ("읽기", ""), ("보내기", "")]
for k, (a_, kk) in enumerate(ARW):
    x = NXS[k] + 340
    o.append(arrow(90, "#9AA0AB", rise(k + 1), f"position:absolute;left:{x + 16}px;top:340px"))
    o.append(p(f"position:absolute;left:{x}px;top:294px;width:122px;text-align:center;font-size:26px;font-weight:700;color:{SUB}", e(a_), rise(k + 1)))
o.append(f'<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible"><path id="p-file" d="M690,470 C900,560 1450,560 1612,474" fill="none" stroke="transparent"/></svg>')
o.append(word("index.html", INK, "#FFFFFF", 26, True, PATH(4, "p-file") + ' id="chip-file"').replace("display:inline-block;", "position:absolute;left:1534px;top:474px;border:3px solid #9AA0AB;"))
o.append(note(1020, 560, 800, "31의 nginx처럼 폴더에 있는 파일을 그대로 보내는 웹 서버예요.", SRV, 28, fade(5)))
# the address read as server + file
AY_ = 640
o.append(p(f"position:absolute;left:96px;top:{AY_}px;font-size:28px;font-weight:700;color:{INK}", "주소를 나눠 읽어요", fade(6)))
o.append(p(f"position:absolute;left:96px;top:{AY_ + 60}px;font-family:{MONO};font-size:48px;font-weight:700;color:{INK};white-space:pre", '<span style="color:#6A7180">http://</span><span style="color:' + SRV + '">127.0.0.1:3000</span><span style="color:' + INK + '">/index.html</span>', fade(6)))
AX0 = 96 + tw("http://", 48)
AX1 = AX0 + tw("127.0.0.1:3000", 48)
o.append(lead_down(7, AX0 + tw("127.0.0.1:3000", 48) / 2, AY_ + 140, AY_ + 230, SRV, "내 컴퓨터(127.0.0.1)의 3000번 문, Live Preview 서버", 28))
o.append(lead_down(7, AX1 + tw("/index.html", 48) / 2, AY_ + 140, AY_ + 170, INK, "~/profile 폴더의 index.html", 28))
o.append(note(1180, AY_ + 66, 640, "포트 번호는 31의 80, 8080과 같은 뜻이에요.", SUB, 28, fade(7)))
W("big", o, "오늘 쓰는 도구가 어디에 있는지 한 그림으로 봐요. VS Code에서 index.html을 고치고 저장하면 내 컴퓨터의 profile 폴더에 파일이 남아요. Live Preview 확장은 이 폴더를 맡은 작은 웹 서버를 켜요. 브라우저가 주소로 파일을 달라고 하면 서버가 폴더의 index.html을 그대로 보내고, 브라우저는 받은 HTML을 화면에 그려요. 31에서 nginx가 하던 일과 같아요. 127.0.0.1은 내 컴퓨터를 가리키는 주소이고, 3000은 31의 80, 8080 같은 포트 번호예요. Live Preview는 저장 전에도 화면을 바꿔 줄 때가 있지만, 파일에 남는 건 저장한 내용뿐이에요.")

o = [sec("hello")] + head(EB1, "가장 작은 HTML: 한 줄만 적어도 제목이 나와요", K1)
o.append(vsc(96, 260, 820, ["<h1>안녕하세요</h1>"], "hello.html", "html", 44, h=220))
o.append(arrow(90, "#9AA0AB", rise(1), "position:absolute;left:944px;top:355px"))
o.append(chrome(1060, 260, 764, "127.0.0.1:3000/hello.html", "127.0.0.1:3000/hello.html", "hello.png", 70, attrs=rise(1), body_h=180))
o.append(lead_down(2, vx(96, "", 44) + tw("<h1>", 44) / 2, vy(260, 0, 44) + 30, 620, TAGC, "여는 태그", 30))
o.append(lead_down(2, vx(96, "<h1>안녕하세요", 44) + tw("</h1>", 44) / 2, vy(260, 0, 44) + 30, 620, TAGC, "닫는 태그 (/가 붙어요)", 30))
o.append(lead_down(3, vx(96, "<h1>", 44) + tw("안녕하세요", 44) / 2, vy(260, 0, 44) + 30, 720, CONC, "내용", 30))
o.append(ring(4, 1060 + 6, 260 + CHROME_TOP + 6, 250, 70, TAGC, 5))
o.append(caption("&lt;h1&gt;은 가장 큰 제목이에요. 시작과 끝을 태그 두 개로 감싸요.", 900, 5))
W("hello", o, "가장 작은 예제부터 돌려 봐요. hello.html 파일에 h1 태그로 감싼 한 줄만 적었어요. 브라우저로 열면 안녕하세요가 크고 굵은 제목으로 나와요. 꺾쇠 안의 h1이 여는 태그, 슬래시가 붙은 h1이 닫는 태그예요. 그 사이가 내용이에요. h1의 h는 heading, 제목이라는 뜻이고 1은 가장 큰 제목이라는 뜻이에요. 사실 이 파일에는 뼈대가 빠져 있어요. 브라우저가 알아서 채워 보여 줬을 뿐이에요. 3파트에서 뼈대를 제대로 세워요." + SHOT)

# ---------- part 2 ----------
o = [sec("folder")] + head(EB2, "profile 폴더를 만들고 VS Code에서 폴더째 열어요", K2)
for k, (x, t_) in enumerate([(96, "터미널에서 폴더 만들기"), (720, "VS Code: File > Open Folder"), (1340, "새 파일 index.html")]):
    o.append(f'<div{rise(k) if k else ""} style="position:absolute;left:{x}px;top:230px;display:flex;flex-direction:row;align-items:center;gap:16px">' + num(k + 1, K2, 36) + p(f"font-size:30px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + '</div>')
o.append(term(96, 320, 600, [("$", "mkdir ~/profile"), ("$", "ls ~"), ("o", "Desktop  Documents  profile ...")], 28, tid="t-mk"))
o.append(note(96, 560, 580, "ls 출력은 컴퓨터마다 달라요. 01에서 배운 mkdir, ls예요.", SUB, 24))
MENU = ["New Text File", "New File...", "New Window", "-", "Open File...", "Open Folder...", "Open Recent", "-", "Save", "Save As..."]
mo = [f'<div{rise(1)} id="menu" style="position:absolute;left:720px;top:320px;width:540px;background:{VBAR};border-radius:12px;padding:12px 0;box-shadow:0 10px 30px rgba(20,24,32,0.22);display:flex;flex-direction:column">']
for m_ in MENU:
    if m_ == "-":
        mo.append('<div style="height:2px;margin:8px 18px;background:#454545"></div>')
    else:
        on = m_ == "Open Folder..."
        mo.append(p(f"padding:0 28px;font-size:26px;line-height:48px;color:{'#FFFFFF' if on else '#CCCCCC'};background:{'#04395E' if on else 'transparent'}", e(m_), ' id="m-open"' if on else ""))
mo.append('</div>')
o.append("".join(mo))
o.append(cursor(2, target="m-open"))
o.append(explorer(1340, 320, 484, [("index.html", 0, False, "#FFFFFF", rise(3))], "PROFILE", rise(2), h=300))
o.append(note(1340, 650, 484, "EXPLORER의 새 파일 아이콘을 누르고 이름을 적어요.", SUB, 24, rise(3)))
o.append(caption("파일 하나가 아니라 폴더를 열어요. Live Preview와 launch.json이 이 폴더를 기준으로 움직여요.", 900, 4))
W("folder", o, "수업 과제를 담을 profile 폴더부터 만들어요. 01에서 배운 mkdir로 홈 폴더 아래에 profile을 만들어요. 그다음 VS Code의 File 메뉴에서 Open Folder를 골라 profile 폴더를 통째로 열어요. 파일 하나만 열면 안 돼요. Live Preview 서버는 연 폴더를 맡고, 뒤에서 볼 launch.json도 연 폴더 안의 .vscode 폴더에서 읽혀요. 폴더가 열리면 EXPLORER에 PROFILE이라는 이름이 보여요. 새 파일 아이콘을 눌러 index.html을 만들어요. Mac 메뉴도 같은 자리에 Open Folder가 있어요." + DRAW, ("p2", "도구 준비"))

o = [sec("ext")] + head(EB2, "확장 두 개를 설치해요: Live Preview와 Prettier", K2)
o.append(cmdrow(96, 210, "확장 화면 열기", "Ctrl+Shift+X", "Cmd+Shift+X"))
EXTS = [("Live Preview", "Microsoft", "Hosts a local server in your workspace for you to preview your webpages on.", "ms-vscode.live-server", "live preview", SRV, "브라우저로 보여 줄 서버를 켜요"),
        ("Prettier - Code formatter", "Prettier", "Code formatter using prettier", "esbenp.prettier-vscode", "prettier", "#B26A00", "저장할 때 코드를 가지런히 정리해요")]
for k, (nm, pub, desc, xid, q, c_, what) in enumerate(EXTS):
    x = 96 + k * 884
    at = rise(2) if k else ""
    o.append(f'<div{at} style="position:absolute;left:{x}px;top:310px;width:844px;height:440px;background:{VBAR};border-radius:16px;padding:26px 30px;display:flex;flex-direction:column;gap:18px;box-shadow:0 10px 30px rgba(20,24,32,0.18)">'
             + f'<div style="height:52px;background:#3C3C3C;border:2px solid #3794FF;border-radius:6px;display:flex;align-items:center;padding:0 16px">' + p("font-size:24px;color:#CCCCCC", e(q)) + '</div>'
             + f'<div style="display:flex;flex-direction:row;gap:24px;align-items:flex-start;padding:10px 0">'
             + f'<div style="width:120px;height:120px;flex:none;border-radius:20px;background:{c_}"></div>'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:8px">'
             + p("font-size:38px;font-weight:700;color:#FFFFFF;white-space:nowrap", e(nm))
             + p("font-size:28px;line-height:1.45;color:#CCCCCC", e(desc))
             + f'<div style="display:flex;flex-direction:row;align-items:center;gap:18px;margin-top:6px">' + p("font-size:26px;color:#9DA1A6", e(pub)) + vbtn("Install", fs=26, attrs=f' id="ins{k}"') + '</div>'
             + '</div></div></div>')
    o.append(p(f"position:absolute;left:{x}px;top:790px;font-size:32px;font-weight:700;color:{c_};white-space:nowrap", e(what), rise(1 + 2 * k)))
    o.append(p(f"position:absolute;left:{x}px;top:844px;font-family:{MONO};font-size:24px;color:{GRAY};white-space:nowrap", "확장 ID " + e(xid), rise(1 + 2 * k)))
    o.append(cursor(1 + 2 * k, target=f"ins{k}"))
o.append(caption("이름과 만든 곳(Microsoft, Prettier)을 확인하고 Install을 눌러요.", 940, 4))
W("ext", o, "VS Code 왼쪽의 확장 화면을 열어요. 단축키는 Windows Ctrl+Shift+X, Mac Cmd+Shift+X예요. 검색 칸에 live preview를 치고 Microsoft가 만든 Live Preview를 설치해요. 비슷한 이름의 확장이 많아서 만든 곳을 꼭 봐요. 다음으로 prettier를 검색해서 Prettier - Code formatter를 설치해요. Live Preview는 폴더를 브라우저로 보여 줄 서버를 켜고, Prettier는 저장할 때 들여쓰기와 줄을 가지런히 정리해요. 확장 ID는 확장 화면의 이름 옆에서 볼 수 있는 고유한 이름이에요." + DRAW)

o = [sec("preview")] + head(EB2, "Live Preview: Show Preview를 누르면 VS Code 안에 페이지가 떠요", K2)
o.append(vsc(96, 220, 900, PROFILE, "index.html", "html", 24, tid="ed-prev"))
BTN_X, BTN_Y = 96 + 900 - 70, 220 + 10
o.append(p(f"position:absolute;left:{BTN_X}px;top:{BTN_Y}px;width:44px;height:36px;border-radius:6px;background:#3C3C3C;font-size:22px;line-height:36px;text-align:center;color:#FFFFFF", "▣", ' id="btn-prev"'))
o.append(label(BTN_X - 160, 172, "Show Preview 버튼", "#1E5FA8", 26, fade(1)))
o.append(cursor(1, target="btn-prev"))
o.append(chrome(1040, 220, 784, "Preview", "127.0.0.1:3000/index.html", "profile.png", 150, attrs=rise(2), tid="w-prev", url_color=SRV, body_h=VTH + 32 + 12 * 36 - CHROME_TOP))
o.append(tag(1040 + 480, 220 + 52 + 30, "Live Preview 서버 주소", SRV, 2, 24))
o.append(note(96, 220 + VTH + 32 + 12 * 36 + 40, 900, "EXPLORER에서 index.html을 오른쪽 클릭하고 Show Preview를 골라도 돼요.", SUB, 26, fade(3)))
o.append(caption("고친 내용이 오른쪽 창에 바로 보여요. 주소는 127.0.0.1:3000이에요.", 930, 4))
W("preview", o, "index.html을 연 채로 편집기 오른쪽 위의 Show Preview 버튼을 누르면 VS Code 안에 작은 브라우저 창이 열려요. EXPLORER에서 파일을 오른쪽 클릭하고 Show Preview를 골라도 같아요. 이때 Live Preview가 3000번 포트로 서버를 켜요. 창 위 주소가 127.0.0.1:3000/index.html인 걸 확인해요. 코드를 고치면 이 창이 따라 바뀌어서 브라우저를 오가지 않고 결과를 볼 수 있어요. 다만 창이 VS Code 안이라 좁고, 개발자 도구를 쓰기 불편해요. 그래서 뒤에서 진짜 Chrome으로 여는 방법을 더 배워요." + DRAW + SHOT)

o = [sec("prettier-set")] + head(EB2, "Prettier는 저장할 때 정리하도록 설정 두 개를 바꿔요", K2)
o.append(cmdrow(96, 210, "설정 열기", "Ctrl+,", "Cmd+,"))
SETS = [("format on save", "Editor: Format On Save", "Format a file on save. A formatter must be available, the file must not be saved after delay, and the editor must not be shutting down.", "check"),
        ("default formatter", "Editor: Default Formatter", "Defines a default formatter which takes precedence over all other formatter settings. Must be the identifier of an extension contributing a formatter.", "drop")]
for k, (q, nm, desc, kind) in enumerate(SETS):
    y = 310 + k * 300
    ctl = (f'<div style="display:flex;flex-direction:row;align-items:center;gap:16px"><div id="chk" style="width:34px;height:34px;flex:none;border-radius:6px;background:#0E639C;color:#FFFFFF;font-size:26px;line-height:34px;text-align:center">✓</div>' + p("font-size:22px;color:#CCCCCC", "켜기") + '</div>') if kind == "check" else \
          (f'<div id="drop" style="width:420px;height:44px;background:#3C3C3C;border:2px solid #3794FF;border-radius:4px;display:flex;align-items:center;padding:0 14px">' + p("font-size:24px;color:#FFFFFF;white-space:nowrap", "Prettier - Code formatter") + '</div>')
    o.append(f'<div{rise(1 + k * 2)} style="position:absolute;left:96px;top:{y}px;width:900px;height:270px;background:{VBG};border-radius:16px;padding:22px 30px;display:flex;flex-direction:column;gap:14px;box-shadow:0 10px 30px rgba(20,24,32,0.18)">'
             + f'<div style="height:48px;background:#3C3C3C;border-radius:4px;display:flex;align-items:center;padding:0 16px">' + p("font-size:24px;color:#CCCCCC", e(q)) + '</div>'
             + p("font-size:26px;font-weight:700;color:#FFFFFF", e(nm)) + p("font-size:20px;line-height:1.4;color:#9DA1A6", e(desc)) + ctl + '</div>')
o.append(box(2, 96 + 30 - 8, 310 + 22 + 48 + 14 + 38 + 14 + 58 + 14 - 8, 120, 50, OR, 5))
o.append(box(4, 96 + 30 - 6, 610 + 22 + 48 + 14 + 38 + 14 + 58 + 14 - 6, 432, 56, OR, 5))
o.append(p(f"position:absolute;left:1040px;top:310px;font-size:28px;font-weight:700;color:{INK}", "settings.json에는 이렇게 남아요", fade(5)))
o.append(vsc(1040, 360, 784, ['{', '  "editor.formatOnSave": true,', '  "editor.defaultFormatter": "esbenp.prettier-vscode"', '}'], "settings.json", "json", 20, attrs=fade(5)))
o.append(note(1040, 600, 784, "검색 칸에 적은 말로 찾고, 체크와 고르기만 하면 돼요. 이 파일을 직접 고칠 필요는 없어요.", SUB, 24, fade(5)))
o.append(caption("저장(Ctrl+S, Mac Cmd+S)할 때마다 Prettier가 정리해요.", 930, 6))
W("prettier-set", o, "Prettier는 설치만 해서는 움직이지 않아요. 설정 화면을 열어요. Windows Ctrl+쉼표, Mac Cmd+쉼표예요. 위 검색 칸에 format on save를 치고 Editor: Format On Save를 체크해요. 저장할 때 정리하라는 설정이에요. 다음으로 default formatter를 치고 Editor: Default Formatter에서 Prettier - Code formatter를 골라요. 정리를 누구에게 맡길지 정하는 설정이에요. 두 설정은 settings.json 파일에 오른쪽처럼 남아요. 화면에서 고르면 저절로 적혀서 직접 고칠 일은 없어요. 설명 영어 문장은 VS Code 설정 화면에 나오는 문장을 옮겼어요." + DRAW)

# Prettier before and after (morph)
o = [sec("prettier-run")] + head(EB2, "저장하면 Prettier가 들여쓰기와 줄을 가지런히 맞춰요", K2)
PX, PY, PW, PH, PFS = 96, 220, 1080, 570, 26


MKEY = {}


def pblock(lines, bid, attrs):
    rows = []
    for l in lines:
        ind = len(l) - len(l.lstrip(" "))
        body = l.strip()
        inner = vline_html(body, "html")
        key = MKEY.setdefault(body, f"l{len(MKEY)}")
        rows.append(p(f"font-family:{MONO};font-size:{PFS}px;line-height:{PFS * 1.5:.0f}px;white-space:pre;color:{SX['txt']}", "&#160;" * ind + (tok(key, inner) if body else "&#160;")))
    return f'<div id="{bid}"{attrs} style="position:absolute;left:{PX + 16 + 68}px;top:{PY + VTH + 16}px;width:{PW - 100}px;display:flex;flex-direction:column">' + "".join(rows) + '</div>'


fr = (f'<div style="position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;border-radius:16px;overflow:hidden;box-shadow:0 10px 30px rgba(20,24,32,0.18);background:{VBG}">'
      f'<div style="height:{VTH}px;background:{VBAR};display:flex;flex-direction:row"><div style="height:{VTH}px;display:flex;flex-direction:row;align-items:center;gap:14px;padding:0 22px;background:{VBG};border-top:3px solid #3794FF">'
      + p("font-size:22px;color:#FFFFFF", "index.html") + p("font-size:24px;color:#FFFFFF", "×", ' id="pmark" data-start="●"') + '</div></div>'
      + "".join(f'<div style="position:absolute;left:16px;top:{VTH + 16 + i * PFS * 1.5:.0f}px;width:46px;font-family:{MONO};font-size:{PFS * 0.8:.0f}px;line-height:{PFS * 1.5:.0f}px;color:{VLN};text-align:right">{i + 1}</div>' for i in range(12)) + '</div>')
o.append(fr)
o.append(pblock(MESSY, "pm-a", MORPH_FROM()))
o.append(pblock(MESSY_P, "pm-b", MORPH(2, "pm-a")))
o.append(text(1, "pmark", "×"))
LX = PX + PW + 50
o.append(keys(1, LX, PY + PH - 80, "Ctrl+S"))
o.append(tag(LX, vy(PY, 0, PFS), "doctype은 소문자로 바뀌어요 (뜻은 같아요)", TAGC, 3, 26, w=600))
o.append(tag(LX, vy(PY, 3, PFS), "빈 요소 끝에 /> (없어도 같아요)", TAGC, 3, 26, w=600))
o.append(tag(LX, vy(PY, 7.5, PFS), "안쪽은 두 칸씩 들여 써요", GR, 3, 26, w=600))
o.append(caption("● 표시는 아직 저장 안 했다는 뜻이에요. 저장하면 ×로 바뀌고 정리돼요.", 900, 4))
W("prettier-run", o, "Prettier가 하는 일을 실제로 봐요. 들여쓰기가 들쭉날쭉한 파일을 저장 전 상태로 열었어요. 탭의 동그라미 표시는 아직 저장하지 않았다는 뜻이에요. Ctrl+S, Mac은 Cmd+S로 저장하면 Prettier가 줄을 다시 맞춰요. 안쪽에 든 태그는 두 칸씩 들여 쓰고, 대문자 DOCTYPE은 소문자 doctype으로 바꿔요. 대소문자만 다르고 뜻은 같아요. meta 줄 끝에는 슬래시를 붙이는데, 붙여도 안 붙여도 브라우저가 똑같이 읽어요. 수업에서 받은 파일이 대문자여도 저장하면 이렇게 바뀌니 놀라지 않아도 돼요. 정리된 결과는 다음 파트부터 쓸 프로필 페이지와 같아요." + PRET + DRAW)

o = [sec("why-launch")] + head(EB2, "launch.json이 있으면 F5 한 번에 진짜 Chrome으로 열려요", K2)
WAYS = [("파일 더블클릭", "file:///C:/Users/haneul/profile/index.html", GRAY, "서버 없이 파일을 바로 열어요. 주소가 컴퓨터마다 달라요."),
        ("Live Preview 창", "127.0.0.1:3000/index.html", SRV, "VS Code 안의 작은 창이에요. 개발자 도구를 쓰기 불편해요."),
        ("F5 (launch.json)", "127.0.0.1:3000/index.html", CHR, "진짜 Chrome 새 창이에요. 서버 주소 그대로, F12도 돼요.")]
for k, (h_, url, c_, d) in enumerate(WAYS):
    y = 240 + k * 200
    o.append(f'<div id="way{k}"{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:170px;display:flex;flex-direction:row;align-items:center;gap:36px;border-bottom:2px solid {LINE}">'
             + p(f"width:330px;flex:none;font-size:34px;font-weight:700;color:{c_};white-space:nowrap", e(h_))
             + '<div style="flex:1;display:flex;flex-direction:column;gap:14px">'
             + f'<div style="height:56px;border-radius:28px;background:#FFFFFF;border:2px solid #C9CED8;display:flex;align-items:center;padding:0 26px">' + p(f"font-size:26px;color:{INK};white-space:nowrap", e(url)) + '</div>'
             + p(f"font-size:26px;color:{SUB}", e(d)) + '</div></div>')
o.append(spot(4, target="way2", pad=10))
o.append(spot_off(5))
o.append(caption("수업에서 받은 launch.json은 지금 연 파일을 Chrome에서 서버 주소로 열어 주는 설정이에요.", 900, 6))
W("why-launch", o, "같은 index.html을 브라우저로 여는 방법은 세 가지예요. 파일을 더블클릭하면 서버 없이 파일을 바로 열어요. 주소가 file로 시작하고 내 컴퓨터의 폴더 경로가 그대로 보여요. Live Preview 창은 서버 주소로 열지만 VS Code 안의 좁은 창이에요. 수업에서 받은 launch.json을 두면 F5 한 번으로 진짜 Chrome 새 창이 열리고, 주소도 Live Preview 서버 주소 그대로예요. 수강생 모두 같은 주소로 같은 화면을 보고, 3파트에서 배울 개발자 도구도 쓸 수 있어요. 그래서 이 파일이 필요해요. 첫 줄 경로는 Windows의 예시예요.")

o = [sec("launch-make")] + head(EB2, ".vscode 폴더 안에 launch.json을 만들어요", K2)
o.append(explorer(96, 220, 560, [(".vscode", 0, True, "#FFFFFF", rise(1) + ' id="ex-vs"'), ("launch.json", 1, False, "#E9C46A", rise(2) + ' id="ex-lj"'), ("index.html", 0, False, None, "")], "PROFILE", h=260, fs=28))
for k, t_ in enumerate(["새 폴더 .vscode (이름 앞에 점)", "그 안에 새 파일 launch.json", "수업 파일 내용 붙여 넣고 저장"]):
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{510 + k * 70}px;display:flex;flex-direction:row;align-items:center;gap:16px">' + num(k + 1, K2, 32) + p(f"font-size:28px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + '</div>')
o.append(vsc(700, 220, 1124, LAUNCH, "launch.json", "json", 27, attrs=rise(3), tid="ed-lj"))
o.append(note(96, 740, 560, "이름이 한 글자라도 다르면 VS Code가 찾지 못해요.", RED, 26, fade(4)))
o.append(caption("다른 프로젝트에서도 .vscode 폴더를 통째로 복사해 쓰면 돼요.", 930, 5))
W("launch-make", o, "launch.json은 정해진 자리에 있어야 VS Code가 읽어요. 연 폴더 바로 아래에 .vscode라는 폴더를 만들어요. 이름 앞의 점까지 이름이에요. 그 폴더 안에 launch.json 파일을 만들고, 수업에서 받은 내용을 그대로 붙여 넣고 저장해요. 오른쪽 위 복사 버튼으로 이 덱의 코드를 복사해도 돼요. 폴더 이름이나 파일 이름이 한 글자라도 다르면 F5를 눌러도 이 설정을 못 찾아요. 6파트의 카페 페이지처럼 새 폴더에서도 .vscode 폴더를 통째로 복사해 쓰면 돼요." + DRAW)

o = [sec("launch-fields")] + head(EB2, "launch.json의 칸마다 뜻이 있어요", K2)
LFX, LFY, LFS = 96, 200, 26
o.append(vsc(LFX, LFY, 980, LAUNCH, "launch.json", "json", LFS, tid="ed-lf"))
FIELDS = [(1, 1, "형식 버전이에요. 그대로 둬요", GRAY), (2, 1, "실행 설정 목록 [ ]. 지금은 하나예요", GRAY),
          (4, 2, "chrome: Chrome으로 열어요", CHR), (5, 2, "launch: 새 Chrome 창을 띄워요", CHR),
          (6, 3, "실행 목록에 보이는 이름이에요", INK), (7, 4, "열 주소: 서버 주소 + 지금 연 파일", SRV), (8, 5, "주소의 / 가 연 폴더라고 알려 줘요", SRV)]
LH_ = LFS * 1.5
for ln, od, t_, c_ in FIELDS:
    o.append(tag(LFX + 980 + 40, vy(LFY, ln, LFS), t_, c_, od, 26))
for od, (a_, n_) in enumerate([(1, 2), (4, 2), (6, 1), (7, 1), (8, 1)], 1):
    o.append(lspot(od, LFX, LFY + VTH, 980, 16 + 12 * LH_ + 16, LFY + VTH + 16 + a_ * LH_, n_ * LH_, VBG, CHR))
o.append(lspot_off(6))
o.append(caption("고칠 곳은 없어요. url의 ${relativeFile}이 어떻게 바뀌는지만 다음 장에서 봐요.", 930, 6))
W("launch-fields", o, "launch.json을 한 줄씩 읽어 봐요. version은 이 파일 형식의 버전이라 그대로 둬요. configurations는 실행 설정의 목록이에요. 대괄호 안에 중괄호 하나가 설정 하나예요. type chrome은 Chrome으로 열라는 뜻이고, request launch는 새 Chrome 창을 띄우라는 뜻이에요. name은 VS Code 왼쪽 실행 화면의 목록에 보이는 이름이라 아무렇게나 지어도 돼요. url은 열 주소예요. 앞부분은 Live Preview 서버 주소이고, 뒷부분은 지금 연 파일로 바뀌어요. webRoot는 주소의 맨 앞 슬래시가 VS Code로 연 폴더라고 알려 줘요. 수업 파일 그대로 쓰면 고칠 곳은 없어요." + DRAW)

o = [sec("relfile")] + head(EB2, "${relativeFile}은 지금 연 파일 이름으로 바뀌어요", K2)
o.append(strip(96, 210, 1728, 120, [seg([('"url": "', W_), ("http://127.0.0.1:3000/", "#8FD8DE"), ("${relativeFile}", "#F2C46D"), ('",', W_)], 40)]))
o.append(strip(96, 350, 1728, 120, [seg([('"webRoot": "', W_), ("${workspaceFolder}", "#B8E8BE"), ('"', W_)], 40)], attrs=fade(3)))
RH_ = ["지금 연 파일", "${relativeFile}", "F5로 열리는 주소"]
RW_ = [360, 360, 900]
RROWS = [("index.html", "index.html", "http://127.0.0.1:3000/index.html"), ("about.html", "about.html", "http://127.0.0.1:3000/about.html")]
o += plain_rows(96, 540, 1728, RROWS, RW_, 1, 80, RH_, 30, mono_cols=(0, 1, 2))
o.append(label(96, 760, "about.html은 56에서 만들 두 번째 페이지예요.", GRAY, 24, fade(2)))
o.append(tag(96 + tw('"webRoot": "', 40) + 48 + tw("${workspaceFolder}", 40) + 40, 410, "VS Code로 연 폴더 (~/profile)", "#1F8A4C", 3, 28))
o.append(caption("그래서 index.html을 연 채로 F5를 누르면 index.html이 열려요.", 930, 4))
W("relfile", o, "달러와 중괄호로 감싼 이름은 VS Code가 F5를 누르는 순간 실제 값으로 바꿔 넣는 자리예요. relativeFile은 지금 편집기에서 연 파일이 연 폴더 기준으로 어디 있는지예요. index.html을 연 채로 F5를 누르면 주소 끝이 index.html이 되고, about.html을 열고 누르면 about.html이 돼요. 그래서 파일이 늘어나도 launch.json을 고칠 필요가 없어요. workspaceFolder는 VS Code로 연 폴더, 곧 profile 폴더예요. 폴더를 안 열면 이 값을 정할 수 없어서 5파트의 오류가 나요.")

o = [sec("f5")] + head(EB2, "Live Preview를 켜고 F5를 누르면 Chrome 새 창이 열려요", K2)
STEPS5 = [("Live Preview 켜기", "Show Preview 버튼 (서버가 켜져요)"), ("index.html 탭 고르기", "열고 싶은 파일을 앞에 둬요"), ("F5 누르기", "Mac은 F5, 안 되면 fn+F5"), ("Chrome 새 창 확인", "주소 127.0.0.1:3000/index.html")]
for k, (h_, d) in enumerate(STEPS5):
    y = 230 + k * 160
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:760px;height:140px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + num(k + 1, K2, 40) + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:34px;font-weight:700;color:{INK};white-space:nowrap", e(h_)) + p(f"font-size:26px;color:{SUB};white-space:nowrap", e(d)) + '</div></div>')
o.append(keys(3, 640, 230 + 2 * 160 + 40, "F5"))
o.append(chrome(940, 230, 884, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 150, attrs=SLIDE(4, 300, 200), tid="w-f5", url_color=SRV, body_h=420))
o.append(note(940, 230 + CHROME_TOP + 420 + 26, 884, "메뉴로는 Run > Start Debugging이에요. 끝낼 땐 Chrome 창을 닫아요.", SUB, 26, fade(4)))
o.append(caption("서버를 먼저 켜고 F5예요. 순서가 바뀌면 5파트의 연결 오류가 나요.", 930, 5))
W("f5", o, "실제로 열어 봐요. 먼저 Live Preview의 Show Preview를 눌러 서버를 켜요. 그다음 열고 싶은 index.html 탭을 앞에 두고 F5를 눌러요. Mac 키보드에서 F5가 다른 기능으로 잡혀 있으면 fn과 F5를 같이 눌러요. 메뉴로는 Run의 Start Debugging과 같아요. 잠시 뒤 Chrome 새 창이 열리고 주소가 127.0.0.1:3000/index.html이에요. 탭에 페이지 제목이 보여요. 다 보면 Chrome 창을 닫아요. 서버를 켜기 전에 F5를 누르면 연결 오류가 나는데, 5파트에서 봐요." + SHOT)

# ---------- part 3 ----------
o = [sec("tag")] + head(EB3, "여는 태그, 내용, 닫는 태그를 합쳐 요소라고 불러요", K3)
TS, TFS = 300, 80
tx0 = 960 - tw("<h1>김하늘</h1>", TFS) / 2
o.append(strip(96, 230, 1728, 200, [seg([("<h1>", "#8FB7FF"), ("김하늘", CV), ("</h1>", "#8FB7FF")], TFS)], center=True))
x_open, x_con, x_close = tx0 + tw("<h1>", TFS) / 2, tx0 + tw("<h1>", TFS) + tw("김하늘", TFS) / 2, tx0 + tw("<h1>김하늘", TFS) + tw("</h1>", TFS) / 2
o.append(lead_down(1, x_open, 400, 480, TAGC, "여는 태그", 32, 240, "center"))
o.append(lead_down(2, x_con, 400, 480, CONC, "내용", 32, 120, "center"))
o.append(lead_down(3, x_close, 400, 480, TAGC, "닫는 태그 (/)", 32, 240, "center"))
bx0, bx1 = tx0 - 10, tx0 + tw("<h1>김하늘</h1>", TFS) + 10
o.append(f'<svg{fade(4)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><path d="M{bx0:.0f},580 L{bx0:.0f},610 L{bx1:.0f},610 L{bx1:.0f},580" fill="none" stroke="{INK}" stroke-width="4"/></svg>')
o.append(p(f"position:absolute;left:{bx0:.0f}px;top:630px;width:{bx1 - bx0:.0f}px;text-align:center;font-size:40px;font-weight:900;color:{INK}", "요소 (element)", fade(4)))
TAGS3 = [("h1", "가장 큰 제목 (heading)"), ("p", "문단 (paragraph)"), ("title", "탭에 보이는 제목")]
o.append(f'<div{STAGGER(5, 120)} style="position:absolute;left:96px;top:760px;width:1728px;display:flex;flex-direction:row;gap:60px;justify-content:center">'
         + "".join(f'<div style="display:flex;flex-direction:row;align-items:center;gap:14px">' + word(f"<{t}>", TAGC, K1BG, 30, True) + p(f"font-size:28px;color:{SUB};white-space:nowrap", e(d)) + '</div>' for t, d in TAGS3) + '</div>')
o.append(caption("태그 이름은 꺾쇠 &lt; &gt; 안에 적고, 닫는 태그에는 / 를 붙여요.", 930, 6))
W("tag", o, "h1 줄 하나를 뜯어 봐요. 꺾쇠 안에 h1을 적은 앞부분이 여는 태그예요. 여기서부터 제목이 시작된다는 표시예요. 가운데 김하늘이 내용이고, 꺾쇠 안에 슬래시와 h1을 적은 뒷부분이 닫는 태그예요. 제목이 여기서 끝난다는 표시예요. 여는 태그부터 닫는 태그까지 한 덩어리를 요소라고 불러요. 그래서 h1 요소, p 요소라고 말해요. 오늘은 제목 h1, 문단 p, 탭 제목 title을 써요. 다른 글자 태그는 55에서 더 배워요.", ("p3", "HTML 뼈대"))

o = [sec("attr")] + head(EB3, "여는 태그 안에 속성을 적고, 내용 없는 요소는 닫는 태그가 없어요", K3)
AFS = 54
a1 = [("<html ", "#8FB7FF"), ("lang", "#F2C46D"), ("=", W_), ('"ko"', "#F2A36D"), (">", "#8FB7FF")]
o.append(strip(96, 210, 1728, 140, [seg(a1, AFS)]))
ax = 96 + 48
o.append(lead_down(1, ax + tw("<html ", AFS) + tw("lang", AFS) / 2, 320, 450, ATTC, "속성 이름: 이 페이지의 언어", 30))
o.append(lead_down(1, ax + tw('<html lang=', AFS) + tw('"ko"', AFS) / 2, 320, 380, ATTC, '값: 큰따옴표 안에 적어요 (ko는 한국어)', 30))
a2 = [("<meta ", "#8FB7FF"), ("charset", "#F2C46D"), ("=", W_), ('"UTF-8"', "#F2A36D"), (" />", "#8FB7FF")]
o.append(strip(96, 560, 1728, 140, [seg(a2, AFS)], attrs=rise(2)))
o.append(lead_down(3, ax + tw('<meta charset="UTF-8"', AFS) + tw(" />", AFS) / 2 + 10, 670, 730, TAGC, "닫는 태그가 없어요. 내용이 없는 빈 요소예요", 30))
o.append(note(ax + tw('<meta charset="UTF-8"', AFS) + 10, 790, 900, "/> 는 Prettier가 붙인 표시예요. 없어도 브라우저는 같게 읽어요.", SUB, 26, fade(3)))
o.append(caption("속성은 이름=\"값\" 모양이에요. 태그에 정보를 하나 더 붙여요.", 930, 4))
W("attr", o, "여는 태그 안에는 속성을 적을 수 있어요. html 태그의 lang이 속성 이름이고, 등호 뒤 큰따옴표 안의 ko가 값이에요. 이 페이지가 한국어라는 정보를 붙인 거예요. 이름, 등호, 큰따옴표로 감싼 값 순서로 적어요. 아래 meta 태그는 charset이라는 속성 하나만 있고 내용이 없어요. 감쌀 내용이 없으니 닫는 태그도 없어요. 이런 요소를 빈 요소라고 해요. 끝의 공백과 슬래시는 Prettier가 붙인 표시인데, 있어도 없어도 브라우저는 똑같이 읽어요. charset의 뜻은 조금 뒤에서 봐요.")

o = [sec("emmet")] + head(EB3, "느낌표 하나와 Tab으로 뼈대를 한 번에 채워요", K3)
o.append(vsc(96, 210, 400, ["!"], "index.html", "html", 40, h=160))
o.append(keys(1, 540, 250, "!+Tab"))
o.append(note(820, 262, 1004, "VS Code에 들어 있는 Emmet 기능이에요. 따로 설치하지 않아요.", SUB, 26, fade(1)))
EX, EYY, EFS = 96, 410, 24
o.append(vsc(EX, EYY, 1728, EMMET_P, "index.html", "html", EFS, attrs=rise(1), tid="ed-em"))
o.append(vtint(2, EX, EYY, 1, "<html lang=", '"en"', ATTC, EFS))
o.append(tag(vx(EX, '<html lang="en">', EFS) + 30, vy(EYY, 1, EFS), '"ko"로 바꿔요', ATTC, 2, 26))
o.append(vband(3, EX, EYY, 1728, 4, 1, EFS, GRAY))
o.append(tag(vx(EX, '    <meta name="viewport" content="width=device-width, initial-scale=1.0" />', EFS) + 30, vy(EYY, 4, EFS), "휴대폰 화면용, 오늘은 지워요", GRAY, 3, 26))
o.append(vtint(4, EX, EYY, 5, "    <title>", "Document", ATTC, EFS))
o.append(tag(vx(EX, "    <title>Document</title>", EFS) + 30, vy(EYY, 5, EFS), "페이지 제목으로 바꿔요", ATTC, 4, 26))
o.append(caption("저장하면 Prettier가 정리해서 이 모양이 돼요. 세 군데만 고치면 우리 뼈대예요.", 900, 5))
W("emmet", o, "뼈대를 처음부터 손으로 다 칠 필요는 없어요. 빈 index.html에 느낌표 하나를 치고 Tab을 누르면 VS Code에 들어 있는 Emmet 기능이 뼈대를 채워 줘요. 오른쪽은 채운 뒤 저장해서 Prettier가 정리한 모양이에요. 그대로 쓰지 말고 세 군데를 고쳐요. lang의 en은 영어라서 한국어 ko로 바꿔요. viewport가 적힌 meta 줄은 휴대폰 화면에 맞추는 설정인데, 이 과정에서는 다루지 않아서 지워요. title의 Document는 내 페이지 제목으로 바꿔요. Emmet이 채운 직후에는 들여쓰기가 네 칸인데, 저장하면 Prettier가 두 칸으로 바꿔요." + PRET + DRAW)

o = [sec("skeleton")] + head(EB3, "뼈대는 상자 안의 상자예요: html 안에 head와 body", K3)
SKX, SKY, SKF = 96, 200, 26
o.append(vsc(SKX, SKY, 880, PROFILE, "index.html", "html", SKF, tid="ed-sk"))
o.append(tag(SKX + 880 + 16, vy(SKY, 0, SKF), "HTML 문서라는 선언", GRAY, 1, 24))
for od, c_, ls in [(2, TAGC, (1, 11)), (3, OR, (2, 5)), (4, GR, (6, 10))]:
    for ln in ls:
        o.append(vband(od, SKX, SKY, 880, ln, 1, SKF, c_))
BXL = 1290
o.append(f'<div{rise(2)} style="position:absolute;left:{BXL}px;top:260px;width:534px;height:640px;border:5px solid {TAGC};border-radius:22px;background:#FFFFFF">'
         + p(f"position:absolute;left:24px;top:14px;font-family:{MONO};font-size:30px;font-weight:700;color:{TAGC}", "html") + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:{BXL + 30}px;top:330px;width:474px;height:200px;border:5px solid {OR};border-radius:18px;background:{K2BG}">'
         + p(f"position:absolute;left:22px;top:12px;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", "head")
         + p(f"position:absolute;left:22px;top:66px;font-size:24px;color:{SUB}", "페이지 정보 (화면에 안 나와요)")
         + chips(22, 116, [word("meta", INK, "#FFFFFF", 24, True), word("title", INK, "#FFFFFF", 24, True)]).replace("position:absolute;left:22px", "position:absolute;left:22px") + '</div>')
o.append(f'<div{rise(4)} style="position:absolute;left:{BXL + 30}px;top:560px;width:474px;height:310px;border:5px solid {GR};border-radius:18px;background:{GRBG}">'
         + p(f"position:absolute;left:22px;top:12px;font-family:{MONO};font-size:28px;font-weight:700;color:{GR}", "body")
         + p(f"position:absolute;left:22px;top:66px;font-size:24px;color:{SUB}", "화면에 나오는 내용")
         + f'<div style="position:absolute;left:22px;top:116px;display:flex;flex-direction:column;gap:12px">' + word("<!-- 주석 -->", GRAY, "#FFFFFF", 24, True) + word("h1", INK, "#FFFFFF", 24, True) + word("p", INK, "#FFFFFF", 24, True) + '</div></div>')
o.append(caption("28의 들여쓰기처럼 상자 안에 상자가 들어 있어요. 닫는 태그가 상자의 끝이에요.", 930, 5))
W("skeleton", o, "Emmet으로 만들고 고친 뼈대를 한 줄씩 봐요. 첫 줄 doctype은 이 파일이 HTML이라고 알려 주는 선언이에요. 늘 맨 위에 한 번 적어요. 그 아래 html 요소가 페이지 전체를 감싸는 가장 큰 상자예요. html 상자 안에는 head와 body 두 상자가 들어 있어요. head에는 글자 방식과 탭 제목 같은 페이지 정보를 넣고, body에는 화면에 나올 내용을 넣어요. 28에서 들여쓰기를 상자 안의 상자로 읽었던 것과 같아요. 파이썬은 들여쓰기가 상자를 정했지만, HTML은 여는 태그와 닫는 태그가 상자를 정해요.")

o = [sec("headbody")] + head(EB3, "head의 title은 탭 이름이 되고, body는 화면에 나와요", K3)
HBX, HBY, HBF = 96, 210, 26
o.append(vsc(HBX, HBY, 860, PROFILE, "index.html", "html", HBF, tid="ed-hb"))
o.append(vtint(1, HBX, HBY, 4, "    <title>", "김하늘의 프로필", OR, HBF))
o.append(chrome(1000, 240, 824, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 150, tid="w-hb", body_h=420))
o.append(link(1, vx(HBX, "    <title>김하늘의 프로필</title>", HBF) + 16, vy(HBY, 4, HBF), 1000 + 30, 240 + 30, OR, 4))
o.append(box(1, 1000 + 14, 240 + 6, 440, 50, OR, 4, 10))
o.append(vband(2, HBX, HBY, 860, 7, 3, HBF, GR))
o.append(box(2, 1000 + 8, 240 + CHROME_TOP + 6, 816, 230, GR, 4, 10))
o.append(label(1000, 240 + CHROME_TOP + 420 + 30, "주석은 화면에 안 나와요", GRAY, 28, fade(3)))
o.append(caption("head 안의 내용은 화면 대신 탭과 브라우저 설정에 쓰여요.", 930, 4))
W("headbody", o, "head와 body가 화면 어디에 나오는지 맞춰 봐요. head 안의 title에 적은 김하늘의 프로필은 페이지 본문이 아니라 브라우저 탭 이름으로 나와요. 1파트 첫 장에서 탭 이름이 주소로 나왔던 건 title이 없어서였어요. body 안의 h1과 p는 화면 본문에 나와요. 주석 줄도 body 안에 있지만 화면에는 보이지 않아요. 조금 뒤에서 봐요. 북마크나 검색 결과에 보이는 제목도 title에서 와요." + SHOT)

o = [sec("charset")] + head(EB3, "meta charset은 파일의 글자를 어떤 방식으로 읽을지 알려 줘요", K3)
o.append(strip(96, 210, 1728, 120, [seg([("<meta ", "#8FB7FF"), ("charset", "#F2C46D"), ("=", W_), ('"UTF-8"', "#F2A36D"), (" />", "#8FB7FF")], 44)]))
CY_ = 470
o.append(p(f"position:absolute;left:96px;top:{CY_ - 70}px;font-size:28px;font-weight:700;color:{SUB}", "글자", fade(1)))
o.append(p(f"position:absolute;left:96px;top:{CY_}px;width:180px;height:180px;border-radius:20px;border:4px solid {INK};background:#FFFFFF;font-size:110px;font-weight:700;line-height:170px;text-align:center;color:{INK}", "김", fade(1)))
o.append(arrow(90, "#9AA0AB", rise(1), f"position:absolute;left:300px;top:{CY_ + 75}px"))
o.append(p(f"position:absolute;left:420px;top:{CY_ - 70}px;font-size:28px;font-weight:700;color:{SUB}", "파일에 저장된 숫자 (UTF-8)", rise(1)))
o += boxes(["EA", "B9", "80"], 420, CY_ + 40, 150, 100, OR, K2BG, fs=44, attrs=[rise(1)] * 3)
o.append(arrow(90, "#9AA0AB", rise(2), f"position:absolute;left:920px;top:{CY_ + 75}px"))
o.append(f'<div{rise(2)} style="position:absolute;left:1040px;top:{CY_ - 20}px;width:784px;height:110px;border-radius:18px;border:4px solid {GR};background:{GRBG};display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 30px">'
         + p(f"font-size:28px;font-weight:700;color:{GR};white-space:nowrap", "UTF-8로 읽으면") + p(f"font-size:64px;font-weight:700;color:{INK}", "김") + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:1040px;top:{CY_ + 130}px;width:784px;height:110px;border-radius:18px;border:4px solid {RED};background:{K5BG};display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 30px">'
         + p(f"font-size:28px;font-weight:700;color:{RED};white-space:nowrap", "다른 방식으로 읽으면") + p(f"font-family:serif;font-size:56px;font-weight:700;color:{INK}", "ê¹€") + '</div>')
o.append(note(96, 790, 1728, "VS Code는 UTF-8로 저장해요. 아래 상태 표시줄에 UTF-8이 보여요.", SUB, 28, fade(4)))
o.append(caption("그래서 head 맨 위에 charset을 적어 둬요. 빠뜨린 화면은 5파트에서 봐요.", 930, 5))
W("charset", o, "컴퓨터는 글자를 숫자로 바꿔서 파일에 저장해요. 김이라는 글자는 UTF-8 방식으로 EA, B9, 80 세 개의 숫자가 돼요. 브라우저는 파일을 받으면 이 숫자들을 다시 글자로 읽어야 하는데, 어떤 방식으로 저장했는지 모르면 다른 방식으로 읽을 수 있어요. 같은 숫자를 서유럽 글자 방식으로 읽으면 이상한 글자 세 개가 돼요. meta charset UTF-8은 이 파일을 UTF-8로 읽으라고 알려 주는 줄이에요. VS Code는 기본으로 UTF-8로 저장해서, 창 아래 상태 표시줄에 UTF-8이 보여요. 오른쪽 아래 깨진 글자는 5파트에서 실제로 찍은 화면의 첫 글자와 같아요.")

o = [sec("comment")] + head(EB3, "주석은 나를 위한 메모예요. 화면에 나오지 않아요", K3)
CMX, CMY, CMF = 96, 210, 26
o.append(vsc(CMX, CMY, 880, PROFILE, "index.html", "html", CMF, tid="ed-cm"))
o.append(vtint(1, CMX, CMY, 7, "    ", "<!-- 자기소개 -->", COMC, CMF))
o.append(tag(vx(CMX, "    <!-- 자기소개 -->", CMF) + 30, vy(CMY, 7, CMF), "<!-- 와 --> 사이", COMC, 1, 26))
o.append(chrome(1020, 240, 804, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 150, tid="w-cm", attrs=rise(2)))
o.append(label(1020, 240 + CHROME_TOP + 150 * 3 * 804 / SHOT_W + 24, "↑ 자기소개라는 글자가 없어요", COMC, 28, fade(2)))
o.append(cmdrow(1020, 720, "줄 주석 넣고 빼기", "Ctrl+/", "Cmd+/", attrs=fade(3)))
o.append(caption("무엇을 적은 부분인지 남겨 두면 나중에 찾기 쉬워요.", 930, 4))
W("comment", o, "느낌표와 줄표 두 개로 열고 줄표 두 개로 닫은 부분이 주석이에요. 브라우저는 주석을 읽고 지나가서 화면에 아무것도 보이지 않아요. 오른쪽 화면에 자기소개라는 글자가 없어요. 파이썬의 샵 주석처럼 코드를 읽을 사람을 위한 메모예요. VS Code에서 줄에 커서를 두고 Windows Ctrl+슬래시, Mac Cmd+슬래시를 누르면 주석이 생기고, 한 번 더 누르면 풀려요. 다만 6파트에서 볼 소스 보기로는 누구나 주석을 읽을 수 있어서 비밀번호 같은 건 적지 않아요." + SHOT)

o = [sec("indent")] + head(EB3, "들여쓰기는 사람을 위한 거예요. 브라우저는 같게 그려요", K3)
IFS = 18
o.append(vsc(96, 224, 840, FLAT, "flat.html", "html", IFS, tid="ed-flat"))
o.append(vsc(984, 224, 840, PROFILE, "index.html", "html", IFS, tid="ed-ind", attrs=rise(1)))
o.append(label(96, 182, "들여쓰기 없음", GRAY, 26))
o.append(label(984, 182, "Prettier로 들여 쓴 파일", GR, 26, rise(1)))
BYI = 224 + VTH + 32 + 12 * 27 + 22
o.append(chrome(96, BYI, 840, "김하늘의 프로필", "127.0.0.1:3000/flat.html", "flat.png", 115, attrs=rise(2)))
o.append(chrome(984, BYI, 840, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 115, attrs=rise(2)))
o.append(p(f"position:absolute;left:910px;top:{BYI + 170}px;width:100px;text-align:center;font-size:60px;font-weight:900;color:{GR}", "=", fade(3)))
o.append(caption("브라우저는 줄바꿈과 앞 칸을 무시해요. 들여 쓰는 건 상자를 눈으로 찾기 위해서예요.", 968, 4))
W("indent", o, "왼쪽은 들여쓰기를 하나도 안 한 파일, 오른쪽은 Prettier가 두 칸씩 들여 쓴 파일이에요. 두 파일을 브라우저로 열면 화면이 똑같아요. 브라우저는 태그만 보고 상자를 나누고, 줄 앞의 빈칸은 무시해요. 28의 파이썬과 다른 점이에요. 파이썬에서는 들여쓰기가 틀리면 IndentationError가 났지만, HTML은 오류 없이 그대로 그려요. 그래도 들여 쓰면 어느 태그가 어느 상자 안에 있는지 눈으로 바로 보여요. 그래서 저장할 때마다 Prettier가 맞춰 주게 설정했어요. 아래 두 화면은 실제로 찍은 결과예요." + SHOT)

# DevTools (drawn, light theme like Chrome's default)
o = [sec("devtools")] + head(EB3, "F12 개발자 도구는 브라우저가 이해한 상자를 보여 줘요", K3)
o.append(cmdrow(96, 200, "개발자 도구", "F12", "Cmd+Option+I"))
DW = 820
o.append(chrome(96, 290, DW, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 150, tid="w-dt", body_h=360))
k_ = DW / SHOT_W
o.append(f'<div{fade(2)} style="position:absolute;left:{96 + 2 + 8 * 3 * k_:.0f}px;top:{290 + 2 + CHROME_TOP + 21.4 * 3 * k_:.0f}px;width:{(560 - 16) * 3 * k_:.0f}px;height:{44 * 3 * k_:.0f}px;background:rgba(111,168,220,0.45)"></div>')
o.append(p(f"position:absolute;left:{96 + DW - 190}px;top:{290 + 2 + CHROME_TOP + 21.4 * 3 * k_ + 12:.0f}px;font-size:22px;font-weight:700;color:#FFFFFF;background:#333;border-radius:6px;padding:2px 12px;white-space:nowrap", "h1  544 × 44", fade(2)))
DT = [("<!DOCTYPE html>", 0, False), ('<html lang="ko">', 0, False), ("▶ <head>…</head>", 1, False), ("▼ <body>", 1, False), ("<!-- 자기소개 -->", 2, False),
      ("<h1>김하늘</h1>", 2, True), ("<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>", 2, False), ("</body>", 1, False), ("</html>", 0, False)]


def dt_html(t_):
    o_ = []
    for m in re.finditer(r'(<!--.*?-->)|(</?[\w!]+|>|…)|(\s[\w-]+)(=)("[^"]*")|([▶▼] )|([^<>…]+)', t_):
        if m.group(1):
            o_.append(f'<span style="color:#236E25">{e(m.group(1))}</span>')
        elif m.group(2):
            o_.append(f'<span style="color:#881280">{e(m.group(2))}</span>')
        elif m.group(3):
            o_.append(f'<span style="color:#994500">{e(m.group(3))}</span><span style="color:#881280">=</span><span style="color:#1A1AA6">{e(m.group(5))}</span>')
        elif m.group(6):
            o_.append(f'<span style="color:#6E6E6E">{m.group(6)}</span>')
        else:
            o_.append(f'<span style="color:#222">{e(m.group(7))}</span>')
    return "".join(o_)


DX = 960
rows_ = []
for t_, d, sel_ in DT:
    rows_.append(p(f"padding-left:{24 + d * 34}px;font-family:{MONO};font-size:22px;line-height:44px;white-space:pre;background:{'#CFE8FC' if sel_ else 'transparent'}", dt_html(t_), ' id="dt-sel"' if sel_ else ""))
o.append(f'<div{SLIDE(1, 200, 0)} style="position:absolute;left:{DX}px;top:290px;width:864px;height:540px;background:#FFFFFF;border:2px solid #C9CED8;border-radius:16px;overflow:hidden;display:flex;flex-direction:column">'
         + f'<div style="height:52px;background:#F1F3F4;border-bottom:2px solid #E3E5E8;display:flex;flex-direction:row;align-items:center;gap:30px;padding:0 24px">'
         + p(f"font-size:22px;font-weight:700;color:#1A73E8;border-bottom:3px solid #1A73E8;line-height:46px", "Elements") + p("font-size:22px;color:#5F6368", "Console") + p("font-size:22px;color:#5F6368", "Sources") + '</div>'
         + '<div style="padding:14px 0;display:flex;flex-direction:column">' + "".join(rows_) + '</div></div>')
o.append(spot(2, target="dt-sel", pad=6))
o.append(spot_off(3))
o.append(caption("코드 줄에 마우스를 올리면 왼쪽 화면에서 그 상자가 파랗게 칠해져요.", 930, 3))
W("devtools", o, "Chrome에서 F12를 누르면 개발자 도구가 열려요. Mac은 Cmd+Option+I예요. Elements 탭에는 브라우저가 HTML을 읽고 만든 상자들이 나무 모양으로 보여요. 화살표를 눌러 상자를 열고 닫을 수 있어요. h1 줄에 마우스를 올리면 화면에서 h1이 차지한 상자가 파랗게 칠해져요. 그래서 이 코드가 화면 어디인지 바로 찾을 수 있어요. 여기서 고친 글자는 화면에만 잠깐 바뀌고 파일에는 남지 않아요. 고칠 땐 VS Code에서 고쳐요. 개발자 도구 화면은 실제 화면을 보고 그린 그림이고, 왼쪽 페이지는 실제로 찍었어요.")

o = [sec("source")] + head(EB3, "페이지 소스 보기는 서버가 보낸 파일을 그대로 보여 줘요", K3)
o.append(cmdrow(96, 200, "페이지 소스 보기", "Ctrl+U", "Cmd+Option+U"))
o.append(chrome(96, 290, 1060, "view-source:127.0.0.1:3000/index.html", "view-source:127.0.0.1:3000/index.html", "source.png", 250, tid="w-src"))
CMPX = 1220
o.append(f'<div{rise(1)} style="position:absolute;left:{CMPX}px;top:300px;width:604px;display:flex;flex-direction:column;gap:14px">'
         + p(f"font-size:32px;font-weight:700;color:{INK}", "소스 보기 (Ctrl+U)") + p(f"font-size:28px;line-height:1.45;color:{SUB};word-break:keep-all", "서버가 보낸 파일 글자 그대로예요. doctype도 소문자 그대로, 줄 번호가 붙어요.") + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:{CMPX}px;top:560px;width:604px;display:flex;flex-direction:column;gap:14px">'
         + p(f"font-size:32px;font-weight:700;color:{INK}", "개발자 도구 (F12)") + p(f"font-size:28px;line-height:1.45;color:{SUB};word-break:keep-all", "브라우저가 이해한 상자예요. 고친 모양이 다를 수 있어요.") + '</div>')
o.append(caption("둘이 다르면 브라우저가 내 코드를 다르게 이해한 거예요. 5파트에서 써먹어요.", 930, 3))
W("source", o, "페이지에서 오른쪽 클릭하고 페이지 소스 보기를 고르거나 Windows Ctrl+U, Mac Cmd+Option+U를 누르면 서버가 보낸 HTML 파일이 글자 그대로 보여요. 줄 번호가 붙고, Prettier가 바꾼 소문자 doctype도 그대로예요. 개발자 도구는 브라우저가 이 파일을 읽고 이해한 결과라서, 실수가 있으면 두 화면이 달라져요. 5파트에서 닫는 태그를 빠뜨렸을 때 이 차이로 원인을 찾아요. 남의 페이지도 소스를 볼 수 있으니 공부할 때 써 봐요. 소스 화면은 실제 Chromium으로 찍었어요.")

# ---------- part 4 ----------
o = [sec("cmp-indent")] + head(EB4, "28의 파이썬은 들여쓰기가 상자를 정하고, HTML은 태그가 정해요", K4)
o.append(label(96, 210, "28 파이썬", INK, 30))
o.append(vsc(96, 260, 840, ["for x in [1, 2]:", "print(x)"], "main.py", "py", 30))
o.append(mono(96, 470, ['  File "main.py", line 2', "    print(x)", "    ^^^^^", "IndentationError: expected an indented block", "after 'for' statement on line 1"], 22, 1.45, RED, w=840))
o.append(label(984, 210, "54 HTML", INK, 30, rise(1)))
o.append(vsc(984, 260, 840, ["<body>", "<h1>김하늘</h1>", "</body>"], "index.html", "html", 30, attrs=rise(1)))
o.append(chrome(984, 500, 840, "127.0.0.1:3000/index.html", "127.0.0.1:3000/index.html", "bodyflat.png", 60, attrs=rise(1)))
o += plain_rows(96, 740, 1728, [("상자를 정하는 것", "들여쓰기 (4칸)", "여는 태그와 닫는 태그"), ("들여쓰기가 틀리면", "IndentationError", "오류 없이 그려요")], [440, 600, 600], 2, 76, None, 30)
o.append(caption("HTML도 두 칸씩 들여 쓰는 건 사람이 상자를 빨리 찾게 하려고예요.", 960, 4))
W("cmp-indent", o, "28에서 들여쓰기를 상자 안의 상자로 읽었어요. 파이썬은 들여쓰기 자체가 문법이라서, for 아래 줄을 들여 쓰지 않으면 IndentationError가 나요. HTML은 여는 태그와 닫는 태그가 상자를 정해요. 그래서 body 안의 h1을 들여 쓰지 않아도 오류 없이 제목이 나와요. 둘 다 들여 쓰는 건 같지만, 파이썬은 컴퓨터가 읽는 규칙이고 HTML은 사람이 읽기 위한 약속이에요. 파이썬 오류와 HTML 화면은 실제로 실행하고 찍은 결과예요.", ("p4", "앞에서 배운 것과 비교"))

o = [sec("cmp-json")] + head(EB4, "launch.json은 15의 딕셔너리, 13의 리스트와 모양이 같아요", K4)
o.append(label(96, 210, "launch.json (JSON)", INK, 30))
o.append(vsc(96, 260, 840, ['{', '  "type": "chrome",', '  "request": "launch",', '  "configurations": [ {...} ]', '}'], "launch.json", "json", 28))
o.append(label(984, 210, "15 파이썬 딕셔너리", INK, 30, rise(1)))
o.append(vsc(984, 260, 840, ['config = {', '    "type": "chrome",', '    "request": "launch",', '    "configurations": [{...}]', '}'], "main.py", "py", 28, attrs=rise(1)))
o += plain_rows(96, 600, 1728, [("{ }", "키와 값 짝 (15 딕셔너리)", "같아요"), ("[ ]", "여러 개를 차례로 (13 리스트)", "같아요"), ("키 따옴표", "늘 큰따옴표", "작은따옴표도 돼요"), ("참과 거짓", "true, false", "True, False")],
                [300, 700, 600], 2, 70, ["", "JSON", "파이썬"], 30, mono_cols=())
o.append(caption("JSON은 설정과 데이터를 글자로 주고받는 형식이에요.", 960, 6))
W("cmp-json", o, "launch.json의 json은 JSON이라는 글자 형식이에요. 중괄호 안에 키와 값을 짝지어 적는 모양이 15의 딕셔너리와 같고, 대괄호 안에 여러 개를 차례로 넣는 모양이 13의 리스트와 같아요. configurations는 15에서 본 딕셔너리 리스트예요. 다른 점도 있어요. JSON은 키와 글자 값을 늘 큰따옴표로 감싸고, 참과 거짓을 소문자 true, false로 적어요. 쉼표 하나만 빠져도 VS Code가 빨간 밑줄로 알려 줘요. settings.json도 같은 형식이에요.")

o = [sec("cmp-server")] + head(EB4, "Live Preview는 31의 nginx처럼 폴더의 파일을 그대로 보내요", K4)
SV = [("하는 일", "폴더의 파일을 그대로 보내요", "폴더의 파일을 그대로 보내요"), ("켜는 법", "docker compose up -d", "Show Preview 버튼"),
      ("주소", "localhost:8080", "127.0.0.1:3000"), ("맡은 폴더", "~/cafe/site", "~/profile (연 폴더)"), ("쓰는 곳", "실제 서비스", "만들면서 확인할 때")]
o += plain_rows(96, 230, 1728, SV, [300, 680, 680], 1, 100, ["", "31 nginx", "54 Live Preview"], 32, mono_cols=())
o.append(box(6, 90, 230 + 58 + 4, 1740, 92, GR, 5, 12))
o.append(note(96, 830, 1728, "localhost와 127.0.0.1은 둘 다 내 컴퓨터를 가리켜요.", SUB, 28, fade(6)))
o.append(caption("둘 다 웹 서버라서 브라우저 입장에서는 하는 일이 같아요.", 930, 7))
W("cmp-server", o, "31에서 nginx를 카운터에 비유했어요. 있는 파일을 그대로 건네주는 웹 서버였어요. Live Preview도 같은 웹 서버예요. 다른 점은 켜는 법과 쓰는 곳이에요. nginx는 Docker로 켜서 실제 서비스에 쓰고, Live Preview는 VS Code 버튼으로 켜서 만들면서 확인할 때 써요. 주소도 localhost 8080과 127.0.0.1 3000으로 달라 보이지만, localhost와 127.0.0.1은 둘 다 내 컴퓨터를 뜻해요. 그래서 오늘 만든 페이지를 31의 site 폴더에 넣으면 nginx로도 똑같이 보여요.")

# ---------- part 5 ----------
o = [sec("e-charset")] + head(EB5, "charset 줄이 빠지면 한글이 깨질 수 있어요", K5)
ECX, ECY, ECF = 96, 210, 22
o.append(vsc(ECX, ECY, 760, NOCH, "index.html", "html", ECF))
o.append(f'<div style="position:absolute;left:{ECX + 80}px;top:{vy(ECY, 3, ECF) - 2 - ECF * 0.75:.0f}px;width:240px;height:4px;background:{RED}"></div>')
o.append(label(ECX, ECY + VTH + 32 + 11 * 33 + 20, "↑ 3번 줄 아래에 meta charset 줄이 없어요", RED, 26))
BW = 940
bimg = f'<img src="data:image/png;base64,{shot_uri("nocharset.png", 150)}" style="position:absolute;left:0;top:0;width:{BW}px">'
gimg = f'<img src="data:image/png;base64,{shot_uri("profile.png", 150)}" style="position:absolute;left:0;top:0;width:{BW}px">'
o.append(chrome(884, 210, BW, "ê¹€í•˜ëŠ˜ì˜ í”„ë¡œí•„", "127.0.0.1:3000/index.html", inner="", body_h=150 * 3 * BW / SHOT_W, tid="w-cs"))
o.append(compare("cmp-cs", 884 + 2, 210 + 2 + CHROME_TOP, BW - 4, int(150 * 3 * BW / SHOT_W) - 2, bimg, gimg, 55))
o.append(note(884, 210 + CHROME_TOP + 150 * 3 * BW / SHOT_W + 24, BW, "가운데 막대를 끌어 보세요. 왼쪽은 깨진 화면, 오른쪽은 charset을 넣은 화면이에요.", SUB, 24))
o.append(shake(1, "w-cs"))
o.append(fix(96, 790, "(빠짐)", '<meta charset="UTF-8" />', 2, 32))
o.append(caption("오류 메시지 없이 글자만 깨져요. head 맨 위에 charset부터 확인해요.", 930, 3))
W("e-charset", o, "head에서 meta charset 줄을 빠뜨린 파일이에요. 글자 방식을 알려 주지 않는 서버로 열었더니 탭 이름과 본문이 모두 이상한 글자로 나왔어요. 3파트에서 본 것처럼 브라우저가 UTF-8 숫자를 서유럽 글자 방식으로 읽은 거예요. 오류 메시지는 없어요. 서버나 브라우저에 따라 charset 없이도 멀쩡히 보일 때가 있어요. 파일을 더블클릭해서 열었을 땐 Chrome이 UTF-8로 짐작해서 멀쩡했어요. 그래도 다른 컴퓨터에서는 깨질 수 있으니 늘 head 맨 위에 적어요. 이 화면은 charset을 알려 주지 않는 연습용 서버로 실제 Chromium에서 찍었어요. 가운데 막대를 끌면 고친 화면과 비교할 수 있어요.", ("p5", "오류와 함정"))

o = [sec("e-unclosed")] + head(EB5, "닫는 태그를 빠뜨리면 오류 없이 모양이 이상해져요", K5)
EUX, EUY, EUF = 96, 210, 22
o.append(vsc(EUX, EUY, 820, UNCL, "index.html", "html", EUF))
o.append(f'<div style="position:absolute;left:{vx(EUX, "    <h1>김하늘", EUF) + 4:.0f}px;top:{vy(EUY, 8, EUF) - EUF * 0.75:.0f}px;width:{tw("</h1>", EUF) + 8:.0f}px;height:{EUF * 1.5:.0f}px;border:3px dashed {RED};border-radius:6px"></div>')
o.append(tag(vx(EUX, "    <h1>김하늘", EUF) + tw("</h1>", EUF) + 30, vy(EUY, 8, EUF), "</h1>이 없어요", RED, None, 24))
o.append(chrome(984, 210, 840, "김하늘의 프로필", "127.0.0.1:3000/index.html", "unclosed.png", 230, tid="w-uc"))
o.append(ring(1, 984 + 20, 210 + CHROME_TOP + 140, 780, 190, RED, 5))
DTU = [("▼ <h1>", 0), ("김하늘", 1), ("<p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>", 1), ("</h1>", 0)]
o.append(f'<div{rise(2)} style="position:absolute;left:984px;top:{210 + CHROME_TOP + 230 * 3 * 840 / SHOT_W + 24:.0f}px;width:840px;background:#FFFFFF;border:2px solid #C9CED8;border-radius:14px;padding:14px 0;display:flex;flex-direction:column">'
         + p(f"padding:0 20px 6px;font-size:20px;font-weight:700;color:#1A73E8", "개발자 도구 Elements")
         + "".join(p(f"padding-left:{20 + d * 34}px;font-family:{MONO};font-size:20px;line-height:36px;white-space:pre;background:{'#FCE8E6' if t_.startswith('<p>') else 'transparent'}", dt_html(t_)) for t_, d in DTU) + '</div>')
o.append(fix(96, 700, "<h1>김하늘", "<h1>김하늘</h1>", 3, 30, 860))
o.append(caption("이상하면 F12로 상자를 열어 봐요. p가 h1 상자 안에 들어가 있어요.", 950, 4))
W("e-unclosed", o, "h1의 닫는 태그를 빠뜨렸어요. 파이썬과 달리 오류 메시지가 없어요. 대신 아래 문단까지 크고 굵은 제목 글씨로 나와요. 개발자 도구로 열어 보면 이유가 보여요. 브라우저는 h1이 어디서 끝나는지 몰라서 아래 p까지 h1 상자 안에 넣었어요. 아래 개발자 도구 줄은 실제 Chromium이 만든 구조를 옮긴 거예요. 3파트에서 본 것처럼 소스 보기와 개발자 도구가 다르면 이런 실수를 의심해요. 닫는 태그를 넣으면 바로 고쳐져요. Prettier도 닫는 태그를 대신 넣어 주지는 않아요." + SHOT)

o = [sec("e-unsaved")] + head(EB5, "탭에 ●가 보이면 아직 파일에 저장되지 않았어요", K5)
UNS = PROFILE[:10] + ["    <p>취미는 사진 찍기예요.</p>"] + PROFILE[10:]
o.append(vsc(96, 210, 900, UNS, "index.html", "html", 24, dirty=True, tid="ed-us"))
o.append(vband(1, 96, 210, 900, 10, 1, 24, OR))
o.append(tag(96 + 330, 210 + VTH / 2, "● 저장 안 함", RED, 1, 26))
o.append(p(f"position:absolute;left:1040px;top:210px;font-size:28px;font-weight:700;color:{INK}", "파일에 저장된 내용", fade(2)))
o.append(term(1040, 260, 784, [("$", "cat ~/profile/index.html")] + [("o", l) for l in PROFILE], 20, attrs=fade(2)))
o.append(tag(1040 + 34 + tw("    <p>안녕하세요. AI 엔지니어를 꿈꾸는 김하늘이에요.</p>", 20) - 300, tline(260, 11, 20) + 14, "새 줄이 없어요", RED, 2, 24))
o.append(fix(96, 830, "● index.html", "× index.html  (Ctrl+S, Mac Cmd+S)", 3, 30))
o.append(caption("저장해야 파일에 남고, Prettier 정리도 저장할 때 돼요.", 940, 4))
W("e-unsaved", o, "새 문단을 한 줄 더했는데 탭에 동그라미가 떠 있어요. 아직 저장하지 않았다는 뜻이에요. 터미널에서 cat으로 파일을 보면 새 줄이 없어요. Live Preview 창은 설정에 따라 저장 전에도 바뀐 화면을 보여 줄 때가 있어서 저장했다고 착각하기 쉬워요. 하지만 VS Code를 닫거나 파일을 과제로 낼 때 남는 건 저장한 내용뿐이에요. Prettier 정리도 저장하는 순간에만 일어나요. Ctrl+S, Mac은 Cmd+S로 저장하면 동그라미가 X로 바뀌어요. cat 출력은 저장하기 전 파일을 실제로 찍은 결과예요." + DRAW)

o = [sec("e-refused")] + head(EB5, "서버를 켜기 전에 F5를 누르면 연결을 거부해요", K5)
ERR = (f'<div style="position:absolute;left:120px;top:60px;width:700px;display:flex;flex-direction:column;gap:22px">'
       + f'<div style="width:72px;height:72px;border-radius:12px;border:6px solid #5F6368;position:relative"><div style="position:absolute;left:16px;top:20px;width:28px;height:6px;background:#5F6368;transform:rotate(45deg)"></div><div style="position:absolute;left:16px;top:20px;width:28px;height:6px;background:#5F6368;transform:rotate(-45deg)"></div></div>'
       + p("font-size:40px;font-weight:500;color:#202124", "이 사이트에 연결할 수 없음")
       + p("font-size:26px;color:#5F6368", "<b>127.0.0.1</b>에서 연결을 거부했습니다.")
       + p("font-family:monospace;font-size:22px;color:#5F6368;margin-top:20px", "ERR_CONNECTION_REFUSED") + '</div>')
o.append(chrome(96, 210, 1000, "127.0.0.1", "127.0.0.1:3000/index.html", inner=ERR, body_h=500, tid="w-ref"))
o.append(shake(1, "w-ref"))
o.append(p(f"position:absolute;left:1160px;top:240px;width:664px;font-size:32px;font-weight:700;line-height:1.45;color:{INK};word-break:keep-all", "3000번에서 기다리는 서버가 아직 없어요", fade(2)))
for k, t_ in enumerate(["Live Preview의 Show Preview 누르기", "Chrome 창을 닫고 다시 F5"]):
    o.append(f'<div{rise(3)} style="position:absolute;left:1160px;top:{380 + k * 90}px;display:flex;flex-direction:row;align-items:center;gap:18px">' + num(k + 1, GR, 34) + p(f"font-size:30px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + '</div>')
o.append(note(1160, 580, 664, "VS Code를 껐다 켜면 서버도 꺼져요. 다시 켜고 F5를 눌러요.", SUB, 26, fade(3)))
o.append(caption("31에서 컨테이너가 꺼졌을 때 브라우저가 열리지 않던 것과 같아요.", 930, 4))
W("e-refused", o, "Live Preview 서버를 켜기 전에 F5를 누르면 Chrome 새 창에 이 사이트에 연결할 수 없음이 떠요. 127.0.0.1에서 연결을 거부했다는 말은 내 컴퓨터의 3000번에서 기다리는 서버가 없다는 뜻이에요. launch.json은 Chrome을 열어 줄 뿐 서버를 켜 주지 않아요. Show Preview를 눌러 서버를 켜고, 열린 Chrome 창을 닫은 뒤 다시 F5를 눌러요. VS Code를 다시 켜면 서버도 꺼져 있으니 다시 켜야 해요. 이 화면은 Chrome의 오류 화면을 보고 그린 그림이에요. 화면 자동 캡처에서는 이 오류 화면이 빈 화면으로 찍혀서 그렸어요.")

o = [sec("e-folder")] + head(EB5, "폴더를 안 열었으면 F5가 launch.json을 못 찾아요", K5)
o.append(f'<div style="position:absolute;left:96px;top:220px;width:520px;height:440px;background:{VBAR};border-radius:16px;padding:22px 26px;display:flex;flex-direction:column;gap:20px;box-shadow:0 10px 30px rgba(20,24,32,0.18)">'
         + p("font-size:20px;font-weight:700;letter-spacing:1px;color:#BBBBBB", "EXPLORER") + p("font-size:22px;font-weight:700;color:#CCCCCC", "⌄ NO FOLDER OPENED")
         + p("font-size:24px;line-height:1.45;color:#CCCCCC", "You have not yet opened a folder.") + f'<div>{vbtn("Open Folder", fs=24, attrs=chr(32) + "id=\"btn-of\"")}</div>' + '</div>')
QP = ["Web App (Chrome)", "Web App (Edge)", "Node.js", "Install an extension for HTML..."]
o.append(f'<div{rise(1)} style="position:absolute;left:680px;top:220px;width:1144px;background:{VBAR};border-radius:12px;padding:16px 0;box-shadow:0 14px 34px rgba(20,24,32,0.28);display:flex;flex-direction:column">'
         + f'<div style="margin:0 18px 10px;height:50px;background:#3C3C3C;border:2px solid #3794FF;border-radius:4px;display:flex;align-items:center;padding:0 16px">' + p("font-size:24px;color:#9DA1A6", "Select debugger") + '</div>'
         + "".join(p(f"padding:0 34px;font-size:26px;line-height:52px;color:#CCCCCC;background:{'#04395E' if i == 0 else 'transparent'}", e(q)) for i, q in enumerate(QP)) + '</div>')
o.append(tag(680 + 30, 220 + 16 + 66 + 4 * 52 + 50, "launch.json 대신 디버거를 고르라고 물어요", RED, 1, 28, lead=False))
o.append(cursor(2, target="btn-of"))
for k, t_ in enumerate(["Esc로 목록 닫기", "File > Open Folder로 profile 폴더 열기", ".vscode/launch.json 자리 확인하고 다시 F5"]):
    o.append(f'<div{rise(3)} style="position:absolute;left:680px;top:{620 + k * 76}px;display:flex;flex-direction:row;align-items:center;gap:18px">' + num(k + 1, GR, 32) + p(f"font-size:28px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + '</div>')
o.append(caption("파일 하나만 열었거나 launch.json이 .vscode 밖에 있으면 이렇게 돼요.", 930, 4))
W("e-folder", o, "index.html 파일 하나만 열고 F5를 누르면 VS Code가 launch.json을 찾지 못해요. launch.json은 연 폴더 안의 .vscode 폴더에서 읽기 때문이에요. 그러면 어떤 디버거로 실행할지 고르라는 목록이 떠요. 여기서 아무거나 고르지 말고 Esc로 닫아요. EXPLORER에 폴더가 없다고 나오면 Open Folder로 profile 폴더를 열고 다시 F5를 눌러요. 폴더를 열었는데도 이 목록이 뜨면 launch.json이 .vscode 폴더 밖에 있거나 이름이 다른 거예요. 목록에 나오는 항목은 설치한 확장에 따라 달라요." + DRAW)

o = [sec("e-formatter")] + head(EB5, "저장해도 정리가 안 되면 기본 포매터를 골랐는지 봐요", K5)
o.append(vsc(96, 220, 860, MESSY, "index.html", "html", 24))
o.append(f'<div{SLIDE(1, 300, 0)} style="position:absolute;left:1000px;top:220px;width:824px;background:{VBAR};border-radius:12px;padding:24px 28px;box-shadow:0 14px 34px rgba(20,24,32,0.28);display:flex;flex-direction:column;gap:20px">'
         + f'<div style="display:flex;flex-direction:row;gap:16px;align-items:flex-start">' + p("font-size:30px;color:#3794FF;line-height:1.2", "ⓘ") + p("font-size:24px;line-height:1.5;color:#CCCCCC", "There are multiple formatters for 'HTML' files. One of them should be configured as default formatter.") + '</div>'
         + f'<div style="display:flex;flex-direction:row;justify-content:flex-end">{vbtn("Configure...", fs=22, attrs=chr(32) + "id=\"btn-cf\"")}</div></div>')
o.append(cursor(2, target="btn-cf"))
o.append(note(1000, 520, 824, "HTML을 정리할 수 있는 확장이 여럿이라 무엇을 쓸지 묻는 알림이에요.", SUB, 26, fade(1)))
o.append(fix(1000, 620, "(없음)", "Prettier - Code formatter", 3, 26, 824))
o.append(note(1000, 720, 824, "Format On Save도 켜져 있는지 같이 봐요 (2파트 설정 두 개).", SUB, 26, fade(3)))
o.append(caption("Configure...를 누르고 Prettier - Code formatter를 고르면 돼요.", 930, 4))
W("e-formatter", o, "저장했는데 들여쓰기가 그대로이고 오른쪽 아래에 이런 알림이 뜨면, HTML을 정리할 수 있는 확장이 여러 개라서 VS Code가 무엇을 쓸지 묻는 거예요. Configure 버튼을 누르고 Prettier - Code formatter를 골라요. 2파트의 Default Formatter 설정과 같은 일을 해요. 알림 없이 정리만 안 되면 Format On Save가 꺼져 있는지 봐요. 알림 문구는 VS Code가 띄우는 문장을 옮겼어요." + DRAW)

# ---------- part 6 ----------
o = [sec("x-profile")] + head(EB6, "과제: 프로필 페이지의 첫 화면을 만들어요", K6)
XS = ["mkdir ~/profile, File > Open Folder", ".vscode/launch.json 넣기", "index.html에 ! + Tab", "lang ko, title, viewport 줄 지우기", "body에 주석, h1, p 적기", "저장, Show Preview, F5"]
for k, t_ in enumerate(XS):
    o.append(f'<div{rise(1)}{DELAY(k * 80)} style="position:absolute;left:96px;top:{220 + k * 96}px;width:760px;height:84px;display:flex;flex-direction:row;align-items:center;gap:22px;border-bottom:2px solid {LINE}">' + num(k + 1, K6, 34) + p(f"font-size:29px;font-weight:700;color:{INK};white-space:nowrap", e(t_)) + '</div>')
o.append(chrome(920, 220, 904, "김하늘의 프로필", "127.0.0.1:3000/index.html", "profile.png", 150, attrs=rise(2), tid="w-xp", body_h=300, url_color=SRV))
o.append(vsc(920, 220 + CHROME_TOP + 300 + 24, 904, PROFILE[7:10], "index.html", "html", 22, start=8, attrs=rise(3)))
o.append(caption("이름과 소개는 내 것으로 바꿔요. 55부터 이 페이지에 내용을 더해요.", 930, 4))
W("x-profile", o, "오늘 과제는 HTML 태그만 써서 간단한 프로필 페이지를 만드는 거예요. 첫 화면까지의 순서를 모았어요. profile 폴더를 만들어 열고, 수업에서 받은 launch.json을 .vscode 폴더에 넣어요. index.html에 느낌표와 Tab으로 뼈대를 채우고 lang, title을 고치고 viewport 줄을 지워요. body에 주석, 이름 h1, 소개 p를 적어요. 저장하고 Show Preview로 서버를 켠 뒤 F5로 Chrome에서 확인해요. 이름과 소개는 내 것으로 바꿔요. 55에서 글자 태그, 56에서 링크와 사진을 더해 이 페이지를 키워 나가요." + SHOT, ("p6", "실제 상황"))

o = [sec("x-cafe")] + head(EB6, "새 폴더 cafe-site에 카페 하루 소개 페이지를 만들어요", K6)
o.append(vsc(96, 210, 960, CAFE, "index.html", "html", 24, tid="ed-cafe"))
o.append(vtint(2, 96, 210, 4, "    <title>", "카페 하루", OR, 24))
o.append(explorer(1110, 210, 714, [(".vscode", 0, True, None, ""), ("launch.json", 1, False, "#E9C46A", ""), ("index.html", 0, False, "#FFFFFF", "")], "CAFE-SITE", h=250, fs=26))
o.append(tag(1110 + 340, ey(210, 1, 26), "profile에서 복사", K6, 1, 26))
o.append(chrome(1110, 490, 714, "카페 하루", "127.0.0.1:3000/index.html", "cafe.png", 160, attrs=rise(3), url_color=SRV, tid="w-cafe"))
o.append(box(3, 1110 + 14, 490 + 6, 440, 50, OR, 4, 10))
o.append(caption("폴더마다 .vscode를 복사하면 F5가 그 폴더의 파일을 열어요.", 940, 4))
W("x-cafe", o, "같은 방법으로 두 번째 페이지를 만들어요. 31의 cafe 폴더와 헷갈리지 않게 cafe-site라는 새 폴더를 만들고 VS Code로 열어요. profile 폴더의 .vscode 폴더를 통째로 복사해 넣으면 launch.json을 다시 만들 필요가 없어요. index.html에 뼈대를 채우고 title은 카페 하루, body에는 가게 소개 h1과 문단 두 개를 적었어요. 저장하고 Show Preview, F5를 누르면 오른쪽 아래처럼 나와요. 탭 이름이 카페 하루로 바뀐 걸 확인해요. Live Preview는 지금 연 폴더를 맡으니, profile 창은 닫고 열어요." + SHOT)

# ---------- closing ----------
o = [sec("trouble")] + head("정리", "막히면 저장, 서버, 폴더, charset 순서로 봐요", RED)
TBL = [("한글이 이상한 글자로 나와요", "head에 charset이 없어요", '<meta charset="UTF-8" />'),
       ("아래 글까지 제목처럼 커요", "닫는 태그가 빠졌어요 (F12로 확인)", "</h1>"),
       ("고쳤는데 파일에 없어요", "탭에 ●, 저장 안 했어요", "Ctrl+S (Mac Cmd+S)"),
       ("ERR_CONNECTION_REFUSED", "Live Preview 서버가 꺼져 있어요", "Show Preview 뒤 F5"),
       ("F5가 Select debugger를 물어요", "폴더를 안 열었거나 .vscode 밖이에요", "File > Open Folder"),
       ("저장해도 정리가 안 돼요", "기본 포매터나 Format On Save", "Prettier - Code formatter")]
for i, (q, a_, cmd) in enumerate(TBL):
    o.append(f'<div data-build-in="rise order {i + 1}" style="position:absolute;left:96px;top:{196 + i * 116}px;width:1728px;height:116px;display:flex;flex-direction:row;align-items:center;gap:26px;border-bottom:2px solid {LINE}">'
             + '<div style="flex:1;display:flex;flex-direction:column;gap:4px">' + p(f"{'font-family:' + MONO + ';' if q.isascii() else ''}font-size:26px;font-weight:700;color:{RED};white-space:nowrap", e(q)) + p(f"font-size:26px;color:{INK}", e(a_)) + '</div>'
             + p(f"width:600px;flex:none;font-family:{MONO};font-size:26px;font-weight:700;color:{GR};white-space:pre", '✓ ' + e(cmd)) + '</div>')
o.append(caption("HTML은 틀려도 오류를 안 내요. 화면이 이상하면 F12와 소스 보기부터 열어요.", 930))
W("trouble", o, "막혔을 때 볼 곳을 모았어요. 한글이 깨지면 charset, 아래 글까지 제목처럼 크면 닫는 태그예요. 고친 게 파일에 없으면 탭의 동그라미를 보고 저장해요. 연결 거부는 서버가 꺼진 거라 Show Preview부터 눌러요. F5가 디버거를 물으면 폴더를 열었는지, launch.json이 .vscode 안에 있는지 봐요. 저장해도 정리가 안 되면 기본 포매터와 Format On Save 설정이에요. HTML은 틀려도 오류를 거의 내지 않으니 화면을 보고 개발자 도구로 확인하는 습관을 들여요.", ("trouble", "정리"))

o = [sec("recap")] + head("정리", "웹 페이지의 뼈대와 도구, 다섯 가지", K1)
STEPS = [("도구", "Live Preview, Prettier", "서버와 저장할 때 정리", K2),
         ("launch.json", ".vscode/launch.json", "F5로 Chrome에서 지금 연 파일", K2),
         ("태그와 요소", "<h1>김하늘</h1>", "여는 태그, 내용, 닫는 태그", K3),
         ("뼈대", "<!doctype html> <html> <head> <body>", "head는 정보, body는 화면", K3),
         ("확인", "F12, Ctrl+U", "브라우저가 이해한 상자와 받은 파일", K4)]
for i, (h_, code, d, c_) in enumerate(STEPS):
    y = 196 + i * 136
    o.append(f'<div{rise(1 + i)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:122px;display:flex;flex-direction:row;align-items:center;gap:30px;border-bottom:2px solid {LINE}">'
             + num(i + 1, c_, 40) + p(f"width:280px;flex:none;font-size:34px;font-weight:700;color:{INK}", e(h_))
             + p(f"flex:1;font-family:{MONO};font-size:26px;font-weight:700;line-height:1.5;color:{INK};white-space:pre", e(code))
             + p(f"width:520px;flex:none;font-size:26px;color:{SUB}", e(d)) + '</div>')
o.append(caption("다음 챕터: h2~h6, 줄바꿈, 강조 같은 글자 태그로 프로필을 채워요 (55).", 950, 6))
W("recap", o, "오늘 배운 것을 정리해요. Live Preview로 서버를 켜고 Prettier가 저장할 때 정리하게 설정했어요. 수업의 launch.json은 .vscode 폴더에 두면 F5로 지금 연 파일을 Chrome에서 열어 줘요. HTML은 여는 태그, 내용, 닫는 태그로 요소를 만들고, doctype, html, head, body로 뼈대를 세워요. 개발자 도구와 소스 보기로 브라우저가 내 코드를 어떻게 읽었는지 확인해요. 다음 55에서는 글자 태그로 프로필 내용을 채워요.", ("recap", "정리"))

o = [f'<section id="cheatsheet" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">한 장으로 보는 오늘의 뼈대와 단축키</h2>']
o.append(vsc(96, 200, 900, PROFILE, "index.html", "html", 26))
SC = [("확장 화면", "Ctrl+Shift+X", "Cmd+Shift+X"), ("설정", "Ctrl+,", "Cmd+,"), ("저장", "Ctrl+S", "Cmd+S"), ("뼈대 채우기", "! Tab", "! Tab"),
      ("Chrome으로 열기", "F5", "F5 (fn+F5)"), ("주석", "Ctrl+/", "Cmd+/"), ("개발자 도구", "F12", "Cmd+Option+I"), ("소스 보기", "Ctrl+U", "Cmd+Option+U")]
o += plain_rows(1040, 200, 784, SC, [250, 230, 264], 0, 70, ["", "Windows", "Mac"], 26, mono_cols=(1, 2))
o.append(p(f"position:absolute;left:96px;top:830px;width:1728px;font-size:30px;font-weight:700;line-height:1.5;color:{INK}", "launch.json은 .vscode 폴더 안, F5 전에 Show Preview로 서버부터 켜요."))
W("cheatsheet", o, "오늘의 뼈대와 단축키를 한 장에 모았어요. 왼쪽 뼈대는 과제의 첫 화면이에요. 오른쪽 위 복사 버튼으로 가져가 내 이름으로 바꿔 써도 돼요. 단축키는 Windows와 Mac을 나란히 적었어요.")

# ---------- order and toc ----------
want = ["cover", "toc", "why", "big", "hello",
        "folder", "ext", "preview", "prettier-set", "prettier-run", "why-launch", "launch-make", "launch-fields", "relfile", "f5",
        "tag", "attr", "emmet", "skeleton", "headbody", "charset", "comment", "indent", "devtools", "source",
        "cmp-indent", "cmp-json", "cmp-server",
        "e-charset", "e-unclosed", "e-unsaved", "e-refused", "e-folder", "e-formatter",
        "x-profile", "x-cafe", "trouble", "recap", "cheatsheet"]
assert sorted(want) == sorted(ORDER), (set(want) ^ set(ORDER))
ORDER[:] = want
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
parts_ = [("Lightbulb", K1, "왜 필요한가", "why", "hello"), ("Tool", K2, "도구 준비", "folder", "f5"), ("Code", K3, "HTML 뼈대", "tag", "source"),
          ("Activity", K4, "앞에서 배운 것과 비교", "cmp-indent", "cmp-server"), ("Warning", K5, "오류와 함정", "e-charset", "e-formatter"), ("Star", K6, "실제 상황", "x-profile", "x-cafe")]
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(parts_):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    t.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:44px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{page[a]}–{page[b]}쪽</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page["trouble"]}–{page["cheatsheet"]}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 HTML이 왜 필요한지와 오늘 쓰는 도구의 큰 그림을 봐요. 2파트는 Live Preview, Prettier, 수업 launch.json을 준비하고 F5로 Chrome에서 열어요. 3파트는 태그와 요소, 뼈대, 개발자 도구를 배워요. 4파트는 28, 15, 31과 비교하고, 5파트는 자주 나는 오류, 6파트는 프로필 과제와 카페 페이지예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-30T09:00:00Z"}, "lists": "css", "title": "웹 페이지의 뼈대 (HTML 1)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
