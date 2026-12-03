# =====================================================================================================================
# Part 2: sorting and finding
# =====================================================================================================================
P2 = "2. 줄 세우고 찾기"


def cell1(x, y, w, h, text, color, order=None, fs=24, bg="#FFFFFF", kind="fade", src=None, did=None):
    return one(x, y, w, h, text, color, order, kind, fs, src, did, bg)


# ---- sort1
o = [sec("sort1")] + head(P2, "sort()는 글자 순서로 줄 세워요")
ed, con = pair("sort1", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, OR, 4, 8))
o.append(lspot_off(3))
BEF = ["모카", "라떼", "아메리카노", "녹차"]
AFT = ["녹차", "라떼", "모카", "아메리카노"]
CW, XA, Y1, Y2 = 210, 150, 620, 840
o.append(p(f"position:absolute;left:{XA}px;top:{Y1 - 56}px;font-size:28px;font-weight:700;color:{GRAY}", "sort 전", rise(1)))
for k, m in enumerate(BEF):
    o.append(cell1(XA + k * CW, Y1, CW, 76, m, GRAY, 1))
o.append(p(f"position:absolute;left:{XA}px;top:{Y2 + 92}px;font-size:28px;font-weight:700;color:{OR}", "sort 후", rise(2)))
for k, m in enumerate(AFT):
    o.append(cell1(XA + k * CW, Y2, CW, 76, m, OR, 2, bg="#FBEBD2"))
for k, m in enumerate(BEF):
    j = AFT.index(m)
    o.append(link(2, XA + k * CW + CW / 2, Y1 + 80, XA + j * CW + CW / 2, Y2 - 6, OR, 4))
o.append(tag(XA + 4 * CW + 40, Y1 + 38, "원본 menus가 바뀌어요", RED, 2, 28))
o.append(tag(XA + 4 * CW + 40, Y2 + 38, "한글은 가나다 순으로 나와요", OR, 2, 28))
o.append(pybox(con.left, con.top + con.h + 30, 1824 - con.left, ["menus.sort()   # 22"], "파이썬 sort()와 같아요", 26, None, rise(3)))
W("sort1", o, "sort는 배열의 칸을 줄 세워요. 괄호를 비우면 칸을 글자로 보고 글자 코드 순서로 세워요. 한글은 가나다 순으로 나와요. 모카, 라떼, 아메리카노, 녹차가 녹차, 라떼, 모카, 아메리카노로 바뀌었어요. 이때 원래 배열 menus가 바뀌어요. 파이썬 22의 sort()와 같은 일이에요. 숫자 배열에서는 이 방식이 문제가 되는데 다음 장에서 봐요." + REAL + PRET)

