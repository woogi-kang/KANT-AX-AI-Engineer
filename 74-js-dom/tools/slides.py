# Slides of the DOM deck (74). Run through gen.py, which defines the helpers.

# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 74</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">DOM으로<br>화면 바꾸기</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">JS가 HTML 태그를 찾아 글자와 모양을 바꾸고<br>새 태그를 만들어 붙여요</p>']
# a small tree: ul with three li, a fourth li flies in
TX, TY = 1180, 250
cov.append(p(f"position:absolute;left:{TX}px;top:{TY}px;padding:14px 30px;border-radius:14px;background:#2B3242;border:3px solid #5B82D6;font-family:{MONO};font-size:32px;font-weight:700;color:#8FB4F5", "ul#menu", rise(2)))
for k, t in enumerate(["아메리카노 4500원", "라떼 5000원", "모카 5500원", "녹차 4800원"]):
    y = TY + 130 + k * 104
    new = k == 3
    cov.append(f'<svg{rise(2) if not new else fade(3)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px"><path d="M{TX + 60},{TY + 74} L{TX + 60},{y + 36} L{TX + 120},{y + 36}" fill="none" stroke="#5B82D6" stroke-width="3"/></svg>')
    cov.append(p(f"position:absolute;left:{TX + 120}px;top:{y}px;width:470px;padding:12px 26px;box-sizing:border-box;border-radius:12px;background:{'#1F3D2C' if new else '#2B3242'};border:3px solid {'#3FB37A' if new else '#5B82D6'};font-family:{MONO};font-size:28px;font-weight:700;color:#F6F5F1;white-space:nowrap",
                 "li&#160;&#160;" + e(t), (fly(3, "cov-new") if new else rise(2) + DELAY(k * 80)), ))
cov.append(p(f"position:absolute;left:{TX + 120}px;top:{TY + 130 + 3 * 104 + 120}px;font-family:{MONO};font-size:26px;color:#3FB37A", "menuList.append(li)", ' id="cov-new"' + fade(3)))
W("cover", cov, "오늘은 JS로 웹 페이지의 화면을 바꿔요. 66부터 72까지는 node main.js로 터미널에 값을 찍었어요. 오늘부터는 브라우저에서 HTML과 같이 돌려서, HTML 태그를 찾아 글자와 모양을 바꾸고 새 태그를 만들어 붙여요. 오른쪽 그림처럼 메뉴판 목록에 새 메뉴 한 줄을 JS로 붙이는 데까지 가요. 이 덱은 수업 내용을 복습하도록 정리했어요.")
ORDER.append("toc")

# =====================================================================================================================
# Part 1: why a separate file, why the browser
# =====================================================================================================================
P1 = "1. 브라우저에서 JS 돌리기"
o = [sec("why")] + head(P1, "코드를 HTML 안에 넣으면 페이지마다 따로 고쳐야 해요")
ew = ed("inline", "index.html", 96, 188, 860, fs=19, raw_html=mixed("inline", "index.html"))
o.append(ew.html())
s0, s1 = find_line("inline", "index.html", "<script>"), find_line("inline", "index.html", "</script>")
o.append(tint(1, ew.left + ew.gut - 8, ew.ly(s0 + 1), ew.w - ew.gut, (s1 - s0 - 1) * ew.fs * ew.lh, OR, 0.16))
o.append(tag(ew.left + 520, ew.cy(s0 + 4) - 18, f"HTML 안의 JS {s1 - s0 - 1}줄", OR, 1, 24, lead=False))
pl = find_line("inline", "index.html", "라떼")
o.append(ew.ringw(2, pl, lines_of("inline", "index.html")[pl][:lines_of("inline", "index.html")[pl].index("5500")], "5500", GR))
BX, BW = 1110, 520
bi = Browser(BX, 222, BW, shot("inline", "index.html"), "127.0.0.1:3000/index.html", attrs=rise(1))
bm = Browser(BX, 222 + bi.h + 80, BW, shot("inline", "menu.html"), "127.0.0.1:3000/menu.html", h_css=bi.h_css, attrs=rise(1))
o.append(sat_label(BX, 186, "index.html (가격을 고친 파일)", GR, rise(1)))
o.append(sat_label(BX, bm.top - 36, "menu.html (같은 코드를 복사해 둔 파일)", RED, rise(1)))
o.append(bi.html())
o.append(bm.html())
li_i = by_tag(dom("inline", "index.html"), "li", 1)
li_m = by_tag(dom("inline", "menu.html"), "li", 1)
o.append(box(2, *bi.rect(li_i["trect"], 6), GR, 4, 8))
o.append(box(3, *bm.rect(li_m["trect"], 6), RED, 4, 8))
o.append(tag(bm.left, bm.top + bm.h + 36, "menu.html은 아직 5000원이에요", RED, 3, 28, lead=False))
o.append(tag(bm.left, bm.top + bm.h + 82, "페이지가 열 개면 열 군데를 고쳐요", INK, 4, 28, lead=False))
W("why", o, "수업에서 받은 질문부터 풀어요. HTML과 JS를 왜 파일로 나누냐는 질문이에요. 왼쪽은 우리 카페 첫 페이지 index.html이에요. 메뉴판을 그리는 JS가 script 태그 안에 들어 있어요. 이 코드가 무슨 뜻인지는 오늘 하나씩 배워요. 지금은 자리만 봐요. 메뉴 안내 페이지 menu.html에도 같은 메뉴판이 필요해서 이 코드를 그대로 복사해 두었어요. 라떼 값이 5500원으로 올라서 index.html을 고쳤어요. 그런데 menu.html은 깜빡했어요. 두 페이지가 서로 다른 값을 보여 줘요. 페이지가 열 개면 열 군데를 고쳐야 하고, 한 곳만 빠뜨려도 이렇게 어긋나요. 파일 안에 태그와 코드가 섞여서 찾기도 어려워요." + SHOT + PRET, ("p1", "브라우저에서 JS 돌리기"))

