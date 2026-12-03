# =====================================================================================================================
# Part 5: errors and traps
# =====================================================================================================================
P5 = "5. 오류와 함정"


def fold_err(name):
    """Keep the error text up to the first at-line inside main.js, then the Node version line (the rest of the stack is Node internals)."""
    ls = NS[name]["stderr"].rstrip("\n").split("\n")
    keep, state = [], "head"
    for l in ls:
        pl = plain(l)
        if pl.startswith("Node.js v"):
            keep += ["", l]
            break
        if state == "done":
            continue
        keep.append(l)
        if state == "head" and re.match(r"^\w*Error", pl):
            state = "stack"
        elif state == "stack" and pl.startswith("    at ") and "main.js" in pl:
            state = "done"
    NS[name]["stderr"] = "\n".join(keep) + "\n"


# ---- e-splice
o = [sec("e-splice")] + head(P5, "slice와 splice는 두 번째 숫자의 뜻이 달라요", RED)
ed, con = pair("esplice", 1000, 28, 26, top=200, con_left=1136)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 1, "console.log(menus.slice(1, ", "3", IDX))
o.append(ed.ringw(2, 2, "console.log(menus.splice(1, ", "3", RED))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, IDX, 4, 8))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 4, 8))
CW = 190
for k, (x0, lab, c_, marks, od) in enumerate([(96, "slice(1, 3)", IDX, [1, 2], 1), (1000, "splice(1, 3)", RED, [1, 2, 3], 2)]):
    o.append(p(f"position:absolute;left:{x0}px;top:572px;font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", lab, fade(od)))
    o.append(cells(x0, 660, ["아메리카노", "라떼", "모카", "녹차"], w=CW, h=76, fs=24, idxfs=22, attrs=[fade(od)] * 4))
    for m in marks:
        o.append(tint(od, x0 + m * CW, 660, CW, 76, c_, 0.25, 0))
o.append(tag(96, 800, "3은 끝 번호예요. 3번 앞까지라 두 칸이에요", IDX, 1, 28, lead=False))
o.append(tag(1000, 800, "3은 개수예요. 1번부터 세 칸이에요", RED, 2, 28, lead=False))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:880px;width:1728px">'
         + p(f"font-size:30px;font-weight:700;line-height:1.5;color:{INK};word-break:keep-all",
             f'두 칸만 빼려면 <span style="font-family:{MONO};color:{GR}">menus.splice(1, 2)</span>라고 써요. 원본이 바뀌는지부터 확인해요.') + '</div>')
W("e-splice", o, "이름이 비슷한 slice와 splice는 두 번째 숫자의 뜻이 달라요. slice(1, 3)의 3은 끝 번호예요. 1번부터 3번 앞까지, 두 칸을 복사해요. splice(1, 3)의 3은 개수예요. 1번부터 세 칸을 빼요. 그래서 같은 숫자를 넣어도 결과가 달라요. 게다가 splice는 원본을 바꿔서, 세 번째 출력처럼 menus에는 아메리카노만 남아요. 두 칸만 빼려면 splice(1, 2)라고 써요. 오류가 안 나서 결과를 찍어 보기 전에는 몰라요." + REAL + PRET, ("p5", "오류와 함정"))