# ---- sort2
o = [sec("sort2")] + head(P2, "숫자 배열에 sort()만 쓰면 순서가 이상해요", RED)
ed, con = pair("sort2", 960, 30, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=RED))
o.append(lspot_off(2))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, RED, 5, 8))
o.append(ringw := box(3, con.lx(0, 0, "[ ") - 6, con.ly(0, 0) + 2, ttw("10000", con.fs) + 12, con.lh - 6, RED, 5, 8))
STR = ["10000", "4500", "5000", "900"]
CW, XA, Y1 = 240, 150, 680
o.append(p(f"position:absolute;left:{XA}px;top:{Y1 - 60}px;font-size:28px;font-weight:700;color:{INK}", "숫자를 글자로 보고 첫 글자부터 비교해요", rise(4)))
for k, sv in enumerate(STR):
    o.append(f'<div{rise(4)}{DELAY(k * 120)} style="position:absolute;left:{XA + k * CW}px;top:{Y1}px;width:{CW - 30}px;height:96px;box-sizing:border-box;background:#FFFFFF;border:3px solid {GRAY};border-radius:12px;display:flex;align-items:center;justify-content:center">'
             + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{INK}", f'"<span style="color:{RED}">{sv[0]}</span>{sv[1:]}"') + '</div>')
    if k < 3:
        o.append(p(f"position:absolute;left:{XA + k * CW + CW - 26}px;top:{Y1 + 22}px;font-size:40px;font-weight:700;color:{RED}", "&lt;", rise(4) + DELAY(k * 120 + 60)))
o.append(tag(XA, Y1 + 150, "'1' < '4' < '5' < '9' 순서라서 900이 맨 뒤로 가요", RED, 4, 30, lead=False))
o.append(pybox(1136, 600, 688, ["sorted([5000, 4500, 10000, 900])"], "파이썬은 숫자를 숫자로 비교해요", 24, ["[900, 4500, 5000, 10000]"], rise(5)))
W("sort2", o, "숫자 배열에 sort를 괄호 비우고 쓰면 숫자를 글자로 바꿔서 첫 글자부터 비교해요. 10000은 1로 시작해서 맨 앞, 900은 9로 시작해서 맨 뒤예요. 그래서 900, 4500, 5000, 10000이 아니라 10000, 4500, 5000, 900이 나와요. 오류는 안 나요. 67에서 글자 10이 글자 9보다 작다고 본 것과 같은 규칙이에요. 파이썬 22의 sorted는 숫자를 숫자로 비교해서 이런 일이 없었어요." + REAL + PRET)

# ---- sort3
o = [sec("sort3")] + head(P2, "비교 함수 (a, b) => a - b를 넘기면 숫자 순서로 세워요")
ed, con = pair("sort3", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=GR))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(ed.lsp(2, 3, bar=OR))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, OR, 4, 8))
o.append(lspot_off(3))
RUL = [("a - b가 음수", "a가 앞", GR), ("0", "그대로", GRAY), ("양수", "b가 앞", OR)]
o.append(p(f"position:absolute;left:96px;top:560px;font-size:30px;font-weight:700;color:{INK}", "sort는 두 값 a, b를 골라 비교 함수에 넣고 돌려받은 숫자로 순서를 정해요", rise(3)))
for k, (a_, b_, c_) in enumerate(RUL):
    x = 96 + k * 580
    o.append(f'<div{rise(4)}{DELAY(k * 110)} style="position:absolute;left:{x}px;top:640px;width:550px;height:100px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {c_};display:flex;flex-direction:row;align-items:center;justify-content:center;gap:24px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", e(a_)) + p(f"font-size:32px;font-weight:900;color:{c_}", "→ " + e(b_)) + '</div>')
o.append(f'<div{rise(5)} style="position:absolute;left:96px;top:790px;width:1728px;height:96px;display:flex;flex-direction:row;align-items:center;gap:30px;border-top:2px solid {LINE}">'
         + p(f"font-size:28px;font-weight:700;color:{SUB}", "예)")
         + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{INK}", f'a = 5000, b = 4500 → 5000 - 4500 = <span style="color:{OR}">500</span>')
         + p(f"font-size:32px;font-weight:700;color:{OR}", "양수라서 4500이 앞으로 와요") + '</div>')
o.append(caption("큰 순서로 세우려면 b - a예요. a와 b를 바꾸면 돼요.", 930, 6))
W("sort3", o, "sort 괄호 안에 비교 함수를 넘기면 숫자 순서로 세울 수 있어요. 69에서 배운 화살표 함수를 그대로 넘겨요. 함수는 두 값 a와 b를 받아서 숫자를 돌려줘요. 음수를 돌려주면 a를 앞에, 양수를 돌려주면 b를 앞에 두고, 0이면 그대로 둬요. a - b는 작은 값이 앞에 오니 오름차순이에요. 예를 들어 5000과 4500을 비교하면 5000 - 4500 = 500으로 양수라서 4500이 앞으로 와요. 큰 순서는 b - a로 쓰면 돼요. 파이썬 22에서는 sorted와 reverse=True로 했던 일이에요." + REAL + PRET)

# ---- sort4
o = [sec("sort4")] + head(P2, "객체 배열은 비교할 칸을 꺼내서 빼요")
ed, con = pair("sort4", 900, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 5))
o.append(ed.under(2, 5, "cart.sort((a, b) => ", "a.price - b.price", OR, 5))
o.append(lspot_off(3))
o.append(box(3, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
CW, Y1, Y2 = 320, 660, 860
for k, (nm, pr) in enumerate([("모카", "5500"), ("아메리카노", "4500"), ("라떼", "5000")]):
    o.append(cell1(150 + k * CW, Y1, CW - 20, 84, f"{nm} {pr}", GRAY, 1, 26))
    o.append(p(f"position:absolute;left:{150 + k * CW}px;top:{Y1 - 52}px;font-size:26px;font-weight:700;color:{GRAY}", "처음" if k == 0 else "", rise(1)))
for k, (nm, pr) in enumerate([("아메리카노", "4500"), ("라떼", "5000"), ("모카", "5500")]):
    o.append(cell1(150 + k * CW, Y2, CW - 20, 84, f"{nm} {pr}", OR, 3, 26, "#FBEBD2"))
o.append(p(f"position:absolute;left:150px;top:{Y2 - 52}px;font-size:26px;font-weight:700;color:{OR}", "가격이 싼 순서", fade(3)))
o.append(pybox(1136, 560, 688, ["cart.sort(key=lambda m: m[1])   # 22"], "파이썬은 key= 로 비교할 값을 골랐어요", 22, None, rise(4)))
W("sort4", o, "객체가 담긴 배열은 객체끼리 빼면 안 되니까, 비교할 칸을 꺼내서 빼요. a.price - b.price는 두 객체의 가격을 꺼내서 빼요. 그러면 가격이 싼 순서로 서요. 결과는 객체 전체를 찍는 대신 map으로 이름만 뽑아서 찍었어요. 아메리카노, 라떼, 모카 순서예요. 파이썬 22에서는 key=lambda로 비교할 값을 골랐는데, JS는 그 값을 직접 빼서 비교해요." + REAL + PRET)

# ---- sort5
o = [sec("sort5")] + head(P2, "sort는 원본을 바꿔요. 지키려면 slice()로 복사하고 세워요", RED)
ed, con = pair("sort5", 960, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, 3, bar=RED))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] + con.ys[1][1] - 4, RED, 4, 8))
o.append(ed.lsp(2, 5, 3, bar=GR))
o.append(box(2, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] + con.ys[3][1] - 4, GR, 4, 8))
o.append(lspot_off(3))
Y0 = ed.top + ed.h + 36
o.append(f'<div{rise(1)} style="position:absolute;left:96px;top:{Y0}px;width:860px;height:230px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:3px solid {RED};padding:22px 32px">'
         + p(f"font-size:32px;font-weight:700;color:{RED}", "prices.sort(...)")
         + p(f"font-size:28px;color:{INK};margin-top:12px;line-height:1.45;word-break:keep-all", "정렬한 배열을 돌려주지만 새 배열이 아니에요. sorted와 prices는 같은 배열이라 === 가 true예요.") + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:984px;top:{Y0}px;width:840px;height:230px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:3px solid {GR};padding:22px 32px">'
         + p(f"font-size:32px;font-weight:700;color:{GR}", "keep.slice().sort(...)")
         + p(f"font-size:28px;color:{INK};margin-top:12px;line-height:1.45;word-break:keep-all", "slice()로 복사한 새 배열을 세워서 keep은 그대로예요. 파이썬 sorted()가 하던 일이에요.") + '</div>')
