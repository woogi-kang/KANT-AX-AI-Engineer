# =====================================================================================================================
# Part 3: optional chaining ?.
# =====================================================================================================================
P3 = "3. 값이 없을 수도 있을 때 ?."

# ---- why-crash: the problem
fold_err("whycrash")
o = [sec("why-crash")] + head(P3, "주소가 없는 회원 한 명 때문에 프로그램이 멈췄어요", RED)
ed = eds("whycrash", 96, 200, 860, 26)
o.append(ed.html())
con = Term(996, 200, 828, term_rows("whycrash"), 20, lh=1.4)
o.append(con.html())
ER = 1
o.append(ed.ringw(1, 6, "  console.log(m.name, m.address", ".city", RED))
o.append(box(1, con.left + 10, con.ly(ER, 4) - 4, con.w - 20, con.lh + 8, RED, 4, 8))
o.append(box(2, con.left + 10, con.ly(0, 0) - 4, 200, con.lh + 8, GR, 4, 8))
YM = 690
MEM = [("하늘", "서울 출력", GR, "✓"), ("바다", "address가 없어서 멈춤", RED, "✕"), ("구름", "실행되지 않음", GRAY, "–")]
for k, (n_, s_, c_, mk) in enumerate(MEM):
    x = 96 + k * 440
    o.append(f'<div{rise(2 + k)} style="position:absolute;left:{x}px;top:{YM}px;width:400px;height:150px;box-sizing:border-box;border-radius:16px;background:{"#FFFFFF" if k < 2 else "#EEF0F3"};border:3px solid {c_};display:flex;flex-direction:row;align-items:center;gap:22px;padding:0 26px">'
             + p(f"width:60px;height:60px;flex:none;border-radius:50%;background:{c_};color:#FFFFFF;font-size:34px;font-weight:900;line-height:60px;text-align:center", mk)
             + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:34px;font-weight:700;color:{INK if k < 2 else GRAY}", n_) + p(f"font-size:24px;color:{c_}", s_) + '</div></div>')
o.append(tag(1436, YM + 75, "뒤 사람도 못 찍어요", RED, 4, 28, w=380))
o.append(caption("undefined에서 .city를 꺼내려고 하면 TypeError가 나고 그 자리에서 멈춰요.", 940, 4))
W("why-crash", o, "회원 세 명의 이름과 사는 도시를 찍어요. 바다님은 아직 주소를 입력하지 않아서 address 키가 없어요. 없는 키를 꺼내면 undefined이고, undefined에서 다시 .city를 꺼내려고 하니 TypeError: Cannot read properties of undefined가 나요. 오류 줄의 reading 'city'가 무엇을 꺼내다 멈췄는지 알려 줘요. 오류가 나면 프로그램이 그 자리에서 멈추니 세 번째 구름님은 주소가 있는데도 찍히지 않아요. 회원 정보, 서버에서 받은 데이터처럼 빠진 값은 실제로 자주 있어요." + REAL + " 오류 아래 Node 안쪽 at 줄은 한 줄만 남기고 줄였어요." + PRET, ("p3", "?. 옵셔널 체이닝"))

# ---- why-if: the long way
o = [sec("why-if")] + head(P3, "if로 먼저 물어보면 되지만, 꺼낼 때마다 줄이 늘어요")
ed = eds("whyif", 96, 200, 980, 26)
o.append(ed.html())
con = Term(1116, 200, 708, term_rows("whyif"), 26)
o.append(con.html())
o.append(box(1, ed.left + ed.gut - 8, ed.ly(6) - 2, 640, ed.fs * ed.lh * 4 + 4, OR, 5, 10))
o.append(tag(ed.left + ed.gut + 650, ed.cy(7) + 20, "네 줄", OR, 1, 32))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, GR, 4, 8))
o.append(tag(con.left, con.top + con.h + 40, "이제 멈추지 않고 셋 다 찍혀요", GR, 2, 28, lead=False))
sh = Ed(1116, 760, 708, ["console.log(m.name, m.address?.city);"], fs=24, attrs=rise(3), h=54 + 36 + 36 + 14)
o.append(sh.html())
o.append(sh.under(3, 0, "console.log(m.name, m.address", "?.", OPT, 6))
o.append(p(f"position:absolute;left:1116px;top:716px;font-size:26px;font-weight:700;color:{OPT}", "같은 일을 한 줄로", rise(3)))
o.append(caption("주소, 전화번호, 쿠폰처럼 없을 수 있는 값이 늘수록 if도 늘어나요.", 940, 4))
W("why-if", o, "67에서 배운 if로 고칠 수 있어요. m.address가 있을 때만 .city를 꺼내고, 없으면 city를 undefined로 둬요. 이제 바다님에서 멈추지 않고 세 명이 모두 찍혀요. 그런데 꺼낼 값 하나에 네 줄이 들었어요. 전화번호, 쿠폰, 배송지처럼 없을 수 있는 값이 늘면 if도 그만큼 늘어나요. 같은 일을 한 줄로 쓰는 문법이 오른쪽 아래의 물음표 점, ?.이에요." + REAL + PRET)

