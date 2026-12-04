"""Generates every slide of the extra deck "왜 이렇게 하나요?" and slides/deck.json.

Story: class moves fast, and students keep asking root questions ("왜 이걸 하지?", "HTML이랑 JS는 왜 파일을
나눠요?"). Each question gets one slide: the left side tries it without the tool and gets stuck, the right side
shows what the tool changes, one caption gives the answer, and the bottom left links the chapters that teach it.
Four parts follow the course: 터미널과 Git, 파이썬과 머신러닝, Docker와 데이터베이스, 웹. New questions are added
as one more entry in QUESTIONS (one slide each); past 40 slides the deck splits into why-faq-2.

Nothing on these slides is new material. Every answer uses only what the linked chapter already taught (no JS
class). Error lines are copied from the chapters where they were really run: ModuleNotFoundError (45),
ReferenceError: document is not defined (74), the JSON SyntaxError (76), [object Object] (72), and the
numbers 0.99 / 0.93 (50, 51). JSON.stringify output is what Node prints for that object.

Layout rules (Stageshow skill, github.com/benjitaylor/skills, SKILL.md and references/craft, framing, annotations,
motion, teaching, verify, review, choreography read for this deck):
1. one focal object per slide: the right-hand "그래서" scene is the hero (white, raised); the left "없이 하면" scene is
   quieter (flat, gray ground) so the two never read as twin cards (framing.md 1, 19; teaching.md Making a comparison)
2. a comparison changes one thing: both sides show the same task (same files, same people, same numbers)
3. terms are labelled on the picture with leader tags and pen marks, not with extra cards (annotations.md)
4. say it once: the caption carries the answer, the notes carry the explanation (craft.md, Restraint)
5. a few real words per scene, the rest quiet (craft.md, Count the real strings)
6. a change moves instead of swapping: files fly into the staging area, a dot travels the push path (motion.md)
7. one color per idea on every slide: red = stuck, green = solved, part color on the eyebrow
Highlights come from tools/HIGHLIGHT.md, spread across slides. No typing effect.
Usage: python3 tools/gen.py slides
"""
import html, json, os, re, sys, zlib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
from highlight import *  # noqa: F401,F403
pen_box = box

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
CUR = {c["dir"]: c for c in json.load(open(os.path.join(ROOT, "curriculum.json")))["chapters"]}
PAGES = "https://woogi-kang.github.io/fullstack-ax-ai-engineer"

SANS = "'Noto Sans KR', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Noto Sans KR', monospace"
BG, INK, SUB, LINE, CARD = "#F6F5F1", "#1D2330", "#4A5262", "#DCD8CE", "#FFFFFF"
BL, GR, OR, PUR, RED, GRAY, TEAL, MAG = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8", "#A33131", "#6A7180", "#0F7C86", "#A23B72"
WEB = "#E8590C"
KIM, LEE, PARK, GH = "#2459C9", "#1F8A4C", "#B26A00", "#5A3BB8"
STUCK_BG = "#ECEAE3"
SH_HERO = "0 24px 60px rgba(29,35,48,.14)"
SH_SAT = "0 12px 30px rgba(29,35,48,.18)"
L = 96

# the two scenes of a question slide
LX, LY, LW, LH = 96, 232, 790, 640
RX, RY, RW, RH = 958, 232, 866, 640
HDR = 96          # header height inside a scene; content starts below it


def e(s):
    return html.escape(s, quote=False)


def p(style, text, attrs=""):
    return f'<p{attrs} style="{style}">{text}</p>'


def bi(kind, order):
    return f' data-build-in="{kind} order {order}"' if order else ""


ORDER, SECTIONS = [], {}


def W(sid, parts, notes, section=None):
    if section:
        SECTIONS[section[0]] = {"description": section[1], "start": sid}
    if sid not in ORDER:
        ORDER.append(sid)
    with open(os.path.join(OUT, sid + ".html"), "w") as f:
        f.write("\n".join(parts) + f"\n<aside>{e(notes)}</aside>\n</section>\n")


def sec(sid, transition="fade"):
    return (f'<section id="{sid}" data-transition="{transition}" style="background:{BG};color:{INK};font-family:{SANS};'
            f'font-variant-ligatures:none;word-break:keep-all;padding:96px;display:flex;flex-direction:column">')


def t(x, y, text, size=28, color=INK, w=None, weight=700, mono=False, align="left", attrs="", lh=1.35, extra=""):
    wd = f"width:{w}px;" if w else "white-space:nowrap;"
    fam = f"font-family:{MONO};" if mono else ""
    return p(f"position:absolute;left:{x}px;top:{y}px;{wd}{fam}font-size:{size}px;font-weight:{weight};line-height:{lh};color:{color};text-align:{align};{extra}", text, attrs)


def div(x, y, w, h, style="", inner="", attrs=""):
    return f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;{style}">{inner}</div>'


def icon(name, x, y, size, color, attrs=""):
    return f'<x-icon{attrs} name="{name}" style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;color:{color}"></x-icon>'


def tint(hexcolor, a):
    r, g, b = (int(hexcolor[k:k + 2], 16) for k in (1, 3, 5))
    return f"rgba({r},{g},{b},{a})"


def chip(x, y, text, color, size=26, mono=True, attrs="", bg="#FFFFFF", cid=None):
    i = f' id="{cid}"' if cid else ""
    return p(f"position:absolute;left:{x}px;top:{y}px;padding:6px 16px;border-radius:10px;background:{bg};border:3px solid {color};"
             f"font-family:{MONO if mono else SANS};font-size:{size}px;font-weight:700;line-height:1.3;color:{color};white-space:nowrap", text, i + attrs)


def arrow(x1, y1, x2, y2, color, order=None, width=5, head=18, dash=False, wipe=False, pid=None, attrs=""):
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45)
    hx2, hy2 = x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45)
    at = (WIPE(order) if wipe else bi("fade", order)) if order else ""
    da = ' stroke-dasharray="12 10"' if dash else ""
    i = f' id="{pid}"' if pid else ""
    return (f'<svg{at}{attrs} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">'
            f'<g fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path{i}{da} d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}"/><path d="M{hx1:.0f},{hy1:.0f} L{x2:.0f},{y2:.0f} L{hx2:.0f},{hy2:.0f}"/></g></svg>')


def svgpath(d, color, order=None, width=5, pid=None, kind="draw", dash=False):
    i = f' id="{pid}"' if pid else ""
    da = ' stroke-dasharray="12 10"' if dash else ""
    return (f'<svg{bi(kind, order)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;overflow:visible">'
            f'<path{i}{da} d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def dot(x, y, color, r=14, attrs=""):
    return f'<div{attrs} style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{color}"></div>'


def person(x, y, name, color, size=64, attrs=""):
    """A person as a colored disc with the name's first letter, name under it."""
    return (f'<div{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{size + 40}px;display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{color};color:#FFFFFF;font-size:{size * 0.45:.0f}px;font-weight:900;'
            f'line-height:{size}px;text-align:center">{e(name[0].upper())}</div>'
            + p(f"font-family:{MONO};font-size:22px;font-weight:700;color:{color};white-space:nowrap", e(name)) + '</div>')


def doc(x, y, name, color=GRAY, w=200, h=120, attrs="", lines=3, name_color=INK, size=24, bg="#FFFFFF", did=None):
    """A file: a sheet with a folded corner, a few placeholder lines, the name on it."""
    i = f' id="{did}"' if did else ""
    bars = "".join(f'<div style="height:8px;width:{[70, 52, 62, 44][k % 4]}%;border-radius:4px;background:{tint(color, 0.28)}"></div>' for k in range(lines))
    return (f'<div{i}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};'
            f'border:3px solid {color};border-radius:8px 26px 8px 8px;padding:14px 16px;display:flex;flex-direction:column;gap:9px">'
            + p(f"font-family:{MONO};font-size:{size}px;font-weight:700;line-height:1.2;color:{name_color};white-space:nowrap", e(name)) + bars + '</div>')


# ---------- light code (VS Code Light Modern colors) ----------
KW = {"def", "return", "class", "for", "in", "if", "else", "import", "from", "self", "const", "let", "function", "try", "catch",
      "SELECT", "FROM", "WHERE", "INSERT", "INTO", "UPDATE", "SET", "BEGIN", "COMMIT", "ROLLBACK", "JOIN", "ON", "VALUES", "await", "async", "new"}
TOK = re.compile(r'(#.*$|//.*$|"[^"]*"|\'[^\']*\'|\b\d+(?:\.\d+)?\b|[A-Za-z_][\w]*|\s+|.)')


def syn(line):
    out = []
    toks = TOK.findall(line)
    for k, tk in enumerate(toks):
        nxt = next((x for x in toks[k + 1:] if not x.isspace()), "")
        if tk.isspace():
            out.append(tk.replace(" ", "&#160;"))
        elif tk.startswith("#") or tk.startswith("//"):
            out.append(f'<span style="color:#008000">{e(tk)}</span>')
        elif tk[0] in "\"'":
            out.append(f'<span style="color:#A31515">{e(tk)}</span>')
        elif tk[0].isdigit():
            out.append(f'<span style="color:#098658">{e(tk)}</span>')
        elif tk in KW:
            out.append(f'<span style="color:#0000FF">{e(tk)}</span>')
        elif re.match(r"[A-Za-z_]", tk) and nxt == "(":
            out.append(f'<span style="color:#795E26">{e(tk)}</span>')
        else:
            out.append(e(tk))
    return "".join(out)


def code(x, y, w, lines, size=26, attrs="", cid=None, bg="#F7F6F2", border=LINE, raw=None, lh=1.55, pad=22):
    """A light code box sized to its lines. raw maps a line index to ready HTML (for marked spans)."""
    raw = raw or {}
    i = f' id="{cid}"' if cid else ""
    rows = "".join(p(f"height:{size * lh:.0f}px;font-family:{MONO};font-size:{size}px;line-height:{size * lh:.0f}px;white-space:pre;color:{INK}",
                     raw.get(k) or (syn(l) if l else "&#160;")) for k, l in enumerate(lines))
    h = int(len(lines) * round(size * lh) + 2 * pad + 4)
    return (f'<div{i}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};'
            f'border:2px solid {border};border-radius:14px;padding:{pad}px 26px;display:flex;flex-direction:column;overflow:hidden">{rows}</div>')


def code_ly(y, k, size=26, lh=1.55, pad=22):
    """Top of line k in a code box at y."""
    return y + pad + 2 + k * size * lh


def cw(s, size):
    return sum(size * (1.0 if '가' <= ch <= '힣' else 0.6) for ch in s)


def term(x, y, w, lines, size=26, attrs="", tid=None):
    """A small dark terminal: ('$', cmd) or ('o', text) or ('e', error) or ('g', ok)."""
    col = {"o": "#D8DEE9", "e": "#FF9C94", "g": "#7FD18B", "d": "#8A93A3"}
    rows = []
    for kind, s in lines:
        st = f"height:{size * 1.5:.0f}px;font-family:{MONO};font-size:{size}px;line-height:{size * 1.5:.0f}px;white-space:pre;"
        if kind == "$":
            rows.append(p(st + "color:#F2C46D", f'<span style="color:#8FB3FF">$</span> {e(s)}'))
        else:
            rows.append(p(st + f"color:{col[kind]}", e(s)))
    h = int(len(lines) * size * 1.5 + 44 + 40)
    i = f' id="{tid}"' if tid else ""
    dots = ('<div style="height:28px;flex:none;display:flex;flex-direction:row;gap:10px">'
            '<div style="width:14px;height:14px;border-radius:7px;background:#F28B82"></div><div style="width:14px;height:14px;border-radius:7px;background:#F2C46D"></div>'
            '<div style="width:14px;height:14px;border-radius:7px;background:#7FD18B"></div></div>')
    return (f'<div{i}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:#1B2029;'
            f'border-radius:16px;padding:20px 28px;display:flex;flex-direction:column;gap:0;overflow:hidden">{dots}<div style="height:16px"></div>{"".join(rows)}</div>')


def term_ly(y, k, size=26):
    return y + 20 + 28 + 16 + k * size * 1.5


# ---------- the parts ----------
PARTS = [("터미널과 Git", BL, "Terminal"), ("파이썬과 머신러닝", GR, "Code"), ("Docker와 데이터베이스", PUR, "Database"), ("웹", WEB, "Globe")]


def progress(n):
    items = []
    for i, (tt, c, _) in enumerate(PARTS, 1):
        on = i == n
        items.append(f'<span style="display:flex;align-items:center;gap:8px;color:{c if on else "#B4B0A6"}">'
                     f'<span style="width:30px;height:30px;border-radius:50%;background:{c if on else "#E4E0D6"};color:{"#FFFFFF" if on else "#8E8A80"};'
                     f'font-size:18px;font-weight:900;line-height:30px;text-align:center">{i}</span>{e(tt)}</span>')
    return (f'<div id="progress" style="position:absolute;right:{L}px;top:42px;display:flex;flex-direction:row;gap:26px;font-size:22px;font-weight:700;'
            f'line-height:30px;white-space:nowrap">' + "".join(items) + '</div>')


def chap_title(d):
    return f"{d[:2]} {CUR[d]['title']}"


def chapter_links(dirs):
    """Bottom-left row: the chapters that teach this answer, each a link to its slides."""
    items = [p(f"font-size:24px;font-weight:700;color:{GRAY};white-space:nowrap", "자세히 보기")]
    for d in sorted(dirs):
        url = f"{PAGES}/{d}/{CUR[d]['slides']}"
        items.append(f'<a href="{url}" target="_blank" style="text-decoration:none;display:flex;align-items:center;gap:10px;padding:6px 16px;border-radius:10px;'
                     f'background:#FFFFFF;border:2px solid {LINE}"><span style="font-family:{MONO};font-size:24px;font-weight:700;color:{INK}">{d[:2]}</span>'
                     f'<span style="font-size:22px;font-weight:500;color:{SUB};white-space:nowrap">{e(short_title(d))}</span></a>')
    return (f'<div id="links" style="position:absolute;left:{L}px;top:978px;height:52px;display:flex;flex-direction:row;align-items:center;gap:14px">'
            + "".join(items) + '</div>')


SHORT = {"01": "터미널 기초", "02": "Git 기본 흐름", "03": "브랜치와 협업", "04": "Git diff", "05": "Git Graph", "06": "팀 레포와 충돌",
         "08": "합치는 방법 비교", "09": "uv", "11": "gh", "19": "함수 1", "20": "함수 2", "24": "클래스 1", "25": "클래스 2", "28": "장바구니와 모듈",
         "29": "Docker 1", "32": "데이터베이스 기초", "34": "PostgreSQL 컨테이너", "35": "Docker 명령어", "36": "SQL 1", "37": "제약 조건",
         "40": "UNION과 JOIN", "42": "SQL 7", "43": "트랜잭션", "44": "psycopg", "45": "NumPy와 pandas", "46": "데이터 정리",
         "50": "다중 회귀", "51": "나누기와 스케일링", "54": "HTML 1", "56": "링크와 이미지", "60": "CSS 1", "61": "박스 모델",
         "66": "JS 시작과 값", "69": "JS 함수", "70": "배열과 객체", "72": "JSON", "74": "DOM", "75": "이벤트", "76": "예외 처리", "78": "동기와 비동기"}


def short_title(d):
    return SHORT[d[:2]]


def scene_head(x, y, stuck, attrs=""):
    if stuck:
        return (icon("Warning", x + 36, y + 30, 40, RED, attrs) + t(x + 90, y + 30, "없이 하면", 30, RED, attrs=attrs))
    return (icon("CheckCircle", x + 36, y + 30, 40, GR, attrs) + t(x + 90, y + 30, "그래서 이걸 써요", 30, GR, attrs=attrs))


QN = [0]


def qslide(sid, part, question, left, right, answer, dirs, notes, how="그림은 설명을 위해 단순하게 그렸어요.", extra=None, first=False, rorder=2):
    """One question: left = stuck without the tool, right = what the tool changes, caption = the answer."""
    QN[0] += 1
    name, color, _ = PARTS[part - 1]
    o = [sec(sid)]
    o.append(p(f"position:absolute;left:{L}px;top:44px;font-size:26px;font-weight:700;color:{color};white-space:nowrap", f"{part} · {e(name)} · 질문 {QN[0]}", ' id="eyebrow"'))
    o.append(f'<h2 id="title" style="position:absolute;left:{L}px;top:92px;width:1728px;font-size:52px;font-weight:700;line-height:1.2;color:{INK}">{question}</h2>')
    if first:
        o.append(progress(part))
    o.append(div(LX, LY, LW, LH, f"background:{STUCK_BG};border-radius:22px", attrs=' id="stuck"'))
    o.append(scene_head(LX, LY, True))
    o += left
    o.append(arrow(LX + LW + 14, LY + LH / 2, RX - 14, LY + LH / 2, GRAY, order=rorder, width=4, head=14))
    o.append(div(RX, RY, RW, RH, f"background:{CARD};border-radius:22px;box-shadow:{SH_HERO}", attrs=' id="solved"' + bi("rise", rorder)))
    o.append(scene_head(RX, RY, False, bi("rise", rorder)))
    o += right
    o.append(p(f"position:absolute;left:{L}px;top:900px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}", answer, ' id="caption"' + bi("rise", rorder + 1 if isinstance(rorder, int) else rorder)))
    o.append(chapter_links(dirs))
    if extra:
        o += extra
    nt = notes + " " + how
    W(sid, o, nt, (f"p{part}", PARTS[part - 1][0]) if first else None)


# ============================== cover ==============================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px;overflow:hidden">',
       '<p style="font-size:28px;font-weight:700;color:#F2B27A;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 번외</p>',
       f'<h1{SLAM(1)} style="font-size:100px;font-weight:900;line-height:1.15;color:#F6F5F1">왜 이렇게<br>하나요?</h1>',
       '<p style="font-size:40px;line-height:1.45;color:#BFC6D4">수업에서 나온 "왜?" 질문 24개를<br>없이 해 보면 막히는 장면으로 풀어요</p>']
