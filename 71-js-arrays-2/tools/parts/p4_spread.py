# =====================================================================================================================
# Part 4: spread and destructuring
# =====================================================================================================================
P4 = "4. 펼치기와 구조 분해"
DOTS = "#5A3BB8"

# ---- spread1
o = [sec("spread1")] + head(P4, "점 세 개 ...를 붙이면 배열을 펼쳐서 넣어요")
ed, con = pair("spread1", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 3, bar=DOTS))
o.append(ed.under(2, 3, "const all = [", "...hot, ...cold", DOTS, 5))
o.append(ed.lsp(3, 4, bar=GR))
o.append(ed.under(4, 4, "const more = [", "...hot", DOTS, 5))
o.append(lspot_off(5))
W_, XH, XC, Y1, Y2 = 190, 100, 640, 640, 850
o.append(p(f"position:absolute;left:{XH}px;top:{Y1 - 54}px;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", "hot"))
o.append(p(f"position:absolute;left:{XC}px;top:{Y1 - 54}px;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", "cold"))
for k, nm in enumerate(["아메리카노", "라떼"]):
    o.append(one(XH + k * W_, Y1, W_, 76, nm, IDX, None, "fade", 22, did=f"h{k}"))
for k, nm in enumerate(["에이드", "스무디"]):
    o.append(one(XC + k * W_, Y1, W_, 76, nm, TEAL, None, "fade", 22, did=f"c{k}"))
XA2, XM = 100, 960
o.append(p(f"position:absolute;left:{XA2}px;top:{Y2 - 54}px;font-family:{MONO};font-size:26px;font-weight:700;color:{DOTS}", "all", fade(2)))
for k, (nm, src, col) in enumerate([("아메리카노", "h0", IDX), ("라떼", "h1", IDX), ("에이드", "c0", TEAL), ("스무디", "c1", TEAL)]):
    o.append(one(XA2 + k * W_, Y2, W_, 76, nm, col, 2, "fly", 22, src))
o.append(p(f"position:absolute;left:{XM}px;top:{Y2 - 54}px;font-family:{MONO};font-size:26px;font-weight:700;color:{GR}", "more", fade(4)))
for k, (nm, src, col) in enumerate([("아메리카노", "h0", IDX), ("라떼", "h1", IDX)]):
    o.append(one(XM + k * W_, Y2, W_, 76, nm, col, 4, "fly", 22, src))
o.append(one(XM + 2 * W_, Y2, W_, 76, "모카", GR, 4, "fade", 22, bg="#E3F3E9"))
o.append(pybox(con.left, con.top + con.h + 30, 1824 - con.left, ["all = hot + cold   # 13"], "파이썬은 + 로 이었어요", 26, None, rise(5)))
W("spread1", o, "배열 앞에 점 세 개를 붙이면 배열의 칸을 하나씩 펼쳐서 넣어요. 이름은 펼치기 문법이라고 불러요. 대괄호 안에서 hot과 cold를 펼치면 네 칸짜리 새 배열 all이 만들어져요. 파이썬 13에서 두 리스트를 + 로 이었던 일이에요. 펼친 칸 뒤에 다른 값을 적으면 이어서 넣을 수도 있어요. 4번 줄은 hot의 두 칸 뒤에 모카를 붙여 more를 만들었어요. 원래 배열 hot과 cold는 그대로예요." + REAL + PRET, ("p4", "펼치기와 구조 분해"))

# ---- spread2
o = [sec("spread2")] + head(P4, "b = a는 복사가 아니에요. 복사는 [...a]예요", RED)
ed, con = pair("spread2", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 2, bar=RED))
o.append(ed.lsp(2, 3, bar=GR))
o.append(ed.lsp(3, 4, bar=OR))
o.append(lspot_off(4))
XN, XB, Y1, Y2, WW = 120, 600, 640, 850, 200
# the array that a and b share
o.append(f'<div style="position:absolute;left:{XB - 24}px;top:{Y1 - 24}px;width:{3 * WW + 48}px;height:124px;border-radius:16px;background:rgba(166,51,49,0.06);border:3px dashed {RED}"></div>')
for k, nm in enumerate(["라떼", "모카"]):
    o.append(one(XB + k * WW, Y1, WW, 76, nm, IDX, None, "fade", 24))
o.append(one(XB + 2 * WW, Y1, WW, 76, "녹차", OR, 4, "fly", 24, src="push-src", bg="#FBEBD2"))
o.append(f'<p id="push-src" style="position:absolute;left:{ed.cx(3, "b.push(")}px;top:{ed.ly(3)}px;width:1px;height:1px"></p>')
for k, nm in enumerate(["라떼", "모카"]):
    o.append(one(XB + k * WW, Y2, WW, 76, nm, GR, None, "fade", 24))
