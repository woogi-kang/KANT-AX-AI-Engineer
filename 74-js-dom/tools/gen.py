"""Generates every slide of the DOM deck (74) and slides/deck.json.

Story: 66 to 72 ran JS with `node main.js` and saw values in the terminal. Class students asked why HTML and JS sit in
different files and why any of this is needed, so the deck opens on the trouble first: two cafe pages each carry the
same menu code inside a script tag, the price is fixed in one and the other still shows the old price. Moving the code
to main.js fixes it once for both pages. Then the same DOM line run with node fails (document is not defined), which is
why this chapter runs in the browser. Part 1 sets up ~/js-web (index.html, style.css, main.js, Live Preview, F12) and
changes the h1 in one line, and shows that the file did not change: the DOM did. Part 2 finds elements: the DOM tree,
querySelector with 60's CSS selectors, the first match or null, and lines typed straight into the Console. Part 3
changes them: textContent read and written, classList.add and remove with a CSS class. Part 4 makes them: createElement
(not on screen yet), append, a menu board from 70's array with for...of, and sold-out items through if; then the hand
written ul of 57 beside the generated one. Part 5: script in head (null), a selector without #, a missing append, a dot
in classList.add, a typo in the script file name. Part 6: the count line, today's menu by index, the finished page.

Every code box is the file after Prettier 3.8.1 (tools/demo.js runs prettier --write, the way VS Code saves). Every
browser picture is a real Chromium screenshot of that file at http://127.0.0.1:3000 (Live Preview's address), and every
Console and Elements line is drawn from what Chromium reported through the DevTools protocol (tools/out/res.json).
The terminal line comes from `node main.js` run in /Users/haneul/js-web with Node.js v22.23.5.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review, choreography, rehearse read for this deck):
1. one focal object per slide: the editor beside the browser it produced; Console, Elements and the CSS file are small
   satellites straddling an edge (framing.md 1, 7, 17)
2. terms are labelled on the code or the screenshot with leader tags and pen marks, not cards (annotations.md)
3. say it once: notes carry the explanation, the slide keeps one caption at most (craft.md, Restraint)
4. no empty bands: code and screenshots grow to fill their column (craft.md, Restraint; framing.md 4)
5. one color per idea on every slide: the HTML file orange, the DOM tree blue, main.js yellow-brown, CSS blue-gray,
   a change green (craft.md, Color and looks)
6. a change moves instead of swapping: a made li flies into the ul, before and after share one frame with a slider
   (motion.md, Things that appear, travel and leave)
7. a comparison changes one thing (teaching.md, Making a comparison): the hand-written ul and the generated ul
8. real chrome only where it helps: VS Code editor, a browser with its address bar, DevTools (craft.md, Chrome)
Highlights come from tools/HIGHLIGHT.md, as many kinds as fit. No typing effect.
New syntax gets the "왜 이렇게 쓰나요?" line at the bottom left (CLAUDE.md 2-3).
Usage: python3 tools/gen.py slides
"""

import base64, io, json, os, re, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from highlight import *
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = json.load(open(os.path.join(HERE, "out", "res.json")))
PG = RES["pages"]
SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
INK, SUB, LINE, CARD = "#1D2330", "#4A5262", "#E1DED6", "#FFFFFF"
BL, GR, OR, PUR, RED, TEAL, GRAY = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#0F7C86", "#6A7180"
MAG, SLATE = "#A23B72", "#3F5873"
JSC = "#A67C00"    # JS chapters' eyebrow color, and main.js on every slide
WEB = "#E8590C"    # web chapters' eyebrow color, and the HTML file on every slide
CSSC = "#3F5873"   # style.css
DOMC = BL          # the DOM tree in the browser
CHG = GR           # what JS changed
PRET = " 코드는 저장할 때 Prettier가 정리한 모양 그대로예요."
SHOT = " 브라우저 화면은 이 파일들을 127.0.0.1:3000에 띄우고 실제 Chromium으로 연 캡처예요(글꼴은 리눅스의 나눔고딕이라 수강생 화면과 조금 달라요)."
CONS = " Console 줄은 그때 Chromium이 개발자 도구로 보낸 값을 그대로 옮겨 그린 그림이에요."
ELS = " Elements 그림은 스크립트가 끝난 뒤 브라우저에 있던 DOM을 그대로 옮겨 그린 것이에요."

