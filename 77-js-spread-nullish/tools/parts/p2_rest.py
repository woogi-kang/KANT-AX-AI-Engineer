# =====================================================================================================================
# Part 2: rest parameters
# =====================================================================================================================
P2 = "2. 나머지 매개변수"

# ---- why-rest: the problem
o = [sec("why-rest")] + head(P2, "몇 잔을 계산할지 모르는데, 매개변수는 몇 개 만들어야 할까요?", RED)
ed, con = pair("whyrest", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 4, 8))
SW, SH, XS = 190, 76, 300
ROWS = [("total(4500, 5000, 5500)", ["4500", "5000", "5500"], [], "15000", GR, 1),
        ("total(4500, 5000)", ["4500", "5000", "undefined"], [], "NaN", RED, 2),
        ("total(4500, 5000, 5500, 4800)", ["4500", "5000", "5500"], ["4800"], "15000", RED, 3)]
for j, n_ in enumerate(("a", "b", "c")):
    o.append(p(f"position:absolute;left:{XS + j * (SW + 20)}px;top:560px;width:{SW}px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:{KEY}", n_))
for k, (call, slots, extra, res, col, od) in enumerate(ROWS):
    y = 610 + k * 104
    o.append(p(f"position:absolute;left:96px;top:{y + 22}px;width:190px;font-size:24px;font-weight:700;color:{GRAY}", ["세 잔", "두 잔", "네 잔"][k], rise(od)))
    for j, v in enumerate(slots):
        empty = v == "undefined"
        o.append(one(XS + j * (SW + 20), y, SW, SH, v, EMPTY if empty else BL, od, "rise", 24, bg="#EEF0F3" if empty else "#FFFFFF", tcol=GRAY if empty else INK))
    for j, v in enumerate(extra):
        o.append(one(XS + 3 * (SW + 20) + 40, y, SW, SH, v, RED, od, "rise", 24, bg="#FDECEC", tcol=RED))
        o.append(f'<div{fade(od)} style="position:absolute;left:{XS + 3 * (SW + 20) + 40 + 14}px;top:{y + SH / 2 - 2:.0f}px;width:{SW - 28}px;height:4px;background:{RED}"></div>')
    o.append(p(f"position:absolute;left:{XS + 4 * (SW + 20) + 80}px;top:{y + 16}px;font-family:{MONO};font-size:32px;font-weight:700;color:{col}", "→ " + res, rise(od)))
o.append(tag(1430, 610 + 104 + 38, "c가 비어서 undefined를 더했어요", RED, 2, 26))
o.append(tag(1430, 610 + 208 + 38, "넷째 값은 받을 칸이 없어 버려졌어요", RED, 3, 26))
o.append(caption("69에서 본 대로 모자라면 undefined, 남으면 버려져요.", 940, 4))
W("why-rest", o, "잔 값을 모두 더하는 total 함수를 만들었어요. 매개변수를 a, b, c 세 개로 만들어서 세 잔일 때는 맞아요. 두 잔이면 c가 비어서 undefined를 더하니 NaN이 나와요. 네 잔이면 넷째 값 4800은 받을 칸이 없어서 버려지고, 15000이라고 틀린 합계가 나와요. 69에서 인자가 모자라면 undefined, 남으면 버려진다고 배운 그대로예요. 손님마다 잔 수가 다른데 매개변수 수를 미리 정할 수가 없어요." + REAL + PRET, ("p2", "나머지 매개변수"))