# ---- opt1: ?.
o = [sec("opt1")] + head(P3, "?.는 앞의 값이 없으면 꺼내지 않고 undefined를 돌려줘요")
ed, con = pair("opt1", 980, 26, 26, top=200)
o.append(ed.html())
o.append(con.html())
o.append(ed.lsp(1, 6, bar=OPT))
o.append(ed.under(1, 6, "  console.log(m.name, m.address", "?.", OPT, 6))
o.append(box(2, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, OPT, 4, 8))
o.append(lspot_off(3))
YF, BH = 640, 76


def step(x, y, w, txt, col, od, bg="#FFFFFF", tc=INK, mono=True):
    return one(x, y, w, BH, txt, col, od, "rise", 24, bg=bg, tcol=tc, mono=mono)


for k, (nm, has, od) in enumerate([("하늘", True, 2), ("바다", False, 3)]):
    y = YF + k * 130
    o.append(p(f"position:absolute;left:96px;top:{y + 20}px;font-size:28px;font-weight:700;color:{INK}", nm, rise(od)))
    o.append(step(200, y, 230, "m.address", BL, od))
    o.append(p(f"position:absolute;left:444px;top:{y + 8}px;font-size:40px;font-weight:900;color:{GRAY}", "→", rise(od)))
    o.append(step(500, y, 200, "있나요?", OPT, od, bg="#E6EEFB", tc=OPT, mono=False))
    o.append(p(f"position:absolute;left:714px;top:{y + 8}px;font-size:40px;font-weight:900;color:{GR if has else RED}", "→", rise(od)))
    if has:
        o.append(step(770, y, 260, "있어요 .city", GR, od, tc=GR, mono=False))
        o.append(p(f"position:absolute;left:1044px;top:{y + 8}px;font-size:40px;font-weight:900;color:{GRAY}", "→", rise(od)))
        o.append(step(1100, y, 200, '"서울"', GR, od))
    else:
        o.append(step(770, y, 260, "없어요, 멈춰요", RED, od, bg="#FDECEC", tc=RED, mono=False))
        o.append(p(f"position:absolute;left:1044px;top:{y + 8}px;font-size:40px;font-weight:900;color:{GRAY}", "→", rise(od)))
        o.append(step(1100, y, 200, "undefined", EMPTY, od, bg="#EEF0F3", tc=GRAY))
o.append(tag(1340, YF + 168, "오류 없이 다음 회원으로 넘어가요", OPT, 3, 26, w=480))
o.append(why("없을 수 있는 값마다 if를 쓰면 길어지고, 하나만 빠뜨려도 프로그램이 멈춰요.", 4, OPT))
W("opt1", o, "점 앞에 물음표를 붙여 ?.로 쓰면, 물음표 앞의 값이 있을 때만 점 뒤를 꺼내요. 앞의 값이 undefined나 null이면 꺼내지 않고 그 자리에서 undefined를 돌려줘요. 이름은 옵셔널 체이닝이에요. 하늘님은 address가 있으니 .city까지 가서 서울이 나와요. 바다님은 address가 없으니 멈추고 undefined가 나와요. 오류가 아니라서 프로그램은 다음 회원으로 넘어가 구름님의 부산까지 찍어요. 앞 장의 if 네 줄이 하던 일을 물음표 하나가 해요." + REAL + PRET)

# ---- opt2: methods and indexes
o = [sec("opt2")] + head(P3, "메서드를 부를 때도, 없는 번호의 칸에도 ?.를 써요")
ed, con = pair("opt2", 980, 28, 26, top=200)
o.append(ed.html())
o.append(con.html())
RW = [(3, "sky.phone?.slice(-4)", "phone이 있어서 slice까지 불러요", '"5678"', GR, 0),
      (4, "sea.phone?.slice(-4)", "phone이 없어서 slice를 부르지 않아요", "undefined", GRAY, 1),
      (6, "orders[5]?.length", "5번 칸이 없어서 length를 꺼내지 않아요", "undefined", GRAY, 2)]
for k, (ln, code, mean, res, c_, row) in enumerate(RW):
    o.append(ed.lsp(k + 1, ln - 1, bar=OPT))
    o.append(box(k + 1, con.left + 6, con.ry(row) + 2, con.w - 12, con.ys[row][1] - 4, c_, 4, 8))
    y = 600 + k * 96
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:88px;display:flex;flex-direction:row;align-items:center;gap:30px;border-top:2px solid {LINE}">'
             + p(f"width:470px;font-family:{MONO};font-size:30px;font-weight:700;color:{OPT}", e(code))
             + p(f"width:640px;font-size:28px;color:{INK}", e(mean))
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", "→ " + e(res)) + '</div>')
o.append(lspot_off(4))
o.append(caption("?.는 없을 수 있는 값 바로 뒤에만 붙여요. 꼭 있는 값에는 붙이지 않아요.", 940, 4))
W("opt2", o, "?.는 메서드를 부를 때도 써요. 하늘님은 전화번호가 있어서 slice(-4)로 끝 네 자리 5678을 꺼내요. 바다님은 phone이 없으니 slice를 부르지 않고 undefined가 나와요. 그냥 점을 썼다면 앞 장처럼 TypeError로 멈췄을 거예요. 배열에서 없는 번호의 칸을 꺼내면 undefined이니, 그 뒤에 무언가를 꺼낼 때도 ?.를 붙여요. 다만 ?.는 없을 수 있는 값 바로 뒤에만 붙여요. 꼭 있어야 하는 값까지 붙이면 진짜 실수를 덮어 버려요." + REAL + PRET)
