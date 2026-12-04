# =====================================================================================================================
# Part 1: object spread
# =====================================================================================================================
P1 = "1. 객체 펼치기"

# ---- why-copy: the problem first
o = [sec("why-copy")] + head(P1, "친구 주문을 복사해서 사이즈만 바꿨는데, 친구 것도 바뀌었어요", RED)
ed, con = pair("whycopy", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=RED))
o.append(ed.lsp(2, 2, bar=RED))
o.append(lspot_off(3))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 5, 8))
o.append(tag(con.left, con.top + con.h + 40, "base도 L이 됐어요", RED, 3, 28, lead=False))
# drawing: two names, one object
YN, XN, XO = 610, 120, 560
for k, nm in enumerate(["base", "myOrder"]):
    y = YN + k * 120
    o.append(f'<div{rise(1 + k)} style="position:absolute;left:{XN}px;top:{y}px;width:190px;height:60px;border-radius:30px;background:{INK};color:#FFFFFF;font-family:{MONO};font-size:28px;font-weight:700;line-height:60px;text-align:center">{nm}</div>')
    o.append(link(1 + k, XN + 190, y + 30, XO - 10, YN + 150, RED, 4))
ob, rt, oh = objbox(XO, YN - 20, 460, "주문 객체 하나", [("menu", '"라떼"'), ("size", '"M"'), ("shot", "1")], RED, 26, 60)
o.append(ob)
o.append(f'<p{fade(2)} style="position:absolute;left:{XO + 3 + 193}px;top:{rt(1) + 2}px;height:56px;width:200px;background:#FDECEC;font-family:{MONO};font-size:26px;font-weight:700;line-height:56px;color:{RED}">"L"</p>')
o.append(tag(XO + 500, YN + 70, "= 는 객체를 복사하지 않아요", RED, 2, 28))
o.append(tag(XO + 500, YN + 130, "같은 객체에 이름이 하나 더 붙어요", INK, 2, 28, lead=False))
o.append(caption("71에서 본 배열의 b = a와 같은 일이에요. 객체도 따로 복사해야 해요.", 940, 4))
W("why-copy", o, "카페에서 친구가 라떼 M을 시켰어요. 나도 같은 걸로 하되 사이즈만 L로 바꾸려고 myOrder = base로 복사한 다음 size를 L로 바꿨어요. 그런데 base를 찍어 보니 친구 주문도 L이 됐어요. 등호는 객체를 복사하지 않고, 같은 객체에 myOrder라는 이름을 하나 더 붙여요. 71에서 배열의 b = a로 본 것과 같은 일이에요. 객체를 따로 하나 더 만드는 방법이 이번 파트의 객체 펼치기예요." + REAL + PRET, ("p1", "객체 펼치기"))

# ---- recap of 71
o = [sec("recap71")] + head(P1, "71에서 배운 배열 펼치기 세 가지를 다시 봐요")
ed, con = pair("recap", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 2, bar=SPR))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, SPR, 4, 8))
o.append(ed.lsp(2, 3, bar=SPR))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, SPR, 4, 8))
o.append(ed.lsp(3, 6, bar=SPR))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, SPR, 4, 8))
o.append(lspot_off(4))
RW = [("[...hot, ...cold]", "이어 붙이기", "배열 두 개를 새 배열 하나로"), ("[...hot]", "복사", "같은 칸을 담은 다른 배열"), ("Math.max(...prices)", "하나씩 넘기기", "Math.max(4500, 5000, 5500)과 같아요")]
for k, (a_, b_, c_) in enumerate(RW):
    y = 640 + k * 92
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:84px;display:flex;flex-direction:row;align-items:center;gap:30px;border-top:2px solid {LINE}">'
             + p(f"width:460px;font-family:{MONO};font-size:30px;font-weight:700;color:{SPR}", e(a_))
             + p(f"width:260px;font-size:30px;font-weight:700;color:{INK}", e(b_))
             + p(f"font-size:28px;color:{SUB}", e(c_)) + '</div>')
o.append(caption("오늘은 같은 점 세 개를 객체 { } 안과 함수의 괄호 안에서 써요.", 940, 4))
W("recap71", o, "71에서 배운 배열 펼치기를 짧게 다시 봐요. 대괄호 안에서 점 세 개를 붙이면 배열의 칸이 하나씩 펼쳐져서 두 배열을 이어 붙이거나 복사할 수 있었어요. 함수를 부르는 괄호 안에서 펼치면 칸을 하나씩 따로 넘겨서 Math.max가 가장 큰 값을 찾았어요. 오늘은 같은 점 세 개를 객체의 중괄호 안에서 쓰고, 함수를 만드는 괄호 안에서도 써요." + REAL + PRET)

