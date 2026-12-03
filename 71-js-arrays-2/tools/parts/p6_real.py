# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"


def steprow(x, y, w, n, color, text, od, fs=28):
    return (f'<div{rise(od)} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;display:flex;flex-direction:row;align-items:center;gap:20px">'
            + num(n, color, 36) + p(f"font-size:{fs}px;font-weight:700;line-height:1.4;color:{INK};word-break:keep-all", text) + '</div>')


# ---- x-top3
o = [sec("x-top3")] + head(P6, "많이 팔린 메뉴 3개를 순서대로 뽑아요", GR)
ed, con = pair("xtop3", 1000, 24, 24, top=200, con_left=1136)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 7, 1, bar=DOTS))
o.append(ed.lsp(2, 8, 1, bar=OR))
o.append(ed.lsp(3, 9, 1, bar=IDX))
o.append(ed.lsp(4, 10, 1, bar=TEAL))
o.append(lspot_off(5))
o.append(box(5, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, GRAY, 4, 8))
SX, SW = 1136, 688
o.append(steprow(SX, 470, SW, 1, DOTS, "[...orders]로 복사해요. 원본은 지켜요", 1))
o.append(steprow(SX, 550, SW, 2, OR, "sort로 많이 팔린 순서로 세워요", 2))
o.append(steprow(SX, 630, SW, 3, IDX, "slice(0, 3)으로 앞 세 칸만 가져와요", 3))
o.append(steprow(SX, 710, SW, 4, TEAL, "map으로 글자로 바꿔요", 4))
o.append(tag(SX, 830, "원본 orders[0]은 그대로 라떼예요", GRAY, 5, 28, lead=False))
o.append(caption("복사, 정렬, 자르기, 바꾸기를 점 하나로 이어 쓰면 새 배열 하나가 나와요.", 960, 5))
W("x-top3", o, "주문 다섯 건 가운데 많이 팔린 세 메뉴를 뽑아요. 1단계는 [...orders]로 복사해요. sort가 원본을 바꾸니까 복사본에 해요. 2단계는 sort로 count가 큰 순서로 세워요. b.count - a.count라서 큰 수가 앞에 와요. 3단계는 slice(0, 3)으로 앞 세 칸만 가져오고, 4단계는 map으로 이름과 잔 수를 글자로 바꿔요. 마지막 줄에서 orders[0].name을 찍으면 원본 첫 칸은 그대로 라떼예요. 70의 map, filter 이어 쓰기에 이번 장의 sort, slice, 펼치기를 더한 모양이에요." + REAL + PRET, ("p6", "실제 상황"))

# ---- x-total
o = [sec("x-total")] + head(P6, "장바구니 합계와 가장 비싼 메뉴를 구해요", GR)
ed, con = pair("xtotal", 1090, 22, 24, top=200, con_left=1226)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 5, 1, bar=OR))
o.append(ed.lsp(2, 6, 1, bar=KEY))
o.append(lspot_off(3))
RWS = [("아메리카노", "4500 × 2", "9000"), ("라떼", "5000 × 1", "5000"), ("모카", "5500 × 1", "5500")]
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 30}px;font-size:28px;font-weight:700;color:{OR}", "reduce가 칸마다 더한 값", fade(1)))
for k, (nm, calc, v) in enumerate(RWS):
    y = ed.top + ed.h + 80 + k * 64
    o.append(f'<div{fade(1)} style="position:absolute;left:96px;top:{y}px;width:780px;height:60px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:260px;font-size:28px;color:{INK}", nm) + p(f"width:300px;font-family:{MONO};font-size:28px;color:{SUB}", calc)
             + p(f"flex:1;text-align:right;font-family:{MONO};font-size:28px;font-weight:700;color:{OR}", v) + '</div>')