o.append(f'<div style="position:absolute;left:{XB - 24}px;top:{Y2 - 24}px;width:{2 * WW + 48}px;height:124px;border-radius:16px;background:rgba(31,138,76,0.06);border:3px dashed {GR}"></div>')
for nm, y, c, o_ in [("a", Y1 - 24, INK, 1), ("b", Y1 + 36, INK, 1), ("c", Y2 + 20, INK, 2)]:
    o.append(f'<div{rise(o_)} style="position:absolute;left:{XN}px;top:{y}px;width:90px;height:56px;box-sizing:border-box;border-radius:28px;background:{INK};color:#FFFFFF;font-family:{MONO};font-size:28px;font-weight:700;line-height:56px;text-align:center">{nm}</div>')
for y, o_ in [(Y1 - 24 + 28, 1), (Y1 + 36 + 28, 1)]:
    o.append(link(o_, XN + 90, y, XB - 24, Y1 + 38, RED, 4))
o.append(link(2, XN + 90, Y2 + 48, XB - 24, Y2 + 38, GR, 4))
o.append(tag(XB + 3 * WW + 60, Y1 + 38, "a와 b는 같은 배열에 붙은 이름 두 개예요", RED, 1, 28))
o.append(tag(XB + 3 * WW + 60, Y1 + 90, "b에 push하면 a에서도 보여요", RED, 4, 28))
o.append(tag(XB + 2 * WW + 60, Y2 + 38, "c는 복사한 다른 배열이라 그대로예요", GR, 2, 28))
o.append(pybox(1260, 470, 564, ["b = a", "c = a.copy()   # 20"], "파이썬 20과 같은 일이에요", 24, None, rise(5)))
W("spread2", o, "b = a는 배열을 복사하는 게 아니에요. 같은 배열에 b라는 이름을 하나 더 붙인 거예요. 그래서 b에 녹차를 push하면 같은 배열이 바뀌니 a를 찍어도 녹차가 보여요. 배열을 복사하려면 대괄호 안에 [...a]처럼 펼치기를 써요. 새 배열이 만들어져서 c는 그대로 두 칸이에요. 파이썬 20에서 b = a와 a.copy()로 배운 것과 같은 일이에요. 앞에서 본 slice()도 복사였는데, 점 세 개가 더 짧아서 많이 써요." + REAL + PRET)