# ---- obj1: { ...base }
o = [sec("obj1")] + head(P1, "{ ...base }는 키를 모두 펼쳐 담은 새 객체를 만들어요")
ed, con = pair("obj1", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=SPR))
o.append(ed.under(1, 1, "const myOrder = ", "{ ...base }", SPR, 5))
o.append(ed.lsp(3, 2, bar=OR))
o.append(lspot_off(4))
o.append(box(4, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, GR, 4, 8))
o.append(tag(con.left, con.top + con.h + 40, "base는 그대로 M이에요", GR, 4, 28, lead=False))
YB = 600
b1, rb, hb = objbox(140, YB, 420, "base", [("menu", '"라떼"'), ("size", '"M"'), ("shot", "1")], BL, 26, 58, ids=["b0", "b1", "b2"])
o.append(b1)
b2, rm, hm = objbox(760, YB, 420, "myOrder", [("menu", '"라떼"'), ("size", '"M"'), ("shot", "1")], SPR, 26, 58, attrs=[fly(2, "b0"), fly(2, "b1"), fly(2, "b2")], box_attrs=fade(2))
o.append(b2)
o.append(f'<p{fade(3)} style="position:absolute;left:{760 + 3 + 176 + 1}px;top:{rm(1) + 2}px;height:54px;width:200px;background:#FBEBD2;font-family:{MONO};font-size:26px;font-weight:700;line-height:54px;color:{OR}">"L"</p>')
o.append(p(f"position:absolute;left:580px;top:{YB + 100}px;width:160px;text-align:center;font-family:{MONO};font-size:24px;font-weight:700;color:{SPR}", "{ ...base }", fade(2)))
o.append(p(f"position:absolute;left:580px;top:{YB + 150}px;width:160px;text-align:center;font-size:60px;font-weight:900;color:{SPR}", "→", fade(2)))
o.append(tag(1210, YB + 22, "키를 하나씩 꺼내 새 객체에 담아요", SPR, 2, 28))
o.append(tag(1210, rm(1) + 29, "바꿔도 새 객체만 바뀌어요", OR, 3, 28))
o.append(why("= 로는 이름만 하나 더 붙어서, 한쪽을 고치면 다른 쪽 주문도 같이 바뀌어요.", 5, SPR))
W("obj1", o, "중괄호 안에 점 세 개와 객체 이름을 적으면 그 객체의 키와 값을 모두 꺼내서 새 객체에 담아요. 71의 [...hot]이 배열을 복사했던 것처럼, { ...base }는 객체를 복사해요. 이제 myOrder는 base와 다른 객체라서 size를 L로 바꿔도 base는 M 그대로예요. 앞 장에서 = 를 쓰면 이름만 하나 더 붙어서 두 주문이 같이 바뀌었던 문제가 이렇게 풀려요." + REAL + PRET)

# ---- obj2: overwrite, later wins
o = [sec("obj2")] + head(P1, "펼친 뒤에 같은 키를 또 적으면, 뒤에 적은 값이 이겨요")
ed = eds("obj2", 96, 200, 980, 28)
con = Term(1116, 200, 708, term_rows("obj2"), 22)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=SPR))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, SPR, 4, 8))
o.append(ed.lsp(2, 2, bar=RED))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(ed.lsp(3, 3, bar=GR))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, GR, 4, 8))
o.append(lspot_off(4))
LANE_Y, CHW, CHH = 660, 230, 66


def chip(x, y, txt, col, at="", strike=False, bg="#FFFFFF"):
    st = f"text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:{RED};color:{GRAY};" if strike else f"color:{INK};"
    return (f'<div{at} style="position:absolute;left:{x}px;top:{y}px;width:{CHW}px;height:{CHH}px;box-sizing:border-box;border-radius:12px;background:{bg};border:3px solid {col};display:flex;align-items:center;justify-content:center">'
            + p(f"font-family:{MONO};font-size:24px;font-weight:700;white-space:nowrap;{st}", e(txt)) + '</div>')


LANES = [("a", "{ ...base, size: \"L\" }", [("menu: 라떼", SPR), ("size: M", SPR), ("shot: 1", SPR), ("size: L", OR)], 1, "size는 L", OR, 1),
         ("b", "{ size: \"L\", ...base }", [("size: L", OR), ("menu: 라떼", SPR), ("size: M", SPR), ("shot: 1", SPR)], 0, "size는 M", RED, 2)]