exec(open(os.path.join(HERE, "base.py")).read())


def files(name):
    return PG[name]["files"]


def lines_of(name, f, a=None, b=None, dedent=0):
    ls = files(name)[f].rstrip("\n").split("\n")[a:b]
    return [l[dedent:] for l in ls]


def ed(name, f, left, top, w, fs=28, a=None, b=None, dedent=0, **kw):
    start = (a or 0) + 1
    return Ed(left, top, w, lines_of(name, f, a, b, dedent), fname=f, fs=fs, start=start, **kw)


def find_line(name, f, needle, nth=0):
    hits = [i for i, l in enumerate(files(name)[f].split("\n")) if needle in l]
    return hits[nth]


# ---------- HTML and CSS colors in the dark editor (VS Code Dark Modern) ----------
H = {"punc": "#808080", "tag": "#569CD6", "attr": "#9CDCFE", "val": "#CE9178", "text": "#D4D4D4", "doc": "#569CD6"}
HTMLRE = re.compile(r'(<!doctype html>)|(</?)([a-z0-9]+)|(\s+)([a-z-]+)(?:(=)("[^"]*"))?(?=[\s/>])|(/?>)|([^<>]+)')


def htmlsyn(line):
    out, intag = [], False
    i = 0
    for m in HTMLRE.finditer(line):
        if m.group(1):
            out.append(f'<span style="color:{H["punc"]}">&lt;!</span><span style="color:{H["doc"]}">doctype</span> <span style="color:{H["attr"]}">html</span><span style="color:{H["punc"]}">&gt;</span>')
        elif m.group(3):
            intag = True
            out.append(f'<span style="color:{H["punc"]}">{e(m.group(2))}</span><span style="color:{H["tag"]}">{m.group(3)}</span>')
        elif m.group(5) and intag:
            out.append(m.group(4).replace(" ", "&#160;") + f'<span style="color:{H["attr"]}">{m.group(5)}</span>'
                       + (f'<span style="color:{H["text"]}">=</span><span style="color:{H["val"]}">{e(m.group(7))}</span>' if m.group(6) else ""))
        elif m.group(8):
            intag = False
            out.append(f'<span style="color:{H["punc"]}">{e(m.group(8))}</span>')
        else:
            t = m.group(0)
            out.append(f'<span style="color:{H["text"]}">{e(t).replace(" ", "&#160;")}</span>')
    return "".join(out)


def csssyn(line):
    m = re.match(r"^(\s*)([a-z-]+)(:\s*)([^;]+)(;)$", line)
    if m:
        return (m.group(1).replace(" ", "&#160;") + f'<span style="color:#9CDCFE">{m.group(2)}</span><span style="color:#D4D4D4">{e(m.group(3))}</span>'
                + f'<span style="color:#CE9178">{e(m.group(4))}</span><span style="color:#D4D4D4">;</span>')
    m = re.match(r"^([^{]+)(\{)$", line)
    if m:
        return f'<span style="color:#D7BA7D">{e(m.group(1))}</span><span style="color:#D4D4D4">{{</span>'
    return f'<span style="color:#D4D4D4">{e(line)}</span>'


def mixed(name, f):
    """An HTML file whose <script> body is JS: JS colors inside the script lines."""
    ls = files(name)[f].rstrip("\n").split("\n")
    raw, injs = {}, False
    for k, l in enumerate(ls):
        if "</script>" in l:
            injs = False
        if injs:
            ind = len(l) - len(l.lstrip(" "))
            raw[k] = "&#160;" * ind + jsyn(l.lstrip(" ")) if l else "&#160;"
        if re.search(r"<script>\s*$", l):
            injs = True
    return raw


