# Slides of the DOM deck (74), parts 4 to 6 and the end. Run through slides.py.

# =====================================================================================================================
# Part 4: make
# =====================================================================================================================
P4 = "4. 요소 만들어 붙이기"
o = [sec("create")] + head(P4, "createElement로 만든 태그는 아직 화면에 없어요")
ek = ed("create", "main.js", 96, 210, 1000, fs=30)
o.append(ek.html())
ck = Con(96, ek.top + ek.h + 40, 1000, con_rows("create"), 26, attrs=rise(3))
o.append(ck.html())
o.append(ek.lsp(1, 0))
o.append(ek.lsp(2, 1))
o.append(ek.lsp(3, 2))
o.append(lspot_off(4))
# floating li card, outside the tree
o.append(p(f"position:absolute;left:96px;top:{ck.top + ck.h + 50}px;padding:14px 28px;border-radius:12px;background:#FFFFFF;border:3px dashed {CHG};font-family:{MONO};font-size:28px;font-weight:700;color:{CHG};white-space:nowrap",
           "li  녹차 4800원", ' id="float-li"' + rise(2)))
o.append(tag(96 + 360, ck.top + ck.h + 82, "변수 li에만 있고 DOM 나무에는 아직 없어요", CHG, 2, 26))
bk = Browser(1180, 210, 644, shot("create"), attrs=rise(4))
o.append(bk.html())
o.append(tag(1180, bk.top + bk.h + 46, "화면은 그대로 세 줄이에요", RED, 4, 28, lead=False))
o.append(why("태그를 먼저 다 꾸민 뒤 한 번에 붙이려고, 만들기와 붙이기가 나뉘어 있어요.", 4))
W("create", o, "이번에는 새 태그를 만들어요. document.createElement(\"li\")는 빈 li 태그 하나를 만들어 돌려줘요. 변수 li에 담고, 70의 객체처럼 점을 찍어 textContent에 글자를 넣어요. Console에 찍으면 <li>녹차 4800원</li>이 나와요. 그런데 화면에는 녹차가 없어요. 만든 태그는 변수 li 안에만 있고, DOM 나무 어디에도 붙지 않았어요. 브라우저는 나무에 붙은 칸만 그려요. 다음 장에서 붙여요." + CONS + SHOT + PRET)

o = [sec("append")] + head(P4, "append로 붙여야 화면에 나와요")
ea = ed("append", "main.js", 96, 210, 1000, fs=30)
o.append(ea.html())
o.append(ea.lsp(1, 3))
o.append(ea.lsp(2, 4))
o.append(lspot_off(3))
ul = by_id(dom("append"), "menu")
ela = Els(96, ea.top + ea.h + 40, 1000, ul, fs=24, attrs=rise(2))
new_i = len(ela.lines) - 2
ela.marks, ela.mark_order = {new_i: CHG}, 3
o.append(ela.html())
o.append(sat_label(96 + 1000 - 330, ela.top + ela.h + 18, "Elements: 맨 끝에 붙었어요", CHG, rise(3)))
ba = Browser(1180, 210, 644, shot("append"), attrs=rise(2))
o.append(ba.html())
nli = by_tag(dom("append"), "li", 3)
o.append(f'<div id="land" style="position:absolute;left:{ba.rect(nli["trect"], 0)[0]:.0f}px;top:{ba.rect(nli["trect"], 0)[1]:.0f}px;width:1px;height:1px"></div>')
o.append(spot(3, *ba.rect(nli["rect"], 4)))
o.append(spot_off(4))
o.append(why("append는 맨 끝에 붙여서, 배열 순서대로 붙이면 화면도 그 순서가 돼요.", 4))
W("append", o, "붙일 자리를 먼저 찾아요. 넷째 줄은 id가 menu인 ul을 찾아 menuList에 담아요. 다섯째 줄의 menuList.append(li)는 만든 li를 그 ul 안 맨 끝에 붙여요. 70에서 배열 끝에 넣던 push와 비슷해요. 이제 DOM 나무에 녹차 칸이 생겼고, 화면에도 네 번째 줄로 나와요. Elements를 열면 맨 끝에 새 li가 보여요. 만들고, 꾸미고, 붙이는 세 단계가 한 묶음이에요." + ELS + SHOT + PRET)