W("sort5", o, "sort는 원본 배열을 바꿔요. 그리고 정렬한 배열을 돌려주는데, 그게 새 배열이 아니라 원본 그대로예요. 2번 줄에서 sorted에 받아도 prices와 sorted는 같은 배열이라서 prices를 찍어도 이미 정렬되어 있고, sorted === prices는 true예요. 원본을 지키고 싶으면 앞에서 배운 slice()로 먼저 복사하고 그 복사본을 sort해요. 그러면 keep은 처음 순서 그대로예요. 파이썬 22의 sorted()가 원본을 안 건드리던 것과 달라서 조심해야 해요." + REAL + PRET)

# ---- find
o = [sec("find")] + head(P2, "find는 조건에 맞는 첫 칸 하나, filter는 모두예요")
ed, con = pair("find", 800, 24, 22, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 6, bar=GR))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(ed.lsp(2, 7, bar=IDX))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, IDX, 4, 8))
o.append(ed.lsp(3, 8, bar=RED))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 4, 8))
o.append(lspot_off(4))
Y0 = ed.top + ed.h + 40
FR = [("find", GR, "맞는 첫 칸 하나를 돌려줘요 (칸 그대로)", "배열이 아니에요"), ("filter", IDX, "맞는 칸 모두를 배열로 돌려줘요", "하나뿐이어도 배열이에요"), ("find, 맞는 칸이 없으면", RED, "undefined예요", "빈 배열 [] 이 아니에요")]
for k, (a_, c_, b_, d_) in enumerate(FR):
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{96 + k * 584}px;top:{Y0}px;width:560px;height:210px;box-sizing:border-box;border-radius:14px;background:#FFFFFF;border:3px solid {c_};padding:20px 28px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(a_))
             + p(f"font-size:26px;font-weight:700;color:{INK};margin-top:12px;line-height:1.4;word-break:keep-all", e(b_))
             + p(f"font-size:24px;color:{SUB};margin-top:8px", e(d_)) + '</div>')
