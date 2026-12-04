# =====================================================================================================================
# Part 4: default values ?? and ||
# =====================================================================================================================
P4 = "4. 값이 없을 때 채우기 ??"

# ---- why-default: the problem
o = [sec("why-default")] + head(P4, "멈추지는 않지만, 손님 화면에 undefined와 null이 그대로 나와요", RED)
ed, con = pair("whydefault", 980, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 6, "  console.log(`${m.name} 전화: ", "${m.phone}", RED))
o.append(box(1, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(box(1, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 4, 8))
# a drawn receipt-like member card
YC = 620
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:{YC}px;width:780px;height:250px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border:2px solid {LINE};padding:28px 36px;display:flex;flex-direction:column;gap:18px">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY}", "회원 카드 (바다)")
         + p(f"font-size:36px;font-weight:700;color:{INK}", f'전화: <span style="color:{RED};font-family:{MONO}">undefined</span>')
         + p(f"font-size:26px;color:{SUB}", "손님은 undefined가 무슨 뜻인지 몰라요") + '</div>')
o.append(f'<div{rise(3)} style="position:absolute;left:960px;top:{YC}px;width:780px;height:250px;box-sizing:border-box;border-radius:18px;background:#FFFFFF;border:3px solid {NUL};padding:28px 36px;display:flex;flex-direction:column;gap:18px">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY}", "이렇게 보여 주고 싶어요")
         + p(f"font-size:36px;font-weight:700;color:{INK}", f'전화: <span style="color:{NUL}">미등록</span>')
         + p(f"font-size:26px;color:{SUB}", "값이 없을 때 넣을 기본값이 필요해요") + '</div>')
o.append(caption("없는 키는 undefined, 비워 둔 칸은 null이에요. 둘 다 \"미등록\"으로 바꾸고 싶어요.", 940, 4))
W("why-default", o, "이번에는 회원 전화번호를 찍어요. ?.를 쓰지 않아도 멈추지는 않아요. 없는 키를 꺼내면 undefined가 나오고, 66에서 본 null은 일부러 비워 둔 값이에요. 문제는 이 값이 손님 화면에 그대로 나온다는 거예요. 바다님 카드에 전화: undefined라고 찍히면 무슨 뜻인지 알 수 없어요. 값이 없을 때는 미등록 같은 기본값으로 바꿔서 보여 주고 싶어요." + REAL + PRET, ("p4", "?? 기본값"))

# ---- or1: || gives back a value
o = [sec("or1")] + head(P4, "|| 는 왼쪽이 거짓 같은 값이면 오른쪽 값을 돌려줘요")
ed, con = pair("or1", 980, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 6, bar=ORC))
o.append(ed.under(1, 6, "  console.log(`${m.name} 전화: ${", 'm.phone || "미등록"', ORC, 5))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, ORC, 4, 8))
o.append(box(2, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, ORC, 4, 8))
o.append(lspot_off(3))
YR = 640
for k, (left_, truthy, res, od) in enumerate([('"010-1234-5678"', True, '"010-1234-5678"', 1), ("undefined", False, '"미등록"', 2), ("null", False, '"미등록"', 2)]):
    y = YR + k * 92
    o.append(one(96, y, 360, 74, left_ + ' || "미등록"', ORC, od, "rise", 22))
    o.append(p(f"position:absolute;left:480px;top:{y + 14}px;font-size:28px;font-weight:700;color:{GR if truthy else GRAY}", "참 같은 값이라 왼쪽" if truthy else "거짓 같은 값이라 오른쪽", rise(od)))
    o.append(p(f"position:absolute;left:860px;top:{y + 12}px;font-family:{MONO};font-size:30px;font-weight:700;color:{INK}", "→ " + e(res), rise(od)))
