# =====================================================================================================================
# Part 1: cutting and splicing
# =====================================================================================================================
P1 = "1. 자르고 끼우기"
SL, ELB = IDX, OR


def arrow_cells(x, y, items, w=230, h=84, fs=26, ids=None, marks=None, idxfs=24, lab=None, labcol=INK, attrs=None):
    """A labelled row of array cells; marks = {index: color} tints a cell."""
    out = []
    if lab:
        out.append(p(f"position:absolute;left:{x}px;top:{y - 86}px;font-family:{MONO};font-size:28px;font-weight:700;color:{labcol}", lab, (attrs or [None] * len(items))[0] or ""))
    out.append(cells(x, y, items, w=w, h=h, fs=fs, ids=ids, idxfs=idxfs, attrs=attrs))
    for k, c in (marks or {}).items():
        out.append(tint(None, x + k * w, y, w, h, c, 0.22, 0))
    return "".join(out)


# ---- why
o = [sec("why")] + head(P1, "앞의 3개만 뽑는데 네 줄이나 써야 할까요?")
ed, con = pair("why", 1000, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(box(1, ed.left + ed.gut - 6, ed.ly(1) - 4, 700, ed.fs * ed.lh * 4 + 8, RED, 5, 10))
o.append(tag(96, 590, "위 네 줄이 하는 일이 앞 3개를 담는 거예요", RED, 1, 28, lead=False))
sh = Ed(96, 650, 1000, ["const top3 = menus.slice(0, 3);"], fs=34, attrs=rise(2), h=54 + 36 + 34 * 1.5 + 20)
o.append(sh.html())
o.append(sh.under(3, 0, "const top3 = menus.", "slice(0, 3)", GR, 6))
o.append(tag(sh.left + sh.gut + tw("const top3 = menus.slice(0, 3);", 34) + 30, sh.cy(0), "한 줄", GR, 2, 34))
o.append(pybox(con.left, 650, 1824 - con.left, ["top3 = menus[:3]"], "파이썬 13의 슬라이싱이에요", 28, None, rise(4)))
o.append(caption("배열의 일부를 새 배열로 뽑는 메서드가 slice예요. 이번 파트는 slice와 splice예요.", 900, 4))
W("why", o, "메뉴 네 개 가운데 앞의 세 개만 새 배열에 담고 싶어요. 70에서 배운 것만으로는 빈 배열을 만들고, for로 세 번 돌면서 push해야 해서 네 줄이 필요해요. 배열의 일부를 잘라 새 배열로 뽑는 메서드가 slice예요. 한 줄이면 끝나요. 파이썬 13의 menus[:3]과 같은 일이에요. 이번 파트에서는 일부를 뽑는 slice와, 원래 배열에서 칸을 빼고 끼우는 splice를 봐요." + REAL + PRET, ("p1", "자르고 끼우기"))

# ---- slice1
o = [sec("slice1")] + head(P1, "slice(시작, 끝)은 시작 칸부터 끝 칸 앞까지를 새 배열로 뽑아요")
ed, con = pair("slice1", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.under(2, 1, "const part = menus.slice(", "1, 3", OR, 6))
o.append(lspot_off(3))
CX0, CY0, CW = 150, 640, 200
o.append(p(f"position:absolute;left:{CX0}px;top:{CY0 - 90}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus"))
o.append(cells(CX0, CY0, ["아메리카노", "라떼", "모카", "녹차"], w=CW, h=96, fs=24, ids=["s0", "s1", "s2", "s3"]))
o.append(tint(2, CX0 + CW, CY0, 2 * CW, 96, SL, 0.22, 0))
o.append(tag(CX0 + CW, CY0 + 150, "1번부터", IDX, 2, 28, lead=False))
o.append(tag(CX0 + 2 * CW + 70, CY0 + 150, "3번 칸 앞까지 (3번은 빼요)", OR, 2, 28, lead=False))
PX = 1100
for k, (nm, src) in enumerate([("라떼", "s1"), ("모카", "s2")]):
    o.append(f'<div{fly(3, src)} style="position:absolute;left:{PX + k * CW}px;top:{CY0}px;width:{CW}px;height:96px;box-sizing:border-box;background:#FFFFFF;border:3px solid {SL};border-radius:12px;display:flex;align-items:center;justify-content:center">' + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:{INK}", e(nm)) + '</div>')
o.append(p(f"position:absolute;left:{PX}px;top:{CY0 - 90}px;font-family:{MONO};font-size:28px;font-weight:700;color:{SL}", "part", fade(3)))
o.append(pybox(1100, 790, 724, ["part = menus[1:3]"], "파이썬과 같은 규칙이에요", 26, None, rise(4)))
o.append(caption("원래 배열 menus는 그대로예요. 4번 줄이 네 칸을 모두 보여 줘요.", 900, 5))
W("slice1", o, "slice는 배열의 일부를 새 배열로 뽑아요. 괄호 안에 시작 번호와 끝 번호를 적어요. 시작 칸은 포함하고 끝 칸은 포함하지 않아요. slice(1, 3)은 1번 칸부터 3번 칸 앞까지니까 1번과 2번 두 칸이에요. 파이썬 13의 menus[1:3]과 같은 규칙이에요. 원래 배열은 그대로 네 칸이 남아 있어요. 뽑아낸 칸은 새 배열에 복사돼요." + REAL + PRET)


def card_cells(x, y, items, w=200, h=84, fs=24, color=IDX, ids=None, attrs=None, bg="#FFFFFF", idx=True, start=0):
    return cells(x, y, items, w=w, h=h, fs=fs, color=color, ids=ids, attrs=attrs, bg=bg, idx=idx, start=start)


def one(x, y, w, h, text, color, order=None, kind="fade", fs=24, src=None, did=None, bg="#FFFFFF"):
    at = ""
    if order:
        at = fly(order, src) if kind == "fly" else (rise(order) if kind == "rise" else fade(order))
    i_ = f' id="{did}"' if did else ""
    return (f'<div{i_}{at} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:3px solid {color};border-radius:12px;display:flex;align-items:center;justify-content:center">'
            + p(f"font-family:{MONO};font-size:{fs}px;font-weight:700;color:{INK};white-space:nowrap", e(text)) + '</div>')


# ---- slice2
o = [sec("slice2")] + head(P1, "시작만 적거나 음수를 쓰면 뒤에서부터도 뽑아요")
ed, con = pair("slice2", 960, 28, 26, top=200, con_kw={"row_h": 48})
o.append(ed.html())
o.append(con.html())
ROWS = [("menus.slice(1)", "1번 칸부터 끝까지", "menus[1:]", 1), ("menus.slice(-2)", "뒤에서 두 칸", "menus[-2:]", 2),
        ("menus.slice(0, 3)", "0번부터 2번까지", "menus[0:3]", 3), ("menus.slice()", "처음부터 끝까지, 통째로 복사", "menus[:]  또는 menus.copy()", 4)]
for k, (c_, mean, py_, ln) in enumerate(ROWS):
    o.append(ed.lsp(k + 1, ln))
    y = 622 + k * 78
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:70px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
             + p(f"width:520px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", e(c_))
             + p(f"width:700px;font-size:30px;font-weight:700;color:{IDX if k < 3 else GR}", e(mean))
             + p(f"flex:1;font-family:{MONO};font-size:26px;color:{PYC}", e(py_)) + '</div>')
o.append(lspot_off(5))
o.append(p(f"position:absolute;left:96px;top:580px;font-size:24px;font-weight:700;color:{JSC}", "JS", rise(1)))
o.append(p(f"position:absolute;left:1316px;top:580px;font-size:24px;font-weight:700;color:{PYC}", "파이썬", rise(1)))
o.append(caption("slice는 음수 번호가 돼요. menus[-2]는 undefined였지만 slice(-2)는 뒤에서 두 칸이에요.", 966, 5))
W("slice2", o, "slice의 끝 번호는 생략할 수 있어요. slice(1)은 1번 칸부터 끝까지예요. 음수를 쓰면 뒤에서부터 세요. slice(-2)는 뒤에서 두 칸이에요. 70에서 menus[-1]은 undefined였지만 slice 안의 음수는 뒤에서 세는 번호로 읽어요. 아무것도 적지 않은 slice()는 처음부터 끝까지 통째로 복사한 새 배열이에요. 오른쪽 열은 파이썬 13의 슬라이싱과 같은 일이에요." + REAL + PRET)

# ---- splice1
o = [sec("splice1")] + head(P1, "splice(시작, 개수)는 원래 배열에서 칸을 빼내요")
ed, con = pair("splice1", 960, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(lspot_off(3))
W1, XA, YA, YB = 200, 150, 580, 810
o.append(p(f"position:absolute;left:{XA}px;top:{YA - 90}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus (처음)"))
o.append(cells(XA, YA, ["아메리카노", "라떼", "모카", "녹차"], w=W1, h=84, fs=24, ids=["p0", "p1", "p2", "p3"]))
o.append(tint(2, XA + W1, YA, 2 * W1, 84, RED, 0.22, 0))
o.append(tag(XA + W1, YA + 130, "1번부터 2칸을 빼요", RED, 2, 28, lead=False))
o.append(p(f"position:absolute;left:{XA}px;top:{YB - 62}px;font-family:{MONO};font-size:28px;font-weight:700;color:{RED}", "removed", fade(3)))
for k, (nm, src) in enumerate([("라떼", "p1"), ("모카", "p2")]):
    o.append(one(XA + k * W1, YB, W1, 84, nm, RED, 3, "fly", 24, src))
XB = 760
o.append(p(f"position:absolute;left:{XB}px;top:{YB - 62}px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", "menus (뒤)", fade(3)))
for k, nm in enumerate(["아메리카노", "녹차"]):
    o.append(one(XB + k * W1, YB, W1, 84, nm, IDX, 3, "fade", 24))
o.append(tag(XB + 2 * W1 + 40, YB + 42, "남은 칸이 붙어요", IDX, 3, 28))
o.append(pybox(con.left, con.top + con.h + 30, 1824 - con.left, ["removed = menus[1:3]", "del menus[1:3]"], "파이썬은 두 줄이에요", 26, None, rise(4)))
o.append(caption("splice는 원래 배열을 바꾸고, 빼낸 칸을 새 배열로 돌려줘요.", 950, 4))
W("splice1", o, "splice는 원래 배열에서 칸을 빼내요. 첫째 숫자는 어디서부터인지, 둘째 숫자는 몇 칸인지예요. 슬라이스의 두 번째 숫자는 끝 번호였지만 splice의 두 번째 숫자는 개수라서 헷갈리기 쉬워요. splice(1, 2)는 1번 칸부터 두 칸을 빼요. 빼낸 라떼와 모카는 새 배열로 돌려줘서 removed에 담겼어요. 원래 배열에는 아메리카노와 녹차가 남아서 붙어요. 파이썬은 빼낼 칸을 복사하는 줄과 지우는 del 줄이 따로예요." + REAL + PRET)

# ---- splice2
o = [sec("splice2")] + head(P1, "빼는 개수를 0으로 하면 끼워 넣고, 1로 하면 바꿔요")
ed, con = pair("splice2", 800, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.lsp(3, 3))
o.append(lspot_off(5))
W2, XA, Y1, Y2 = 200, 150, 650, 850
o.append(p(f"position:absolute;left:{XA}px;top:{Y1 - 60}px;font-size:28px;font-weight:700;color:{GR}", "끼우기: splice(1, 0, ...)", fade(1)))
o.append(one(XA, Y1, W2, 76, "아메리카노", IDX, 1))
o.append(f'<p id="vsrc" style="position:absolute;left:{ed.cx(1, "menus.splice(1, 0, ")}px;top:{ed.ly(1)}px;width:1px;height:1px"></p>')
o.append(one(XA + W2, Y1, W2, 76, "바닐라라떼", GR, 2, "fly", 24, "vsrc", bg="#E3F3E9"))
o.append(one(XA + 2 * W2, Y1, W2, 76, "라떼", IDX, 1))
o.append(one(XA + 3 * W2, Y1, W2, 76, "모카", IDX, 1))
o.append(p(f"position:absolute;left:{XA}px;top:{Y2 - 60}px;font-size:28px;font-weight:700;color:{OR}", "바꾸기: splice(2, 1, ...)", fade(3)))
o.append(one(XA, Y2, W2, 76, "아메리카노", IDX, 3))
o.append(one(XA + W2, Y2, W2, 76, "바닐라라떼", IDX, 3))
o.append(one(XA + 2 * W2, Y2, W2, 76, "카페라떼", OR, 4, "fade", 24, bg="#FBEBD2"))
o.append(one(XA + 3 * W2, Y2, W2, 76, "모카", IDX, 3))
o.append(tag(XA + 4 * W2 + 30, Y1 + 38, "아무것도 안 빼요(0칸)", GR, 2, 28))
o.append(tag(XA + 4 * W2 + 30, Y2 + 38, "라떼 한 칸을 빼고 그 자리에 넣어요", OR, 4, 28))
o.append(note(con.left, con.top + con.h + 30, 1824 - con.left, "세 번째 값부터는 끼울 값이에요. 값이 여러 개여도 돼요.", SUB, 26, rise(5)))
W("splice2", o, "splice의 세 번째 값부터는 빼낸 자리에 넣을 값이에요. 빼는 개수를 0으로 하면 아무것도 빼지 않고 그 자리에 끼워 넣기만 해요. 2번 줄은 1번 칸 앞에 바닐라라떼를 끼워요. 라떼와 모카는 한 칸씩 뒤로 밀려요. 빼는 개수를 1로 하고 값을 적으면 그 칸을 빼고 새 값을 넣으니 바꾸기가 돼요. 4번 줄은 2번 칸의 라떼를 카페라떼로 바꿔요." + REAL + PRET)

# ---- cmp1
o = [sec("cmp1")] + head(P1, "slice는 원본 그대로, splice는 원본이 바뀌어요")
ed, con = pair("cmp1", 800, 30, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, GR, 4, 8))
o.append(ed.lsp(2, 3))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, OR, 4, 8))
o.append(lspot_off(3))
CD = [("slice", GR, "원본 그대로", "뽑은 칸을 새 배열로 돌려줘요", 96, ["가", "나", "다", "라"], {1: GR, 2: GR}),
      ("splice", OR, "원본이 바뀌어요", "빼낸 칸을 새 배열로 돌려줘요", 960, ["가", "라"], {})]