o = [sec("loop")] + head(P4, "배열을 for...of로 돌며 li를 만들면 메뉴판이 생겨요")
el_ = ed("loop", "main.js", 96, 200, 1040, fs=24)
o.append(el_.html())
f0 = find_line("loop", "main.js", "for (")
o.append(el_.lsp(1, 0, 6))
o.append(el_.lsp(2, f0 - 2))
o.append(el_.lsp(3, f0, 5))
o.append(lspot_off(4))
a = find_line("loop", "index.html", "<ul")
eh2 = ed("loop", "index.html", 1220, 200, 604, fs=20, a=a - 2, b=a + 1, dedent=4, attrs=rise(1))
o.append(sat_label(1220, 166, "index.html: ul은 비어 있어요", WEB, rise(1)))
o.append(eh2.html())
bl = Browser(1220, eh2.top + eh2.h + 70, 604, shot("loop"), attrs=rise(3))
o.append(sat_label(1220, bl.top - 34, "결과", CHG, rise(3)))
o.append(bl.html())
o.append(tag(1220, bl.top + bl.h + 44, "배열 네 칸이 li 네 개가 됐어요", CHG, 3, 26, lead=False))
W("loop", o, "앞 장의 세 단계를 반복문에 넣어요. menus는 70에서 쓴 메뉴 객체 배열이에요. index.html의 ul은 비워 두었어요. for...of로 메뉴를 하나씩 꺼내 m에 담고, li를 만들고, 템플릿 문자열로 이름과 가격을 넣고, ul에 붙여요. 배열이 네 칸이라 li도 네 개가 붙어요. 메뉴가 바뀌면 배열만 고치면 되고, HTML은 손대지 않아요. 70에서 터미널에 찍던 배열이 이제 화면의 메뉴판이 됐어요." + SHOT + PRET)

o = [sec("soldout")] + head(P4, "if로 품절 메뉴에만 class를 붙여요")
eso = ed("soldout", "main.js", 96, 200, 1040, fs=24)
o.append(eso.html())
i0 = find_line("soldout", "main.js", "if (m.soldOut)")
o.append(eso.lsp(1, 2))
o.append(eso.lsp(2, i0, 3, bar=CHG))
o.append(lspot_off(3))
bs = Browser(1220, 200, 604, shot("soldout"), attrs=rise(2))
o.append(bs.html())
lat = by_tag(dom("soldout"), "li", 1)
o.append(box(3, *bs.rect(lat["trect"], 6), CHG, 4, 8))
o.append(tag(1220, bs.top + bs.h + 50, "soldOut이 true인 라떼만 회색 줄이에요", CHG, 3, 26, lead=False, w=604))
o.append(tag(1220, bs.top + bs.h + 140, "모양은 style.css의 .soldout이 정해요", CSSC, 4, 24, lead=False, w=604))
W("soldout", o, "메뉴 객체에는 soldOut이라는 키가 있어요. 라떼만 true예요. 반복문 안에서 li를 만든 뒤, 67에서 배운 if로 m.soldOut이 true인지 물어요. 참이면 classList.add로 soldout class를 붙여요. 붙이는 append는 if 밖에 있어서 모든 메뉴가 붙어요. 라떼만 회색 줄로 나와요. 품절이 바뀌면 배열의 true와 false만 바꾸면 돼요." + SHOT + PRET)