o.append(tag(1300, YR + 120, "67의 truthy, falsy로 골라요", GRAY, 2, 26, w=500))
o.append(why("값이 있는지 if로 묻고 기본값을 넣는 다섯 줄을 식 하나로 써요.", 4, ORC))
W("or1", o, "67에서 || 는 조건 두 개 중 하나라도 맞으면 true라고 배웠어요. 사실 || 는 true, false 말고 값을 돌려줘요. 왼쪽 값이 참 같은 값이면 왼쪽 값을, 거짓 같은 값이면 오른쪽 값을 돌려줘요. 67에서 배운 거짓 같은 값은 false, 0, 빈 글자, null, undefined, NaN이었어요. 그래서 m.phone || 미등록은 전화번호가 있으면 번호를, undefined나 null이면 미등록을 돌려줘요. if로 묻고 기본값을 넣는 여러 줄을 식 하나로 써요." + REAL + PRET)

# ---- or-trap: 0 is falsy
o = [sec("or-trap")] + head(P4, "그런데 || 는 0도 없는 값으로 봐요. 수량 0이 1이 됐어요", RED)
ed, con = pair("ortrap", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.ringw(1, 0, "const order = { menu: \"라떼\", ", "qty: 0", BL))
o.append(ed.ringw(1, 0, "const order = { menu: \"라떼\", qty: 0, ", "discount: 0", BL))
o.append(ed.lsp(2, 1, bar=RED))
o.append(box(2, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, RED, 4, 8))
o.append(ed.lsp(3, 2, bar=RED))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, RED, 4, 8))
o.append(lspot_off(4))
YT = 600
for k, (lab, want, got, od) in enumerate([("수량", "0잔 (주문 취소)", "1잔", 2), ("할인", "0% (할인 없음)", "10%", 3)]):
    y = YT + k * 140
    o.append(p(f"position:absolute;left:96px;top:{y + 30}px;font-size:32px;font-weight:700;color:{INK}", lab, rise(od)))
    o.append(one(240, y, 420, 100, want, BL, od, "rise", 30, mono=False))
    o.append(p(f"position:absolute;left:690px;top:{y + 18}px;font-size:48px;font-weight:900;color:{RED}", "→", rise(od)))
    o.append(one(780, y, 300, 100, got, RED, od, "rise", 34, bg="#FDECEC", tcol=RED, mono=False))
o.append(tag(1120, YT + 50, "0은 거짓 같은 값이라 오른쪽 기본값이 나왔어요", RED, 2, 28, w=700))
o.append(tag(1120, YT + 190, "오류도 안 나서 계산서가 틀린 채로 나가요", RED, 3, 28, w=700))
o.append(caption("0, 빈 글자 \"\", false는 없는 값이 아니라 진짜 값일 때가 많아요.", 940, 4))
W("or-trap", o, "|| 에는 함정이 있어요. 수량 0이나 할인 0처럼 0이 진짜 값일 때도 0은 거짓 같은 값이라 오른쪽 기본값이 나와요. 손님이 수량을 0으로 바꿔 취소했는데 1잔이 되고, 할인이 없는 주문인데 10퍼센트가 할인돼요. 오류가 나지 않아서 계산서를 보기 전에는 몰라요. 빈 글자와 false도 같은 일이 생겨요. 값이 정말 없을 때, 그러니까 undefined와 null일 때만 기본값을 쓰고 싶어요." + REAL + PRET)

# ---- nullish1: ??
o = [sec("nullish1")] + head(P4, "?? 는 왼쪽이 null이나 undefined일 때만 오른쪽 값을 써요")
ed, con = pair("nullish1", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 1, bar=NUL))
o.append(ed.under(1, 1, "const qty = order.qty ", "??", NUL, 6))
o.append(box(1, con.left + 6, con.ry(0) + 2, con.w - 12, con.ys[0][1] - 4, NUL, 4, 8))
o.append(ed.lsp(2, 2, bar=NUL))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, NUL, 4, 8))
o.append(ed.lsp(3, 5, bar=NUL))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, NUL, 4, 8))
o.append(lspot_off(4))
YG = 640
# a gate drawing: only null / undefined pass to the default
o.append(p(f"position:absolute;left:96px;top:{YG}px;font-size:28px;font-weight:700;color:{GRAY}", "왼쪽 값이", fade(1)))
GL = [("null", True), ("undefined", True), ("0", False), ('""', False), ("false", False)]
for k, (v, empty) in enumerate(GL):
    x = 96 + k * 200
    o.append(one(x, YG + 50, 180, 70, v, EMPTY if empty else BL, 1, "rise", 26, bg="#EEF0F3" if empty else "#FFFFFF", tcol=GRAY if empty else INK))
    o.append(p(f"position:absolute;left:{x}px;top:{YG + 140}px;width:180px;text-align:center;font-size:24px;font-weight:700;color:{NUL if empty else BL}", "기본값" if empty else "그대로", fade(2) + DELAY(k * 80)))