# split into main.js
o = [sec("split")] + head(P1, "코드를 main.js로 빼면 한 곳만 고치면 돼요")
em = ed("split", "main.js", 96, 200, 820, fs=24)
o.append(em.html())
pl = find_line("split", "main.js", "라떼")
o.append(em.ringw(2, pl, lines_of("split", "main.js")[pl][:lines_of("split", "main.js")[pl].index("5500")], "5500", GR))
o.append(tag(96, em.top + em.h + 40, "60에서 CSS를 style.css로 뺀 것과 같아요", CSSC, 3, 28, lead=False))
CX0, CW, BX2, BW2 = 990, 400, 1414, 410
for k, (pg, label) in enumerate([("index.html", "index.html"), ("menu.html", "menu.html")]):
    y0 = 236 + k * 340
    a = find_line("split", pg, "<h1>")
    eh = ed("split", pg, CX0, y0, CW, fs=17, a=a, b=a + 3, dedent=4, attrs=rise(1))
    o.append(sat_label(CX0, y0 - 38, label, WEB, rise(1)))
    o.append(eh.html())
    sl = 2
    o.append(tint(1, eh.left + eh.gut - 8, eh.ly(sl), eh.w - eh.gut, eh.fs * eh.lh, JSC, 0.22))
    o.append(arrow(em.left + em.w + 10, em.top + 120 + k * (em.h - 240), CX0 - 12, eh.cy(sl), JSC, 1, 4, dash=True))
    b_ = Browser(BX2, y0, BW2, shot("split", pg), "127.0.0.1:3000/" + pg, attrs=rise(2))
    o.append(b_.html())
    li = by_tag(dom("split", pg), "li", 1)
    o.append(box(2, *b_.rect(li["trect"], 5), GR, 4, 8))
o.append(tag(CX0, 900, "두 페이지가 같은 main.js를 읽어서 둘 다 5500원이에요", GR, 2, 28, lead=False, w=820))
o.append(why("main.js로 나누면 화면(HTML)과 동작(JS)을 따로 고치고, 여러 페이지가 한 파일을 같이 써요.", 3))
W("split", o, "그래서 코드를 main.js라는 파일로 따로 빼요. 두 페이지는 script 태그에 src=\"main.js\"만 적어요. 56의 img src처럼 파일 이름으로 가져오는 거예요. 이제 라떼 값은 main.js 한 곳에서 고치면 돼요. 두 페이지가 같은 파일을 읽으니 둘 다 5500원으로 바뀌어요. 60에서 모양을 style.css로 따로 뺀 것과 같은 이유예요. HTML은 뼈대, CSS는 모양, JS는 동작을 맡고, 각자 자기 파일에서 고쳐요." + SHOT + PRET)

# node: document is not defined
o = [sec("node")] + head(P1, "이 코드를 node로 돌리면 document가 없다고 나와요")
en = Ed(96, 196, 1100, files("small")["main.js"].rstrip("\n").split("\n"), fs=26, folder="js-web")
o.append(en.html())
err = RES["nodeRun"]["stderr"].rstrip("\n").split("\n")
shown = err[:6] + ["\x1b[90m    … Node 안쪽 기록 7줄\x1b[39m", "", err[-1]]
th, thtml = term(96, en.top + en.h + 30, 1100, shown, 22)
o.append(thtml)
TT = en.top + en.h + 30
ly = TT + 46 + 12 + 33 * 5
o.append(underline(1, 96 + 24 + tw("ReferenceError: ", 22), 96 + 24 + tw("ReferenceError: document is not defined", 22), ly + 30, RED, 5))
KX = 1270
for k, (title, c, ic, lines_) in enumerate([("Node.js", GRAY, "Code", ["터미널에서 돌아요", "화면이 없어요", "document도 없어요"]),
                                              ("브라우저", DOMC, "Globe", ["HTML을 읽어 화면을 그려요", "그 화면을 document로 줘요", "JS가 document를 바꿔요"])]):
    y = 200 + k * 380
    o.append(f'<div{rise(2 + k)} style="position:absolute;left:{KX}px;top:{y}px;width:554px;height:340px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:3px solid {c};padding:28px 34px">'
             + f'<div style="display:flex;flex-direction:row;align-items:center;gap:18px"><x-icon name="{ic}" style="width:44px;height:44px;color:{c}"></x-icon>'
             + p(f"font-size:36px;font-weight:900;color:{c}", title) + '</div>'
             + "".join(p(f"margin-top:22px;font-size:28px;line-height:1.35;color:{INK};word-break:keep-all", e(t)) for t in lines_) + '</div>')
o.append(caption("그래서 오늘부터는 node 대신 브라우저에서 main.js를 돌려요.", 960, 4))
W("node", o, "같은 줄을 지금까지처럼 node main.js로 돌려 봐요. ReferenceError: document is not defined가 나와요. document라는 이름이 없다는 뜻이에요. document는 브라우저가 HTML을 읽고 만들어 주는 페이지예요. Node.js는 터미널에서 도는 프로그램이라 그릴 화면도, 읽을 HTML도 없어요. 그래서 document도 없어요. 66부터 72까지 배운 변수, if, for, 배열, 객체는 Node와 브라우저 어디서나 똑같이 돌아요. 화면을 바꾸는 document만 브라우저에 있어요. 그래서 오늘부터는 main.js를 HTML에 붙여 브라우저에서 돌려요." + " 터미널 줄은 /Users/haneul/js-web에서 node main.js(Node.js v22.23.5)로 실제로 실행한 출력이고, 회색 at 줄 일곱 개는 한 줄로 줄였어요." + PRET)