for k, (nm, code, chips, lose, res, rcol, od) in enumerate(LANES):
    y = LANE_Y + k * 150
    o.append(p(f"position:absolute;left:96px;top:{y - 44}px;font-family:{MONO};font-size:26px;font-weight:700;color:{rcol}", e(f"const {nm} = {code}"), fade(od)))
    for j, (t_, c_) in enumerate(chips):
        x = 96 + j * (CHW + 20)
        o.append(chip(x, y, t_, c_, rise(od) + DELAY(j * 90), bg="#FBEBD2" if c_ == OR else "#FFFFFF"))
    sx = 96 + lose * (CHW + 20) if k == 0 else 96
    o.append(f'<div{fade(od)}{DELAY(500)} style="position:absolute;left:{sx + 14}px;top:{y + CHH / 2 - 2:.0f}px;width:{CHW - 28}px;height:4px;background:{RED};border-radius:2px"></div>')
    o.append(p(f"position:absolute;left:{96 + 4 * (CHW + 20) + 10}px;top:{y + 14}px;font-size:30px;font-weight:700;color:{rcol}", "→ " + e(res), fade(od) + DELAY(600)))
o.append(tag(1300, LANE_Y + 33, "왼쪽부터 차례로 적어요", GRAY, 1, 26, lead=False))
o.append(tag(1300, LANE_Y + 183, "같은 키는 나중 값이 덮어써요", GRAY, 2, 26, lead=False))
o.append(caption("바꿀 값은 펼친 다음에 적어요. 새 키를 적으면 그냥 더해져요(c의 ice).", 940, 3))
W("obj2", o, "펼친 객체 뒤에 키를 또 적으면 왼쪽부터 차례로 담겨요. 같은 키가 두 번 나오면 나중에 적은 값이 앞의 값을 덮어써요. a는 base를 펼친 다음 size: L을 적어서 L이 남아요. b는 size: L을 먼저 적고 base를 펼쳐서, base의 size M이 L을 덮어썼어요. 오류가 나지 않으니 바꿀 값은 꼭 펼친 다음에 적어요. c처럼 base에 없는 키를 적으면 덮어쓰지 않고 새 키가 더해져요." + REAL + PRET)

# ---- obj3: base + custom
o = [sec("obj3")] + head(P1, "기본 주문 위에 고객 옵션 객체를 통째로 덮어써요")
ed = eds("obj3", 96, 200, 1140, 24)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 30, 1140, term_rows("obj3"), 26)
o.append(con.html())
o.append(ed.lsp(1, 2, bar=SPR))
o.append(ed.under(1, 2, "const order = { ", "...base, ...custom", SPR, 5))
o.append(lspot_off(2))
XB, XC, YT, BW = 1270, 1574, 200, 250
bb, rb, hb = objbox(XB, YT, BW, "base", [("menu", '"라떼"'), ("size", '"M"'), ("shot", "1"), ("milk", '"우유"')], BL, 22, 50, keyw=96, ids=["o3b0", "o3b1", "o3b2", "o3b3"])
o.append(bb)
cb, rc, hc = objbox(XC, YT, BW, "custom", [("size", '"L"'), ("milk", '"귀리"')], OR, 22, 50, keyw=96, ids=["o3c0", "o3c1"])
o.append(cb)
YO = 560
ob_, ro, ho = objbox(XB, YO, 554, "order", [("menu", '"라떼"'), ("size", '"L"'), ("shot", "1"), ("milk", '"귀리"')], SPR, 26, 64, keyw=170,
                     attrs=[fly(2, "o3b0"), fly(3, "o3c0"), fly(2, "o3b2"), fly(3, "o3c1")], box_attrs=fade(2), row_bg={1: "#FBEBD2", 3: "#FBEBD2"})
o.append(ob_)
o.append(p(f"position:absolute;left:{XB}px;top:{YO - 50}px;font-size:24px;font-weight:700;color:{GRAY}", "파랑은 base에서, 주황은 custom에서 왔어요", fade(3)))
o.append(caption("기본값은 base 한 곳에 두고, 손님마다 다른 것만 custom에 적어요.", 940, 4))
W("obj3", o, "점 세 개를 두 번 쓰면 두 객체를 하나로 합칠 수 있어요. 앞에서 본 규칙대로 뒤에 적은 객체가 이겨요. 기본 주문 base에는 라떼, M, 1샷, 우유가 있고, 손님이 바꾼 옵션 custom에는 L과 귀리 우유만 있어요. { ...base, ...custom }은 base를 먼저 담고 custom으로 겹치는 키를 덮어써서, size와 milk만 바뀐 새 주문을 만들어요. base는 그대로라 다음 손님도 같은 기본 주문으로 시작해요." + REAL + PRET)