o.append(f'<div{fade(2)} style="position:absolute;left:96px;top:{YG + 190}px;width:380px;height:6px;border-radius:3px;background:{NUL}"></div>')
o.append(f'<div{fade(2)} style="position:absolute;left:496px;top:{YG + 190}px;width:580px;height:6px;border-radius:3px;background:{BL}"></div>')
o.append(tag(1120, YG + 85, "진짜 없는 값만 기본값으로 바꿔요", NUL, 2, 28, w=700))
o.append(tag(1120, YG + 160, "0, 빈 글자, false는 그대로 남아요", BL, 2, 28, w=700))
o.append(why("|| 는 0과 빈 글자까지 기본값으로 바꿔서 수량 0, 할인 0을 망가뜨려요.", 5, NUL))
W("nullish1", o, "물음표 두 개 ?? 는 왼쪽 값이 null이나 undefined일 때만 오른쪽 기본값을 써요. 이름은 null 병합 연산자예요. 0은 null도 undefined도 아니니 그대로 남아요. 그래서 수량은 0, 할인도 0이 나와요. order에 size 키가 없으니 order.size는 undefined이고, 기본값 M이 나와요. 0, 빈 글자, false가 진짜 값일 수 있는 자리, 특히 숫자에는 || 대신 ?? 를 써요." + REAL + PRET)

# ---- table: || and ?? side by side
o = [sec("table")] + head(P4, "다섯 가지 값으로 || 와 ?? 를 나란히 놓고 봐요")
ed = eds("table", 96, 200, 1100, 26)
o.append(ed.html())
con = Term(1236, 200, 588, term_rows("table"), 22)
o.append(con.html())
TB = [("undefined", '"기본"', '"기본"', True), ("null", '"기본"', '"기본"', True), ("0", '"기본"', "0", False), ('"" (빈 글자)', '"기본"', '""', False), ("false", '"기본"', "false", False)]
TY = 600
o.append(f'<div style="position:absolute;left:96px;top:{TY}px;width:1728px;height:56px;display:flex;flex-direction:row;align-items:center">'
         + p(f"width:420px;font-size:26px;font-weight:700;color:{GRAY}", "왼쪽 값") + p(f"width:420px;font-family:{MONO};font-size:26px;font-weight:700;color:{ORC}", '값 || "기본"')
         + p(f"width:420px;font-family:{MONO};font-size:26px;font-weight:700;color:{NUL}", '값 ?? "기본"') + '</div>')
rows_ = []
for k, (v, o_, n_, same) in enumerate(TB):
    rows_.append(f'<div style="height:58px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE};background:{"transparent" if same else "#FFF6E6"}">'
                 + p(f"width:420px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK};padding-left:12px;box-sizing:border-box", e(v))
                 + p(f"width:420px;font-family:{MONO};font-size:28px;font-weight:700;color:{ORC}", e(o_))
                 + p(f"width:420px;font-family:{MONO};font-size:28px;font-weight:700;color:{NUL}", e(n_))
                 + p(f"flex:1;font-size:26px;font-weight:700;color:{OR if not same else GRAY}", "결과가 달라요" if not same else "같아요") + '</div>')