# ---- spread3
o = [sec("spread3")] + head(P4, "함수 괄호 안에서 펼치면 값을 하나씩 넘겨요")
ed, con = pair("spread3", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=DOTS))
o.append(ed.lsp(2, 2, bar=GR))
o.append(ed.lsp(3, 3, bar=RED))
o.append(lspot_off(4))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 5, 8))
RW = [("console.log(...prices)", "console.log(4500, 5000, 5500)", DOTS, 1), ("Math.max(...prices)", "Math.max(4500, 5000, 5500)", GR, 2), ("Math.max(prices)", "배열 하나를 넘기면 숫자로 못 읽어서 NaN이에요", RED, 3)]
o.append(p(f"position:absolute;left:96px;top:540px;font-size:26px;font-weight:700;color:{GRAY}", "펼치면 이렇게 풀려요", rise(1)))
for k, (a_, b_, c_, od) in enumerate(RW):
    y = 580 + k * 100
    o.append(f'<div{rise(od)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:88px;display:flex;flex-direction:row;align-items:center;gap:30px;border-top:2px solid {LINE}">'
             + p(f"width:620px;font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(a_))
             + p(f"font-size:36px;font-weight:900;color:{GRAY}", "=")
             + p(f"font-family:{MONO if k < 2 else SANS};font-size:{30 if k < 2 else 28}px;font-weight:700;color:{INK if k < 2 else RED}", e(b_)) + '</div>')
o.append(pybox(96, 900, 900, ["max(prices)   # 13"], "파이썬은 max()에 배열을 그대로 넘겨요", 26, None, rise(4)))
W("spread3", o, "함수를 부르는 괄호 안에서 펼치기를 쓰면 배열의 칸을 하나씩 따로 넘겨요. console.log(...prices)는 console.log(4500, 5000, 5500)과 같아서 값이 한 줄에 나란히 나와요. Math.max는 숫자를 하나씩 받아서 가장 큰 값을 돌려주는 함수라서, 배열을 펼쳐서 넘기면 5500이 나와요. 펼치지 않고 배열을 그대로 넘기면 숫자로 읽을 수 없어서 오류 없이 NaN이 나와요. 파이썬 13의 max(prices)는 배열을 그대로 받았지만 JS의 Math.max는 값을 하나씩 받아요." + REAL + PRET)

# ---- destr1
o = [sec("destr1")] + head(P4, "구조 분해는 배열의 칸을 변수에 한꺼번에 담아요")
ed, con = pair("destr1", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
Y1, WW, X0 = 660, 230, 150
o.append(p(f"position:absolute;left:{X0}px;top:{Y1 - 62}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus"))
o.append(cells(X0, Y1, ["아메리카노", "라떼", "모카", "녹차"], w=WW, h=76, fs=24, idxfs=22))
o.append(ed.lsp(1, 1, bar=IDX))
o.append(tint(1, X0, Y1, 2 * WW, 76, IDX, 0.25, 0))
o.append(ed.lsp(2, 2, bar=GR))
o.append(tint(2, X0 + 2 * WW, Y1, WW, 76, GR, 0.25, 0))
o.append(ed.lsp(3, 3, bar=OR))
o.append(f'<div{fade(3)} style="position:absolute;left:{X0-6}px;top:{Y1-6}px;width:{WW+12}px;height:88px;border-radius:10px;border:5px solid {OR}"></div>')
o.append(f'<div{fade(3)} style="position:absolute;left:{X0+WW-6}px;top:{Y1-6}px;width:{3*WW+12}px;height:88px;border-radius:10px;border:5px dashed {DOTS}"></div>')
o.append(lspot_off(4))
RR = [(1, "first = 아메리카노,  second = 라떼", IDX), (2, "앞 두 칸은 쉼표로 건너뛰고  third = 모카", GR), (3, "head = 아메리카노,  나머지는 others = [ 라떼, 모카, 녹차 ]", OR)]
for k, (od, tx, c_) in enumerate(RR):
    o.append(p(f"position:absolute;left:{X0}px;top:{Y1 + 100 + k * 56}px;font-family:{MONO};font-size:28px;font-weight:700;color:{c_}", e(tx), fade(od)))
o.append(pybox(1136, 700, 688, ["first, second, third, fourth = menus", "# 13"], "파이썬 13에서 꺼내 담던 것과 같아요", 24, None, rise(4)))
W("destr1", o, "구조 분해는 배열의 칸을 변수 여러 개에 한꺼번에 담는 문법이에요. const 뒤에 대괄호를 쓰고 이름을 적으면 앞 칸부터 차례로 담겨요. 2번 줄은 first에 아메리카노, second에 라떼가 담겨요. 쉼표만 적으면 그 칸은 건너뛰어서 3번 줄은 앞 두 칸을 건너뛰고 모카를 third에 담아요. 이름 앞에 점 세 개를 붙이면 나머지를 배열로 모아서 담아요. 4번 줄의 others는 라떼, 모카, 녹차가 든 배열이에요. 파이썬 13의 a, b, c = 튜플과 같은 일이에요." + REAL + PRET)

# ---- destr2
o = [sec("destr2")] + head(P4, "객체는 중괄호로 키 이름을 맞춰 꺼내 담아요")
ed, con = pair("destr2", 990, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=KEY))
o.append(lspot_off(2))
o.append(objcard(96, 540, 560, [("name", '"라떼"'), ("price", "5000"), ("hot", "true")], "latte", fs=30, tid="lat", rowh=70))
for k, (kk, vv, c_) in enumerate([("name", '"라떼"', KEY), ("price", "5000", KEY)]):
    y = 540 + int(30 * 1.7) + 70 * k + 35
    o.append(link(2, 660, y, 780, 580 + k * 120, KEY, 4))
    o.append(one(790, 560 + k * 120, 300, 80, f"{kk} = {vv}", KEY, 2, "fade", 26, bg="#EDE8F8"))
o.append(tag(1110, 600, "키 이름과 같은 변수가 생겨요", KEY, 2, 28))
o.append(tag(1110, 930, "hot은 안 꺼냈으니 변수가 없어요", GRAY, 2, 26))
LONG = ["const name = latte.name;", "const price = latte.price;"]
lg = Ed(1100, 710, 724, LONG, fs=26, attrs=rise(3), h=54 + 36 + 2 * 39 + 10)
o.append(lg.html())
o.append(p(f"position:absolute;left:1100px;top:{710 - 44}px;font-size:26px;font-weight:700;color:{GRAY}", "원래 긴 방법과 같아요", rise(3)))
W("destr2", o, "객체도 구조 분해를 해요. 이번에는 대괄호가 아니라 중괄호를 써요. 객체는 번호가 아니라 키 이름으로 꺼내니까 변수 이름을 키 이름과 똑같이 적어요. const 중괄호 name, price 뒤에 latte를 적으면 latte.name이 name에, latte.price가 price에 담겨요. 객체에 있어도 적지 않은 hot은 꺼내지 않아요. 오른쪽 두 줄은 같은 일을 원래 방법으로 쓴 거예요. 키가 많은 객체에서 몇 개만 꺼낼 때 편해요." + REAL + PRET)

# ---- destr3
o = [sec("destr3")] + head(P4, "for...of 괄호 안에서도 바로 풀어서 써요")
ed, con = pair("destr3", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 4, 3, bar=KEY))
o.append(ed.under(2, 4, "for (const ", "{ name, qty }", KEY, 5))
o.append(lspot_off(3))
o.append(p(f"position:absolute;left:96px;top:590px;font-size:28px;font-weight:700;color:{GRAY}", "구조 분해 없이 쓰면", rise(3)))
L2 = ["for (const item of cart) {", "  console.log(`${item.name} ${item.qty}잔`);", "}"]
lg = Ed(96, 640, 960, L2, fs=28, attrs=rise(3))
o.append(lg.html())
o.append(tag(96, 640 + lg.h + 40, "item. 을 매번 붙이지 않아도 돼요", KEY, 4, 30, lead=False))
o.append(pybox(1136, 560, 688, ["for name, qty in pairs:", "    print(name, qty)"], "파이썬 13의 for a, b in 튜플리스트와 비슷해요", 24, None, rise(5)))
W("destr3", o, "객체가 담긴 배열을 for...of로 돌 때, 칸 하나인 객체를 item 변수에 받고 item.name처럼 꺼냈어요. 변수 자리에 구조 분해를 쓰면 객체에서 필요한 키를 바로 꺼내서 name과 qty로 받아요. 템플릿 문자열 안에서 item. 을 매번 붙이지 않아도 돼요. 아래 코드는 같은 일을 구조 분해 없이 쓴 거예요. 70에서 Object.entries와 for...of로 대괄호 두 개를 풀어 쓴 것도 같은 구조 분해예요." + REAL + PRET)

