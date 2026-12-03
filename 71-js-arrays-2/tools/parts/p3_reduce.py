# =====================================================================================================================
# Part 3: reduce
# =====================================================================================================================
P3 = "3. 하나로 합치기"

# ---- reducewhy
o = [sec("reducewhy")] + head(P3, "칸을 하나씩 더해 값 하나로 합치는 일은 자주 해요")
ed, con = pair("reducewhy", 960, 28, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=OR))
o.append(ed.lsp(2, 2, 3, bar=OR))
o.append(ed.lsp(3, 5, bar=GR))
o.append(lspot_off(4))
Y1, XA = 640, 150
o.append(p(f"position:absolute;left:{XA}px;top:{Y1 - 70}px;font-size:28px;font-weight:700;color:{INK}", "total 상자에 칸을 하나씩 더해요", rise(1)))
steps = [("0", None), ("4500", "+ 4500"), ("9500", "+ 5000"), ("15000", "+ 5500")]
for k, (v, add) in enumerate(steps):
    x = XA + k * 400
    o.append(one(x, Y1, 230, 96, v, OR if k < 3 else GR, 1 if k == 0 else 2 + k, "fade", 36, bg="#FBEBD2" if k < 3 else "#E3F3E9"))
    if add:
        o.append(p(f"position:absolute;left:{x - 170}px;top:{Y1 - 34}px;width:170px;text-align:center;font-family:{MONO};font-size:28px;font-weight:700;color:{IDX}", add, fade(2 + k)))
        o.append(p(f"position:absolute;left:{x - 100}px;top:{Y1 + 12}px;font-size:44px;font-weight:700;color:{GRAY}", "→", fade(2 + k)))
o.append(p(f"position:absolute;left:{XA}px;top:{Y1 + 120}px;font-size:26px;font-weight:700;color:{GRAY}", "처음", fade(1)))
o.append(caption("이런 일을 한 줄로 해 주는 메서드가 reduce예요. 합계, 개수, 가장 큰 값이 대표 예시예요.", 900, 6))
o.append(pybox(con.left, con.top + con.h + 30, 1824 - con.left, ["total = sum(prices)   # 13"], "파이썬은 sum()이 있었어요", 26, None, rise(5)))
W("reducewhy", o, "70에서 배열을 for...of로 돌면서 합계를 구했어요. 처음 값 0을 total 상자에 넣고, 칸을 하나씩 꺼내 더해요. 이렇게 칸을 하나씩 처리하면서 값 하나로 합치는 일은 자주 해요. 합계, 개수, 가장 큰 값 같은 것들이에요. 파이썬 13에서는 sum()이 있었지만 JS 배열에는 sum이 없어요. 대신 이 일을 한 줄로 해 주는 reduce가 있어요." + REAL + PRET, ("p3", "하나로 합치기"))

# ---- reduce
o = [sec("reduce")] + head(P3, "reduce는 누적 상자 sum에 칸을 하나씩 합쳐요")
ed, con = pair("reduce", 1180, 30, 28, top=200)
o.append(ed.html())
o.append(con.html())
x_sum = ed.cx(1, "const total = prices.reduce((")
x_p = ed.cx(1, "const total = prices.reduce((sum, ")
x_0 = ed.cx(1, "const total = prices.reduce((sum, p) => sum + p, ")
yl = ed.ly(1) + ed.fs * ed.lh
o.append(underline(1, x_sum, x_sum + tw("sum", ed.fs), yl - 4, OR, 5))
o.append(underline(2, x_p, x_p + tw("p", ed.fs), yl - 4, IDX, 5))
o.append(underline(3, x_0, x_0 + tw("0", ed.fs), yl - 4, GR, 5))
for k, (nm, tx, c_) in enumerate([("sum", "지금까지 합친 값", OR), ("p", "이번 칸", IDX), ("0", "sum의 처음 값", GR)]):
    x = 100 + k * 520
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{x}px;top:470px;height:60px;display:flex;flex-direction:row;align-items:center;gap:16px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", nm) + p(f"font-size:28px;font-weight:700;color:{INK}", tx) + '</div>')
Y0 = 620
HD = ["번째", "sum", "p", "sum + p"]
CWS = [180, 260, 260, 340]
o.append(f'<div{rise(4)} style="position:absolute;left:100px;top:{Y0 - 56}px;font-size:26px;font-weight:700;color:{GRAY}">칸마다 함수가 이렇게 불려요</div>')
for r, vals in enumerate([("1", "0", "4500", "4500"), ("2", "4500", "5000", "9500"), ("3", "9500", "5500", "15000")]):
    y = Y0 + 66 + r * 92
    x = 100
    for k, v in enumerate(vals):
        c = [GRAY, OR, IDX, GR][k]
        o.append(p(f"position:absolute;left:{x}px;top:{y}px;width:{CWS[k]}px;text-align:center;font-family:{MONO};font-size:40px;font-weight:700;color:{c}", v, rise(4 + r) + DELAY(k * 60)))
        x += CWS[k]