qs = ["왜 터미널을 써요?", "왜 add를 또 해요?", "왜 uv를 써요?", "왜 Docker를 써요?", "왜 JS 파일을 나눠요?", "왜 JSON으로 바꿔요?"]
for i, q in enumerate(qs):
    x = 1150 + (i % 2) * 60
    y = 230 + i * 104
    c = [BL, BL, GR, PUR, WEB, WEB][i]
    cov.append(p(f"position:absolute;left:{x}px;top:{y}px;padding:14px 28px;border-radius:40px 40px 40px 10px;background:#2B3242;border:3px solid {c};"
                 f"font-size:32px;font-weight:700;color:#F6F5F1;white-space:nowrap", e(q), (' id="cov-q"' if i == 4 else "") + bi("rise", 2) + DELAY(i * 90)))
cov.append(shine(3, "cov-q"))
W("cover", cov, "수업 진도가 빨라서 '이걸 왜 하지?'가 남은 분을 위한 번외 자료예요. 수업에서 실제로 나온 질문을 한 장에 하나씩 모았어요. 장마다 왼쪽은 그 도구 없이 해 보다 막히는 장면, 오른쪽은 도구를 쓰면 무엇이 달라지는지예요. 아래 칸의 챕터 번호를 누르면 그 내용을 배운 덱이 열려요. 새 질문이 생기면 한 장씩 더해요.", ("intro", "들어가기"))

ORDER.append("toc")

# ============================== why: the questions that stay behind ==============================
o = [sec("intro")]
o.append(p(f"position:absolute;left:{L}px;top:44px;font-size:26px;font-weight:700;color:{INK}", "들어가기", ' id="eyebrow"'))
o.append(f'<h2 id="title" style="position:absolute;left:{L}px;top:92px;width:1728px;font-size:52px;font-weight:700;line-height:1.2;color:{INK}">진도가 빠르면 "어떻게"는 남고 "왜"는 빠져요</h2>')
# course track
TY = 330
segs = [("터미널과 Git", "01–11", BL, 96, 380), ("파이썬과 머신러닝", "12–53", GR, 476, 560), ("Docker와 DB", "29–44", PUR, 1036, 340), ("웹", "54–78", WEB, 1376, 448)]
for k, (nm, rng, c, x, w) in enumerate(segs):
    o.append(div(x, TY, w - 12, 18, f"background:{c};border-radius:9px", attrs=WIPE(1) + DELAY(k * 120)))
    o.append(t(x, TY + 34, e(nm), 28, c, attrs=bi("fade", 1) + DELAY(k * 120)))
    o.append(t(x, TY + 76, rng, 24, GRAY, mono=True, attrs=bi("fade", 1) + DELAY(k * 120)))
qm = [(180, "터미널은 왜?"), (560, "가상환경은 왜?"), (1090, "Docker는 왜?"), (1450, "JS 파일은 왜 따로?")]
for k, (x, q) in enumerate(qm):
    o.append(p(f"position:absolute;left:{x}px;top:{TY - 100}px;padding:10px 22px;border-radius:30px 30px 30px 8px;background:#FFFFFF;border:3px solid {RED};"
               f"font-size:28px;font-weight:700;color:{RED};white-space:nowrap", e(q), bi("rise", 2) + DELAY(k * 110)))
# how a slide reads
HY = 560
o.append(t(L, HY, "이 덱의 한 장은 이렇게 읽어요", 34, INK))
steps = [(RED, "Warning", "없이 하면", "아는 것만으로 해 보다 막히는 장면"), (GR, "CheckCircle", "그래서 이걸 써요", "그 도구를 쓰면 바뀌는 것"), (GRAY, "Book", "자세히 보기", "그 내용을 배운 챕터 덱")]
for k, (c, ic, h_, d_) in enumerate(steps):
    x = L + k * 590
    o.append(f'<div{bi("rise", 3)}{DELAY(k * 120)} style="position:absolute;left:{x}px;top:{HY + 80}px;width:540px;height:200px;box-sizing:border-box;'
             f'border-top:6px solid {c};padding:26px 0 0 0">'
             f'<x-icon name="{ic}" style="width:44px;height:44px;color:{c}"></x-icon>'
             + p(f"margin-top:14px;font-size:34px;font-weight:700;color:{c}", e(h_)) + p(f"margin-top:8px;font-size:28px;color:{SUB}", e(d_)) + '</div>')
    if k < 2:
        o.append(arrow(x + 548, HY + 160, x + 582, HY + 160, LINE, order=3, width=4, head=12))
o.append(p(f"position:absolute;left:{L}px;top:900px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}",
           "명령은 따라 쳤는데 왜 쓰는지 모르겠다면, 그 도구 없이 해 본 장면부터 보면 돼요.", ' id="caption"' + bi("rise", 4)))
W("intro", o, "명령을 어떻게 치는지는 남았는데 왜 쓰는지는 빠진 곳을 채우는 덱이에요. 수업은 한 챕터에 새 도구와 명령이 여럿 나와서 '어떻게'를 따라가기에도 시간이 빠듯해요. 그래서 '터미널은 왜 써요?', 'HTML이랑 JS는 왜 파일을 나눠요?' 같은 물음이 남아요. 이 덱은 그 물음마다 도구 없이 해 보면 어디서 막히는지를 먼저 보여 줘요. 그다음 도구를 쓰면 무엇이 달라지는지, 그 내용을 배운 챕터가 어디인지 이어 줘요. 처음부터 다 볼 필요는 없어요. 목차에서 궁금한 질문만 골라 봐요.")