# ---------- browser window with a real screenshot ----------
SHOTS = os.path.join(HERE, "out", "shots")
BAR = 56


def content_h(shot):
    im = Image.open(os.path.join(SHOTS, shot)).convert("L")
    w, h = im.size
    px = im.load()
    for y in range(h - 1, 0, -1):
        if any(px[x, y] < 245 for x in range(0, w, 3)):
            return y / 2
    return 60


def shot_uri(shot, h_css, y0=0):
    im = Image.open(os.path.join(SHOTS, shot))
    im = im.crop((0, int(y0 * 2), im.size[0], int((y0 + h_css) * 2)))
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Browser:
    """A browser window: address bar, then the real Chromium screenshot (440 css px wide) scaled to w.
    pt(x, y) maps a point of the page (css px) onto the slide."""
    def __init__(self, left, top, w, shot, url="127.0.0.1:3000/index.html", h_css=None, tid=None, attrs="", after=None, after_attrs="", title=None, y0=0):
        self.left, self.top, self.w, self.shot, self.url, self.y0 = left, top, w, shot, url, y0
        self.h_css = h_css or (max(content_h(shot), content_h(after) if after else 0) + 24)
        self.s = w / 440
        self.h = int(BAR + self.h_css * self.s)
        self.tid, self.attrs, self.after, self.after_attrs, self.title = tid, attrs, after, after_attrs, title

    def pt(self, x, y):
        return self.left + x * self.s, self.top + BAR + (y - self.y0) * self.s

    def rect(self, r, pad=6):
        x, y = self.pt(r[0], r[1])
        return x - pad, y - pad, r[2] * self.s + 2 * pad, r[3] * self.s + 2 * pad

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        ih = self.h - BAR
        img = f'<img src="{shot_uri(self.shot, self.h_css, self.y0)}" style="position:absolute;left:0;top:{BAR}px;width:{self.w}px;height:{ih}px">'
        if self.after:
            img += f'<img{self.after_attrs} src="{shot_uri(self.after, self.h_css, self.y0)}" style="position:absolute;left:0;top:{BAR}px;width:{self.w}px;height:{ih}px">'
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;border-radius:14px;overflow:hidden;background:#FFFFFF;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                f'<div style="height:{BAR}px;background:#DEE1E6;display:flex;flex-direction:row;align-items:center;gap:10px;padding:0 20px">'
                + "".join(f'<div style="width:16px;height:16px;flex:none;border-radius:50%;background:{c}"></div>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
                + p(f"margin-left:14px;flex:1;height:36px;border-radius:18px;background:#FFFFFF;font-family:{SANS};font-size:20px;line-height:36px;padding-left:20px;color:#3C4043;white-space:nowrap;overflow:hidden", e(self.url))
                + '</div>' + img + '</div>')


def node_at(dom, pred):
    """First element in the saved DOM tree for which pred(node) is true (depth first)."""
    if "tag" not in dom:
        return None
    if pred(dom):
        return dom
    for k in dom["kids"]:
        r = node_at(k, pred)
        if r:
            return r
    return None


def by_id(dom, i):
    return node_at(dom, lambda n: ("id", i) in [tuple(a) for a in n["attrs"]])


def by_tag(dom, t, nth=0):
    hits = []

    def walk(n):
        if "tag" not in n:
            return
        if n["tag"] == t:
            hits.append(n)
        for k in n["kids"]:
            walk(k)
    walk(dom)
    return hits[nth]


def dom(name, pg="index.html", after=False):
    return PG[name]["pages"][pg]["domAfter" if after else "dom"]


def shot(name, pg="index.html", after=False):
    return PG[name]["pages"][pg]["shotAfter" if after else "shot"]


# ---------- DevTools (light theme) ----------
C_STR, C_NUM, C_GRAY, C_INK = "#C41A16", "#1A1AA6", "#80868B", "#1F1F1F"
D_TAG, D_ATTR, D_VAL = "#881280", "#994500", "#1A1AA6"
DT_TAB = 50