o = [sec("hand")] + head(P4, "손으로 적은 ul과 JS로 만든 ul은 DOM에서 같아요")
a = find_line("hand", "index.html", "<ul")
ehd = ed("hand", "index.html", 96, 230, 840, fs=22, a=a, b=a + 6, dedent=4)
o.append(sat_label(96, 192, "57처럼 index.html에 손으로 적기", WEB))
o.append(ehd.html())
o.append(Els(96, ehd.top + ehd.h + 30, 840, by_id(dom("hand"), "menu"), fs=21, attrs=rise(1)).html())
ejs = ed("loop", "main.js", 984, 230, 840, fs=22, a=find_line("loop", "main.js", "for ("), b=find_line("loop", "main.js", "for (") + 5)
o.append(sat_label(984, 192, "JS로 배열에서 만들기", JSC))
o.append(ejs.html())
o.append(Els(984, ejs.top + ejs.h + 30, 840, by_id(dom("loop"), "menu"), fs=21, attrs=rise(1)).html())
YT = 830
for k, (a_, b_, c_) in enumerate([("메뉴 하나를 더하면", "li 줄을 하나 더 적어요", "배열에 객체 하나를 더해요"), ("두 페이지에 같은 메뉴판", "두 파일에 똑같이 적어요", "같은 main.js를 붙여요")]):
    o.append(f'<div{rise(2 + k)} style="position:absolute;left:96px;top:{YT + k * 64}px;width:1728px;height:64px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:440px;font-size:28px;font-weight:700;color:{INK}", a_) + p(f"width:448px;font-size:28px;color:{WEB}", b_) + p(f"font-size:28px;color:{JSC}", c_) + '</div>')
W("hand", o, "57에서는 메뉴판을 HTML에 li로 직접 적었어요. 오른쪽은 오늘처럼 JS로 배열에서 만든 메뉴판이에요. Elements를 열어 보면 두 DOM이 똑같아요. 브라우저는 li가 파일에 적혀 있었는지 JS가 붙였는지 따지지 않고 똑같이 그려요. 차이는 고칠 때 나요. 메뉴가 하나 늘면 왼쪽은 li 줄을 새로 적고, 오른쪽은 배열에 객체 하나를 더해요. 메뉴판이 두 페이지에 있으면 왼쪽은 두 파일을 고치고, 오른쪽은 main.js 하나만 고쳐요. 메뉴가 몇 개 안 되고 잘 안 바뀌면 손으로 적어도 돼요." + ELS + PRET)

# =====================================================================================================================
# Part 5: errors
# =====================================================================================================================
P5 = "5. 오류와 함정"
o = [sec("ehead")] + head(P5, "script를 head에 두면 querySelector가 null을 돌려줘요", RED)
eh3 = ed("ehead", "index.html", 96, 200, 900, fs=21, a=0, b=13)
o.append(eh3.html())
sl = find_line("ehead", "index.html", "<script")
hl = find_line("ehead", "index.html", "<h1>")
o.append(eh3.lsp(1, sl, bar=RED))
o.append(eh3.lsp(2, hl, bar=GRAY))
o.append(lspot_off(3))
o.append(tag(eh3.left + eh3.w + 20, eh3.cy(sl), "1. 여기서 main.js가 먼저 돌아요", RED, 1, 24, w=800))
o.append(tag(eh3.left + eh3.w + 20, eh3.cy(hl), "2. h1은 이 뒤에 읽어요", GRAY, 2, 24, w=800))
ce = Con(1040, 650, 784, con_rows("ehead"), 22, attrs=rise(1))
o.append(ce.html())
o.append(tag(1040, ce.top + ce.h + 46, "고치기: script를 body 맨 끝으로 옮겨요", GR, 3, 28, lead=False))
o.append(tag(1040, ce.top + ce.h + 100, "찾을 태그를 다 읽은 뒤에 JS가 돌아요", GR, 3, 26, lead=False))
W("ehead", o, "script 태그를 head 안에 두면 이런 오류가 나요. Cannot set properties of null (setting 'textContent'), null에 textContent를 넣을 수 없다는 뜻이에요. 브라우저는 HTML을 위에서부터 읽다가 script를 만나면 그 자리에서 main.js를 돌려요. 그때는 아직 body를 읽기 전이라 h1이 DOM에 없어요. 그래서 querySelector가 null을 돌려주고, null에 글자를 넣으려다 오류가 나요. script를 body 맨 끝으로 옮기면 위의 태그를 다 읽은 뒤에 돌아요. 다른 곳에서 미리 넣는 방법도 있지만 오늘은 body 맨 끝으로 맞춰요." + CONS + PRET)

o = [sec("ehash")] + head(P5, "#을 빼면 today라는 태그를 찾아서 null이에요", RED)
eh4 = ed("ehash", "main.js", 96, 210, 1100, fs=30)
o.append(eh4.html())
pre = eh4.lines[0]
o.append(eh4.ringw(1, 0, pre[:pre.index('"today"')], '"today"', RED))
ch = Con(96, eh4.top + eh4.h + 40, 1100, con_rows("ehash"), 24, attrs=rise(1))
o.append(ch.html())
o.append(sat_label(1290, 214, "고친 줄", GR, rise(2)))
o.append(p(f"position:absolute;left:1290px;top:256px;width:534px;padding:20px 26px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:2px solid #CDE6D6;font-family:{MONO};font-size:24px;line-height:1.5;white-space:pre;color:{INK}",
           light('document.querySelector(') + f'<span style="color:#A31515">"</span><span {MARK(3)} style="color:{GR};font-weight:700;background:#E3F1E8">#</span><span style="color:#A31515">today"</span>' + light(")"), rise(2)))
o.append(tag(1290, 430, '"today"는 &lt;today&gt; 태그를 찾아요', RED, 2, 26, lead=False, w=534))
o.append(tag(1290, 490, "id는 #, class는 점을 붙여요", GR, 3, 26, lead=False, w=534))
W("ehash", o, "같은 오류인데 까닭이 달라요. querySelector(\"today\")는 샵이 없어서 today라는 이름의 태그를 찾아요. 그런 태그는 없으니 null이 오고, 다음 줄에서 null에 글자를 넣다가 오류가 나요. 오류 줄 끝의 main.js:2가 둘째 줄을 가리키지만, 고칠 곳은 첫째 줄의 선택자예요. Cannot set properties of null이 나오면 바로 위의 querySelector부터 봐요. Console에 선택자를 쳐서 null이 나오는지 확인하면 빨라요." + CONS + PRET)

o = [sec("enoappend")] + head(P5, "append를 빼먹으면 오류 없이 메뉴판이 비어요", RED)
en2 = ed("enoappend", "main.js", 96, 200, 1040, fs=24)
o.append(en2.html())
fl = find_line("enoappend", "main.js", "li.textContent")
o.append(f'<div{fade(1)} style="position:absolute;left:{en2.left + en2.gut + 30:.0f}px;top:{en2.ly(fl + 1) - 2:.0f}px;width:{en2.w - en2.gut - 60:.0f}px;height:4px;border-radius:2px;background:{RED}"></div>')
o.append(tag(96, en2.top + en2.h + 46, f"{fl + 1}줄과 {fl + 2}줄 사이에 menuList.append(li);가 없어요", RED, 1, 28, lead=False))
be = Browser(1220, 200, 604, shot("enoappend"), attrs=rise(2))
o.append(be.html())
o.append(Els(1220, be.top + be.h + 30, 604, by_id(dom("enoappend"), "menu"), fs=22, attrs=rise(2)).html())
o.append(tag(1220, be.top + be.h + 180, "ul이 비어 있고 Console에도 오류가 없어요", RED, 3, 26, lead=False, w=604))
W("enoappend", o, "li를 만들고 글자까지 넣었는데 append를 빼먹었어요. 오류는 나지 않아요. 반복문은 네 번 돌면서 li를 네 개 만들었지만 어디에도 붙이지 않았어요. 그래서 ul은 비어 있고 화면에는 메뉴판 제목만 남아요. 오류가 없는데 화면에 아무것도 안 나오면 Elements에서 ul 안을 열어 보고, 만든 요소를 붙였는지 확인해요." + ELS + SHOT + PRET)

o = [sec("edot")] + head(P5, "classList.add에 점을 넣으면 모양이 안 바뀌어요", RED)
ed5 = ed("edot", "main.js", 96, 210, 1000, fs=30)
o.append(ed5.html())
pre = ed5.lines[1]
o.append(ed5.ringw(1, 1, pre[:pre.index('".soldout"')], '".soldout"', RED))
eld = Els(96, ed5.top + ed5.h + 40, 1000, by_id(dom("edot"), "menu"), fs=24, attrs=rise(2))
li_i = eld.find(lambda n: ("id", "latte") in [tuple(x) for x in n.get("attrs", [])])
eld.marks, eld.mark_order = {li_i: RED}, 2
o.append(eld.html())
bd = Browser(1180, 210, 644, shot("edot"), attrs=rise(2))
o.append(bd.html())
o.append(tag(1180, bd.top + bd.h + 46, "class 이름이 .soldout이 돼서 CSS가 못 알아봐요", RED, 2, 26, lead=False, w=644))
o.append(tag(1180, bd.top + bd.h + 140, '고치기: classList.add("soldout")', GR, 3, 28, lead=False, w=644))
W("edot", o, "CSS에서 .soldout으로 적던 습관대로 점을 넣으면 오류는 안 나지만 모양이 그대로예요. Elements를 보면 class=\".soldout\"처럼 점까지 class 이름이 됐어요. CSS의 .soldout은 이름이 soldout인 class를 고르는 선택자라서 이 li를 못 알아봐요. querySelector는 선택자를 받아서 점을 붙이고, classList는 class 이름을 받아서 점을 안 붙여요. 헷갈리면 Elements에서 class 칸을 확인해요." + ELS + SHOT + PRET)

o = [sec("esrc")] + head(P5, "script 파일 이름이 틀리면 Console에 404가 떠요", RED)
a = find_line("esrc", "index.html", "<script")
es5 = ed("esrc", "index.html", 96, 210, 1000, fs=26, a=a - 2, b=a + 2, dedent=2)
o.append(es5.html())
pre = es5.lines[2]
o.append(es5.ringw(1, 2, pre[:pre.index("mian.js")], "mian.js", RED))
cs = Con(96, es5.top + es5.h + 40, 1000, con_rows("esrc"), 24, attrs=rise(2))
o.append(cs.html())
o.append(tag(96, cs.top + cs.h + 46, "404는 그런 파일이 없다는 뜻이에요 (56)", RED, 2, 28, lead=False))
o.append(tag(96, cs.top + cs.h + 100, "고치기: 파일 목록의 이름과 한 글자씩 맞춰 봐요", GR, 3, 28, lead=False))
bsr = Browser(1180, 210, 644, shot("esrc"), attrs=rise(2))
o.append(bsr.html())
o.append(tag(1180, bsr.top + bsr.h + 46, "main.js가 아예 안 돌아서 제목도 그대로예요", GRAY, 2, 26, lead=False, w=644))
W("esrc", o, "main.js를 mian.js로 잘못 적었어요. 브라우저는 127.0.0.1:3000/mian.js를 달라고 했다가 404를 받아요. 56에서 그림 경로가 틀렸을 때 본 그 404예요. main.js는 아예 읽히지 않아서 화면은 HTML 그대로이고, JS 오류도 없어요. 화면이 하나도 안 바뀌면 Console에서 404 줄부터 찾아요. 파일 이름과 폴더 위치를 VS Code 파일 목록과 맞춰 봐요." + " Console 줄은 Chromium이 이 페이지를 열 때 실제로 남긴 기록이에요. Live Preview 서버도 없는 파일에는 404를 돌려줘요." + SHOT + PRET)

# =====================================================================================================================
# Part 6: real cases
# =====================================================================================================================
P6 = "6. 실제 상황"
o = [sec("xcount")] + head(P6, "filter와 length로 주문 가능한 메뉴 수를 보여 줘요", GR)
c0 = find_line("xcount", "main.js", "const ready")
exc = ed("xcount", "main.js", 96, 210, 1120, fs=22, a=c0, b=c0 + 4)
o.append(exc.html())
o.append(exc.lsp(1, 0, 2))
o.append(exc.lsp(2, 2, 2))
o.append(lspot_off(3))
o.append(tag(96, exc.top + exc.h + 40, "앞 줄(1~17)은 품절 장의 메뉴판 코드 그대로예요", GRAY, None, 24, lead=False))
o.append(tag(96, exc.top + exc.h + 90, "filter는 70, 고른 배열의 length가 개수예요", OR, 1, 26, lead=False))
bx = Browser(1260, 210, 564, shot("xcount"), attrs=rise(2))
o.append(bx.html())
cn = by_id(dom("xcount"), "count")
o.append(box(3, *bx.rect(cn["trect"], 6), CHG, 4, 8))
o.append(tag(1260, bx.top + bx.h + 46, "품절이 바뀌면 숫자도 같이 바뀌어요", CHG, 3, 26, lead=False, w=564))
W("xcount", o, "메뉴판 아래에 주문 가능한 메뉴와 품절 메뉴가 몇 개인지 보여 줘요. 70에서 배운 filter로 품절이 아닌 메뉴만 고른 ready와 품절인 메뉴만 고른 sold를 만들어요. 고른 배열의 length가 개수예요. id가 count인 p를 찾아 템플릿 문자열로 글자를 넣어요. 배열에서 라떼의 soldOut을 false로 바꾸면 메뉴판의 줄과 이 숫자가 함께 바뀌어요. 개수를 손으로 세어 적지 않아도 돼요." + SHOT + PRET, ("p6", "실제 상황"))

o = [sec("xtoday")] + head(P6, "번호 하나만 바꾸면 오늘의 메뉴가 바뀌어요", GR)
t0 = find_line("xtoday2", "main.js", "const pick")
ex2 = ed("xtoday2", "main.js", 96, 210, 1110, fs=25, a=t0, b=t0 + 3)
o.append(ex2.html())
pre = ex2.lines[0]
o.append(ex2.ringw(1, 0, pre[:pre.index("2")], "2", OR))
o.append(cells(96, ex2.top + ex2.h + 110, ["아메리카노", "라떼", "모카", "녹차"], w=250, h=88, fs=26, attrs=[rise(1)] * 4))
o.append(tag(96, ex2.top + ex2.h + 260, "menus[2]는 세 번째 칸, 모카예요 (70)", BL, 1, 26, lead=False))
o.append(tag(96, ex2.top + ex2.h + 316, "3으로 바꾸면 녹차예요", OR, 3, 26, lead=False))
by2 = Browser(1260, 210, 564, shot("xtoday2"), attrs=rise(2))
by3 = Browser(1260, 210 + by2.h + 90, 564, shot("xtoday3"), h_css=by2.h_css, attrs=rise(3))
o.append(sat_label(1260, 176, "menus[2]", BL, rise(2)))
o.append(by2.html())
o.append(sat_label(1260, by3.top - 34, "menus[3]", OR, rise(3)))
o.append(by3.html())
for b_, nm in ((by2, "xtoday2"), (by3, "xtoday3")):
    o.append(box(2 if b_ is by2 else 3, *b_.rect(by_id(dom(nm), "today")["trect"], 5), CHG, 4, 8))
W("xtoday", o, "오늘의 메뉴를 배열에서 골라 보여 줘요. menus[2]는 70에서 배운 번호로 꺼내기라서 세 번째 칸인 모카예요. 꺼낸 객체의 name과 price를 템플릿 문자열로 이어 #today에 넣어요. 내일은 번호만 3으로 바꾸면 녹차가 나와요. 이름과 가격을 두 군데 적지 않으니, 메뉴판의 가격을 고치면 오늘의 메뉴 가격도 같이 맞아요." + SHOT + PRET)

o = [sec("xfinal")] + head(P6, "오늘 배운 다섯 가지로 메뉴판 페이지를 완성해요", GR)
efn = ed("final", "main.js", 96, 196, 1060, fs=18)
o.append(efn.html())
BANDS = [(0, 6, BL, "데이터 (70)"), (7, 17, JSC, "메뉴판: 찾기, 만들기, class, 붙이기"), (18, 22, OR, "개수"), (23, 26, GR, "오늘의 메뉴")]
for k, (a_, b_, c_, lab) in enumerate(BANDS):
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{efn.left + efn.w + 14}px;top:{efn.ly(a_):.0f}px;width:6px;height:{(b_ - a_) * efn.fs * efn.lh:.0f}px;border-radius:3px;background:{c_}"></div>')
    o.append(p(f"position:absolute;left:{efn.left + efn.w + 32}px;top:{efn.ly(a_) - 2:.0f}px;width:150px;font-size:21px;font-weight:700;line-height:1.3;color:{c_};word-break:keep-all", e(lab), rise(1 + k)))
bfn = Browser(1340, 196, 484, shot("final"), attrs=rise(5))
o.append(bfn.html())
W("xfinal", o, "오늘 배운 것을 모두 모은 main.js예요. 맨 위는 70의 메뉴 배열이에요. 그 아래 메뉴판은 querySelector로 ul을 찾고, 반복문 안에서 createElement로 li를 만들고, textContent로 글자를 넣고, 품절이면 classList로 class를 붙이고, append로 붙여요. 그 아래는 개수 줄, 맨 아래는 오늘의 메뉴예요. 데이터는 맨 위 한 곳에 있고, 나머지는 그 데이터를 화면에 옮기는 코드예요. 가격이나 품절이 바뀌면 배열만 고치고 저장하면 Live Preview가 다시 불러서 화면 전체가 맞춰져요." + SHOT + PRET)

# =====================================================================================================================
# end
# =====================================================================================================================
o = [sec("vs")] + head("정리", "node로 돌릴 때와 브라우저에서 돌릴 때")
VS = [("실행", "node main.js", "Live Preview로 index.html 열기"), ("결과가 나오는 곳", "VS Code 터미널", "브라우저 화면, F12 Console"),
      ("document", "없어요 (ReferenceError)", "있어요, HTML로 만든 DOM"), ("console.log", "터미널에 찍혀요", "F12 Console에 찍혀요"),
      ("다시 돌리기", "저장하고 node main.js", "저장하면 Live Preview가 다시 불러요"), ("공통", "변수, if, for, 함수, 배열, 객체 (66~72)", "똑같이 돌아요")]
o.append(p(f"position:absolute;left:556px;top:210px;font-size:30px;font-weight:900;color:{GRAY}", "Node.js (66~72)"))
o.append(p(f"position:absolute;left:1190px;top:210px;font-size:30px;font-weight:900;color:{DOMC}", "브라우저 (74부터)"))
rows_ = []
for k, (a_, b_, c_) in enumerate(VS):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:460px;font-size:30px;font-weight:700;color:{INK}", e(a_)) + p(f"width:634px;font-size:28px;color:{SUB};word-break:keep-all;padding-right:24px", e(b_))
                 + p(f"flex:1;font-size:28px;color:{DOMC};font-weight:700;word-break:keep-all", e(c_)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:270px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("vs", o, "지금까지 쓴 node와 오늘 쓴 브라우저를 나란히 봐요. node는 터미널에서 돌고 결과도 터미널에 나와요. 브라우저는 HTML과 같이 돌고, 결과는 화면과 F12 Console에 나와요. document는 브라우저에만 있어요. 변수, if, for, 함수, 배열, 객체처럼 66부터 72까지 배운 문법은 어디서나 똑같아요. 화면을 다루는 일만 브라우저 몫이에요. 76부터 다시 node로 돌리는 챕터도 있어서, 무엇을 할 때 어디서 돌리는지 이 표로 구분해요.", ("end", "정리"))

o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("document is not defined", "node main.js로 실행했어요", "Live Preview로 index.html을 열어요"),
      ("Cannot set properties of null", "querySelector가 못 찾았어요", "script 자리, 선택자의 # . 을 봐요"),
      ("화면이 하나도 안 바뀌어요", "main.js가 안 읽혔어요", "Console의 404 줄, 파일 이름을 봐요"),
      ("오류 없이 목록이 비어요", "append를 빼먹었어요", "Elements에서 ul 안을 열어 봐요"),
      ("class를 붙였는데 모양이 그대로", "class 이름에 점을 넣었어요", 'classList.add("soldout")'),
      ("고친 내용이 안 나와요", "저장하지 않았어요", "탭의 흰 점을 보고 저장해요"),
      ("Console에서 바꾼 게 사라져요", "새로고침하면 처음부터 다시 돌아요", "남길 코드는 main.js에 적어요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:740px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1290px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a_, b_, c_) in enumerate(TR):
    mono_a = a_[0].isascii()
    rows_.append(f'<div style="height:92px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:644px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{25 if mono_a else 28}px;font-weight:700;color:{RED}", e(a_))
                 + p(f"width:550px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b_))
                 + p(f"flex:1;font-family:{MONO if c_.startswith('classList') else SANS};font-size:26px;line-height:1.4;font-weight:700;color:{GR}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. document is not defined는 node로 돌렸다는 뜻이니 브라우저에서 열어요. Cannot set properties of null은 querySelector가 못 찾았다는 뜻이에요. script가 head에 있는지, 선택자에 샵과 점을 맞게 붙였는지 봐요. 화면이 하나도 안 바뀌면 main.js가 안 읽혔을 수 있으니 Console에서 404를 찾아요. 오류가 없는데 이상하면 Elements를 열어 DOM을 직접 봐요. 오늘 본 함정 셋은 오류 없이 화면만 달랐어요.")

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("태그 하나 찾기", "querySelector", 'document.querySelector("#today")', JSC),
      ("태그 안 글자 읽기, 바꾸기", "textContent", 'today.textContent = "오늘의 메뉴: 모카";', CHG),
      ("CSS class 붙이기, 떼기", "classList", 'li.classList.add("soldout");', CSSC),
      ("새 태그 만들기", "createElement", 'const li = document.createElement("li");', OR),
      ("만든 태그를 맨 끝에 붙이기", "append", "menuList.append(li);", OR),
      ("배열을 화면 목록으로", "for...of + 위 셋", "for (const m of menus) { … }", BL)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:560px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:360px;font-family:{MONO};font-size:28px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:25px;color:{SUB};white-space:pre", light(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "다음 75")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "이벤트: 버튼을 누르거나 글자를 칠 때 함수를 불러서, 오늘 배운 DOM 바꾸기를 그때그때 해요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 태그 하나를 찾을 때는 querySelector, 글자를 읽거나 바꿀 때는 textContent, 모양을 바꿀 때는 classList로 CSS class를 붙이고 떼요. 새 태그는 createElement로 만들고 append로 붙여요. 배열을 화면 목록으로 만들 때는 for...of 안에서 만들고 꾸미고 붙여요. 오늘 코드는 페이지를 열 때 한 번만 돌았어요. 다음 75에서는 버튼을 누를 때마다 돌게 만들어요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "DOM에서 자주 쓰는 줄")
CA = [("태그로 찾기", 'document.querySelector("h1")'), ("class로 찾기", 'document.querySelector(".notice")'), ("id로 찾기", 'document.querySelector("#today")'),
      ("없으면", "null"), ("변수에 담기", 'const today = document.querySelector("#today");'), ("글자 읽기", "today.textContent"),
      ("글자 바꾸기", "today.textContent = `오늘의 메뉴: ${pick}`;"), ("class 붙이기", 'li.classList.add("soldout");'), ("class 떼기", 'li.classList.remove("soldout");')]
CB = [("만들기", 'const li = document.createElement("li");'), ("꾸미기", 'li.textContent = "녹차 4800원";'), ("붙이기", "menuList.append(li);"),
      ("배열로 목록", "for (const m of menus) { … append … }"), ("script 자리", '<script src="main.js"></script>  body 맨 끝'), ("결과 보기", "F12  Console, Elements 탭"),
      ("소스 보기", "Ctrl+U  (Mac Cmd+Option+U)"), ("Console 시험", '> document.querySelector("#today")')]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a_, b_) in enumerate(rows):
        y = 250 + k * 70
        code = light(b_) if not b_.startswith(("<", "F12", "Ctrl", ">")) else f'<span style="color:{INK}">{e(b_)}</span>'
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:70px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:200px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a_))
                   + p(f"flex:1;font-family:{MONO};font-size:22px;color:{INK};white-space:pre", code) + '</div>')
    return out