W("find", o, "find는 조건에 맞는 첫 칸 하나를 돌려줘요. 칸을 그대로 돌려주니 객체 배열에서는 객체 하나가 나와요. filter는 맞는 칸 모두를 배열로 돌려줘요. 같은 조건에서 find는 라떼 객체 하나, filter는 라떼와 모카 두 개가 든 배열이에요. 맞는 칸이 하나도 없으면 find는 undefined를 돌려줘요. filter처럼 빈 배열이 아니에요. 이 undefined에 점을 찍으면 오류가 나는데 오류 파트에서 봐요." + REAL + PRET)

# ---- some
o = [sec("some")] + head(P2, "some은 하나라도, every는 모두 맞는지 true/false로 물어요")
ed, con = pair("some", 960, 30, 28, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=GR))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(ed.lsp(2, 2, bar=RED))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(lspot_off(3))
CW = 200
SOME = [("some: 5500 이상이 하나라도 있나요?", GR, [(GRAY, "#FFFFFF"), (GRAY, "#FFFFFF"), (GR, "#E3F3E9")], "true", "5500 하나면 충분해요"),
        ("every: 모두 5000 이상인가요?", RED, [(RED, "#F6DADA"), (GR, "#E3F3E9"), (GR, "#E3F3E9")], "false", "4500이 걸려서 false예요")]
for r, (lab, col, st, res, why) in enumerate(SOME):
    y = 580 + r * 220
    o.append(p(f"position:absolute;left:96px;top:{y}px;font-size:28px;font-weight:700;color:{col}", e(lab), rise(r + 1)))
    for k, v in enumerate(["4500", "5000", "5500"]):
        o.append(cell1(96 + k * CW, y + 56, CW, 80, v, st[k][0], r + 1, 28, st[k][1]))
    o.append(p(f"position:absolute;left:{96 + 3 * CW + 40}px;top:{y + 66}px;font-family:{MONO};font-size:34px;font-weight:700;color:{col}", "→ " + res, rise(r + 1)))
    o.append(tag(96 + 3 * CW + 250, y + 96, why, col, r + 1, 28))
W("some", o, "some은 하나라도 조건에 맞으면 true를 돌려줘요. every는 모든 칸이 조건에 맞아야 true예요. 5500 이상이 하나라도 있는지 물으면 5500이 있으니 true, 모두 5000 이상인지 물으면 4500이 걸려서 false예요. 같은 일을 filter로 하면 결과 배열의 길이를 확인해야 해서 길어져요. 답이 true나 false뿐이니 if 조건에 바로 써요." + REAL + PRET)