def el_html(s):
    """outerHTML in DevTools colors."""
    out = []
    for m in re.finditer(r'(</?)([a-z0-9]+)|(\s+)([a-z-]+)(=)("[^"]*")|(/?>)|([^<>]+)', s):
        if m.group(2):
            out.append(f'<span style="color:{D_TAG}">{e(m.group(1))}{m.group(2)}</span>')
        elif m.group(4):
            out.append(f' <span style="color:{D_ATTR}">{m.group(4)}</span><span style="color:{D_TAG}">=</span><span style="color:{D_VAL}">{e(m.group(6))}</span>')
        elif m.group(7):
            out.append(f'<span style="color:{D_TAG}">{e(m.group(7))}</span>')
        else:
            out.append(f'<span style="color:{C_INK}">{e(m.group(0))}</span>')
    return "".join(out)


def val_html(a, quote=True):
    t = a.get("type")
    if a.get("html"):
        return el_html(a["html"])
    if t == "string":
        return f'<span style="color:{C_STR}">\'{e(a["value"])}\'</span>' if quote else f'<span style="color:{C_INK}">{e(a["value"])}</span>'
    if t in ("number", "boolean"):
        return f'<span style="color:{C_NUM}">{e(str(a["value"]).lower())}</span>'
    if t == "object" and a.get("subtype") == "null":
        return f'<span style="color:{C_GRAY}">null</span>'
    if t == "undefined":
        return f'<span style="color:{C_GRAY}">undefined</span>'
    return e(a.get("description", t))


def con_rows(name, pg="index.html", only=None):
    rows = []
    for k, l in enumerate(PG[name]["pages"][pg]["logs"]):
        if only is not None and k not in only:
            continue
        if l["kind"] == "log":
            rows.append(("log", "&#160;".join(val_html(a, quote=False) for a in l["args"]), f"main.js:{l['line']}"))
        elif l["kind"] == "error":
            rows.append(("error", e("Uncaught " + l["text"].split("\n")[0]), f"main.js:{l['line']}", e(l["text"].split("\n")[1].strip().replace("http://127.0.0.1:3000/", "") if "\n" in l["text"] else "")))
        else:
            rows.append(("net", e(l["text"]), e(l["url"].split("/")[-1])))
    return rows


def eval_rows(name, pg="index.html"):
    rows = []
    for ev in PG[name]["pages"][pg]["evals"]:
        rows.append(("in", jsyn(ev["expr"]).replace("color:#D4D4D4", f"color:{C_INK}").replace("color:#9CDCFE", "color:#1F1F1F").replace("color:#CE9178", f"color:{C_STR}").replace("color:#DCDCAA", "color:#1F1F1F").replace("color:#569CD6", "color:#0D22AA"), ""))
        rows.append(("out", val_html(ev["result"]), ""))
    return rows