o.append(f'<div{fade(1)} style="position:absolute;left:96px;top:{ed.top + ed.h + 80 + 3 * 64}px;width:780px;height:60px;display:flex;flex-direction:row;align-items:center;border-top:3px solid {OR}">'
         + p(f"flex:1;font-size:28px;font-weight:700;color:{INK}", "합계") + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{OR}", "19500") + '</div>')
o.append(steprow(1226, 520, 598, 1, OR, "reduce로 가격 × 수량을 모두 더해요", 1))
o.append(steprow(1226, 610, 598, 2, KEY, "복사해서 가격이 큰 순서로 세우고, 첫 칸만 구조 분해로 꺼내요", 2))
o.append(tag(1226, 780, "[priciest]는 맨 앞 한 칸만 담아요", KEY, 2, 28, lead=False))
o.append(caption("합계는 reduce, 가장 큰 것은 정렬한 뒤 첫 칸이에요.", 960, 2))
W("x-total", o, "장바구니 합계와 가장 비싼 메뉴를 구해요. 합계는 reduce로 칸마다 가격 곱하기 수량을 더해요. 아메리카노 9000, 라떼 5000, 모카 5500을 더하면 19500이에요. 처음 값 0을 잊지 않아요. 가장 비싼 메뉴는 복사본을 가격 큰 순서로 세우고, 구조 분해로 첫 칸만 꺼내요. const 대괄호 priciest는 맨 앞 한 칸만 담는 모양이에요. 복사하는 이유는 sort가 원본 cart를 바꾸지 않게 하려는 거예요." + REAL + PRET)

# ---- x-page
o = [sec("x-page")] + head(P6, "메뉴판을 한 쪽에 3개씩 나눠 보여요", GR)
ed, con = pair("xpage", 1000, 28, 26, top=200, con_left=1136)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 3, 2, bar=IDX))
o.append(lspot_off(2))
CW = 230
X0, Y1 = 150, 620
o.append(p(f"position:absolute;left:{X0}px;top:{Y1 - 62}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus"))
o.append(cells(X0, Y1, ["아메리카노", "라떼", "모카", "녹차"], w=CW, h=76, fs=24, idxfs=22))
o.append(f'<div{fade(1)} style="position:absolute;left:{X0 - 6}px;top:{Y1 - 6}px;width:{3 * CW + 12}px;height:88px;border-radius:10px;border:5px solid {IDX}"></div>')
o.append(f'<div{fade(2)} style="position:absolute;left:{X0 + 3 * CW - 6}px;top:{Y1 - 6}px;width:{CW + 12}px;height:88px;border-radius:10px;border:5px solid {OR}"></div>')
o.append(tag(X0, Y1 + 130, "1쪽: start 0, slice(0, 3)", IDX, 1, 30, lead=False))
o.append(tag(X0, Y1 + 190, "2쪽: start 3, slice(3, 6)", OR, 2, 30, lead=False))
o.append(note(1136, 560, 688, "끝 번호가 배열보다 커도 오류가 없어요. 있는 칸까지만 가져와요.", SUB, 26, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:900px;width:1728px">'
         + p(f"font-size:30px;font-weight:700;line-height:1.5;color:{INK};word-break:keep-all",
             f'시작 번호는 <span style="font-family:{MONO};color:{IDX}">(page - 1) * size</span>예요. 쪽이 늘어도 같은 식 하나로 돼요.') + '</div>')
W("x-page", o, "메뉴판을 한 쪽에 세 개씩 나눠 보여요. 쪽 번호가 page, 한 쪽에 보일 개수가 size예요. 시작 번호는 (page - 1) * size로 구하고, slice(start, start + size)로 그 쪽 칸만 가져와요. 1쪽은 0번부터 3번 앞까지, 2쪽은 3번부터 6번 앞까지예요. 메뉴가 네 개뿐이라 6번 칸은 없지만 오류 없이 있는 칸만 가져와서 녹차 하나만 나와요. 쪽이 아무리 늘어도 식 하나로 되니, 목록 화면을 만들 때 자주 써요." + REAL + PRET)