for k, h_ in enumerate(HD):
    x = 100 + sum(CWS[:k])
    o.append(p(f"position:absolute;left:{x}px;top:{Y0}px;width:{CWS[k]}px;text-align:center;font-size:26px;font-weight:700;color:{[GRAY, OR, IDX, GR][k]}", h_, rise(4)))
o.append(f'<div{rise(4)} style="position:absolute;left:100px;top:{Y0 + 52}px;width:{sum(CWS)}px;height:2px;background:{LINE}"></div>')
o.append(tag(100 + sum(CWS) + 30, Y0 + 66 + 2 * 92 + 36, "마지막 결과가 total", GR, 6, 30))
o.append(pybox(1236, 650, 588, ["from functools import reduce", "reduce(lambda s, p: s + p, prices)"], "파이썬에도 있지만 sum()을 써요", 22, None, rise(7)))
W("reduce", o, "reduce 괄호 안에는 함수와 처음 값을 넘겨요. 함수는 누적 상자 sum과 이번 칸 p를 받아서 새로운 sum을 돌려줘요. 처음 값 0이 첫 sum이에요. 첫 번째 칸에서 0 + 4500은 4500이고, 이 값이 다음 칸의 sum이 돼요. 두 번째는 4500 + 5000이 9500이고, 세 번째는 9500 + 5500이 15000이에요. 마지막으로 돌려받은 값이 total이에요. 파이썬에서는 합계를 sum()으로 구했지만, JS의 reduce는 합계 말고도 개수나 가장 큰 값을 구할 때 쓸 수 있어요." + REAL + PRET)

# ---- reducecart
o = [sec("reducecart")] + head(P3, "장바구니의 합계와 잔 수도 reduce로 구해요")
ed, con = pair("reducecart", 1180, 24, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 5, bar=GR))
o.append(ed.under(2, 5, "const total = cart.reduce((sum, item) => sum + ", "item.price * item.qty", OR, 4))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(ed.lsp(3, 6, bar=IDX))
o.append(ed.under(3, 6, "const cups = cart.reduce((n, item) => n + ", "item.qty", OR, 4))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, IDX, 4, 8))
o.append(lspot_off(4))
Y0 = ed.top + ed.h + 36
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:{Y0}px;width:1000px;height:150px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {GR};padding:18px 30px">'
         + p(f"font-size:26px;font-weight:700;color:{GR}", "합계: 가격 × 개수를 더해요")
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK};margin-top:12px", "4500×2 + 5000×1 + 5500×1 = ") + '</div>')
o.append(f'<p{COUNT(2)} style="position:absolute;left:640px;top:{Y0 + 62}px;font-family:{MONO};font-size:34px;font-weight:700;color:{GR}">19500</p>')
o.append(f'<div{rise(3)} style="position:absolute;left:1124px;top:{Y0}px;width:700px;height:150px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {IDX};padding:18px 30px">'
         + p(f"font-size:26px;font-weight:700;color:{IDX}", "잔 수: 개수만 더해요")
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK};margin-top:12px", "2 + 1 + 1 = 4") + '</div>')
o.append(caption("sum과 n은 이름이에요. 합계는 sum, 개수는 n처럼 뜻에 맞게 지어요.", 900, 4))
W("reducecart", o, "객체 배열에서도 reduce를 써요. 칸 하나가 객체라서 item.price, item.qty처럼 키를 꺼내 계산해요. 합계는 가격에 개수를 곱해서 더하고, 4500 곱하기 2에 5000과 5500을 더한 19500원이에요. 잔 수는 개수만 더해서 4잔이에요. 같은 reduce에서 처음 값과 더하는 식만 바꾸면 돼요. 70에서 for...of로 합계를 구하던 코드를 한 줄로 줄인 거예요. sum과 n은 이름일 뿐이라 뜻에 맞게 지으면 돼요." + REAL + PRET)