for nm, c, a, b, x, cl, mk in CD:
    o.append(f'<div{rise(3)} style="position:absolute;left:{x}px;top:540px;width:864px;height:400px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:3px solid {c};padding:28px 40px">'
             + p(f"font-family:{MONO};font-size:44px;font-weight:700;color:{c}", nm)
             + p(f"font-size:40px;font-weight:700;color:{INK};margin-top:20px", a)
             + p(f"font-size:30px;color:{SUB};margin-top:14px", b) + '</div>')
    o.append(p(f"position:absolute;left:{x + 40}px;top:800px;font-family:{MONO};font-size:26px;font-weight:700;color:{c}", "a (그 뒤)", rise(3)))
    o.append(cells(x + 260, 800, cl, w=120, h=70, fs=28, color=c, idx=False, attrs=[rise(3)] * len(cl)))
    for k2, cc in mk.items():
        o.append(tint(3, x + 260 + k2 * 120, 800, 120, 70, cc, 0.22, 0))
W("cmp1", o, "같은 배열에 slice와 splice를 차례로 써서 비교해요. a.slice(1, 3)을 하고 a를 찍으면 가나다라 네 칸이 그대로예요. a.splice(1, 2)를 하고 a를 찍으면 나와 다가 빠져서 가와 라만 남아요. slice는 원본을 건드리지 않고 복사해서 뽑아요. splice는 원본에서 직접 잘라 내요. 두 메서드 모두 뽑거나 빼낸 칸을 새 배열로 돌려줘요. 원본이 바뀌는지 아닌지가 둘을 가르는 가장 큰 차이예요." + REAL + PRET)