class Con:
    """A drawn DevTools Console. Rows: ('log'|'error'|'net'|'in'|'out', html, source[, second line])."""
    def __init__(self, left, top, w, rows, fs=24, h=None, tid=None, attrs="", row_attrs=None, prompt=True):
        self.left, self.top, self.w, self.rows, self.fs = left, top, w, rows, fs
        self.lh = fs * 1.5
        self.tid, self.attrs, self.row_attrs, self.prompt = tid, attrs, row_attrs or {}, prompt
        self.ys = []
        y = top + DT_TAB + 6
        for r in rows:
            n = 1
            if r[0] in ("error", "log"):
                sw_ = 160 if r[2] else 20
                n = max(1, int(-(-tw(html.unescape(re.sub(r"<[^>]+>", "", r[1])), fs) // (w - 52 - sw_ - 8))))
                if r[0] == "error" and len(r) > 3 and r[3]:
                    n += 1
            if r[0] == "net":
                n = max(1, int(-(-tw(html.unescape(re.sub(r"<[^>]+>", "", r[1])), fs) // (w - 230))))
            hh = int(self.lh * n + 16)
            self.ys.append((y, hh))
            y += hh
        self.end = y
        self.h = h or int(y - top + (self.lh + 18 if prompt else 8))

    def cy(self, i):
        y, hh = self.ys[i]
        return y + hh / 2

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        tabs = "".join(p(f"font-family:{SANS};font-size:20px;line-height:{DT_TAB - 4}px;padding:0 4px;color:{'#1F1F1F' if t == 'Console' else '#5F6368'};font-weight:{700 if t == 'Console' else 400};border-bottom:{'3px solid #1A73E8' if t == 'Console' else '3px solid transparent'}", t)
                       for t in ("Elements", "Console", "Sources", "Network"))
        bar = f'<div style="height:{DT_TAB}px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;align-items:flex-end;gap:28px;padding:0 22px">{tabs}</div>'
        body = []
        for i, r in enumerate(self.rows):
            y, hh = self.ys[i]
            kind = r[0]
            err = kind in ("error", "net")
            bg = "#FCEBEB" if err else "#FFFFFF"
            bd = "#F6C6C6" if err else "#E8EAED"
            ra = self.row_attrs.get(i, "")
            src = p(f"position:absolute;right:16px;top:8px;font-family:{MONO};font-size:{self.fs * 0.72:.0f}px;line-height:{self.lh:.0f}px;color:#5F6368;text-decoration:underline;white-space:nowrap", r[2]) if r[2] else ""
            mark = ""
            if err:
                mark = f'<div style="position:absolute;left:16px;top:{8 + (self.lh - 24) / 2:.0f}px;width:24px;height:24px;border-radius:50%;background:#D93025;color:#FFFFFF;font-family:{SANS};font-size:19px;font-weight:900;line-height:24px;text-align:center">×</div>'
            elif kind == "in":
                mark = p(f"position:absolute;left:18px;top:8px;font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;font-weight:700;color:#1A73E8", "&gt;")
            elif kind == "out":
                mark = p(f"position:absolute;left:18px;top:8px;font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;color:{C_GRAY}", "&lt;·")
            col = "#C5221F" if err else C_INK
            sw = 160 if r[2] else 20
            txt = p(f"font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;color:{col};overflow-wrap:anywhere", r[1])
            if kind == "error" and len(r) > 3 and r[3]:
                txt += p(f"font-family:{MONO};font-size:{self.fs * 0.85:.0f}px;line-height:{self.lh:.0f}px;color:#C5221F;padding-left:28px", r[3])
            body.append(f'<div{ra} style="position:absolute;left:0;top:{y - self.top:.0f}px;width:{self.w}px;height:{hh}px;box-sizing:border-box;background:{bg};border-bottom:1px solid {bd}">'
                        + mark + f'<div style="position:absolute;left:52px;top:8px;width:{self.w - 52 - sw}px">{txt}</div>' + src + '</div>')
        if self.prompt:
            body.append(p(f"position:absolute;left:18px;top:{self.end - self.top + 8:.0f}px;font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;font-weight:700;color:#1A73E8", "&gt;"))
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:#FFFFFF;border-radius:14px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                + bar + "".join(body) + '</div>')


def el_lines(n, depth=0, out=None, skip=("head", "script", "meta", "link", "title")):
    """Elements panel lines for a saved DOM node: (depth, html, node)."""
    out = [] if out is None else out
    if "text" in n:
        out.append((depth, f'<span style="color:{C_INK}">"{e(n["text"].strip())}"</span>', n))
        return out
    attrs = "".join(f' <span style="color:{D_ATTR}">{a}</span><span style="color:{D_TAG}">=</span><span style="color:{D_VAL}">"{e(v)}"</span>' for a, v in n["attrs"])
    open_ = f'<span style="color:{D_TAG}">&lt;{n["tag"]}</span>{attrs}<span style="color:{D_TAG}">&gt;</span>'
    close = f'<span style="color:{D_TAG}">&lt;/{n["tag"]}&gt;</span>'
    kids = [k for k in n["kids"] if not ("tag" in k and k["tag"] in skip)]
    if n["tag"] in skip:
        out.append((depth, f'<span style="color:{C_GRAY}">▸</span> ' + open_ + '<span style="color:#80868B">…</span>' + close, n))
    elif not kids:
        out.append((depth, open_ + close, n))
    elif len(kids) == 1 and "text" in kids[0]:
        out.append((depth, open_ + f'<span style="color:{C_INK}">{e(kids[0]["text"].strip())}</span>' + close, n))
    else:
        out.append((depth, f'<span style="color:{C_GRAY}">▾</span> ' + open_, n))
        for k in kids:
            el_lines(k, depth + 1, out, skip)
        out.append((depth, close, None))
    return out


class Els:
    """A drawn DevTools Elements panel for a subtree of the saved DOM. marks: {line index: color} tints a line."""
    def __init__(self, left, top, w, node, fs=22, attrs="", tid=None, marks=None, mark_order=None, h=None, lines=None):
        self.left, self.top, self.w, self.fs = left, top, w, fs
        self.lines = lines if lines is not None else el_lines(node)
        self.lh = fs * 1.55
        self.attrs, self.tid, self.marks, self.mark_order = attrs, tid, marks or {}, mark_order
        self.h = h or int(DT_TAB + 16 + len(self.lines) * self.lh + 14)

    def ly(self, i):
        return self.top + DT_TAB + 12 + i * self.lh

    def find(self, pred):
        return next(i for i, (_, _, n) in enumerate(self.lines) if n is not None and pred(n))

    def html(self):
        idt = f' id="{self.tid}"' if self.tid else ""
        tabs = "".join(p(f"font-family:{SANS};font-size:20px;line-height:{DT_TAB - 4}px;padding:0 4px;color:{'#1F1F1F' if t == 'Elements' else '#5F6368'};font-weight:{700 if t == 'Elements' else 400};border-bottom:{'3px solid #1A73E8' if t == 'Elements' else '3px solid transparent'}", t)
                       for t in ("Elements", "Console", "Sources", "Network"))
        bar = f'<div style="height:{DT_TAB}px;background:#F1F3F4;border-bottom:1px solid #DADCE0;display:flex;flex-direction:row;align-items:flex-end;gap:28px;padding:0 22px">{tabs}</div>'
        rows = []
        for i, (d, hh, _) in enumerate(self.lines):
            y = self.ly(i) - self.top
            if i in self.marks:
                c = self.marks[i]
                at = MARK(self.mark_order) if self.mark_order else ""
                cc = c.lstrip("#")
                rows.append(f'<div{at} style="position:absolute;left:8px;top:{y:.0f}px;width:{self.w - 16}px;height:{self.lh:.0f}px;border-radius:6px;background:rgba({int(cc[0:2], 16)},{int(cc[2:4], 16)},{int(cc[4:6], 16)},0.16)"></div>')
            rows.append(p(f"position:absolute;left:{20 + d * self.fs * 1.2:.0f}px;top:{y:.0f}px;font-family:{MONO};font-size:{self.fs}px;line-height:{self.lh:.0f}px;white-space:pre;color:{C_INK}", hh))
        return (f'<div{idt}{self.attrs} style="position:absolute;left:{self.left}px;top:{self.top}px;width:{self.w}px;height:{self.h}px;background:#FFFFFF;border-radius:14px;overflow:hidden;box-shadow:0 2px 0 #D9D6CE, 0 18px 40px rgba(29,35,48,0.10)">'
                + bar + "".join(rows) + '</div>')


# ---------- terminal (only for node main.js) ----------
T_BG, T_BAR, T_INK, T_DIM = "#181818", "#1F1F1F", "#CCCCCC", "#8B8B8B"
ANSI = {"32": "#0DBC79", "33": "#E5E510", "90": T_DIM, "31": "#F14C4C", "36": "#11A8CD"}


def ansi_html(line):
    out, col = [], None
    for m in re.finditer(r"\x1b\[([0-9;]*)m|([^\x1b]+)", line):
        if m.group(2) is not None:
            t = e(m.group(2)).replace(" ", "&#160;")
            out.append(f'<span style="color:{col}">{t}</span>' if col else t)
            continue
        for c in (m.group(1) or "0").split(";"):
            if c in ("0", "39"):
                col = None
            elif c in ANSI:
                col = ANSI[c]
    return "".join(out)


def term(left, top, w, lines, fs=24, cmd="node main.js", attrs="", prompt="js-web %"):
    lh = fs * 1.5
    tabs = "".join(p(f"font-family:{SANS};font-size:16px;line-height:44px;color:{'#E7E7E7' if t == 'TERMINAL' else '#9D9D9D'};border-bottom:{'2px solid #E7E7E7' if t == 'TERMINAL' else '2px solid transparent'}", t) for t in ("PROBLEMS", "OUTPUT", "TERMINAL"))
    rows = [p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;white-space:pre;color:{T_INK}", f'{e(prompt)}&#160;<span style="color:#FFFFFF;font-weight:700">{e(cmd)}</span>')]
    rows += [p(f"font-family:{MONO};font-size:{fs}px;line-height:{lh:.0f}px;white-space:pre;color:{T_INK}", ansi_html(l) if l else "&#160;") for l in lines]
    h = int(46 + 20 + lh * len(rows) + 16)
    return h, (f'<div{attrs} style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;background:{T_BG};border-radius:14px;overflow:hidden">'
               f'<div style="height:46px;background:{T_BAR};border-bottom:1px solid #2B2B2B;display:flex;flex-direction:row;align-items:flex-end;gap:24px;padding:0 22px">{tabs}</div>'
               f'<div style="padding:12px 24px">' + "".join(rows) + '</div></div>')


# ---------- the "왜 이렇게 쓰나요?" line: bottom left on every slide that has one ----------
def why(text, order=None):
    at = rise(order) if order else ""
    return (f'<div id="why"{at} style="position:absolute;left:96px;top:976px;max-width:1400px;height:60px;box-sizing:border-box;display:flex;flex-direction:row;align-items:center;gap:18px;padding:0 26px;border-radius:12px;background:#FFF8E6;border:2px solid #E9D18C">'
            + p(f"flex:none;font-size:24px;font-weight:900;color:{JSC};white-space:nowrap", "왜 이렇게 쓰나요?")
            + p(f"font-size:24px;line-height:1.3;color:{INK};white-space:nowrap", text) + '</div>')


def arrow(x1, y1, x2, y2, color, order=None, width=5, head=18, dash=False, wipe=False):
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45)
    hx2, hy2 = x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45)
    at = (WIPE(order) if wipe else fade(order)) if order else ""
    da = ' stroke-dasharray="12 10"' if dash else ""
    return (f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
            f'<g fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path{da} d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}"/><path d="M{hx1:.0f},{hy1:.0f} L{x2:.0f},{y2:.0f} L{hx2:.0f},{hy2:.0f}"/></g></svg>')


def cells(x, y, items, w=200, h=96, fs=34, color=BL, idx=True, attrs=None, ids=None, gap=0, bg="#FFFFFF", vcol=INK, idxfs=26, start=0):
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


def chip(x, y, text, color, attrs="", fs=26, mono=True, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return p(f"position:absolute;left:{x}px;top:{y}px;padding:6px 16px;border-radius:10px;background:#FFFFFF;border:3px solid {color};font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{color};white-space:nowrap", text, idt + attrs)


def sat_label(x, y, text, color=GRAY, attrs=""):
    return p(f"position:absolute;left:{x}px;top:{y}px;font-size:22px;font-weight:700;color:{color};white-space:nowrap", e(text), attrs)


def light(js):
    """JS colors for a light card (cheatsheet, small comparisons)."""
    return (jsyn(js).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515")
            .replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF")
            .replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99").replace("color:#4FC1FF", "color:#0070C1"))


exec(open(os.path.join(HERE, "slides.py")).read())