# ============================== part 1: 터미널과 Git ==============================
# Q1 terminal
lx, ly = LX + 40, LY + HDR + 20
left = []
for k in range(6):
    x, y = lx + (k % 3) * 150, ly + 10 + (k // 3) * 120
    left.append(div(x, y, 110, 82, f"background:#E0A84A;border-radius:10px", attrs=f' id="fold{k}"'))
    left.append(t(x + 8, y + 88, f"day{k + 1}", 20, SUB, mono=True))
left.append(cursor(1, target="fold0"))
left.append(cursor(1, target="fold4"))
left.append(cursor_off(2))
left.append(t(lx + 470, ly + 30, "폴더 20개면<br>클릭 60번", 32, RED, w=260, attrs=bi("fade", 1)))
left.append(div(lx, ly + 290, 710, 170, f"background:#1B2029;border-radius:16px"))
left.append(t(lx + 30, ly + 316, "서버, 컨테이너 안", 26, "#8A93A3"))
left.append(t(lx + 30, ly + 362, "탐색기 창도 마우스도 없어요", 34, "#FF9C94", attrs=' id="nomouse"'))
left.append(t(lx + 30, ly + 416, "29의 docker run -it ... bash 안이 이래요", 24, "#8A93A3"))
rx, ry = RX + 44, RY + HDR + 20
right = [term(rx, ry, 778, [("$", "cd ~/practice"), ("$", "git status"), ("$", "uv run main.py"), ("$", "docker ps")], size=30, tid="q1term", attrs=STAGGER(3))]
right.append(t(rx, ry + 330, "앞으로 쓸 git, uv, docker는<br>모두 터미널에서 치는 명령이에요.", 32, INK, w=778, attrs=bi("fade", 4)))
right.append(t(rx, ry + 440, "친 명령은 글자로 남아서 그대로 다시 칠 수 있어요.", 28, SUB, w=778, attrs=bi("fade", 4)))
qslide("terminal", 1, "마우스로 되는데 왜 터미널을 써요?", left, right,
       "git, uv, docker는 터미널 명령이고, 화면이 없는 서버와 컨테이너에서도 똑같이 쳐요.", ["01-linux-terminal", "29-docker-basics"],
       "터미널을 쓰는 이유는 앞으로 배울 도구가 모두 터미널에서 돌기 때문이에요. 폴더 하나 만들기는 마우스가 편해요. 그런데 폴더 20개를 만들거나 같은 일을 매일 하면 클릭이 쌓여요. 서버나 29에서 들어간 컨테이너 안에는 탐색기 창이 아예 없어요. git, uv, docker는 처음부터 터미널 명령으로 만들어졌어요. 친 명령은 글자로 남아서 README에 적어 두고 그대로 다시 칠 수 있어요.",
       first=True)

# Q2 git instead of copies
left = []
names = ["보고서.docx", "보고서_최종.docx", "보고서_최종2.docx", "보고서_진짜최종.docx"]
for k, nm in enumerate(names):
    left.append(doc(LX + 60 + k * 34, LY + HDR + 20 + k * 104, nm, GRAY, w=470, h=90, lines=1, did=f"cp{k}"))
left.append(ring(1, LX + 60 + 3 * 34, LY + HDR + 20 + 3 * 104, 470, 90))
left.append(t(LX + 60, LY + 560, "어느 게 최신이고 무엇이 바뀌었는지 몰라요", 28, RED, attrs=bi("fade", 1)))
right = [doc(RX + 50, RY + HDR + 30, "보고서.docx", BL, w=300, h=120, lines=2)]
right.append(t(RX + 380, RY + HDR + 70, "파일은 하나", 30, BL))
cy0 = RY + 300
right.append(div(RX + 90, cy0 + 20, 6, 250, f"background:{BL};border-radius:3px", attrs=WIPE(3)))
msgs = ["docs: 목차 쓰기", "docs: 2장 고치기", "docs: 표 넣기"]
for k, m in enumerate(msgs):
    y = cy0 + 30 + k * 90
    right.append(dot(RX + 93, y + 20, BL, 16, attrs=bi("rise", 3) + DELAY(150 + k * 150)))
    right.append(t(RX + 140, y, e(m), 28, INK, attrs=bi("rise", 3) + DELAY(150 + k * 150)))
right.append(t(RX + 520, cy0 + 140, "언제 무엇을<br>바꿨는지는<br>커밋으로", 30, BL, w=300, attrs=bi("fade", 4)))
qslide("git", 1, "'진짜최종' 파일로 저장하면 되지 왜 Git을 써요?", left, right,
       "파일은 하나만 두고, 언제 무엇을 바꿨는지는 커밋 기록으로 남겨요.", ["02-git-basics", "05-git-graph"],
       "Git은 파일을 복사하지 않고 바뀐 기록을 쌓아요. 복사본으로 버전을 남기면 이름만 길어지고, 어느 파일이 최신인지, 최종과 최종2가 무엇이 다른지 알 수 없어요. Git에서는 파일을 하나만 두고 고칠 때마다 커밋을 남겨요. 커밋마다 메시지가 있어서 무엇을 바꿨는지 읽을 수 있고, 04의 git diff로 바뀐 줄을 보고, 필요하면 예전 모습으로 돌아가요.")

# Q3 add and commit
left = [keys(0, LX + 60, LY + HDR + 40, "control+S")]
left.append(doc(LX + 60, LY + HDR + 150, "menu.py", GRAY, w=260, h=130, lines=3))
left.append(t(LX + 350, LY + HDR + 175, "지금 모습으로<br>덮어써요", 30, INK, w=360))
for k in range(2):
    left.append(div(LX + 80 + k * 26, LY + HDR + 330 + k * 22, 220, 110, f"background:#F7F6F2;border:3px dashed #B4B0A6;border-radius:8px 26px 8px 8px;opacity:{0.7 - k * 0.25}"))
left.append(t(LX + 400, LY + HDR + 350, "어제 모습은<br>남지 않아요", 30, RED, w=360, attrs=bi("fade", 1)))
left.append(pen_box(1, LX + 70, LY + HDR + 320, 290, 160, RED, 5, 14))
zx = [RX + 40, RX + 320, RX + 600]
zn = [("작업 폴더", GRAY), ("스테이징 영역", OR), ("저장소", BL)]
right = []
for k, (nm, c) in enumerate(zn):
    right.append(div(zx[k], RY + HDR + 30, 230, 300, f"border:3px solid {c};border-radius:16px;background:{tint(c, 0.06)}"))
    right.append(t(zx[k], RY + HDR + 346, e(nm), 26, c, w=230, align="center"))
right.append(t(zx[1], RY + HDR + 382, "(대기실)", 22, OR, w=230, align="center"))
right.append(doc(zx[0] + 22, RY + HDR + 70, "menu.py", BL, w=186, h=90, lines=1, size=22, did="f-menu"))
right.append(doc(zx[0] + 22, RY + HDR + 190, "test.py", GRAY, w=186, h=90, lines=1, size=22))
right.append(doc(zx[1] + 22, RY + HDR + 70, "menu.py", BL, w=186, h=90, lines=1, size=22, attrs=f' data-build-in="fly order 3" data-from="f-menu"', did="s-menu"))
right.append(t(zx[0] + 150, RY + HDR - 6, "git add menu.py", 22, OR, mono=True, attrs=bi("fade", 3)))
right.append(div(zx[2] + 30, RY + HDR + 80, 170, 150, f"background:{tint(BL, 0.14)};border:3px solid {BL};border-radius:12px", attrs=f' data-build-in="fly order 4" data-from="s-menu"'))
right.append(t(zx[2] + 30, RY + HDR + 100, "한 장면", 26, BL, w=170, align="center", attrs=bi("fade", 4)))
right.append(t(zx[2] + 30, RY + HDR + 146, "menu.py", 22, BL, w=170, align="center", mono=True, attrs=bi("fade", 4)))
right.append(t(zx[2] + 22, RY + HDR + 250, "git commit -m", 20, BL, mono=True, attrs=bi("fade", 4)))
qslide("add-commit", 1, "저장했는데 왜 add와 commit을 또 해요?", left, right,
       "저장은 파일을 덮어쓰고, add는 기록할 파일을 고르고, commit은 고른 것을 한 장면으로 남겨요.", ["02-git-basics", "04-git-diff"],
       "Ctrl+S 저장과 커밋은 하는 일이 달라요. 저장은 파일을 지금 모습으로 덮어써서 어제 모습이 남지 않아요. git add는 이번 기록에 넣을 파일만 스테이징 영역(대기실)에 올려요. 그래서 다 끝난 menu.py만 올리고 아직 시험 중인 test.py는 빼 둘 수 있어요. git commit은 대기실에 올린 것을 메시지와 함께 한 장면으로 남겨요. 04의 git diff로 add 전에 바뀐 줄을 확인하면 실수가 줄어요.",
       rorder=2)

# Q4 git vs github
left = [div(LX + 120, LY + HDR + 60, 420, 260, f"background:#FFFFFF;border:4px solid {GRAY};border-radius:16px")]
left.append(div(LX + 80, LY + HDR + 320, 500, 24, f"background:{GRAY};border-radius:0 0 14px 14px"))
for k in range(3):
    left.append(dot(LX + 200 + k * 130, LY + HDR + 190, BL, 18))
left.append(div(LX + 200, LY + HDR + 188, 260, 4, f"background:{BL}"))
left.append(t(LX + 140, LY + HDR + 90, "내 노트북의 기록", 26, SUB))
left.append(t(LX + 60, LY + HDR + 400, "노트북이 고장 나면 기록도 사라지고,<br>팀원은 내 기록을 볼 수 없어요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(pen_box(1, LX + 66, LY + HDR + 40, 528, 324, RED, 5, 20))
right = [div(RX + 40, RY + HDR + 80, 280, 180, f"background:#FFFFFF;border:4px solid {INK};border-radius:14px")]
right.append(t(RX + 40, RY + HDR + 130, "Git", 40, INK, w=280, align="center", weight=900))
right.append(t(RX + 40, RY + HDR + 194, "내 컴퓨터의 프로그램", 22, SUB, w=280, align="center"))
right.append(div(RX + 520, RY + HDR + 50, 300, 240, f"background:{tint(GH, 0.08)};border:4px solid {GH};border-radius:120px", attrs=' id="ghcloud"'))
right.append(t(RX + 520, RY + HDR + 120, "GitHub", 40, GH, w=300, align="center", weight=900))
right.append(t(RX + 520, RY + HDR + 184, "기록을 올려 두는 사이트", 22, GH, w=300, align="center"))
right.append(svgpath(f"M{RX + 330},{RY + HDR + 140} L{RX + 510},{RY + HDR + 140}", OR, order=3, pid="pushpath"))
right.append(t(RX + 368, RY + HDR + 90, "push", 26, OR, mono=True, attrs=bi("fade", 3)))
right.append(arrow(RX + 510, RY + HDR + 210, RX + 330, RY + HDR + 210, TEAL, order=3, width=5, head=14))
right.append(t(RX + 374, RY + HDR + 222, "pull", 26, TEAL, mono=True, attrs=bi("fade", 3)))
right.append(dot(RX + 510, RY + HDR + 140, OR, 12, attrs=PATH(3, "pushpath")))
for k, (nm, c) in enumerate([("kim", KIM), ("lee", LEE), ("park", PARK)]):
    right.append(person(RX + 470 + k * 120, RY + HDR + 330, nm, c, 56, attrs=bi("rise", 4) + DELAY(k * 90)))
qslide("github", 1, "Git과 GitHub은 뭐가 달라요?", left, right,
       "Git은 내 컴퓨터에서 기록하는 프로그램이고, GitHub은 그 기록을 올려 두고 같이 보는 사이트예요.", ["02-git-basics", "06-team-repo", "11-gh-cli"],
       "Git은 프로그램이고 GitHub은 사이트예요. git init, add, commit은 인터넷 없이 내 컴퓨터에서만 돌아요. 그 기록이 노트북 안에만 있으면 고장 나면 사라지고 팀원도 볼 수 없어요. GitHub에 git push origin main으로 올려 두면 kim, lee, park이 git pull origin main으로 받아서 같이 일해요. 11의 gh는 GitHub 웹에서 하던 레포 만들기와 PR을 터미널에서 하게 해 줘요.")

# Q5 branch
left = []
my = LY + HDR + 140
left.append(div(LX + 60, my, 660, 6, f"background:{INK};border-radius:3px"))
for k in range(3):
    left.append(dot(LX + 100 + k * 160, my + 3, INK, 18))
left.append(dot(LX + 580, my + 3, RED, 22, attrs=' id="brk"'))
left.append(t(LX + 520, my - 74, "main", 24, INK, mono=True))
left.append(t(LX + 430, my + 40, "로그인 만드는 중<br>(아직 안 돌아가요)", 26, RED, w=320, align="center"))
left.append(shake(1, "brk"))
for k, (nm, c) in enumerate([("lee", LEE), ("park", PARK)]):
    left.append(person(LX + 120 + k * 200, LY + HDR + 340, nm, c, 56))
left.append(t(LX + 60, LY + HDR + 470, "받아 간 팀원 코드까지 같이 멈춰요", 28, RED, attrs=bi("fade", 1)))
right = []
ry0 = RY + HDR + 90
right.append(div(RX + 60, ry0, 740, 6, f"background:{INK};border-radius:3px"))
for k in range(3):
    right.append(dot(RX + 100 + k * 150, ry0 + 3, INK, 18))
right.append(dot(RX + 720, ry0 + 3, GR, 22, attrs=bi("rise", 4)))
right.append(t(RX + 60, ry0 - 70, "이름표 main", 24, INK, mono=False))
right.append(svgpath(f"M{RX + 400},{ry0 + 3} C{RX + 430},{ry0 + 160} {RX + 460},{ry0 + 200} {RX + 520},{ry0 + 200} L{RX + 620},{ry0 + 200}", BL, order=3, width=5))
for k in range(2):
    right.append(dot(RX + 520 + k * 100, ry0 + 200, BL, 18, attrs=bi("rise", 3) + DELAY(300 + k * 150)))
right.append(t(RX + 470, ry0 + 236, "이름표 login (만드는 중)", 24, BL, attrs=bi("fade", 3)))
right.append(svgpath(f"M{RX + 620},{ry0 + 200} C{RX + 680},{ry0 + 200} {RX + 700},{ry0 + 80} {RX + 718},{ry0 + 22}", GR, order=4, width=5))
right.append(t(RX + 600, ry0 + 280, "다 되면 merge", 26, GR, attrs=bi("fade", 4)))
right.append(t(RX + 60, ry0 + 350, "main은 늘 돌아가는 상태로 남아요", 28, INK, attrs=bi("fade", 4)))
qslide("branch", 1, "main에서 바로 고치면 되지 왜 브랜치를 만들어요?", left, right,
       "만드는 중인 코드는 브랜치에서 키우고, 다 된 뒤에 main에 합쳐요.", ["03-git-branch", "08-git-merge-ways"],
       "브랜치는 main을 늘 돌아가는 상태로 지키려고 만들어요. 아직 안 돌아가는 로그인 코드를 main에 바로 커밋하면, 그 main을 받아 간 팀원 코드까지 같이 멈춰요. 이름표 login을 새로 달고 그 위에서 커밋을 쌓으면 main은 그대로예요. 다 만든 뒤에 git merge로 main에 합쳐요. 08에서는 합치는 방법 세 가지를 비교해요.")

# Q6 conflict
left = [code(LX + 50, LY + HDR + 20, 330, ['price = 4500'], size=28)]
left.append(person(LX + 50, LY + HDR + 130, "kim", KIM, 52))
left.append(person(LX + 420, LY + HDR + 130, "lee", LEE, 52))
left.append(code(LX + 50, LY + HDR + 250, 330, ['price = 5000'], size=28, raw={0: f'price = <span style="color:{KIM};font-weight:700">5000</span>'}))
left.append(code(LX + 420, LY + HDR + 250, 330, ['price = 4800'], size=28, raw={0: f'price = <span style="color:{LEE};font-weight:700">4800</span>'}, cid="leev"))
left.append(t(LX + 50, LY + HDR + 370, "같은 줄을 둘이 다르게 고쳤어요.<br>Git이 하나를 골라 버리면<br>한 사람 작업이 말없이 사라져요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(pen_box(1, LX + 410, LY + HDR + 240, 350, 92, RED, 5, 12))
cl = ["<<<<<<< HEAD", "price = 5000", "=======", "price = 4800", ">>>>>>> (받아 온 쪽)"]
raw = {0: f'<span style="color:{GRAY}">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</span>',
       1: f'<span style="background:{tint(KIM, 0.14)}">price = <span{MARK(3)} style="color:{KIM};font-weight:700">5000</span></span>',
       2: f'<span style="color:{GRAY}">=======</span>',
       3: f'<span style="background:{tint(LEE, 0.14)}">price = <span{MARK(3)} style="color:{LEE};font-weight:700">4800</span></span>',
       4: f'<span style="color:{GRAY}">&gt;&gt;&gt;&gt;&gt;&gt;&gt; </span><span style="font-family:{SANS};color:{GRAY}">받아 온 쪽</span>'}
right = [code(RX + 50, RY + HDR + 20, 520, cl, size=28, raw=raw, cid="conf")]
right.append(t(RX + 600, RY + HDR + 40, "Git이 멈추고<br>두 값을 다<br>보여 줘요", 30, INK, w=240))
right.append(t(RX + 50, RY + HDR + 340, "사람이 맞는 값을 골라 고치고<br>add, commit 하면 끝나요", 30, GR, w=760, attrs=bi("fade", 4)))
qslide("conflict", 1, "Git이 알아서 합치면 되지 왜 충돌이 나요?", left, right,
       "같은 줄을 둘이 다르게 고치면 Git은 누구 값이 맞는지 몰라서 멈추고 사람에게 골라 달라고 해요.", ["03-git-branch", "06-team-repo"],
       "충돌은 Git이 일부러 멈추는 거예요. 서로 다른 줄을 고쳤다면 Git이 알아서 합쳐요. 그런데 kim은 가격을 5000, lee는 4800으로 같은 줄을 고치면 어느 쪽이 맞는지 Git은 알 수 없어요. 아무거나 골라 버리면 한 사람 작업이 말없이 사라지니까, 파일에 두 값을 다 적어 두고 멈춰요. 맞는 값만 남기고 표시 줄을 지운 뒤 add, commit 하면 돼요.",
       how="충돌 표시 모양은 03과 06에서 실제로 본 것과 같고, 마지막 줄 뒤의 이름만 '받아 온 쪽'으로 줄여 적었어요.")


# ============================== part 2: 파이썬과 머신러닝 ==============================
# Q7 uv
left = [div(LX + 230, LY + HDR + 20, 330, 90, f"background:#FFFFFF;border:3px solid {GRAY};border-radius:14px")]
left.append(t(LX + 230, LY + HDR + 44, "컴퓨터에 파이썬 하나", 26, INK, w=330, align="center"))
left.append(doc(LX + 60, LY + HDR + 190, "가계부", GRAY, w=250, h=110, lines=1))
left.append(doc(LX + 480, LY + HDR + 190, "데이터 분석", GRAY, w=250, h=110, lines=1))
left.append(t(LX + 60, LY + HDR + 310, "pandas 2 필요", 24, SUB))
left.append(t(LX + 480, LY + HDR + 310, "pandas 3 필요", 24, SUB))
left.append(arrow(LX + 330, LY + HDR + 118, LX + 220, LY + HDR + 182, GRAY, width=3, head=10))
left.append(arrow(LX + 460, LY + HDR + 118, LX + 580, LY + HDR + 182, GRAY, width=3, head=10))
left.append(t(LX + 60, LY + HDR + 380, "친구 컴퓨터에서 돌리면", 26, SUB))
left.append(chip(LX + 60, LY + HDR + 426, "ModuleNotFoundError: No module named 'pandas'", RED, 22, cid="mnf"))
left.append(underline(1, LX + 72, LX + 72 + int(cw("ModuleNotFoundError", 22)), LY + HDR + 470, RED))
right = []
for k, (nm, pk) in enumerate([("가계부", "pandas 2"), ("데이터 분석", "pandas 3")]):
    x = RX + 50 + k * 400
    right.append(div(x, RY + HDR + 20, 360, 300, f"border:3px solid {GR};border-radius:16px;background:{tint(GR, 0.05)}", attrs=bi("rise", 3) + DELAY(k * 120)))
    right.append(t(x + 24, RY + HDR + 40, e(nm), 28, GR, attrs=bi("rise", 3) + DELAY(k * 120)))
    right.append(div(x + 24, RY + HDR + 100, 312, 110, f"background:#FFFFFF;border:2px dashed {GR};border-radius:12px", attrs=bi("rise", 3) + DELAY(k * 120)))
    right.append(t(x + 44, RY + HDR + 116, ".venv", 26, GR, mono=True, attrs=bi("rise", 3) + DELAY(k * 120)))
    right.append(t(x + 44, RY + HDR + 158, e(pk), 24, SUB, mono=True, attrs=bi("rise", 3) + DELAY(k * 120)))
    right.append(t(x + 24, RY + HDR + 236, "pyproject.toml, uv.lock", 20, SUB, mono=True, attrs=bi("rise", 3) + DELAY(k * 120)))
right.append(t(RX + 50, RY + HDR + 360, "프로젝트마다 패키지를 따로 담아요", 30, INK, attrs=bi("fade", 4)))
right.append(t(RX + 50, RY + HDR + 410, "친구는", 28, SUB, attrs=bi("fade", 4)))
right.append(chip(RX + 150, RY + HDR + 404, "uv sync", GR, 26, attrs=bi("fade", 4)))
right.append(t(RX + 300, RY + HDR + 410, "한 줄로 같은 패키지를 깔아요", 28, SUB, attrs=bi("fade", 4)))
qslide("uv", 2, "파이썬만 깔면 되지 왜 uv와 가상환경을 써요?", left, right,
       "프로젝트마다 .venv에 패키지를 따로 담고, uv.lock으로 친구 컴퓨터에도 똑같이 깔아요.", ["09-python-uv"],
       "가상환경은 프로젝트끼리 패키지가 섞이지 않게 해요. 컴퓨터에 파이썬이 하나뿐이면 가계부는 pandas 2, 데이터 분석은 pandas 3이 필요할 때 둘 중 하나는 고장 나요. 내 컴퓨터에서 돌던 코드도 친구 컴퓨터에는 pandas가 없어서 ModuleNotFoundError가 나요. uv는 프로젝트 폴더마다 .venv를 만들어 패키지를 따로 담고, 무엇을 깔았는지 pyproject.toml과 uv.lock에 적어 둬요. 친구는 uv sync 한 줄로 같은 패키지를 깔아요.",
       how="ModuleNotFoundError 줄은 45에서 실제로 실행한 결과예요. 그림은 설명을 위해 단순하게 그렸어요.", first=True)

# Q8 function
ll = ["a = 4500 * 2 * 0.9", "b = 5000 * 1 * 0.9", "c = 5500 * 3 * 0.9"]
left = []
for k, l in enumerate(ll):
    raw = {0: syn(l).replace('0.9</span>', f'0.9</span>') }
    left.append(code(LX + 50, LY + HDR + 20 + k * 112, 470, [l], size=28, cid=f"cp-{k}"))
left.append(t(LX + 560, LY + HDR + 40, "할인율이<br>0.8로 바뀌면?", 30, INK, w=220))
left.append(t(LX + 50, LY + HDR + 380, "세 곳을 다 고쳐야 하고,<br>한 곳을 빠뜨려도 오류 없이 값만 틀려요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(ring(1, LX + 50, LY + HDR + 20 + 2 * 112, 470, 94))
fl = ["def pay(price, qty):", "    return price * qty * 0.9", "", "a = pay(4500, 2)", "b = pay(5000, 1)", "c = pay(5500, 3)"]
raw = {1: syn("    return price * qty * ").replace("&#160;", "&#160;") + f'<span{MARK(3)} style="color:#098658;background:{tint(GR, 0.18)};font-weight:700">0.9</span>'}
right = [code(RX + 50, RY + HDR + 20, 560, fl, size=30, raw=raw, cid="fn")]
right.append(t(RX + 640, RY + HDR + 70, "고칠 곳은<br>여기 한 군데", 30, GR, w=200, attrs=bi("fade", 3)))
right.append(arrow(RX + 650, RY + HDR + 110, RX + 594, RY + HDR + 112, GR, order=3, width=4, head=12))
right.append(t(RX + 640, RY + HDR + 270, "부르는 곳은<br>이름만 적어요", 30, INK, w=200, attrs=bi("fade", 4)))
qslide("function", 2, "복사해서 쓰면 되지 왜 함수를 만들어요?", left, right,
       "같은 계산을 함수 하나에 두면, 바꿀 때 한 곳만 고치고 부르는 곳은 그대로예요.", ["19-python-functions", "20-python-scope"],
       "함수는 같은 계산을 한 곳에 모아 두려고 만들어요. 할인 계산을 세 번 복사해 두면 할인율이 바뀔 때 세 곳을 다 고쳐야 해요. 한 곳을 빠뜨려도 오류는 안 나고 값만 틀려서 찾기 어려워요. def pay로 묶어 두면 0.9는 함수 안 한 곳에만 있어요. 부르는 곳은 pay(4500, 2)처럼 이름과 재료만 적어요.")

# Q9 class
dl = ['a = {"flavor": "팥", "price": 1000}', 'b = {"flaver": "슈크림", "price": 1200}', "", "def intro(bread):", '    print(bread["flavor"])']
raw = {1: f'b = {{<span style="color:#A31515">"<span style="background:{tint(RED, 0.2)};font-weight:700">flaver</span>"</span>: <span style="color:#A31515">"슈크림"</span>, <span style="color:#A31515">"price"</span>: <span style="color:#098658">1200</span>}}'}
left = [code(LX + 30, LY + HDR + 20, 730, dl, size=24, raw=raw)]
left.append(t(LX + 30, LY + HDR + 260, "칸 이름 오타를 아무도 안 잡아 줘요.<br>데이터와 하는 일(intro)이 따로 놀아요.", 28, RED, w=730, attrs=bi("fade", 1)))
left.append(pen_box(1, LX + 30 + 26 + int(cw('b = {"', 24)) - 4, LY + HDR + 20 + 22 + 2 + 1 * 24 * 1.55, int(cw("flaver", 24)) + 8, 37, RED, 4, 8))
cl = ["class Bread:", "    def __init__(self, flavor, price):", "        self.flavor = flavor", "        self.price = price", "", "    def intro(self):", "        print(self.flavor)"]
right = [code(RX + 40, RY + HDR + 10, 610, cl, size=24, cid="cls")]
right.append(t(RX + 40, RY + HDR + 340, "붕어빵 틀", 26, OR))
for k, (fl, pr) in enumerate([("팥", "1000"), ("슈크림", "1200")]):
    right.append(div(RX + 220 + k * 300, RY + HDR + 400, 260, 100, f"background:#FFF3DF;border:3px solid {OR};border-radius:50px", attrs=f' data-build-in="fly order 3" data-from="cls"' + DELAY(k * 150)))
    right.append(t(RX + 220 + k * 300, RY + HDR + 410, e(fl), 28, OR, w=260, align="center", attrs=bi("fade", 3) + DELAY(300 + k * 150)))
    right.append(t(RX + 220 + k * 300, RY + HDR + 452, f"Bread(\"{fl}\", {pr})", 18, SUB, w=260, align="center", mono=True, attrs=bi("fade", 3) + DELAY(300 + k * 150)))
right.append(t(RX + 40, RY + HDR + 420, "붕어빵", 26, OR, attrs=bi("fade", 3)))
right.append(t(RX + 670, RY + HDR + 30, "칸 이름과<br>하는 일을<br>틀에 한 번", 26, INK, w=180))
qslide("class", 2, "딕셔너리로 되는데 왜 클래스를 만들어요?", left, right,
       "틀(클래스)에 칸 이름과 하는 일을 한 번 정해 두고, 붕어빵(객체)을 같은 모양으로 찍어요.", ["24-python-class", "25-python-str-repr"],
       "클래스는 같은 모양의 데이터를 여러 개 만들 때 모양을 한 번만 정하려고 써요. 딕셔너리로 붕어빵을 만들면 칸 이름을 매번 손으로 적어서, flaver처럼 틀려도 그대로 들어가요. 그 데이터로 일하는 intro 함수는 따로 떨어져 있어요. 클래스는 __init__에서 칸 이름을, 메서드에서 하는 일을 틀에 같이 적어요. Bread(\"팥\", 1000)처럼 찍으면 모든 붕어빵이 같은 칸과 같은 메서드를 가져요. 파이썬 클래스는 24부터 배웠어요.")

# Q10 import
left = [div(LX + 60, LY + HDR + 10, 330, 470, f"background:#FFFFFF;border:3px solid {GRAY};border-radius:10px 30px 10px 10px")]
left.append(t(LX + 84, LY + HDR + 28, "main.py", 26, INK, mono=True))
for k in range(13):
    w = [70, 52, 62, 44, 58, 66, 40][k % 7]
    left.append(div(LX + 84, LY + HDR + 80 + k * 27, int(270 * w / 100), 9, f"background:{tint(GRAY, 0.3)};border-radius:5px"))
left.append(t(LX + 84, LY + HDR + 438, "600줄", 22, SUB))
left.append(t(LX + 420, LY + HDR + 40, "Product는<br>어디 있지?", 30, RED, w=340, attrs=bi("fade", 1)))
left.append(t(LX + 420, LY + HDR + 200, "둘이 같은 파일을<br>고치면 충돌도<br>자주 나요", 28, SUB, w=340, attrs=bi("fade", 1)))
right = []
for k, (nm, c) in enumerate([("product.py", OR), ("cart.py", TEAL)]):
    right.append(doc(RX + 50, RY + HDR + 30 + k * 160, nm, c, w=280, h=120, lines=2, did=f"mod{k}"))
right.append(code(RX + 410, RY + HDR + 30, 420, ["from product import Product", "from cart import Cart", "", "cart = Cart()"], size=22, cid="mainpy"))
right.append(t(RX + 410, RY + HDR - 6, "main.py", 24, INK, mono=True))
right.append(link(3, RX + 330, RY + HDR + 90, RX + 410, RY + HDR + int(code_ly(30, 0, 22)) + 16, OR))
right.append(link(3, RX + 330, RY + HDR + 250, RX + 410, RY + HDR + int(code_ly(30, 1, 22)) + 16, TEAL))
right.append(t(RX + 50, RY + HDR + 380, "하는 일별로 파일을 나누고<br>import로 불러 써요", 30, INK, w=760, attrs=bi("fade", 4)))
qslide("import", 2, "파일 하나에 다 쓰면 되지 왜 나누고 import해요?", left, right,
       "하는 일별로 파일을 나누고 import로 불러 쓰면, 찾기 쉽고 같이 쓰고 나눠서 일할 수 있어요.", ["28-python-modules"],
       "파일을 나누는 이유는 찾기, 같이 쓰기, 나눠 일하기 세 가지예요. 장바구니 코드가 main.py 한 파일에 600줄로 쌓이면 Product 클래스가 어디 있는지 스크롤해서 찾아야 해요. 둘이 같은 파일을 고치면 Git 충돌도 자주 나요. product.py와 cart.py로 나누고 main.py에서 from product import Product로 불러 쓰면, 고칠 곳이 파일 이름으로 바로 보여요.")

# Q11 numpy pandas
ll = ["total = 0", "for i in range(len(amounts)):", '    if categories[i] == "식비":', "        total = total + amounts[i]", "print(total)"]
left = [code(LX + 30, LY + HDR + 20, 730, ll, size=26)]
left.append(t(LX + 30, LY + HDR + 300, "번호를 세고, 고르고, 더하는 일을<br>매번 손으로 적어요", 30, RED, w=730, attrs=bi("fade", 1)))
left.append(t(LX + 30, LY + HDR + 420, "열이 늘거나 조건이 바뀌면 반복문을 또 써요", 26, SUB))
right = [t(RX + 50, RY + HDR + 30, "spend 표 (한 달 지출 12건)", 26, SUB)]
cols = ["shop", "category", "amount"]
for k, c in enumerate(cols):
    right.append(div(RX + 50 + k * 250, RY + HDR + 80, 240, 56, f"background:{tint(GR, 0.12)};border-radius:8px"))
    right.append(t(RX + 50 + k * 250, RY + HDR + 90, c, 24, GR, w=240, align="center", mono=True))
    for r in range(3):
        right.append(div(RX + 70 + k * 250, RY + HDR + 158 + r * 34, [150, 110, 130][(r + k) % 3], 10, f"background:{tint(GRAY, 0.25)};border-radius:5px"))
right.append(code(RX + 40, RY + HDR + 300, 790, ['spend[spend["category"] == "식비"]["amount"].sum()'], size=23, cid="pd1"))
right.append(pen_box(3, RX + 34, RY + HDR + 292, 802, 98, GR, 5, 14))
right.append(t(RX + 50, RY + HDR + 420, "반복문 없이 열 이름으로 고르고 더해요", 30, INK, attrs=bi("fade", 4)))
qslide("pandas", 2, "리스트로 되는데 왜 NumPy와 pandas를 써요?", left, right,
       "표 모양 데이터는 반복문 대신 열 이름으로 고르고 더하는 한 줄로 다뤄요.", ["45-numpy-pandas", "46-data-cleaning"],
       "pandas는 표 모양 데이터를 열 이름으로 다루려고 써요. 리스트 세 개로 식비 합계를 구하면 range(len())로 번호를 세고, if로 고르고, 더하는 줄을 손으로 적어요. 조건이 바뀌거나 열이 늘면 반복문을 또 써야 해요. pandas 표에서는 '분류가 식비인 줄의 금액 합계'를 한 줄로 적어요. NumPy 배열도 arr * 2처럼 칸마다 계산을 한 번에 해요. 891명짜리 46의 타이타닉 표도 같은 방식으로 다뤄요.")

# Q12 split
left = [t(LX + 60, LY + HDR + 20, "기출문제로 공부하고<br>똑같은 문제로 시험 보기", 30, INK, w=700)]
for k in range(10):
    left.append(dot(LX + 90 + k * 64, LY + HDR + 190, GRAY, 22))
left.append(t(LX + 60, LY + HDR + 240, "학습한 10명 → 다시 그 10명으로 채점", 26, SUB))
left.append(t(LX + 60, LY + HDR + 300, "R² 0.99", 64, INK, weight=900, attrs=' id="r099"', mono=True))
left.append(t(LX + 60, LY + HDR + 410, "새 학생이 와도 이만큼 맞힐까요?<br>이 점수로는 알 수 없어요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(pulse(1, "r099"))
right = []
for k in range(10):
    c = TEAL if k < 7 else MAG
    right.append(dot(RX + 90 + k * 70, RY + HDR + 60, c, 24, attrs=bi("rise", 3) + DELAY(k * 50)))
right.append(div(RX + 60, RY + HDR + 110, 480, 8, f"background:{TEAL};border-radius:4px", attrs=WIPE(3)))
right.append(div(RX + 560, RY + HDR + 110, 200, 8, f"background:{MAG};border-radius:4px", attrs=WIPE(3) + DELAY(200)))
right.append(t(RX + 60, RY + HDR + 136, "학습용 7명", 28, TEAL, attrs=bi("fade", 3)))
right.append(t(RX + 560, RY + HDR + 136, "채점용 3명", 28, MAG, attrs=bi("fade", 3)))
right.append(t(RX + 60, RY + HDR + 220, "fit은 학습용으로만,<br>채점은 처음 보는 3명으로", 30, INK, w=760, attrs=bi("fade", 4)))
right.append(t(RX + 60, RY + HDR + 340, "R² 0.93", 64, MAG, weight=900, mono=True, attrs=bi("fade", 4) + ' id="r093"'))
right.append(t(RX + 380, RY + HDR + 356, "새 데이터에 가까운 점수", 28, SUB, attrs=bi("fade", 4)))
qslide("split", 2, "다 학습시키면 좋은데 왜 데이터를 나눠서 채점해요?", left, right,
       "처음 보는 데이터로 채점해야 새 데이터에서 얼마나 맞힐지 알 수 있어요.", ["50-multiple-regression", "51-train-test-split"],
       "데이터를 나누는 이유는 모델이 처음 보는 데이터를 얼마나 맞히는지 재려고예요. 50에서 학생 10명으로 학습하고 그 10명으로 다시 채점하니 R² 0.99가 나왔어요. 기출문제로 공부하고 같은 문제로 시험 본 셈이라 새 학생에게도 그만큼 맞힐지는 알 수 없어요. 51에서는 train_test_split으로 7명은 학습용, 3명은 채점용으로 나눠 두고 3명으로만 채점했더니 R² 0.93이었어요. 이 점수가 새 데이터에서 기대할 수 있는 점수에 더 가까워요.",
       how="R² 0.99와 0.93은 50, 51에서 실제로 실행한 결과예요. 그림은 설명을 위해 단순하게 그렸어요.")


# ============================== part 3: Docker와 데이터베이스 ==============================
# Q13 docker
left = []
for k, (who, osn, ver, c) in enumerate([("내 컴퓨터", "Windows", "PostgreSQL 16", GRAY), ("친구 컴퓨터", "macOS", "PostgreSQL 18", GRAY)]):
    x = LX + 50 + k * 370
    left.append(div(x, LY + HDR + 20, 330, 200, f"background:#FFFFFF;border:3px solid {c};border-radius:14px"))
    left.append(t(x + 24, LY + HDR + 40, e(who), 26, INK))
    left.append(t(x + 24, LY + HDR + 90, e(osn), 24, SUB))
    left.append(t(x + 24, LY + HDR + 132, e(ver), 24, RED if k else SUB, mono=False))
left.append(t(LX + 50, LY + HDR + 250, "설치 순서, 버전, 설정이 사람마다 달라요", 28, INK))
left.append(t(LX + 50, LY + HDR + 320, "\"제 컴퓨터에서는 되는데요?\"", 34, RED, attrs=bi("fade", 1)))
left.append(t(LX + 50, LY + HDR + 400, "다 쓰고 지우려 해도 여기저기 파일이 남아요", 26, SUB, attrs=bi("fade", 1)))
right = [div(RX + 50, RY + HDR + 20, 280, 120, f"background:{tint(BL, 0.08)};border:3px solid {BL};border-radius:14px")]
right.append(t(RX + 50, RY + HDR + 36, "이미지", 24, BL, w=280, align="center"))
right.append(t(RX + 50, RY + HDR + 76, "postgres:18", 28, BL, w=280, align="center", mono=True))
right.append(t(RX + 360, RY + HDR + 50, "공식 이미지 하나 (붕어빵 틀)", 26, SUB))
lap = []
for k in range(3):
    x = RX + 50 + k * 270
    lap.append(f'<div style="position:absolute;left:{x - RX - 50}px;top:0;width:240px;height:150px;box-sizing:border-box;background:#FFFFFF;border:3px solid {INK};border-radius:12px">'
               f'<div style="position:absolute;left:40px;top:40px;width:160px;height:70px;box-sizing:border-box;border-radius:10px;background:{tint(BL, 0.14)};border:2px solid {BL}">'
               + p(f"font-family:{MONO};font-size:20px;font-weight:700;color:{BL};text-align:center;line-height:66px", "my-pg") + '</div></div>')
right.append(f'<div{STAGGER(3, 140)} style="position:absolute;left:{RX + 50}px;top:{RY + HDR + 200}px;width:780px;height:150px">' + "".join(lap) + '</div>')
right.append(t(RX + 50, RY + HDR + 370, "누구 컴퓨터에서든 같은 버전의 컨테이너(붕어빵)", 28, INK, attrs=bi("fade", 4)))
right.append(t(RX + 50, RY + HDR + 420, "다 쓰면", 26, SUB, attrs=bi("fade", 4)))
right.append(chip(RX + 160, RY + HDR + 414, "docker rm my-pg", BL, 24, attrs=bi("fade", 4)))
right.append(t(RX + 420, RY + HDR + 420, "로 깨끗이 지워요", 26, SUB, attrs=bi("fade", 4)))
qslide("docker", 3, "내 컴퓨터에 설치하면 되지 왜 Docker를 써요?", left, right,
       "공식 이미지 하나로 누구 컴퓨터에서든 같은 버전을 켜고, 다 쓰면 깨끗이 지워요.", ["29-docker-basics", "34-docker-postgres", "35-docker-cli"],
       "Docker는 모두가 같은 환경을 같은 방법으로 켜려고 써요. 데이터베이스를 컴퓨터마다 직접 깔면 Windows와 Mac의 설치 순서가 다르고, 받은 버전도 달라서 '제 컴퓨터에서는 되는데요?'가 나와요. 지우려 해도 설정 파일이 여기저기 남아요. Docker는 postgres:18 같은 공식 이미지(붕어빵 틀) 하나로 컨테이너(붕어빵)를 켜서 누구 컴퓨터에서든 같아요. 다 쓰면 docker stop, docker rm으로 깨끗이 지워요.",
       first=True)

# Q14 database
left = [code(LX + 40, LY + HDR + 20, 520, ['orders = [ ... ]'], size=28)]
left.append(t(LX + 590, LY + HDR + 30, "프로그램을<br>끄면 사라져요", 26, RED, w=180))
left.append(doc(LX + 40, LY + HDR + 190, "주문.xlsx", GR, w=260, h=120, lines=2))
for k, (nm, c) in enumerate([("kim", KIM), ("lee", LEE)]):
    left.append(person(LX + 340 + k * 150, LY + HDR + 200, nm, c, 52))
left.append(t(LX + 40, LY + HDR + 340, "둘이 같은 파일을 열면 한 명은 읽기 전용,<br>나중에 저장한 쪽이 덮어써요", 28, RED, w=720, attrs=bi("fade", 1)))
left.append(t(LX + 40, LY + HDR + 450, "주문이 10만 건이면 열기도 느려요", 26, SUB))
right = [f'<div id="db" style="position:absolute;left:{RX + 300}px;top:{RY + HDR + 150}px;width:260px;height:212px">'
         f'<div style="position:absolute;left:0;top:30px;width:260px;height:150px;background:{tint(PUR, 0.12)};border-left:4px solid {PUR};border-right:4px solid {PUR};box-sizing:border-box"></div>'
         f'<div style="position:absolute;left:0;top:150px;width:260px;height:60px;border-radius:50%;background:{tint(PUR, 0.12)};border:4px solid {PUR};box-sizing:border-box;clip-path:inset(50% 0 0 0)"></div>'
         f'<div style="position:absolute;left:0;top:0;width:260px;height:60px;border-radius:50%;background:#FFFFFF;border:4px solid {PUR};box-sizing:border-box"></div>'
         + p(f"position:absolute;left:0;top:86px;width:260px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:{PUR}", "shop_demo") + '</div>']
right.append(pulse(3, "db"))
cl = [("파이썬 앱", RX + 40, RY + HDR + 30), ("psql", RX + 640, RY + HDR + 30), ("직원 화면", RX + 40, RY + HDR + 390), ("다른 앱", RX + 640, RY + HDR + 390)]
for k, (nm, x, y) in enumerate(cl):
    right.append(chip(x, y, e(nm), INK, 24, mono=False, attrs=bi("rise", 3) + DELAY(k * 100)))
    sx_ = x + 70
    sy_ = y + (60 if y < RY + 300 else -8)
    right.append(arrow(sx_, sy_, RX + 430 + (-90 if x < RX + 300 else 90), RY + HDR + 250 + (-80 if y < RY + 300 else 80), GRAY, order=3, width=3, head=10))
right.append(t(RX + 40, RY + HDR + 470, "끄고 켜도 남고, 여럿이 동시에 읽고 써요", 28, INK, attrs=bi("fade", 4)))
qslide("database", 3, "엑셀이나 변수로 되는데 왜 데이터베이스를 써요?", left, right,
       "데이터베이스는 끄고 켜도 남고, 여러 프로그램과 사람이 동시에 읽고 쓰는 창고예요.", ["32-database-basics", "36-sql-basics"],
       "데이터베이스는 오래 남기고 여럿이 같이 쓸 데이터를 맡기는 창고예요. 파이썬 변수에 담은 주문은 프로그램을 끄면 사라져요. 엑셀 파일은 남지만 둘이 같이 열면 한 명은 읽기 전용이 되거나, 나중에 저장한 쪽이 앞사람 작업을 덮어써요. 데이터베이스 서버(DBMS)는 파일을 대신 읽고 써 주는 프로그램이라서 파이썬 앱, psql, 직원 화면이 동시에 붙어도 줄 단위로 안전하게 다뤄요.")

# Q15 SQL
left = [div(LX + 60, LY + HDR + 30, 200, 160, f"background:{tint(PUR, 0.1)};border:3px solid {PUR};border-radius:14px")]
left.append(t(LX + 60, LY + HDR + 90, "DB", 32, PUR, w=200, align="center", weight=900))
left.append(div(LX + 520, LY + HDR + 30, 220, 160, f"background:#FFFFFF;border:3px solid {GRAY};border-radius:14px"))
left.append(t(LX + 520, LY + HDR + 90, "파이썬", 30, INK, w=220, align="center"))
left.append(arrow(LX + 280, LY + HDR + 110, LX + 500, LY + HDR + 110, RED, order=1, width=26, head=40, wipe=True))
left.append(t(LX + 200, LY + HDR + 200, "100만 줄을 전부 받아 와서", 26, RED, w=400, align="center", attrs=bi("fade", 1)))
left.append(code(LX + 60, LY + HDR + 300, 680, ["for c in all_courses:", "    ...   # 파이썬에서 거르기"], size=24))
left.append(t(LX + 60, LY + HDR + 440, "필요한 건 3줄인데 네트워크와 메모리를 다 써요", 26, SUB))
right = [div(RX + 50, RY + HDR + 30, 200, 160, f"background:{tint(PUR, 0.1)};border:3px solid {PUR};border-radius:14px")]
right.append(t(RX + 50, RY + HDR + 90, "DB", 32, PUR, w=200, align="center", weight=900))
right.append(div(RX + 600, RY + HDR + 30, 220, 160, f"background:#FFFFFF;border:3px solid {GRAY};border-radius:14px"))
right.append(t(RX + 600, RY + HDR + 90, "파이썬", 30, INK, w=220, align="center"))
right.append(arrow(RX + 580, RY + HDR + 70, RX + 270, RY + HDR + 70, OR, order=3, width=4, head=14))
right.append(t(RX + 330, RY + HDR + 24, "SQL 한 문장", 24, OR, attrs=bi("fade", 3)))
right.append(arrow(RX + 270, RY + HDR + 150, RX + 580, RY + HDR + 150, GR, order=4, width=6, head=16, wipe=True))
right.append(t(RX + 350, RY + HDR + 164, "고른 3줄만", 24, GR, attrs=bi("fade", 4)))
sl = ["SELECT name, fee", "FROM courses", "WHERE fee >= 600000;"]
right.append(code(RX + 50, RY + HDR + 270, 560, sl, size=28, cid="sql"))
right.append(underline(4, RX + 50 + 28, RX + 50 + 28 + int(cw("WHERE fee >= 600000", 28)), int(code_ly(RY + HDR + 270, 2, 28)) + 40, GR))
right.append(t(RX + 630, RY + HDR + 300, "44의 psycopg도<br>이 SQL을 보내요", 24, SUB, w=230))
qslide("sql", 3, "파이썬으로 걸러도 되는데 왜 SQL을 배워요?", left, right,
       "고르기는 데이터가 있는 DB에서 SQL로 하고, 파이썬은 고른 줄만 받아요.", ["36-sql-basics", "44-python-postgres"],
       "SQL은 데이터가 있는 곳에서 바로 고르려고 배워요. 강좌가 100만 줄이면 전부 파이썬으로 받아 와서 for로 거르는 동안 네트워크와 메모리를 다 써요. SQL로 WHERE fee >= 600000을 보내면 DB가 직접 골라서 필요한 줄만 돌려줘요. 44에서 파이썬이 psycopg로 하는 일도 결국 이 SQL 문장을 DB에 보내는 거예요. 그래서 파이썬을 써도 SQL은 알아야 해요.",
       how="100만 줄은 설명을 위한 예예요. courses 표와 600000은 41에서 쓴 수업 데이터예요.")

# Q16 JOIN
hdr = ["회원", "사는 구", "강좌"]
rows = [("김하늘", "마포구", "수영"), ("김하늘", "마포구", "요가"), ("김하늘", "마포구", "테니스")]
left = []
for k, h_ in enumerate(hdr):
    left.append(t(LX + 60 + k * 230, LY + HDR + 20, h_, 26, SUB))
for r, row in enumerate(rows):
    y = LY + HDR + 70 + r * 70
    left.append(div(LX + 50, y - 8, 690, 60, f"background:#FFFFFF;border-radius:10px"))
    for k, v in enumerate(row):
        col = RED if k == 1 and r == 2 else INK
        left.append(t(LX + 60 + k * 230, y, e(v), 28, col, attrs=(' id="oldrow"' if (k == 1 and r == 2) else "")))
left.append(pen_box(1, LX + 280, LY + HDR + 202, 170, 60, RED, 4, 10))
left.append(t(LX + 50, LY + HDR + 300, "이사 가면 세 줄을 다 고쳐야 하고,<br>한 줄을 놓치면 주소가 두 개가 돼요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(t(LX + 50, LY + HDR + 420, "같은 이름과 주소가 줄마다 되풀이돼요", 26, SUB))
right = []
def mini(x, y, title, cols, rows_, c, mid=None):
    o_ = [t(x, y, title, 24, c, mono=True)]
    w = 330 if title == "enrollments" else 230
    o_.append(div(x, y + 40, w, 44 + 40 * len(rows_), f"background:#FFFFFF;border:3px solid {c};border-radius:10px", attrs=(f' id="{mid}"' if mid else "")))
    for k, cc in enumerate(cols):
        o_.append(t(x + 14 + k * (w // len(cols)), y + 48, cc, 20, SUB, mono=True))
    for r, row in enumerate(rows_):
        for k, v in enumerate(row):
            o_.append(t(x + 14 + k * (w // len(cols)), y + 90 + r * 40, e(v), 22, INK))
    return o_
right += mini(RX + 40, RY + HDR + 10, "members", ["id", "구"], [("1", "강남구")], BL, "tm")
right += mini(RX + 40, RY + HDR + 220, "courses", ["id", "name"], [("1", "수영"), ("2", "요가"), ("3", "테니스")], OR, "tc")
right += mini(RX + 470, RY + HDR + 110, "enrollments", ["member_id", "course_id"], [("1", "1"), ("1", "2"), ("1", "3")], GR, "te")
right.append(link(3, RX + 470, RY + HDR + 220, RX + 270, RY + HDR + 110, BL))
right.append(link(3, RX + 470, RY + HDR + 260, RX + 270, RY + HDR + 340, OR))
right.append(t(RX + 40, RY + HDR + 470, "이사하면 members 한 줄만 고치고, 볼 때 JOIN으로 붙여요", 26, INK, w=790, attrs=bi("fade", 4)))
qslide("join", 3, "한 표에 다 넣으면 되지 왜 표를 나누고 JOIN해요?", left, right,
       "같은 정보는 한 표에 한 번만 두고, 필요할 때 JOIN으로 옆에 붙여 봐요.", ["37-sql-constraints", "40-sql-union-join"],
       "표를 나누는 이유는 같은 정보를 한 번만 적으려고예요. 신청 표에 회원 이름과 사는 구까지 다 넣으면 김하늘이 강좌 세 개를 신청할 때 이름과 주소가 세 번 적혀요. 이사하면 세 줄을 다 고쳐야 하고, 한 줄을 놓치면 한 사람에게 주소가 두 개 생겨요. members, courses, enrollments로 나누면 주소는 members에 한 줄만 있어요. 신청 목록을 볼 때는 40의 JOIN으로 번호가 같은 줄끼리 옆에 붙여요.",
       how="표 이름은 38부터 쓰는 sports.sql과 같고, 값은 설명을 위해 줄였어요.")

# Q17 transaction
ll = ["INSERT INTO enrollments ...;", "UPDATE courses SET ... - 1 ...;"]
left = [code(LX + 40, LY + HDR + 20, 600, ll, size=26, cid="txl")]
left.append(t(LX + 660, LY + HDR + 40, "✓ 됨", 26, GR))
left.append(t(LX + 660, LY + HDR + 80, "✗ 오류", 26, RED, attrs=' id="txfail"'))
left.append(shake(1, "txl"))
left.append(t(LX + 40, LY + HDR + 200, "신청은 들어갔는데<br>남은 자리는 그대로예요", 32, RED, w=700, attrs=bi("fade", 1)))
left.append(t(LX + 40, LY + HDR + 330, "psql은 문장마다 바로 저장해서<br>앞 문장만 남아요", 28, SUB, w=700))
rl = ["BEGIN;", "INSERT INTO enrollments ...;", "UPDATE courses SET ... - 1 ...;", "COMMIT;"]
right = [code(RX + 50, RY + HDR + 20, 600, rl, size=26, cid="txr")]
bx, by = RX + 50, RY + HDR + 20
for k in range(4):
    right.append(run(3, bx + 4, int(code_ly(by, k, 26)) - 2, 592, 44))
right.append(run_off(4))
right.append(t(RX + 680, RY + HDR + 40, "묶음 하나", 26, BL))
right.append(t(RX + 50, RY + HDR + 260, "둘 다 되면 COMMIT으로 확정,<br>중간에 오류가 나면 ROLLBACK으로 둘 다 취소", 30, INK, w=790, attrs=bi("fade", 4)))
right.append(t(RX + 50, RY + HDR + 400, "모두 되거나 모두 안 되거나", 34, GR, attrs=bi("fade", 4)))
qslide("transaction", 3, "하나씩 실행하면 되지 왜 트랜잭션으로 묶어요?", left, right,
       "같이 되어야 하는 문장은 BEGIN으로 묶어서, 모두 되거나 모두 안 되게 해요.", ["43-sql-transaction", "42-sql-insert-select"],
       "트랜잭션은 반쯤만 된 상태를 막으려고 써요. 수강 신청은 신청 표에 한 줄 넣기와 강좌의 남은 자리 하나 줄이기, 두 문장이 같이 되어야 해요. psql은 문장마다 바로 저장해서 두 번째 문장이 오류로 멈추면 신청만 들어가고 자리는 그대로 남아요. BEGIN으로 묶어 두면 둘 다 됐을 때 COMMIT으로 확정하고, 중간에 오류가 나면 ROLLBACK으로 둘 다 처음으로 돌려요.",
       how="SQL 문장은 43의 수강 신청 예제를 줄여 적었어요.")


# ============================== part 4: 웹 ==============================
# Q18 html css js
left = [div(LX + 40, LY + HDR + 20, 710, 420, f"background:#FFFFFF;border:3px solid {GRAY};border-radius:14px")]
left.append(div(LX + 40, LY + HDR + 20, 710, 50, f"background:#EDEBE5;border-radius:12px 12px 0 0"))
left.append(t(LX + 70, LY + HDR + 30, "127.0.0.1:3000", 20, SUB, mono=True))
left.append(p(f"position:absolute;left:{LX + 70}px;top:{LY + HDR + 96}px;font-family:'Times New Roman',serif;font-size:36px;font-weight:700;color:#000", "우리 카페"))
left.append(p(f"position:absolute;left:{LX + 70}px;top:{LY + HDR + 160}px;font-family:'Times New Roman',serif;font-size:24px;line-height:1.6;color:#000", "아메리카노 4500원<br>라떼 5000원"))
left.append(p(f"position:absolute;left:{LX + 70}px;top:{LY + HDR + 270}px;padding:4px 12px;border:2px solid #767676;border-radius:3px;background:#EFEFEF;font-size:22px;color:#000", "담기", ' id="dumbbtn"'))
left.append(cursor(1, target="dumbbtn"))
left.append(t(LX + 230, LY + HDR + 270, "눌러도 그대로", 26, RED, attrs=bi("fade", 1)))
left.append(t(LX + 40, LY + HDR + 470, "HTML만 있으면 글자는 있지만 꾸밈도 동작도 없어요", 26, SUB))
right = []
lay = [("HTML", "무엇이 있나", "제목, 메뉴, 버튼", WEB), ("CSS", "어떻게 보이나", "글자 크기, 색, 여백", "#3F5873"), ("JS", "누르면 무엇을 하나", "담기를 누르면 수량 +1", "#A67C00")]
right.append(f'<div{STAGGER(3, 160)} style="position:absolute;left:{RX + 50}px;top:{RY + HDR + 20}px;width:770px;height:460px;display:flex;flex-direction:column;gap:24px">'
             + "".join(f'<div style="height:136px;box-sizing:border-box;border-left:10px solid {c};background:{tint(c, 0.07)};border-radius:0 14px 14px 0;padding:22px 30px;display:flex;flex-direction:row;align-items:center;gap:34px">'
                       f'<p style="width:120px;font-family:{MONO};font-size:40px;font-weight:700;color:{c}">{nm}</p>'
                       f'<div><p style="font-size:32px;font-weight:700;color:{INK}">{e(a)}</p><p style="margin-top:6px;font-size:24px;color:{SUB}">{e(b)}</p></div></div>'
                       for nm, a, b, c in lay) + '</div>')
qslide("three", 4, "왜 HTML, CSS, JS 셋을 따로 배워요?", left, right,
       "HTML은 무엇이 있는지, CSS는 어떻게 보이는지, JS는 누르면 무엇을 할지 맡아요.", ["54-html-basics", "60-css-basics", "75-js-events"],
       "셋은 맡은 일이 달라서 따로 배워요. HTML만으로 만든 페이지는 제목과 메뉴는 있지만 브라우저 기본 글꼴 그대로이고, 버튼을 눌러도 아무 일도 없어요. 모양을 맡는 것이 CSS(60), 누르고 칠 때 동작을 맡는 것이 JS예요. 사람으로 치면 HTML은 뼈대, CSS는 옷, JS는 움직임이에요. 하나만 바꿔도 나머지는 그대로라서 고치기 쉬워요.",
       how="왼쪽 화면은 CSS 없이 브라우저 기본 모양을 흉내 내 그린 그림이에요.", first=True)

# Q19 css file
left = []
for k, nm in enumerate(["index.html", "about.html", "contact.html"]):
    y = LY + HDR + 20 + k * 150
    left.append(t(LX + 40, y, nm, 22, SUB, mono=True))
    left.append(code(LX + 40, y + 34, 560, ['<h1 style="color: #2459c9">'], size=22, raw={0: f'&lt;h1 style="color: <span style="color:{BL};font-weight:700">#2459c9</span>"&gt;'}))
left.append(t(LX + 630, LY + HDR + 60, "색을 바꾸면<br>파일마다<br>태그마다<br>고쳐요", 26, RED, w=150, attrs=bi("fade", 1)))
for k in range(3):
    hx = LX + 40 + 26 + int(cw('<h1 style="color: ', 22))
    left.append(pen_box(1, hx - 1, int(code_ly(LY + HDR + 54 + k * 150, 0, 22)) - 6, int(cw("#2459c9", 22)) + 14, 46, RED, 4, 8))
right = []
for k, nm in enumerate(["index.html", "about.html", "contact.html"]):
    right.append(doc(RX + 40, RY + HDR + 20 + k * 140, nm, WEB, w=270, h=110, lines=1, size=22, did=f"pg{k}"))
right.append(code(RX + 480, RY + HDR + 150, 350, ["h1 {", "  color: #2459c9;", "}"], size=24, cid="css"))
right.append(t(RX + 480, RY + HDR + 110, "style.css 하나", 24, "#3F5873"))
for k in range(3):
    right.append(link(3, RX + 310, RY + HDR + 75 + k * 140, RX + 480, RY + HDR + 210, "#3F5873"))
right.append(t(RX + 40, RY + HDR + 460, '<link rel="stylesheet" href="style.css" />', 22, SUB, mono=True, attrs=bi("fade", 4)))
right.append(t(RX + 480, RY + HDR + 330, "여기 한 줄만<br>고치면 세 쪽이<br>다 바뀌어요", 26, GR, w=340, attrs=bi("fade", 4)))
qslide("css-file", 4, "style 속성으로 되는데 왜 CSS 파일을 따로 둬요?", left, right,
       "모양은 style.css 한 파일에 모아 두고, 페이지마다 link 한 줄로 같이 써요.", ["60-css-basics", "61-css-box-model"],
       "CSS 파일을 따로 두면 모양을 한 곳에서 고쳐요. 태그마다 style 속성으로 색을 적으면 제목 색 하나 바꿀 때 index, about, contact 세 파일의 모든 h1을 찾아 고쳐야 해요. style.css에 h1 { color: ... }를 한 번 적고, 페이지마다 head에 link 한 줄을 넣으면 세 페이지가 같은 규칙을 써요. 색을 바꿀 때는 style.css 한 줄만 고쳐요.")

# Q20 js file split (74's opening scene)
left = []
for k, (nm, pr, c) in enumerate([("index.html", "5500", RED), ("menu.html", "5000", INK)]):
    y = LY + HDR + 20 + k * 220
    left.append(t(LX + 40, y, nm, 22, SUB, mono=True))
    raw = {1: f'&#160;&#160;<span style="color:#795E26">price</span>: <span{MARK(1) if k == 0 else ""} style="color:{"#098658" if k else RED};font-weight:700{";background:" + tint(RED, 0.15) if k == 0 else ""}">{pr}</span>,'}
    left.append(code(LX + 40, y + 34, 470, ["<script>", f"  price: {pr},", "</script>"], size=22, raw=raw))
left.append(t(LX + 540, LY + HDR + 70, "한쪽만<br>고쳤어요", 28, RED, w=230, attrs=bi("fade", 1)))
left.append(t(LX + 540, LY + HDR + 290, "같은 메뉴가<br>페이지마다<br>값이 달라요", 28, RED, w=230, attrs=bi("fade", 1)))
right = []
for k, nm in enumerate(["index.html", "menu.html"]):
    right.append(t(RX + 40, RY + HDR + 20 + k * 200, nm, 22, SUB, mono=True))
    right.append(code(RX + 40, RY + HDR + 54 + k * 200, 470, ['<script src="main.js"></script>'], size=20))
right.append(doc(RX + 560, RY + HDR + 120, "main.js", "#A67C00", w=260, h=150, lines=3, did="mainjs"))
for k in range(2):
    right.append(link(3, RX + 460, RY + HDR + 90 + k * 200, RX + 560, RY + HDR + 195, "#A67C00"))
right.append(t(RX + 40, RY + HDR + 430, "화면(HTML)과 동작(JS)을 따로 고치고,<br>여러 페이지가 한 파일을 같이 써요", 30, INK, w=790, attrs=bi("fade", 4)))
qslide("js-file", 4, "HTML 하나에 다 쓰면 되지 왜 JS 파일을 나눠요?", left, right,
       "동작은 main.js 한 파일에 두고, 페이지마다 script src로 불러서 같이 써요.", ["74-js-dom", "56-html-links-images"],
       "JS를 파일로 나누면 고칠 곳이 하나가 돼요. 카페 페이지 두 개에 같은 메뉴 코드를 script 태그로 복사해 두면, 라떼 가격을 한쪽만 고쳤을 때 두 페이지 가격이 달라져요. 오류는 안 나서 손님이 보고 알려 줄 때까지 몰라요. 코드를 main.js에 두고 두 페이지에서 script src=\"main.js\"로 부르면, main.js 한 곳만 고치면 돼요. HTML은 화면, JS는 동작만 맡아서 파일을 열었을 때 찾기도 쉬워요. 74의 첫 장과 같은 장면이에요.")

# Q21 node
left = []
steps = ["index.html 만들기", "script 태그 넣기", "Live Preview 켜기", "브라우저 열기", "F12로 Console 열기"]
for k, s in enumerate(steps):
    left.append(t(LX + 50, LY + HDR + 20 + k * 74, f"{k + 1}", 28, GRAY, weight=900))
    left.append(t(LX + 100, LY + HDR + 20 + k * 74, e(s), 28, INK))
left.append(t(LX + 50, LY + HDR + 420, "console.log 한 줄을 보려고<br>다섯 단계를 거쳐요", 28, RED, w=700, attrs=bi("fade", 1)))
left.append(pen_box(1, LX + 36, LY + HDR + 8, 420, 372, RED, 4, 14))
right = [term(RX + 40, RY + HDR + 20, 560, [("$", "node main.js"), ("o", "아메리카노 4500")], size=30, tid="nodet")]
right.append(t(RX + 630, RY + HDR + 50, "저장하고<br>한 줄 치면 끝", 28, GR, w=210))
right.append(t(RX + 40, RY + HDR + 230, "값, 조건, 반복, 함수는 터미널에서 바로 확인해요", 28, INK, w=790, attrs=bi("fade", 3)))
right.append(t(RX + 40, RY + HDR + 320, "화면을 바꾸는 DOM은 브라우저에만 있어요", 28, SUB, attrs=bi("fade", 4)))
right.append(chip(RX + 40, RY + HDR + 376, "ReferenceError: document is not defined", RED, 24, attrs=bi("fade", 4), cid="docerr"))
right.append(t(RX + 40, RY + HDR + 450, "그래서 74부터는 브라우저에서 돌려요", 28, INK, attrs=bi("fade", 4)))
qslide("node", 4, "브라우저 언어인데 왜 Node로 터미널에서 돌려요?", left, right,
       "값과 문법은 node main.js로 바로 확인하고, 화면을 바꾸는 DOM부터 브라우저에서 돌려요.", ["66-js-values", "74-js-dom"],
       "Node.js로 돌리면 문법 연습이 빨라져요. 브라우저에서 console.log 한 줄을 보려면 HTML 파일, script 태그, Live Preview, 브라우저, F12 Console까지 다섯 단계를 거쳐요. Node.js를 깔면 main.js를 저장하고 node main.js 한 줄로 결과가 터미널에 나와요. 66부터 78까지 배운 값, 조건, 반복, 함수, 배열, JSON은 브라우저든 Node든 똑같이 돌아요. 화면을 바꾸는 document는 브라우저에만 있어서, 같은 줄을 node로 돌리면 document is not defined가 나요. 그래서 DOM과 이벤트(74, 75)만 브라우저에서 해요.",
       how="node main.js 출력은 66의 첫 예제 모양이고, document is not defined는 74에서 Node.js v22.23.5로 실제로 실행한 결과예요.")

# Q22 JSON
left = [code(LX + 40, LY + HDR + 20, 700, ['const cart = { name: "라떼", qty: 2 };', 'fs.writeFileSync("cart.json", "" + cart);'], size=22)]
left.append(t(LX + 40, LY + HDR + 150, "cart.json 안", 24, SUB))
left.append(chip(LX + 40, LY + HDR + 220, "[object Object]", RED, 34, cid="objobj"))
left.append(ring(1, LX + 40, LY + HDR + 220, 330, 62))
left.append(t(LX + 40, LY + HDR + 330, "파일과 서버는 글자만 받아요.<br>객체를 그냥 글자로 바꾸면 내용이 사라져요", 28, RED, w=720, attrs=bi("fade", 1)))
right = [div(RX + 40, RY + HDR + 30, 230, 110, f"background:{tint(BL, 0.1)};border:3px solid {BL};border-radius:14px")]
right.append(t(RX + 40, RY + HDR + 50, "객체", 26, BL, w=230, align="center"))
right.append(t(RX + 40, RY + HDR + 90, "cart", 24, BL, w=230, align="center", mono=True))
right.append(div(RX + 40, RY + HDR + 250, 790, 72, f"background:#FFF1E2;border:3px solid {OR};border-radius:12px"))
right.append(t(RX + 66, RY + HDR + 266, '{"name":"라떼","qty":2}', 28, OR, mono=True))
right.append(t(RX + 520, RY + HDR + 270, "JSON 글자", 24, OR))
right.append(svgpath(f"M{RX + 155},{RY + HDR + 150} L{RX + 155},{RY + HDR + 240}", OR, order=3, pid="jpath"))
right.append(dot(RX + 155, RY + HDR + 240, OR, 11, attrs=PATH(3, "jpath")))
right.append(t(RX + 180, RY + HDR + 172, "JSON.stringify", 24, OR, mono=True, attrs=bi("fade", 3)))
right.append(t(RX + 40, RY + HDR + 350, "파일에 저장하고 다시 읽을 때", 26, SUB, attrs=bi("fade", 4)))
right.append(t(RX + 40, RY + HDR + 396, f"<span style=\"font-family:{MONO};color:{BL};font-weight:700\">JSON.parse</span>로 객체를 되살려요", 26, INK, w=760, attrs=bi("fade", 4)))
right.append(t(RX + 40, RY + HDR + 460, "서버, 설정 파일, 다른 언어도 이 글자를 읽어요", 26, INK, attrs=bi("fade", 4)))
qslide("json", 4, "객체를 그대로 저장하면 되지 왜 JSON으로 바꿔요?", left, right,
       "파일과 서버는 글자만 받으니, 객체를 JSON 글자로 바꿔 보내고 받은 쪽에서 되살려요.", ["72-js-json", "70-js-arrays-objects"],
       "JSON은 객체를 내용 그대로 글자로 옮기는 약속이에요. 파일, 서버, 다른 프로그램은 글자만 주고받아요. 객체를 그냥 글자에 붙이면 [object Object]가 되어 이름과 수량이 사라져요. JSON.stringify는 객체를 {\"name\":\"라떼\",\"qty\":2} 같은 글자로 바꾸고, 다시 읽을 때 JSON.parse로 객체를 되살려요. 파이썬, 서버, VS Code 설정 파일도 같은 JSON 글자를 읽어요.",
       how="[object Object]는 72에서 실제로 본 결과이고, JSON 글자는 이 객체를 Node.js로 stringify한 결과예요.")

# Q23 try catch
ll = ['if (fs.existsSync("config.json")) {', '  const text = fs.readFileSync(...);', "  const config = JSON.parse(text);", "}", 'console.log("주문 받기 시작");']
left = [code(LX + 30, LY + HDR + 20, 730, ll, size=22, cid="tl")]
for k, c in [(0, GR), (1, GR), (2, RED)]:
    left.append(div(LX + 34, int(code_ly(LY + HDR + 20, k, 22)) - 1, 8, 32, f"background:{c};border-radius:4px", attrs=bi("fade", 1) + DELAY(k * 200)))
left.append(div(LX + 30, int(code_ly(LY + HDR + 20, 4, 22)) - 4, 730, 40, f"background:{tint(GRAY, 0.25)};border-radius:6px", attrs=bi("fade", 1) + DELAY(600)))
left.append(chip(LX + 30, LY + HDR + 270, "SyntaxError: Expected double-quoted property name", RED, 20))
left.append(t(LX + 30, LY + HDR + 340, "파일은 있었지만 안의 JSON이 깨져서<br>프로그램이 통째로 멈추고 아래 줄은 안 돌아요", 26, RED, w=730, attrs=bi("fade", 1)))
left.append(t(LX + 30, LY + HDR + 450, "if는 파일이 있는지만 물을 수 있어요", 26, SUB))
rl = ["try {", "  const config = JSON.parse(text);", "} catch (error) {", "  console.log(\"기본 설정으로 시작\");", "}", 'console.log("주문 받기 시작");']
raw = {0: f'<span style="color:{BL};font-weight:700">try</span> {{', 2: f'}} <span style="color:{OR};font-weight:700">catch</span> (error) {{'}
right = [code(RX + 40, RY + HDR + 20, 640, rl, size=24, raw=raw, cid="tr")]
for k in (1, 3, 5):
    right.append(run(3, RX + 44, int(code_ly(RY + HDR + 20, k, 24)) - 2, 632, 40))
right.append(run_off(4))
right.append(t(RX + 700, RY + HDR + 60, "깨져도<br>다른 길로", 26, OR, w=150))
right.append(t(RX + 40, RY + HDR + 350, "미리 물을 수 있으면 if,<br>해 봐야 알면 try", 32, INK, w=790, attrs=bi("fade", 4)))
right.append(t(RX + 40, RY + HDR + 460, "멈추지 않고 아래 줄까지 이어서 돌아요", 26, GR, attrs=bi("fade", 4)))
qslide("try-catch", 4, "if로 막으면 되는데 왜 try catch를 써요?", left, right,
       "미리 물어볼 수 있는 건 if로 막고, 해 봐야 아는 건 try로 감싸서 실패하면 catch로 보내요.", ["76-js-try-catch", "72-js-json"],
       "try는 해 보기 전에는 모르는 실패를 받으려고 써요. fs.existsSync로 파일이 있는지는 if로 미리 물을 수 있어요. 그런데 파일 안의 JSON에 쉼표가 하나 남아 깨졌는지는 JSON.parse를 해 봐야 알아요. 깨진 채로 parse하면 SyntaxError로 프로그램이 통째로 멈추고 아래 줄은 하나도 안 돌아요. try로 감싸면 실패했을 때 catch로 가서 기본 설정으로 시작하고, 아래 줄까지 이어서 돌아요.",
       how="SyntaxError 줄은 76에서 Node.js v22.23.5로 실제로 실행한 결과의 앞부분이에요.")

# Q24 async
left = []
cust = ["손님 1", "손님 2", "손님 3"]
for k, c in enumerate(cust):
    y = LY + HDR + 40 + k * 110
    left.append(t(LX + 40, y + 6, c, 26, INK))
    x0 = LX + 170 + k * 190
    left.append(div(LX + 170, y, x0 - (LX + 170), 44, f"background:{tint(GRAY, 0.3)};border-radius:8px") if k else "")
    left.append(div(x0, y, 190, 44, f"background:{OR};border-radius:8px", attrs=WIPE(1) + DELAY(k * 300)))
left.append(t(LX + 170, LY + HDR + 360, "회색 = 앞 손님 커피를 기다리는 시간", 24, SUB))
left.append(t(LX + 40, LY + HDR + 420, "커피 한 잔을 만드는 동안<br>계산대 전체가 멈춰요", 28, RED, w=720, attrs=bi("fade", 1)))
right = []
for k, c in enumerate(cust):
    y = RY + HDR + 40 + k * 110
    right.append(t(RX + 40, y + 6, c, 26, INK))
    right.append(div(RX + 170 + k * 40, y, 40, 44, f"background:{BL};border-radius:8px", attrs=bi("rise", 3) + DELAY(k * 150)))
    right.append(div(RX + 210 + k * 40, y, 190, 44, f"background:{tint(OR, 0.55)};border-radius:8px", attrs=WIPE(3) + DELAY(200 + k * 150)))
    right.append(dot(RX + 420 + k * 40, y + 22, TEAL, 14, attrs=bi("rise", 4) + DELAY(k * 150)))
right.append(t(RX + 170, RY + HDR + 360, "파랑 = 주문 받기, 주황 = 만드는 중, 점 = 진동벨", 22, SUB))
right.append(t(RX + 560, RY + HDR + 60, "진동벨을 주고<br>다음 손님을<br>받아요", 28, INK, w=280))
right.append(t(RX + 40, RY + HDR + 420, "기다리는 일은 맡겨 두고 다음 일을 해요.<br>끝나면 Promise가 알려 줘요", 28, GR, w=790, attrs=bi("fade", 4)))
qslide("async", 4, "위에서부터 차례로 돌면 되는데 왜 비동기가 필요해요?", left, right,
       "기다리는 일은 맡겨 두고 다음 줄을 먼저 하고, 끝나면 Promise(진동벨)로 결과를 받아요.", ["78-js-async", "69-js-functions"],
       "비동기는 기다리는 동안 다른 일을 하려고 써요. 코드가 위에서부터 한 줄씩만 돌면 커피 한 잔에 3분이 걸릴 때 그동안 계산대 전체가 멈춰서 뒤 손님은 주문도 못 해요. 카페는 주문을 받고 진동벨을 준 뒤 바로 다음 손님을 받아요. JS도 setTimeout이나 파일, 서버 응답처럼 기다리는 일은 맡겨 두고 아래 줄을 먼저 실행해요. 결과는 78의 Promise와 await로 받아요.")


# ============================== index (lookup) ==============================
page = {sid: i + 1 for i, sid in enumerate(ORDER + ["index"])}
QS = [("1 터미널과 Git", BL, [("terminal", "터미널"), ("git", "Git"), ("add-commit", "add와 commit"), ("github", "Git과 GitHub"), ("branch", "브랜치"), ("conflict", "충돌")]),
      ("2 파이썬과 머신러닝", GR, [("uv", "uv와 가상환경"), ("function", "함수"), ("class", "클래스"), ("import", "파일 나누기"), ("pandas", "NumPy, pandas"), ("split", "데이터 나누기")]),
      ("3 Docker와 DB", PUR, [("docker", "Docker"), ("database", "데이터베이스"), ("sql", "SQL"), ("join", "표 나누기, JOIN"), ("transaction", "트랜잭션")]),
      ("4 웹", WEB, [("three", "HTML, CSS, JS"), ("css-file", "CSS 파일"), ("js-file", "JS 파일"), ("node", "Node로 돌리기"), ("json", "JSON"), ("try-catch", "try catch"), ("async", "비동기")])]
o = [sec("index")]
o.append(f'<h2 style="position:absolute;left:{L}px;top:80px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">질문 찾아보기</h2>')
for i, (h_, c, items) in enumerate(QS):
    x = L + i * 440
    o.append(t(x, 220, e(h_), 30, c, attrs=bi("rise", 1) + DELAY(i * 100)))
    o.append(div(x, 268, 400, 4, f"background:{c};border-radius:2px", attrs=bi("rise", 1) + DELAY(i * 100)))
    for j, (sid, lab_) in enumerate(items):
        y = 296 + j * 78
        o.append(f'<div{bi("rise", 1)}{DELAY(i * 100 + j * 40)} style="position:absolute;left:{x}px;top:{y}px;width:400px;height:68px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
                 + p(f"flex:1;font-size:30px;font-weight:700;color:{INK};white-space:nowrap", e(lab_)) + p(f"font-size:26px;color:{GRAY};white-space:nowrap", f"{page[sid]}쪽") + '</div>')
o.append(p(f"position:absolute;left:{L}px;top:900px;width:1728px;font-size:32px;font-weight:700;line-height:1.4;color:{INK}",
           "새로 생긴 '왜?'는 강사에게 알려 주세요. 이 덱에 한 장씩 더해요.", ' id="caption"' + bi("rise", 2)))
W("index", o, "궁금한 질문을 찾아 그 쪽으로 가요. 쪽 번호를 숫자로 치고 Enter를 누르면 바로 그 장으로 가요. 수업에서 새로 생긴 '왜?' 질문은 강사에게 알려 주세요. 같은 모양으로 한 장씩 더해서 이 덱이 계속 늘어나요.", ("end", "찾아보기"))

# ============================== toc ==============================
tt = [f'<section id="toc" data-transition="fade" style="background:{BG};color:{INK};font-family:{SANS};word-break:keep-all;padding:96px;display:flex;flex-direction:column">',
      f'<h2 style="position:absolute;left:{L}px;top:80px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">차례</h2>']
desc = ["터미널, Git, add와 commit, GitHub, 브랜치, 충돌", "uv, 함수, 클래스, import, pandas, 데이터 나누기", "Docker, 데이터베이스, SQL, JOIN, 트랜잭션", "HTML·CSS·JS, CSS 파일, JS 파일, Node, JSON, try, 비동기"]
for i, ((h_, c, ic), (_, _, items)) in enumerate(zip(PARTS, QS), 1):
    y = 230 + (i - 1) * 160
    tt.append(div(L, y, 1728, 2, f"background:{LINE}"))
    tt.append(t(L, y + 30, str(i), 72, c, weight=900))
    tt.append(t(L + 130, y + 30, e(h_), 40, INK))
    tt.append(t(L + 130, y + 92, e(desc[i - 1]), 28, SUB))
    tt.append(t(L + 1428, y + 50, f"{page[items[0][0]]}–{page[items[-1][0]]}쪽", 32, GRAY, w=300, align="right"))
tt.append(div(L, 230 + 4 * 160, 1728, 2, f"background:{LINE}"))
tt.append(t(L, 920, f"{page['intro']}쪽은 이 덱을 읽는 법, {page['index']}쪽은 질문 찾아보기예요. 순서대로 볼 필요 없이 궁금한 질문만 골라 봐요.", 28, SUB))
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(tt) + f"\n<aside>{e('질문을 수업 순서대로 네 묶음으로 나눴어요. 1은 터미널과 Git, 2는 파이썬과 머신러닝, 3은 Docker와 데이터베이스, 4는 HTML부터 JS까지 웹이에요. 순서대로 볼 필요는 없어요. 지금 배우는 챕터에 맞는 묶음부터 봐요.')}</aside>\n</section>\n")

deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T09:00:00Z"}, "lists": "css", "title": "왜 이렇게 하나요?", "order": ORDER + ["index"] if "index" not in ORDER else ORDER,
        "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(deck["order"]), "slides,", QN[0], "questions")