o += sheet(96, "찾고 바꾸기", JSC, CA)
o += sheet(984, "만들고 붙이기", OR, CB)
W("cheatsheet", o, "DOM에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 찾고 바꾸기, 오른쪽은 만들고 붙이기예요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요.")

# ---------- order and toc ----------
PARTS = [("Globe", WEB, "브라우저에서 JS 돌리기", "why", "source"), ("Search", BL, "요소 찾기", "tree", "contry"),
         ("Wrench", CHG, "글자와 class 바꾸기", "textread", "classrm"), ("Tool", OR, "요소 만들어 붙이기", "create", "hand"),
         ("Warning", RED, "오류와 함정", "ehead", "esrc"), ("Star", GR, "실제 상황", "xcount", "xfinal")]
SECTIONS["p3"] = {"description": "글자와 class 바꾸기", "start": "textread"}
SECTIONS["p4"] = {"description": "요소 만들어 붙이기", "start": "create"}
SECTIONS["p5"] = {"description": "오류와 함정", "start": "ehead"}
want = ["cover", "toc", "why", "split", "node", "big", "setup", "smallest", "source",
        "tree", "qs", "qsfirst", "contry", "textread", "textwrite", "classadd", "classrm",
        "create", "append", "loop", "soldout", "hand", "ehead", "ehash", "enoappend", "edot", "esrc",
        "xcount", "xtoday", "xfinal", "vs", "trouble", "recap", "cheatsheet"]
if sorted(want) == sorted(ORDER):
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a_, b_) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a_, 0)}–{page.get(b_, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("setup", 0)}쪽은 실습 준비, {page.get("vs", 0)}–{page.get("cheatsheet", 0)}쪽은 비교, 막힐 때, 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 HTML과 JS를 왜 파일로 나누는지, 왜 브라우저에서 돌리는지부터 봐요. 2파트는 DOM에서 요소를 찾는 querySelector, 3파트는 글자를 바꾸는 textContent와 모양을 바꾸는 classList예요. 4파트는 새 태그를 만드는 createElement와 붙이는 append로 배열에서 메뉴판을 만들어요. 5파트는 자주 나는 오류와 오류 없이 화면만 이상한 함정, 6파트는 개수 줄, 오늘의 메뉴, 완성한 메뉴판 페이지예요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T06:00:00Z"}, "lists": "js", "title": "JS 9: DOM으로 화면 바꾸기", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