# ---- py
o = [sec("py")] + head(P4, "JS와 파이썬을 나란히 놓고 봐요")
PYR = [("menus.slice(1, 3)", "menus[1:3]", "일부 뽑기 (13)", IDX), ("menus.splice(1, 2)", "del menus[1:3]", "원본에서 빼기 (13)", OR),
       ("prices.sort((a, b) => a - b)", "prices.sort()", "숫자 정렬 (22)", TEAL), ("cart.find((m) => …)", "(없어요)", "첫 칸 찾기", GR),
       ("prices.reduce((s, p) => s + p, 0)", "sum(prices)", "합계 (13)", OR), ("[...a, ...b]", "a + b", "이어 붙이기 (13)", DOTS),
       ("[...a]", "a.copy()", "복사 (20)", DOTS), ("const [x, y] = xs", "x, y = xs", "꺼내 담기 (13)", KEY)]
o.append(p(f"position:absolute;left:96px;top:190px;width:760px;font-size:26px;font-weight:700;color:{JSC}", "JS"))
o.append(p(f"position:absolute;left:860px;top:190px;width:520px;font-size:26px;font-weight:700;color:{PYC}", "파이썬"))
rows_ = []
for k, (a_, b_, c_, col) in enumerate(PYR):
    rows_.append(f'<div style="height:92px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:764px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:nowrap", e(a_))
                 + p(f"width:520px;font-family:{MONO};font-size:28px;color:{PYC};white-space:nowrap", e(b_))
                 + p(f"flex:1;font-size:28px;font-weight:700;color:{col}", e(c_)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:240px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(caption("모양은 달라도 하는 일은 같아요. 괄호 안 숫자는 파이썬 챕터 번호예요.", 990, 2))
W("py", o, "지금까지 본 것을 파이썬과 나란히 놓았어요. slice는 파이썬의 슬라이싱, splice는 del과 슬라이싱, sort는 22의 sort와 key, reduce의 합계는 sum이에요. find는 파이썬에 딱 맞는 짝이 없어서 비워 뒀어요. 펼치기는 리스트를 더하는 + 와 copy, 구조 분해는 13에서 꺼내 담던 a, b = 튜플과 같은 일이에요. 하는 일은 같고 문법 모양이 다르니, 파이썬에서 하던 걸 떠올리면 JS 문법을 쉽게 찾아요.")