# ---- e-reduce
o = [sec("e-reduce")] + head(P5, "빈 배열에 reduce를 쓸 때는 처음 값이 꼭 필요해요", RED)
fold_err("ereduce")
ed = eds("ereduce", 96, 196, 1728, 28, lh=1.5)
o.append(ed.html())
o.append(ed.ringw(1, 1, "console.log(prices.reduce((sum, p) => sum + p", ", 0", GR))
o.append(ed.ringw(2, 2, "console.log(prices.reduce((sum, p) => sum + p", ")", RED))
con = Term(96, ed.top + ed.h + 20, 1180, term_rows("ereduce"), 22, lh=1.32)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(1, con.left + 10, con.ry(0) + 2, 220, con.ys[0][1] - 4, GR, 4, 8))
o.append(box(2, con.left + 10, con.ly(ER, 4) - 4, 1090, con.lh + 8, RED, 4, 8))
RX = 1320
o.append(tag(RX, con.cy(0), "2번 줄: 처음 값 0이 있어서 0이에요", GR, 1, 26, lead=False))
o.append(note(RX, con.ly(ER, 0) - 6, 504, "3번 줄: 처음 값도 없고 칸도 없어서 TypeError가 나요.", RED, 26, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:{RX}px;top:{con.ly(ER, 5):.0f}px;width:504px">'
         + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기")
         + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{INK};margin-top:8px;white-space:pre", f'sum + p<span style="color:{GR}">, 0</span>)') + '</div>')
W("e-reduce", o, "reduce에 처음 값 0을 주면 빈 배열에서도 0이 나와요. 처음 값을 빼면 JS는 첫 칸을 처음 값으로 쓰려고 하는데, 빈 배열에는 첫 칸이 없어서 Reduce of empty array with no initial value라는 TypeError가 나요. 장바구니가 비어 있을 때 합계를 구하다 갑자기 멈추는 경우예요. 습관으로 처음 값을 꼭 적어요. 터미널 아래쪽 회색 줄은 Node 안쪽 이야기라서 한 줄만 남기고 접었어요." + REAL + PRET)

# ---- e-find
o = [sec("e-find")] + head(P5, "find가 못 찾으면 undefined예요. 바로 꺼내면 오류가 나요", RED)
fold_err("efind")
ed = eds("efind", 96, 196, 1728, 28, lh=1.5)
o.append(ed.html())
o.append(ed.ringw(1, 1, "const hit = cart.find((item) => item.name === ", '"녹차"', RED))
o.append(ed.ringw(2, 3, "console.log(hit.", "price", RED))
con = Term(96, ed.top + ed.h + 20, 1180, term_rows("efind"), 22, lh=1.32)
o.append(con.html())
ER = len(con.rows) - 1
o.append(box(1, con.left + 10, con.ry(0) + 2, 220, con.ys[0][1] - 4, GRAY, 4, 8))
o.append(box(2, con.left + 10, con.ly(ER, 4) - 4, 1090, con.lh + 8, RED, 4, 8))
o.append(tag(RX, con.cy(0), "3번 줄: 없는 메뉴라 undefined예요", GRAY, 1, 26, lead=False))
o.append(note(RX, con.ly(ER, 0) - 6, 504, "4번 줄: undefined에서 price를 꺼내려다 TypeError가 나요.", RED, 26, fade(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:{RX}px;top:{con.ly(ER, 5):.0f}px;width:504px">'
         + p(f"font-size:28px;font-weight:700;color:{INK}", "고치기")
         + p(f"font-family:{MONO};font-size:26px;font-weight:700;color:{GR};margin-top:8px;white-space:pre", "if (hit) {\n  console.log(hit.price);\n}") + '</div>')
W("e-find", o, "find는 조건에 맞는 칸을 못 찾으면 오류 대신 undefined를 돌려줘요. 그걸 모르고 바로 hit.price처럼 꺼내면 undefined에서 price를 읽을 수 없다는 TypeError가 나요. 67에서 배운 것처럼 undefined는 거짓으로 보니, if 안에서 hit을 먼저 물어보면 찾았을 때만 꺼내요. 70에서 본 없는 키 오류와 같은 모양이에요. 터미널 아래쪽 회색 줄은 Node 안쪽 이야기라서 한 줄만 남기고 접었어요." + REAL + PRET)

# ---- e-sortfn
o = [sec("e-sortfn")] + head(P5, "sort에 중괄호를 쓰면 return을 꼭 적어요", RED)
ed, con = pair("esort", 860, 30, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 1, bar=RED))
o.append(lspot_off(2))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, RED, 4, 8))
o.append(p(f"position:absolute;left:96px;top:{ed.top + ed.h + 50}px;width:1728px;font-size:30px;font-weight:700;line-height:1.5;color:{INK};word-break:keep-all",
           f'<span style="font-family:{MONO};color:{JSC}">(a, b) =&gt; a - b</span>는 return이 저절로 붙지만, 중괄호를 열면 <span style="font-family:{MONO};color:{GR}">return a - b;</span>라고 직접 적어야 해요.', rise(3)))
o.append(tag(96, ed.top + ed.h + 170, "돌려준 값이 없어서 순서가 하나도 안 바뀌었어요", RED, 3, 28, lead=False))
o.append(tag(96, ed.top + ed.h + 230, "오류는 안 나요. 결과를 찍어 봐야 알아요", GRAY, 3, 28, lead=False))
o.append(p(f"position:absolute;left:1000px;top:{ed.top + ed.h + 160}px;font-size:28px;font-weight:700;color:{INK}", "고치기", rise(4)))
fx = Ed(1000, ed.top + ed.h + 210, 824, ["prices.sort((a, b) => a - b);"], fs=30, attrs=rise(4), h=54 + 36 + 30 * 1.5 + 20)
o.append(fx.html())
o.append(fx.under(5, 0, "prices.sort((a, b) => ", "a - b", GR, 6))
W("e-sortfn", o, "sort의 비교 함수도 map처럼 중괄호를 열면 return을 직접 적어야 해요. 2번 줄은 a - b를 계산만 하고 아무것도 돌려주지 않아서, sort는 모든 비교를 같다고 봐요. 그래서 순서가 하나도 안 바뀌고 오류도 안 나요. 70에서 본 map의 return 빼먹기와 같아요. 한 줄로 쓰면 return이 저절로 붙으니 비교 함수는 한 줄로 쓰는 게 안전해요." + REAL + PRET)