# big picture
o = [sec("big")] + head(P1, "브라우저가 HTML로 DOM을 만들고, JS는 그 DOM을 바꿔요")
# three files
FY = 250
for k, (f, c, role) in enumerate([("index.html", WEB, "뼈대"), ("style.css", CSSC, "모양"), ("main.js", JSC, "동작")]):
    y = FY + k * 210
    o.append(f'<div id="f-{k}"{rise(1)}{DELAY(k * 90)} style="position:absolute;left:96px;top:{y}px;width:330px;height:150px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {c};display:flex;flex-direction:column;justify-content:center;padding:0 30px">'
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{c}", f) + p(f"margin-top:6px;font-size:26px;color:{SUB}", role) + '</div>')
# DOM tree in the browser
DX, DY, DW, DH = 640, 220, 620, 680
o.append(f'<div{rise(2)} style="position:absolute;left:{DX}px;top:{DY}px;width:{DW}px;height:{DH}px;box-sizing:border-box;border-radius:18px;background:#EEF3FC;border:3px solid {DOMC}"></div>')
o.append(p(f"position:absolute;left:{DX + 30}px;top:{DY + 22}px;font-size:28px;font-weight:900;color:{DOMC}", "브라우저 안의 DOM (document)", rise(2)))
NODES = [("html", 0), ("head", 1), ("body", 1), ("h1", 2), ("p.notice", 2), ("p#today", 2), ("ul#menu", 2), ("li", 3), ("li", 3), ("li", 3)]
for k, (n_, d) in enumerate(NODES):
    y = DY + 84 + k * 58
    o.append(chip(DX + 40 + d * 56, y, n_, DOMC, rise(2) + DELAY(k * 40), 24))
o.append(arrow(426, FY + 75, DX - 10, DY + 120, WEB, 2, 5, wipe=True))
o.append(tag(440, FY + 40, "읽어서 만들어요", WEB, 2, 22, lead=False))
o.append(arrow(426, FY + 2 * 210 + 75, DX - 10, DY + 470, JSC, 3, 6, wipe=True))
o.append(tag(440, FY + 2 * 210 + 130, "찾고, 바꾸고, 붙여요", JSC, 3, 22, lead=False))
# screen
SX = 1400
sb = Browser(SX, 300, 424, shot("tree"), "127.0.0.1:3000", attrs=rise(4))
o.append(sb.html())
o.append(arrow(DX + DW + 10, DY + DH / 2, SX - 12, sb.top + sb.h / 2, DOMC, 4, 5, wipe=True))
o.append(tag(SX, sb.top - 40, "DOM 그대로 화면을 그려요", DOMC, 4, 24, lead=False))
CY_ = DY + DH + 26
cx_ = SX + 212
o.append(f'<svg{fade(4)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none"><g fill="none" stroke="{CSSC}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path stroke-dasharray="12 10" d="M96,{FY + 285} L64,{FY + 285} L64,{CY_} L{cx_},{CY_} L{cx_},{sb.top + sb.h + 14}"/><path d="M{cx_ - 12},{sb.top + sb.h + 30} L{cx_},{sb.top + sb.h + 14} L{cx_ + 12},{sb.top + sb.h + 30}"/></g></svg>')
o.append(tag(cx_ + 20, CY_ - 30, "모양을 입혀요", CSSC, 4, 22, lead=False))
o.append(caption("DOM은 Document Object Model, 태그 하나하나를 JS 객체로 다루는 모형이에요.", 960, 5))
W("big", o, "오늘 배울 것의 큰 그림이에요. 브라우저는 index.html을 위에서부터 읽어서 태그마다 칸을 만들고, 칸을 상자 안의 상자처럼 이어서 나무 모양으로 둬요. 이 나무를 DOM이라고 불러요. JS에서는 document라는 이름으로 꺼내요. 화면은 이 DOM을 보고 그리고, 모양은 style.css를 보고 입혀요. main.js는 DOM에서 칸을 찾고, 글자나 모양을 바꾸고, 새 칸을 붙여요. DOM이 바뀌면 브라우저가 화면을 바로 다시 그려요. DOM은 Document Object Model의 줄임말이에요. 태그 하나하나를 70에서 배운 객체처럼 다룬다는 뜻이에요." + SHOT)

# setup
o = [sec("setup")] + head("들어가기", "js-web 폴더에 파일 세 개를 두고 Live Preview로 열어요", WEB)
TREE = [("index.html", WEB, "뼈대"), ("style.css", CSSC, "모양"), ("main.js", JSC, "동작")]
o.append(p(f"position:absolute;left:96px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;line-height:56px;color:{INK};white-space:nowrap", "▸ js-web/"))
tx = 300
for i, (n_, c_, t_) in enumerate(TREE):
    o.append(p(f"position:absolute;left:{tx}px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;line-height:56px;color:{c_};white-space:nowrap", e(n_)))
    o.append(p(f"position:absolute;left:{tx + tw(n_, 28) + 12}px;top:196px;font-size:22px;font-weight:700;line-height:56px;color:{c_};white-space:nowrap", t_))
    tx += tw(n_, 28) + 12 + 22 * len(t_) + 44
es = ed("tree", "index.html", 96, 280, 900, fs=18)
o.append(es.html())
ll, sl = find_line("tree", "index.html", "<link"), find_line("tree", "index.html", "<script")
o.append(es.lsp(1, ll, bar=CSSC))
o.append(es.lsp(2, sl, bar=JSC))
o.append(lspot_off(3))
o.append(tag(es.left + es.end(ll) - es.left + 20, es.cy(ll), "style.css 붙이기 (60)", CSSC, 1, 22))
o.append(tag(es.left + es.end(sl) - es.left + 20, es.cy(sl), "body 맨 끝에 main.js", JSC, 2, 22))
STEPS = [("폴더 만들고 VS Code로 열기", "mkdir ~/js-web · File > Open Folder"), ("index.html에서 Show Preview", "Live Preview (54) · 127.0.0.1:3000"),
         ("미리보기 메뉴의 Open in Browser", "또는 54의 F5로 Chrome 창 열기"), ("F12로 개발자 도구 열기", "Mac은 Cmd+Option+I · Console, Elements 탭")]
for i, (t_, s2) in enumerate(STEPS):
    y = 220 + i * 168
    o.append(f'<div{rise(3 + i if i < 2 else 4)} style="position:absolute;left:1040px;top:{y}px;width:784px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, WEB, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(keys(4, 1124, 880, "F12", 26))
o.append(why("script를 body 맨 끝에 두면, 위의 태그를 브라우저가 다 읽은 뒤에 JS가 돌아요.", 2))
W("setup", o, "실습 폴더는 js-web이에요. 66의 js-basics와 따로 만들어요. 안에 index.html, style.css, main.js 세 파일을 둬요. index.html의 head에는 60처럼 link로 style.css를 붙이고, body 맨 끝에는 script 태그로 main.js를 붙여요. 맨 끝에 두는 까닭은 오류 장에서 다시 봐요. 화면은 54에서 쓴 Live Preview로 띄워요. index.html을 열고 Show Preview를 누르면 127.0.0.1:3000 주소로 열려요. 개발자 도구를 쓰려면 미리보기 창 메뉴의 Open in Browser로 같은 주소를 브라우저에서 열거나, 54에서 만든 launch.json으로 F5를 눌러 Chrome 창을 열어요. 그다음 F12, Mac은 Cmd+Option+I로 개발자 도구를 열어요. 오늘은 Console과 Elements 탭을 써요. 파일을 저장하면 Live Preview가 페이지를 다시 불러서 main.js도 다시 돌아요." + PRET)

# smallest
o = [sec("smallest")] + head(P1, "querySelector로 찾고 textContent로 글자를 바꿔요")
e1 = Ed(96, 210, 1040, files("small")["main.js"].rstrip("\n").split("\n"), fs=24, folder="js-web")
o.append(e1.html())
L0 = e1.lines[0]
parts = [("document", DOMC, "페이지 전체 (DOM)"), ('.querySelector("h1")', JSC, "h1 태그를 찾아 와요"), (".textContent = ", CHG, "안쪽 글자를 바꿔요")]
x = e1.left + e1.gut
for k, (t_, c_, lab) in enumerate(parts):
    w_ = tw(t_.rstrip(), e1.fs)
    o.append(underline(1 + k, x, x + w_, e1.ly(0) + e1.fs * e1.lh - 2, c_, 5))
    o.append(tag(x, e1.top + e1.h + 50 + (2 - k) * 64, lab, c_, 1 + k, 28, lead=False))
    o.append(p(f"position:absolute;left:{x:.0f}px;top:{e1.top + e1.h + 6}px;width:4px;height:{30 + (2 - k) * 64}px;background:{c_}", "", fade(1 + k)))
    x += tw(t_, e1.fs)
CB = Browser(0, 0, 640, shot("small-before"), after=shot("small"))
bw = 640
sbh = CB.h
before = Browser(0, 0, bw, shot("small-before"), h_css=CB.h_css).html().replace("position:absolute;left:0px;top:0px", "position:absolute;left:0;top:0")
after = Browser(0, 0, bw, shot("small"), h_css=CB.h_css).html().replace("position:absolute;left:0px;top:0px", "position:absolute;left:0;top:0")
o.append(compare("cmp-small", 1184, 210, bw, sbh, before, after, start=50))
o.append(sat_label(1184, 210 + sbh + 20, "가운데 막대를 끌어 전과 후를 비교해 봐요 (왼쪽 전, 오른쪽 후)", GRAY))
o.append(why("태그 이름으로 찾아서 고치니, HTML을 다시 쓰지 않고 바뀌는 곳만 JS로 바꿔요.", 4))
W("smallest", o, "가장 짧은 예부터 돌려 봐요. main.js에 한 줄만 적어요. document는 브라우저가 만든 페이지 전체예요. 점을 찍고 querySelector에 \"h1\"을 넣으면 h1 태그를 찾아 와요. 다시 점을 찍고 textContent에 새 글자를 넣으면 그 태그 안의 글자가 바뀌어요. 오른쪽 그림의 막대를 끌어 보면 왼쪽은 JS가 돌기 전, 오른쪽은 돈 뒤예요. 제목이 우리 카페에서 우리 카페 메뉴판으로 바뀌었어요. 찾고, 점을 찍고, 바꾸는 이 모양이 오늘 배울 전부의 뼈대예요." + " 왼쪽 그림은 같은 페이지를 JS를 끈 Chromium으로 연 캡처, 오른쪽은 켠 캡처예요." + SHOT + PRET)

# source vs DOM
o = [sec("source")] + head(P1, "파일은 그대로예요. 바뀐 것은 브라우저 안의 DOM이에요")
src_lines = lines_of("small", "index.html", 7, 17)
o.append(sat_label(96, 196, "소스 보기 (Ctrl+U, Mac Cmd+Option+U): 파일 내용", WEB))
es2 = Ed(96, 236, 840, src_lines, fname="index.html", fs=21, start=8, tid="src-ed")
o.append(es2.html())
h1l = next(i for i, l in enumerate(src_lines) if "<h1>" in l)
o.append(es2.ringw(1, h1l, src_lines[h1l][:src_lines[h1l].index("우리")], "우리 카페", RED))
body = by_tag(dom("small"), "body")
els = Els(1000, 236, 824, body, fs=21)
o.append(sat_label(1000, 196, "F12 Elements: 지금 DOM", DOMC))
o.append(els.html().replace('style="position:absolute;left:1000px', rise(1) + ' style="position:absolute;left:1000px', 1))
hi = els.find(lambda n: n.get("tag") == "h1")
o.append(box(2, 1000 + 20 + tw("  ", 21), els.ly(hi), tw("<h1>우리 카페 메뉴판</h1>", 21) + 16, els.lh, CHG, 4, 8))
o.append(tag(1000, els.top + els.h + 40, "JS가 바꾼 것은 이쪽이에요", CHG, 2, 28, lead=False))
o.append(tag(96, es2.top + es2.h + 40, "새로고침하면 파일을 다시 읽고, main.js도 다시 돌아요", INK, 3, 28, lead=False))
W("source", o, "JS가 파일을 고친 걸까요? 아니에요. 브라우저에서 Ctrl+U, Mac은 Cmd+Option+U로 소스 보기를 열면 index.html 파일 내용이 그대로 나와요. 제목은 아직 우리 카페예요. 개발자 도구의 Elements 탭은 지금 브라우저 안에 있는 DOM을 보여 줘요. 여기는 우리 카페 메뉴판이에요. JS는 파일이 아니라 브라우저가 읽어 둔 DOM을 바꿔요. 새로고침하면 브라우저가 파일을 다시 읽어서 DOM을 새로 만들고, main.js가 다시 돌아서 또 바꿔요. 54에서 본 소스 보기와 개발자 도구의 차이가 여기서 쓰여요." + ELS + PRET)

# =====================================================================================================================
# Part 2: find
# =====================================================================================================================
P2 = "2. 요소 찾기"
o = [sec("tree")] + head(P2, "태그 하나하나가 DOM 나무의 칸이 돼요")
a = find_line("tree", "index.html", "<body>")
eb = ed("tree", "index.html", 96, 210, 760, fs=24, a=a, b=a + 11, dedent=2)
o.append(eb.html())
# tree drawing from the saved DOM
T0X, T0Y = 960, 200
tnodes = [("document", 0, None)]


def tlabel(n):
    s_ = n["tag"]
    for k_, v_ in n["attrs"]:
        if k_ == "id":
            s_ += "#" + v_
        if k_ == "class":
            s_ += "." + v_
    return s_


def twalk(n, d):
    if "tag" not in n or n["tag"] in ("meta", "title", "link"):
        return
    tnodes.append((tlabel(n), d, n))
    if n["tag"] in ("head",):
        return
    for k_ in n["kids"]:
        twalk(k_, d + 1)


twalk(dom("tree"), 1)
RH = 62
for k, (lab, d, n) in enumerate(tnodes):
    y = T0Y + k * RH
    c = DOMC if lab != "document" else INK
    if d:
        o.append(f'<svg{rise(1)}{DELAY(k * 40)} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px"><path d="M{T0X + (d - 1) * 60 + 26},{y - RH + 46} L{T0X + (d - 1) * 60 + 26},{y + 24} L{T0X + d * 60},{y + 24}" fill="none" stroke="#9DB5E6" stroke-width="3"/></svg>')
    o.append(chip(T0X + d * 60, y, e(lab), c, rise(1) + DELAY(k * 40), 22, tid=f"tn-{k}"))
    if n and "text" in (n["kids"][0] if n["kids"] else {}) and len(n["kids"]) == 1:
        o.append(p(f"position:absolute;left:{T0X + d * 60 + tw(lab, 22) + 60:.0f}px;top:{y + 8}px;font-size:22px;color:{GRAY};white-space:nowrap", "“" + e(n["kids"][0]["text"]) + "”", rise(1) + DELAY(k * 40)))
o.append(tag(96, eb.top + eb.h + 40, "칸 하나를 요소(element)라고 불러요", DOMC, 2, 30, lead=False))
o.append(tag(96, eb.top + eb.h + 96, "JS에서는 70의 객체처럼 점(.)으로 속성을 꺼내요", INK, 3, 28, lead=False))
W("tree", o, "HTML을 다시 봐요. 54에서 태그를 상자 안의 상자로 읽었어요. 브라우저는 이 상자들을 나무 모양으로 이어요. 맨 위가 document, 그 아래 html, 그 아래 head와 body예요. body 안에 h1, p, ul이 있고, ul 안에 li 세 개가 있어요. 칸 하나를 요소, 영어로 element라고 불러요. 오른쪽 그림은 이 페이지를 연 브라우저에서 DOM을 그대로 읽어 그린 거예요. JS에서 요소는 객체예요. 70에서 객체의 값을 점으로 꺼냈듯이, 요소도 점을 찍어 글자나 class를 꺼내고 바꿔요." + ELS + PRET, ("p2", "요소 찾기"))

# querySelector selectors
o = [sec("qs")] + head(P2, "querySelector에는 60의 CSS 선택자를 그대로 넣어요")
eq = ed("qs", "main.js", 96, 210, 1000, fs=28)
o.append(eq.html())
cq = Con(96, eq.top + eq.h + 40, 1000, con_rows("qs"), 24, attrs=rise(1))
o.append(cq.html())
CSSX = 1200
o.append(sat_label(CSSX, 214, "60에서 style.css에 쓴 선택자", CSSC, rise(2)))
for k, (sel, what, c) in enumerate([("h1", "태그 이름", BL), (".notice", "class는 점", PUR), ("#today", "id는 샵", OR)]):
    y = 260 + k * 150
    o.append(f'<div{rise(2)}{DELAY(k * 80)} style="position:absolute;left:{CSSX}px;top:{y}px;width:624px;height:120px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:2px solid #D5DAE3;display:flex;flex-direction:row;align-items:center;padding:0 28px;gap:24px">'
             + p(f"width:250px;flex:none;font-family:{MONO};font-size:32px;font-weight:700;white-space:nowrap;color:{c}", e(sel) + " { }") + p(f"font-size:28px;color:{SUB}", what) + '</div>')
    sx = eq.cx(k, 'console.log(document.querySelector(')
    o.append(underline(3, sx, sx + tw(f'"{sel}"', eq.fs), eq.ly(k) + eq.fs * eq.lh - 3, c, 5))
o.append(tag(CSSX, 760, "찾은 요소를 찍으면 그 태그가 통째로 나와요", INK, 4, 26, lead=False, w=624))
o.append(why("CSS에서 쓰던 고르는 법을 그대로 써서, 태그·class·id를 같은 모양으로 찾아요.", 4))
W("qs", o, "querySelector의 괄호에는 무엇을 찾을지 적어요. 적는 법은 60에서 CSS에 쓴 선택자와 똑같아요. 태그 이름만 적으면 그 태그, 점을 붙이면 class, 샵을 붙이면 id예요. 따옴표로 감싸서 글자로 넣어요. 찾은 요소를 console.log로 찍으면 브라우저 Console에 그 태그가 통째로 나와요. Console의 줄 끝 main.js:1은 몇째 줄에서 찍었는지 알려 줘요. Console 줄의 태그를 누르면 Elements 탭에서 그 칸으로 가요." + CONS + PRET)

# first one, or null
o = [sec("qsfirst")] + head(P2, "여럿이면 첫 번째 하나, 없으면 null이에요")
ef = ed("qsfirst", "main.js", 96, 210, 1000, fs=28)
o.append(ef.html())
cf = Con(96, ef.top + ef.h + 40, 1000, con_rows("qsfirst"), 24, attrs=rise(1))
o.append(cf.html())
bf = Browser(1180, 210, 644, shot("qsfirst"), attrs=rise(1))
o.append(bf.html())
lis = [by_tag(dom("qsfirst"), "li", k) for k in range(3)]
o.append(spot(2, *bf.rect(lis[0]["rect"], 4)))
o.append(spot_off(3))
o.append(tag(1180, bf.top + bf.h + 46, "li가 세 개지만 맨 위 하나만 와요", BL, 2, 28, lead=False))
o.append(ring(3, 96 + 52, cf.cy(1) - 16, 70, 32, RED, 5))
o.append(tag(96, cf.top + cf.h + 46, "#coupon은 페이지에 없어서 null이에요", RED, 3, 28, lead=False))
o.append(tag(96, cf.top + cf.h + 96, "null은 66에서 본 '값이 비었음'이에요", GRAY, 4, 26, lead=False))
W("qsfirst", o, "querySelector는 맞는 요소가 여럿이면 위에서부터 읽어서 처음 만난 하나만 돌려줘요. li가 세 개지만 아메리카노 줄만 왔어요. 여러 개를 한꺼번에 고르는 방법은 다른 메서드가 맡아요. 오늘은 하나씩 찾거나, 직접 만들어 붙이는 쪽으로 가요. 페이지에 없는 것을 찾으면 null이 와요. 66에서 본 값이 비었다는 뜻이에요. 오류는 나지 않아요. 그런데 null에서 글자를 바꾸려 하면 오류가 나요. 오류 장에서 다시 봐요." + CONS + SHOT + PRET)

# console try
o = [sec("contry")] + head(P2, "F12 Console에 직접 쳐서 바로 확인할 수 있어요")
ct = Con(96, 210, 1000, eval_rows("contry"), 24, attrs=rise(1))
o.append(ct.html())
bt = Browser(1180, 210, 644, shot("contry"), after=shot("contry", after=True), after_attrs=fade(3), attrs=rise(1))
o.append(bt.html())
o.append(cursor(2, 96 + 300, ct.cy(4)))
h1n = by_tag(dom("contry", after=True), "h1")
o.append(box(3, *bt.rect(h1n["trect"], 6), CHG, 4, 8))
o.append(cursor_off(4))
o.append(tag(96, ct.top + ct.h + 46, "> 뒤에 치고 Enter, 아래 줄에 돌려준 값이 나와요", INK, 1, 28, lead=False))
o.append(tag(96, ct.top + ct.h + 100, "새로고침하면 처음으로 돌아가요. 남길 코드는 main.js에 적어요", GRAY, 4, 26, lead=False))
o.append(keys(1, 1180, bt.top + bt.h + 40, "F12", 24))
W("contry", o, "Console 탭의 > 칸에는 JS를 직접 칠 수 있어요. 66의 node REPL과 같아요. 친 줄 아래에 돌려준 값이 나와요. document.querySelector(\"#today\")를 치면 그 p 태그가, 뒤에 .textContent를 붙이면 글자가 나와요. 마지막 줄처럼 값을 넣으면 화면이 그 자리에서 바뀌어요. 어떤 선택자로 찾을지, 무슨 글자가 들어 있는지 main.js에 적기 전에 여기서 먼저 확인하면 편해요. Console에서 바꾼 것은 새로고침하면 사라져요. 남길 코드는 main.js에 적어요." + " Console 줄은 페이지를 연 뒤 Chromium 개발자 도구에 이 세 줄을 실제로 보내고 받은 값이에요." + SHOT)

# =====================================================================================================================
# Part 3: change
# =====================================================================================================================
P3 = "3. 글자와 class 바꾸기"
o = [sec("textread")] + head(P3, "textContent로 태그 안의 글자를 꺼내요")
er = ed("textread", "main.js", 96, 210, 1000, fs=30)
o.append(er.html())
cr = Con(96, er.top + er.h + 40, 1000, con_rows("textread"), 26, attrs=rise(2))
o.append(cr.html())
o.append(er.lsp(1, 0))
o.append(er.lsp(2, 1))
o.append(lspot_off(3))
# drawing of the p tag and its text
DX0, DY0 = 1180, 250
o.append(p(f"position:absolute;left:{DX0}px;top:{DY0}px;font-family:{MONO};font-size:30px;font-weight:700;color:{WEB};white-space:nowrap",
           '&lt;p id="today"&gt;<span style="display:inline-block;padding:4px 10px;margin:0 6px;border-radius:8px;background:#E3F1E8;color:#1F8A4C">오늘의 메뉴: 라떼</span>&lt;/p&gt;', rise(1)))
tx0 = DX0 + tw('<p id="today">', 30) + 6
o.append(underline(2, tx0, tx0 + tw("오늘의 메뉴: 라떼", 30) + 20, DY0 + 58, CHG, 5))
o.append(tag(tx0, DY0 + 110, "textContent는 태그 안의 글자만이에요", CHG, 2, 26, lead=False))
bb = Browser(1180, 440, 644, shot("textread"), attrs=rise(1))
o.append(bb.html())
o.append(box(2, *bb.rect(by_id(dom("textread"), "today")["trect"], 6), CHG, 4, 8))
o.append(why("태그는 그대로 두고 안쪽 글자만 꺼내거나 바꿀 수 있어요.", 3))
W("textread", o, "찾은 요소를 변수에 담아 두면 여러 번 쓰기 편해요. 첫 줄은 id가 today인 p를 찾아 today에 담아요. 둘째 줄의 today.textContent는 그 p 안의 글자예요. 태그와 속성은 빼고 글자만 나와요. Console에 오늘의 메뉴: 라떼가 찍혔어요. 글자를 찍을 때 Console은 따옴표 없이 보여 줘요." + CONS + SHOT + PRET)

o = [sec("textwrite")] + head(P3, "textContent에 값을 넣으면 화면 글자가 바뀌어요")
ewt = ed("textwrite", "main.js", 96, 210, 1000, fs=30)
o.append(ewt.html())
cw = Con(96, ewt.top + ewt.h + 40, 1000, con_rows("textwrite"), 26, attrs=rise(3))
o.append(cw.html())
o.append(ewt.lsp(1, 2))
o.append(lspot_off(3))
pre = lines_of("textwrite", "main.js")[2]
sx = ewt.cx(2, pre[:pre.index("`")])
o.append(underline(2, sx, sx + tw(pre[pre.index("`"):-1], ewt.fs), ewt.ly(2) + ewt.fs * ewt.lh - 3, OR, 5))
o.append(tag(96, ewt.top + ewt.h + 40 + cw.h + 40, "백틱과 ${ }는 66의 템플릿 문자열이에요", OR, 2, 26, lead=False))
_t = by_id(dom("textwrite"), "today")["rect"]
_n = node_at(dom("textwrite"), lambda n: ("class", "notice") in [tuple(a) for a in n["attrs"]])["rect"]
CY0, CH = _n[1] - 4, _t[1] + _t[3] + 12 - (_n[1] - 4)
b0 = Browser(1180, 210, 644, shot("textread"), attrs=rise(1), y0=CY0, h_css=CH)
b1 = Browser(1180, 210 + b0.h + 110, 644, shot("textwrite"), h_css=CH, y0=CY0, attrs=rise(3))
o.append(sat_label(1180, b1.top - 36, "후", CHG, rise(3)))
o.append(sat_label(1180, 176, "전", GRAY, rise(1)))
o.append(b0.html())
o.append(arrow(1500, b0.top + b0.h + 16, 1500, b1.top - 16, CHG, 3, 5))
o.append(b1.html())
o.append(box(3, *b1.rect(by_id(dom("textwrite"), "today")["trect"], 6), CHG, 4, 8))
W("textwrite", o, "textContent는 읽기만 하는 게 아니에요. 등호로 값을 넣으면 그 태그의 글자가 바뀌고, 브라우저가 화면을 바로 다시 그려요. 셋째 줄은 66에서 배운 템플릿 문자열로 글자를 만들어 넣어요. 변수 pick이 모카라서 오늘의 메뉴: 모카가 돼요. 넣은 뒤 다시 찍으면 바뀐 글자가 나와요. 변수에 담긴 값을 화면에 보여 주는 가장 흔한 방법이에요." + " 오른쪽 그림은 페이지에서 바뀐 부분만 잘라 보여 줘요." + CONS + SHOT + PRET)

# classList.add
o = [sec("classadd")] + head(P3, "classList.add로 class를 붙이면 CSS 모양이 입혀져요")
ec = Ed(96, 210, 640, files("classadd")["style.css"].rstrip("\n").split("\n"), fname="style.css", fs=24)
o.append(ec.html())
s5 = next(i for i, l in enumerate(ec.lines) if ".soldout" in l)
o.append(ec.lsp(1, s5, 4, bar=CSSC))
o.append(lspot_off(2))
ej = ed("classadd", "main.js", 96, ec.top + ec.h + 30, 1000, fs=28)
o.append(ej.html())
pre = ej.lines[1]
sx = ej.cx(1, pre[:pre.index('"soldout"')])
o.append(underline(2, sx, sx + tw('"soldout"', ej.fs), ej.ly(1) + ej.fs * ej.lh - 3, CHG, 5))
o.append(tag(sx, ej.top + ej.h + 36, "점 없이 class 이름만 적어요", CHG, 2, 26, lead=False))
bc = Browser(1180, 210, 644, shot("classadd"), attrs=rise(2))
o.append(bc.html())
lat = by_id(dom("classadd"), "latte")
o.append(box(3, *bc.rect(lat["trect"], 6), CHG, 4, 8))
ul = by_id(dom("classadd"), "menu")
elc = Els(1180, bc.top + bc.h + 30, 644, ul, fs=19, attrs=rise(3))
li_i = elc.find(lambda n: ("id", "latte") in [tuple(x) for x in n.get("attrs", [])])
elc.marks, elc.mark_order = {li_i: CHG}, 3
o.append(elc.html())
o.append(why("모양은 CSS에 두고 JS는 class 이름만 붙여서, 색을 바꿀 때는 style.css만 고쳐요.", 4))
W("classadd", o, "글자 말고 모양도 바꿔 봐요. style.css에 품절 모양을 soldout이라는 class로 미리 적어 두었어요. 회색 글자에 가운데 줄이에요. main.js는 라떼 li를 찾아서 classList.add로 soldout을 붙여요. classList는 그 요소에 붙은 class 목록이고, add는 하나를 더해요. CSS 선택자에서는 점을 붙였지만 여기서는 class 이름만 적어요. Elements를 보면 li에 class=\"soldout\"이 생겼고, 화면의 라떼에 줄이 그어졌어요. JS가 색과 줄을 직접 정하지 않고 class만 붙이니, 품절 모양을 바꾸고 싶으면 style.css만 고치면 돼요." + CONS.replace("Console 줄은", "Elements 그림은 스크립트가 끝난 뒤의 DOM이고") + SHOT + PRET)

o = [sec("classrm")] + head(P3, "classList.remove로 떼면 원래 모양으로 돌아와요")
a = find_line("classrm", "index.html", 'id="latte"')
eh = ed("classrm", "index.html", 96, 210, 1000, fs=24, a=a - 1, b=a + 2, dedent=4)
o.append(sat_label(96, 176, "index.html: 처음부터 품절로 적어 둔 라떼", WEB))
o.append(eh.html())
ejr = ed("classrm", "main.js", 96, eh.top + eh.h + 70, 1000, fs=28, attrs=rise(1))
o.append(sat_label(96, ejr.top - 34, "main.js: 다시 들어왔으니 떼요", JSC, rise(1)))
o.append(ejr.html())
pre = ejr.lines[1]
sx = ejr.cx(1, pre[:pre.index("remove")])
o.append(underline(1, sx, sx + tw("remove", ejr.fs), ejr.ly(1) + ejr.fs * ejr.lh - 3, CHG, 5))
_u = by_id(dom("classrm"), "menu")["rect"]
CY0, CH = _u[1] - 4, _u[3] + 16
r0 = Browser(1180, 210, 644, shot("classrm-before"), attrs="", y0=CY0, h_css=CH)
r1 = Browser(1180, 210 + r0.h + 110, 644, shot("classrm"), h_css=CH, y0=CY0, attrs=rise(2))
o.append(sat_label(1180, r1.top - 36, "JS가 돈 뒤", CHG, rise(2)))
o.append(sat_label(1180, 176, "JS가 돌기 전", GRAY))
o.append(r0.html())
o.append(arrow(1500, r0.top + r0.h + 16, 1500, r1.top - 16, CHG, 2, 5))
o.append(r1.html())
o.append(box(2, *r1.rect(by_id(dom("classrm"), "latte")["trect"], 6), CHG, 4, 8))
# small table add/remove
TY_ = ejr.top + ejr.h + 60
for k, (m_, what) in enumerate([("classList.add(\"이름\")", "class 붙이기"), ("classList.remove(\"이름\")", "class 떼기")]):
    o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{TY_ + k * 76}px;width:1000px;height:76px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:560px;font-family:{MONO};font-size:28px;color:{INK}", light(m_)) + p(f"font-size:28px;color:{SUB}", what) + '</div>')
W("classrm", o, "반대로 붙어 있는 class를 떼어 볼게요. 이번에는 index.html에 라떼를 처음부터 class=\"soldout\"으로 적어 두었어요. JS가 돌기 전에는 줄이 그어져 있어요. 라떼가 다시 들어왔다고 치고 classList.remove로 soldout을 떼면 원래 모양으로 돌아와요. 붙일 때는 add, 뗄 때는 remove예요. 두 메서드 모두 괄호 안에 점 없이 class 이름만 적어요. 다음 75에서는 버튼을 누를 때마다 붙였다 뗐다 해요." + " 위 그림은 JS를 끈 Chromium, 아래 그림은 켠 Chromium의 캡처이고, 메뉴 목록 부분만 잘라 보여 줘요." + SHOT + PRET)

exec(open(os.path.join(HERE, "slides2.py")).read())