# ---- rest1
o = [sec("rest1")] + head(P2, "매개변수 앞에 ...를 붙이면 들어온 값을 모두 배열로 모아요")
ed, con = pair("rest1", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 0, bar=REST))
o.append(ed.under(1, 0, "function total(", "...prices", REST, 5))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, REST, 4, 8))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, REST, 4, 8))
o.append(box(4, con.left + 6, con.ry(4) + 2, con.w - 12, con.ys[4][1] - 4, GRAY, 4, 8))
o.append(lspot_off(5))
YA, AW = 690, 180
o.append(p(f"position:absolute;left:96px;top:{YA - 70}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "total(4500, 5000, 5500, 4800)", fade(2)))
for j, v in enumerate(["4500", "5000", "5500", "4800"]):
    o.append(f'<p id="ra{j}" style="position:absolute;left:{96 + tw("total(", 28) + j * tw("4500, ", 28):.0f}px;top:{YA - 70}px;width:{tw("4500", 28):.0f}px;height:40px"></p>')
o.append(p(f"position:absolute;left:96px;top:{YA + 20}px;font-family:{MONO};font-size:28px;font-weight:700;color:{REST}", "prices", fade(3)))
o.append(cells(260, YA + 10, ["4500", "5000", "5500", "4800"], w=AW, h=76, fs=26, color=REST, idxfs=22, attrs=[fly(3, f"ra{j}") for j in range(4)]))
o.append(tag(260 + 4 * AW + 30, YA + 48, "몇 개가 와도 배열 하나에 담겨요", REST, 3, 28))
o.append(tag(96, YA + 150, "배열이니까 71의 reduce로 더해요. 하나도 안 오면 빈 배열 [ ]이에요", INK, 4, 28, lead=False))
o.append(why("매개변수를 a, b, c로 정해 두면 잔 수가 바뀔 때마다 함수를 고쳐야 해요.", 6, REST))
W("rest1", o, "매개변수 이름 앞에 점 세 개를 붙이면, 함수를 부를 때 들어온 인자를 모두 배열 하나에 모아 줘요. 이걸 나머지 매개변수라고 불러요. total(4500, 5000)이면 prices는 두 칸, 네 개를 넘기면 네 칸 배열이에요. 아무것도 안 넘기면 빈 배열이에요. prices가 진짜 배열이라서 71에서 배운 reduce로 바로 합계를 구해요. 이제 잔 수가 달라져도 함수를 고칠 필요가 없어요." + REAL + PRET)

# ---- rest2
o = [sec("rest2")] + head(P2, "앞 매개변수부터 채우고, 남은 값만 ...menus에 모여요")
ed, con = pair("rest2", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 0, bar=REST))
o.append(ed.under(1, 0, "function receipt(", "name", BL, 5))
o.append(ed.under(2, 0, "function receipt(name, ", "...menus", REST, 5))
o.append(lspot_off(3))
YC = 640
call = 'receipt("하늘", "라떼", "모카", "녹차")'
o.append(p(f"position:absolute;left:96px;top:{YC - 60}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", e(call)))
pre = 'receipt('
for j, v in enumerate(['"하늘"', '"라떼"', '"모카"', '"녹차"']):
    o.append(f'<p id="rc{j}" style="position:absolute;left:{96 + tw(pre, 30):.0f}px;top:{YC - 60}px;width:{tw(v, 30):.0f}px;height:42px"></p>')
    pre += v + ", "
o.append(p(f"position:absolute;left:96px;top:{YC + 74}px;font-family:{MONO};font-size:28px;font-weight:700;color:{BL}", "name", fade(1)))
o.append(one(250, YC + 50, 190, 76, "하늘", BL, 1, "fly", 26, src="rc0"))
o.append(p(f"position:absolute;left:520px;top:{YC + 74}px;font-family:{MONO};font-size:28px;font-weight:700;color:{REST}", "menus", fade(2)))
o.append(cells(680, YC + 50, ["라떼", "모카", "녹차"], w=180, h=76, fs=26, color=REST, idxfs=22, attrs=[fly(2, f"rc{j}") for j in (1, 2, 3)]))
o.append(tag(96, YC + 200, "첫 값은 name에, 나머지는 모두 menus 배열에 들어가요", INK, 2, 28, lead=False))
o.append(tag(1260, YC + 88, "...는 맨 뒤 하나만", RED, 3, 28))
o.append(caption("receipt(\"바다\", \"아메리카노\")처럼 한 잔이어도 menus는 한 칸 배열이에요.", 940, 3))
W("rest2", o, "보통 매개변수와 나머지 매개변수를 같이 쓸 수도 있어요. 앞에 적은 name부터 차례로 채우고, 남은 인자만 menus 배열에 모아요. 하늘님이 세 잔을 시키면 name은 하늘, menus는 라떼, 모카, 녹차예요. 바다님이 한 잔만 시켜도 menus는 한 칸짜리 배열이라 length와 for...of를 똑같이 써요. 남은 값을 모으는 거라서 점 세 개는 매개변수 맨 뒤에 하나만 적을 수 있어요. 앞에 적으면 생기는 오류는 5파트에서 봐요." + REAL + PRET)

# ---- rest-vs-spread
o = [sec("restspread")] + head(P2, "같은 점 세 개, 만들 때는 모으고 부를 때는 펼쳐요")
ed, con = pair("restspread", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 0, bar=REST))
o.append(ed.lsp(2, 4, bar=SPR))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, SPR, 4, 8))
o.append(ed.lsp(3, 5, bar=RED))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(lspot_off(4))
# two panels: gather and spread
YP = 590
for k, (lab, code, col, od, gather) in enumerate([("함수를 만들 때 (매개변수 자리)", "function total(...prices)", REST, 1, True), ("함수를 부를 때 (값 자리)", "total(...cart)", SPR, 2, False)]):
    x0 = 96 + k * 600
    o.append(p(f"position:absolute;left:{x0}px;top:{YP}px;font-size:26px;font-weight:700;color:{GRAY}", lab, fade(od)))
    o.append(p(f"position:absolute;left:{x0}px;top:{YP + 44}px;font-family:{MONO};font-size:28px;font-weight:700;color:{col}", e(code), fade(od)))
    ys = [YP + 120, YP + 170, YP + 220]
    if gather:
        for j, v in enumerate(["4500", "5000", "5500"]):
            o.append(p(f"position:absolute;left:{x0}px;top:{ys[j] - 18}px;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", v, fade(od)))
            o.append(link(od, x0 + 90, ys[j], x0 + 250, YP + 170, col, 4))
        o.append(one(x0 + 260, YP + 135, 260, 70, "[4500, 5000, 5500]", col, od, "fade", 22))
        o.append(p(f"position:absolute;left:{x0 + 260}px;top:{YP + 220}px;font-size:28px;font-weight:900;color:{col}", "모아요", fade(od)))
    else:
        o.append(one(x0, YP + 135, 260, 70, "[4500, 5000, 5500]", col, od, "fade", 22))
        for j, v in enumerate(["4500", "5000", "5500"]):
            o.append(link(od, x0 + 270, YP + 170, x0 + 420, ys[j], col, 4))
            o.append(p(f"position:absolute;left:{x0 + 430}px;top:{ys[j] - 18}px;font-family:{MONO};font-size:26px;font-weight:700;color:{INK}", v, fade(od)))
        o.append(p(f"position:absolute;left:{x0}px;top:{YP + 220}px;font-size:28px;font-weight:900;color:{col}", "펼쳐요", fade(od)))