o.append(f'<div{STAGGER(1, 90)} style="position:absolute;left:96px;top:{TY + 56}px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(box(2, 96, TY + 56 + 2 * 58, 1728, 3 * 58, OR, 5, 10))
o.append(caption("0, 빈 글자, false를 그대로 두고 싶으면 ?? 예요. 그 셋도 기본값으로 바꾸려면 || 예요.", 966, 3))
W("table", o, "다섯 가지 값을 || 와 ?? 왼쪽에 넣어 봤어요. 터미널은 배열 두 칸으로 찍어서 앞 칸이 || 결과, 뒤 칸이 ?? 결과예요. undefined와 null은 둘 다 기본이 나와요. 차이는 아래 세 줄이에요. 0, 빈 글자, false를 || 는 기본으로 바꾸고, ?? 는 그대로 둬요. 빈 이름처럼 빈 글자도 기본값으로 바꾸고 싶을 때만 || 를 쓰고, 나머지는 ?? 를 쓰면 실수가 적어요." + REAL + PRET)

# ---- combo: ?. and ?? together
o = [sec("combo")] + head(P4, "?.로 꺼내고 ??로 채우면, 없는 주소도 한 줄로 처리해요")
ed, con = pair("combo", 980, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 6, bar=NUL))
o.append(ed.under(1, 6, "  const city = m.address", "?.", OPT, 6))
o.append(ed.under(2, 6, "  const city = m.address?.city ", '?? "주소 미등록"', NUL, 6))
o.append(lspot_off(3))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, NUL, 4, 8))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, NUL, 4, 8))
YK = 650
SEGS = [("m.address", BL, 270), ("?.city", OPT, 200), ('?? "주소 미등록"', NUL, 330)]
x = 96
for k, (t_, c_, w_) in enumerate(SEGS):
    o.append(one(x, YK, w_, 80, t_, c_, k + 1, "rise", 26))
    x += w_ + 16
o.append(tag(96, YK + 130, "바다: address가 없어요 → ?.가 undefined → ??가 \"주소 미등록\"", INK, 2, 28, lead=False))
o.append(tag(96, YK + 190, "구름: address는 있는데 city가 없어요 → undefined → \"주소 미등록\"", INK, 3, 28, lead=False))
o.append(caption("?.는 멈추지 않게, ??는 빈자리를 채우게 해요. 둘은 자주 같이 써요.", 940, 4))
W("combo", o, "?.와 ?? 는 자주 같이 써요. ?.로 꺼내다가 중간에 값이 없으면 undefined가 나오고, ?? 가 그 undefined를 기본값으로 바꿔요. 바다님은 address 자체가 없어서 ?.에서 멈추고 주소 미등록이 나와요. 구름님은 address는 있는데 안에 city가 없어서 .city가 undefined이고 역시 주소 미등록이 나와요. ?.는 프로그램이 멈추지 않게, ?? 는 빈자리를 채우게 해요." + REAL + PRET)

# ---- cmp: 69 default parameters and Python
o = [sec("cmp")] + head(P4, "69의 기본값 매개변수, 파이썬 15의 get()과 비교해요")
ed, con = pair("defparam", 980, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.under(1, 0, "function order(menu, ", "qty = 1", PUR, 5))
o.append(box(2, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, RED, 4, 8))
o.append(tag(con.left, con.top + con.h + 40, "기본값은 undefined일 때만, null은 그대로", RED, 2, 26, w=700))
o.append(pybox(96, 640, 980, ['sea = {"name": "바다", "qty": 0}', 'print(sea.get("phone", "미등록"))', 'print(sea.get("qty", 1))', 'print(sea["qty"] or 1)'], "파이썬 15의 get()과 or", 24,
               ["→ 미등록", "→ 0", "→ 1   # or도 0을 없는 값으로 봐요"], rise(3)))
o.append(tag(1110, 760, "get(키, 기본값)은 키가 없을 때만, ?? 와 비슷해요", PYC, 3, 26, w=700))
o.append(tag(1110, 860, "파이썬 or도 || 와 같은 함정이 있어요", PYC, 4, 26, w=700))
W("cmp", o, "69에서 배운 기본값 매개변수 qty = 1도 값이 없을 때 쓰는 기본값이에요. 다만 인자가 undefined일 때만 기본값을 쓰고, null을 넘기면 null이 그대로 들어가요. null까지 1로 바꾸려면 부르는 쪽에서 null ?? 1처럼 ?? 를 써요. 파이썬 15의 get(키, 기본값)은 키가 없을 때만 기본값을 돌려줘서 ?? 와 비슷해요. 파이썬의 or는 JS의 || 와 같아서 0도 없는 값으로 보고 1을 돌려줘요. 파이썬 출력은 같은 코드를 python3로 실제로 실행한 결과예요." + REAL + PRET)
