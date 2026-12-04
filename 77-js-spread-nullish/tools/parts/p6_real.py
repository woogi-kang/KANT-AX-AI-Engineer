# =====================================================================================================================
# Part 6: real situations
# =====================================================================================================================
P6 = "6. 실제 상황"

# ---- x-order
o = [sec("x-order")] + head(P6, "주문 세 건에 기본 주문을 깔고, 손님이 고른 것만 덮어써요")
ed = eds("xorder", 96, 196, 1100, 26)
o.append(ed.html())
con = Term(1236, 196, 588, term_rows("xorder"), 26)
o.append(con.html())
o.append(ed.lsp(1, 0, bar=BL))
o.append(ed.lsp(2, 1, 5, bar=OR))
o.append(ed.lsp(3, 6, bar=SPR))
o.append(ed.under(3, 6, "const orders = requests.map((r) => (", "{ ...base, ...r }", SPR, 5))
o.append(lspot_off(4))
for k in range(3):
    o.append(box(4, con.left + 6, con.ry(k) + 2, con.w - 12, con.ys[k][1] - 4, SPR, 4, 8))
o.append(tag(1236, con.top + con.h + 44, "고르지 않은 칸은 기본값이에요", SPR, 4, 28, w=588))
o.append(tag(1236, con.top + con.h + 104, "70의 ({ })로 객체를 돌려줘요", GRAY, 4, 26, w=588))
o.append(caption("기본값을 고칠 일이 생기면 base 한 곳만 바꾸면 돼요.", 940, 5))
W("x-order", o, "주문서 앱을 만든다고 해 봐요. 기본 주문 base에는 M, 1샷, 우유가 있어요. 손님 요청 requests에는 손님이 바꾼 것만 들어 있어요. map으로 요청마다 { ...base, ...r }를 만들면 기본값 위에 손님 요청을 덮어쓴 주문이 나와요. 화살표 함수가 객체를 돌려줄 때는 70에서 본 대로 소괄호로 감싸요. 둘째 손님은 L과 귀리, 셋째 손님은 2샷만 바뀌고 나머지는 기본값이에요." + REAL + PRET, ("p6", "실제 상황"))

# ---- x-members
o = [sec("x-members")] + head(P6, "전화번호와 주소가 없는 회원도 멈추지 않고 명단에 찍어요")
ed = eds("xmembers", 96, 196, 1100, 24)
o.append(ed.html())
con = Term(1236, 196, 588, term_rows("xmembers"), 26)
o.append(con.html())
o.append(ed.lsp(1, 6, bar=NUL))
o.append(ed.under(1, 6, "  const phone = m.phone ", '?? "미등록"', NUL, 5))
o.append(ed.lsp(2, 7, bar=OPT))
o.append(ed.under(2, 7, "  const city = m.address", "?.", OPT, 5))
o.append(lspot_off(3))
o.append(box(3, con.left + 6, con.ry(1) + 2, con.w - 12, con.ys[1][1] - 4, NUL, 4, 8))
o.append(box(3, con.left + 6, con.ry(2) + 2, con.w - 12, con.ys[2][1] - 4, NUL, 4, 8))
TBY = 680
MB = [("하늘", "010-1234-5678", "서울", False, False), ("바다", "미등록", "-", True, True), ("구름", "미등록", "부산", True, False)]
o.append(f'<div{rise(4)} style="position:absolute;left:96px;top:{TBY}px;width:1100px;height:56px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {INK}">'
         + p(f"width:220px;font-size:26px;font-weight:700;color:{GRAY};padding-left:16px;box-sizing:border-box", "이름") + p(f"width:460px;font-size:26px;font-weight:700;color:{GRAY}", "전화") + p(f"font-size:26px;font-weight:700;color:{GRAY}", "도시") + '</div>')
for k, (n_, ph, ct, eph, ect) in enumerate(MB):
    o.append(f'<div{rise(4)}{DELAY(80 * (k + 1))} style="position:absolute;left:96px;top:{TBY + 56 + k * 70}px;width:1100px;height:70px;display:flex;flex-direction:row;align-items:center;border-bottom:2px solid {LINE}">'
             + p(f"width:220px;font-size:30px;font-weight:700;color:{INK};padding-left:16px;box-sizing:border-box", n_)
             + p(f"width:460px;font-size:30px;font-weight:{700 if eph else 400};color:{NUL if eph else INK};font-family:{SANS if eph else MONO}", e(ph))
             + p(f"font-size:30px;font-weight:{700 if ect else 400};color:{NUL if ect else INK}", e(ct)) + '</div>')
o.append(tag(1236, con.top + con.h + 44, "초록 칸이 기본값으로 채운 자리예요", NUL, 4, 28, w=588))
W("x-members", o, "회원 명단을 찍어요. 바다님은 전화번호를 null로 비워 뒀고 주소도 없어요. 구름님은 phone 키가 아예 없어요. 전화번호는 m.phone ?? 미등록으로 null과 undefined를 모두 미등록으로 바꿔요. 도시는 m.address?.city로 꺼내다가 주소가 없으면 멈추지 않고 undefined를 받고, ?? 로 줄표를 채워요. 아래 표는 터미널 출력을 그대로 옮겨 그린 거예요." + REAL + PRET)

# ---- x-pay
o = [sec("x-pay")] + head(P6, "쿠폰은 없을 수도 있고, 잔 수는 몇 개든 받는 계산 함수")
ed = eds("xpay", 96, 196, 1100, 26)
o.append(ed.html())
con = Term(1236, 196, 588, term_rows("xpay"), 28)
o.append(con.html())
o.append(ed.lsp(1, 0, bar=REST))
o.append(ed.under(1, 0, "function pay(coupon, ", "...prices", REST, 5))
o.append(ed.lsp(2, 2, bar=NUL))
o.append(ed.under(2, 2, "  const rate = coupon", "?.rate ?? 0", NUL, 5))
o.append(lspot_off(3))
PY_ = [("pay({ rate: 10 }, 4500, 5000)", "10% 쿠폰", "8550", 0), ("pay({ rate: 0 }, 4500, 5000)", "0%는 0 그대로 (?? 라서)", "9500", 1), ("pay(null, 4500, 5000, 5500)", "쿠폰 없음, 세 잔", "15000", 2)]
for k, (c_, m_, r_, row) in enumerate(PY_):
    y = 640 + k * 96
    o.append(box(3 + k, con.left + 6, con.ry(row) + 2, con.w - 12, con.ys[row][1] - 4, NUL, 4, 8))
    o.append(f'<div{rise(3 + k)} style="position:absolute;left:96px;top:{y}px;width:1728px;height:88px;display:flex;flex-direction:row;align-items:center;gap:30px;border-top:2px solid {LINE}">'
             + p(f"width:620px;font-family:{MONO};font-size:28px;font-weight:700;color:{INK}", e(c_))
             + p(f"width:520px;font-size:28px;color:{SUB}", e(m_))
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{NUL}", "→ " + r_) + '</div>')
W("x-pay", o, "오늘 배운 셋을 한 함수에 모았어요. 첫 매개변수 coupon은 쿠폰 객체이고, 나머지 잔 값은 ...prices로 몇 개든 배열에 모아요. 할인율은 coupon?.rate ?? 0이에요. 쿠폰이 null이면 ?.가 멈추고 undefined를 주니 ?? 가 0을 채워요. 0퍼센트 쿠폰은 0이 그대로 남아요. 쿠폰이 있는데 rate 키가 빠졌을 때도 0이 들어가요." + REAL + PRET)