o.append(tag(1300, YP + 40, "펼치지 않고 배열을 넘기면", RED, 3, 28, lead=False))
o.append(tag(1300, YP + 90, "prices = [ [4500, 5000, 5500] ]", RED, 3, 26, lead=False, mono=True))
o.append(tag(1300, YP + 140, "0 + 배열이 글자로 붙어요 (67)", RED, 3, 26, lead=False))
o.append(caption("71의 const [h, ...rest] = xs도 남은 칸을 모으는 쪽이에요.", 940, 4))
W("restspread", o, "점 세 개는 자리에 따라 하는 일이 반대예요. 함수를 만드는 괄호, 즉 매개변수 자리에서는 흩어진 값을 배열로 모아요. 함수를 부르는 괄호, 즉 값 자리에서는 배열을 값 하나하나로 펼쳐요. 그래서 cart 배열을 total에 넘길 때는 total(...cart)로 펼쳐야 세 값이 따로 들어가 15000이 나와요. 펼치지 않으면 prices에 배열이 통째로 한 칸 들어가요. reduce가 0에 배열을 더하면서 67에서 본 것처럼 글자로 이어 붙여 0과 4500,5000,5500이 붙은 이상한 값이 나와요. 71의 구조 분해에서 ...rest로 남은 칸을 모은 것도 모으는 쪽이에요." + REAL + PRET)
