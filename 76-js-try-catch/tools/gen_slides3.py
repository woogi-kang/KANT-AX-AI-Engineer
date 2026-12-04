
# =====================================================================================================================
# Part 3: throw an error on purpose
# =====================================================================================================================
P3 = "3. throw로 직접 오류 내기"
o = [sec("noerr")] + head(P3, "수량 0이나 -2도 오류 없이 계산돼서 틀린 금액이 나와요", RED)
ed = eds("noerr", 96, 196, 1000, 36)
o.append(ed.html())
con = Term(1136, 196, 688, term_rows("noerr"), 36)
o.append(con.html())
o.append(trow(con, 1, 1, RED, ttw("0", 36) + 30))
o.append(trow(con, 1, 2, RED, ttw("-10000", 36) + 30))
o.append(ed.lsp(1, 4, 2, bar=RED))
o.append(lspot_off(2))
RY = ed.top + ed.h + 50
RC = [("라떼 × 2", "10000원", INK), ("라떼 × 0", "0원", RED), ("라떼 × -2", "-10000원", RED)]
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:{RY}px;width:620px;box-sizing:border-box;background:#FFFFFF;border:2px solid {LINE};border-radius:14px;padding:22px 32px;display:flex;flex-direction:column;gap:6px">'
         + p(f"font-size:26px;font-weight:700;color:{GRAY};margin-bottom:6px", "오늘 주문 영수증")
         + "".join(f'<div style="display:flex;flex-direction:row;height:52px;align-items:center;border-top:2px dashed {LINE}">' + p(f"font-size:30px;color:{c_}", e(a)) + p(f"margin-left:auto;font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(b)) + '</div>' for a, b, c_ in RC) + '</div>')
o.append(note(780, RY + 20, 1044, "오류가 안 나니 잘못된 주문이 영수증에 그대로 찍혀요. 이럴 때는 함수가 스스로 \"이 값은 안 돼요\" 하고 오류를 내야 해요.", INK, 32, rise(3)))
W("noerr", o, "주문 금액을 내는 함수예요. 가격과 수량을 곱해서 돌려줘요. 2잔은 10000원으로 맞아요. 그런데 수량 0과 -2를 넣어도 오류 없이 0원, 마이너스 10000원이 나와요. 컴퓨터 입장에서는 곱셈을 잘했을 뿐이라 오류가 아니에요. 하지만 가게 입장에서는 있을 수 없는 주문이에요. 조용히 틀린 값이 나오면 영수증과 매출 합계까지 틀려요. 이럴 때는 함수가 스스로 이 값은 안 된다고 오류를 내야 해요." + REAL + PRET, ("p3", "throw로 직접 오류 내기"))

o = [sec("newerr")] + head(P3, "new Error(\"설명\")로 오류 객체를 직접 만들어요", RED)
ed = eds("newerr", 96, 196, 1100, 34)
o.append(ed.html())
o.append(ed.under(1, 0, "const err = ", 'new Error("수량은 1 이상이어야 해요")', THR, 6))
con = Term(96, ed.top + ed.h + 24, 1100, term_rows("newerr"), 32)
o.append(con.html())
o.append(trow(con, 2, 1, RED, ttw("Error", 32) + 30))
o.append(trow(con, 2, 2, RED, ttw("수량은 1 이상이어야 해요", 32) + 30))
OX = 1240
o.append(p(f"position:absolute;left:{OX}px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "err", rise(2)))
o.append(objbox(OX, 244, 584, [("name", '"Error"'), ("message", '"수량은 1 이상…"')], 28, rise(2), keyw=190))
o.append(tag(OX, 392, "JSON.parse가 만든 오류(SyntaxError)와 같은 모양이에요", GRAY, 2, 26, lead=False, w=584))
o.append(why(OX, 600, 584, "이름과 설명을 객체 하나에 담아 두면, 받는 catch가 늘 error.message로 꺼내요.", 3))
W("newerr", o, "직접 오류를 내려면 먼저 오류 객체를 만들어요. new Error 괄호 안에 무엇이 잘못됐는지 설명을 글자로 넣어요. new는 Error라는 틀로 새 객체를 하나 만든다는 뜻이에요. 지금은 이 모양 그대로 외워 둬요. 만든 err를 찍어 보면 typeof는 object, name은 Error, message에는 넣은 설명이 들어 있어요. 2파트에서 JSON.parse가 만든 오류도 name과 message를 가진 객체였어요. 같은 모양이라 catch에서 똑같이 error.message로 꺼내 쓸 수 있어요. 만들기만 해서는 아무 일도 안 일어나요. 다음 장에서 throw로 던져요." + REAL + PRET)

o = [sec("throw")] + head(P3, "throw는 오류를 던져요. 잡지 않으면 프로그램이 멈춰요", RED)
ed = eds("throw", 96, 196, 900, 28)
o.append(ed.html())
o.append(ed.lsp(1, 7, bar=RED))
o.append(ed.lsp(2, 2, bar=RED))
o.append(lspot_off(3))
con = Term(1020, 196, 804, term_rows("throw"), 18, lh=1.4)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 18) + 16))
o.append(paint(ed, 3, 8, GRAY, 0.55))
o.append(tag(96, ed.top + ed.h + 36, "9번 줄 \"다음 주문\"은 찍히지 않았어요", GRAY, 3, 28, lead=False))
o.append(why(96, ed.top + ed.h + 110, 900, "잘못된 값으로 계산을 이어 가지 않게, 그 자리에서 멈춰 세워요.", 4))
o.append(tag(1020, con.top + con.h + 36, "Error: 뒤에 우리가 적은 설명이 그대로 나와요", RED, 2, 26, lead=False, w=804))
W("throw", o, "수량이 1보다 작으면 throw new Error로 오류를 던져요. throw는 던지다라는 뜻이에요. 앞 장에서 만든 오류 객체를 던지면 JSON.parse가 실패했을 때와 똑같은 일이 일어나요. 8번 줄에서 수량 0을 넣었더니 3번 줄에서 오류가 던져졌어요. 아무도 잡지 않아서 프로그램이 멈췄고, 9번 줄 다음 주문은 찍히지 않았어요. 터미널의 Error 줄에는 우리가 적은 설명이 그대로 나와요. 아래 at orderPrice는 오류가 난 함수와 줄, 그 아래 at 줄은 그 함수를 부른 8번 줄이에요. throw도 return처럼 만나는 순간 함수가 끝나요. 그래서 5번 줄 계산은 하지 않아요." + REAL + PRET + FOLD)

o = [sec("catchthrow")] + head(P3, "함수 안에서 던진 오류는 부른 곳의 catch가 잡아요", RED)
ed = eds("catchthrow", 96, 190, 1000, 27, lh=1.45)
o.append(ed.html())
o.append(bracket(ed, None, 7, 9, TRY))
o.append(bracket(ed, None, 10, 11, CAT))
con = Term(1136, 190, 688, term_rows("catchthrow"), 26)
o.append(con.html())
o.append(ed.lsp(1, 8, bar=TRY))
o.append(ed.lsp(2, 2, bar=RED))
o.append(ed.lsp(3, 11, bar=CAT))
o.append(jump(3, ed.end(2) + 20, ed.cy(2), ed.left + ed.w - 50, ed.cy(11), ed.end(11) + 24, RED, 4))
o.append(lspot_off(4))
for i in (4, 5, 9):
    o.append(paint(ed, 4, i, GRAY, 0.55))
o.append(trow(con, 4, 0, CAT, ttw("주문 실패: 수량은 1 이상이어야 해요", 26) + 30))
o.append(trow(con, 4, 1, GR, ttw("다음 주문", 26) + 30))
SK = [("① 9번 줄", "orderPrice(5000, 0)을 불러요", TRY), ("② 3번 줄", "throw로 오류를 던져요", RED), ("③ 12번 줄", "부른 곳의 catch가 받아요", CAT), ("④ 건너뛴 줄", "5, 6, 10번 (회색)", GRAY)]
for k, (a, b, c_) in enumerate(SK):
    y = con.top + con.h + 40 + k * 104
    o.append(f'<div{fade(k + 1)} style="position:absolute;left:1136px;top:{y}px;width:688px;display:flex;flex-direction:column;gap:2px">'
             + p(f"font-size:28px;font-weight:700;color:{c_}", e(a)) + p(f"font-size:26px;color:{INK}", e(b)) + '</div>')
W("catchthrow", o, "이번에는 orderPrice를 부르는 9번 줄을 try로 감쌌어요. 함수 안 3번 줄에서 오류를 던지면 함수가 바로 끝나요. 오류는 함수를 부른 곳으로 거슬러 올라가는데, 그곳이 try 안이라서 12번 줄 catch가 받아요. 그래서 주문 실패와 우리가 적은 설명이 찍히고, 프로그램은 멈추지 않고 다음 주문까지 찍어요. 5번 줄 계산해요, 6번 줄 return, 10번 줄 합계는 모두 건너뛰었어요. 오류를 내는 쪽은 함수, 잡는 쪽은 함수를 부른 곳이에요. 함수는 무엇이 잘못됐는지만 알리고, 어떻게 할지는 부른 쪽이 정해요." + REAL + PRET)

o = [sec("vsreturn")] + head(P3, "return -1로 알리면, 확인을 빼먹은 곳에서 틀린 합계가 나와요", RED)
ed = eds("vsreturn", 96, 196, 980, 27)
o.append(ed.html())
o.append(ed.ringw(1, 2, "    return ", "-1", RED, 4))
o.append(ed.lsp(2, 8, bar=RED))
o.append(lspot_off(3))
con = Term(96, ed.top + ed.h + 24, 980, term_rows("vsreturn"), 28)
o.append(con.html())
o.append(trow(con, 2, 0, RED, ttw("합계: 9999", 28) + 30))
o.append(p(f"position:absolute;left:1140px;top:196px;font-size:28px;font-weight:700;color:{GRAY}", "합계"))
o.append(p(f"position:absolute;left:1140px;top:236px;font-family:{MONO};font-size:120px;font-weight:700;color:{RED}", "9999", ' id="sum"' + COUNT(2)))
o.append(tag(1140, 420, "10000 + (-1). -1이 금액처럼 더해졌어요", RED, 2, 28, lead=False, w=684))
CMPR = [("return -1", "부른 쪽이 if로 확인을 잊으면 틀린 값이 그대로 흘러가요", RED), ("throw", "잡지 않으면 프로그램이 멈추고 설명을 보여 줘요. 그냥 지나갈 수 없어요", GR)]
for k, (a, b, c_) in enumerate(CMPR):
    y = 520 + k * 150
    o.append(f'<div{rise(3)}{DELAY(k * 90)} style="position:absolute;left:1140px;top:{y}px;width:684px;box-sizing:border-box;border-top:4px solid {c_};padding-top:16px;display:flex;flex-direction:column;gap:6px">'
             + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{c_}", e(a)) + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all", e(b)) + '</div>')
o.append(why(1140, 840, 684, "값으로 알리면 확인을 잊기 쉬워요. throw는 잡지 않으면 멈춰서 못 지나쳐요.", 4))
W("vsreturn", o, "오류를 내지 말고 -1 같은 표시 값을 돌려주면 안 될까요? 수량이 잘못되면 -1을 돌려주는 함수를 만들었어요. 부를 때마다 if로 -1인지 확인하면 되지만, 9번 줄처럼 확인을 빼먹으면 -1이 금액처럼 합계에 더해져요. 그래서 합계가 9999원이 됐어요. 오류도 안 나서 한참 뒤에야 알아채요. throw는 달라요. 부른 쪽이 잡지 않으면 프로그램이 멈추고 설명을 보여 줘요. 잘못된 값이 조용히 흘러갈 수 없어요. 이것이 직접 오류를 던지는 까닭이에요." + REAL + PRET)

o = [sec("vsif")] + head(P3, "미리 물을 수 있으면 if, 해 봐야 알면 try예요")
IFR = [("수량이 1보다 작나요?", "if로 묻고 throw", "직접 확인할 수 있어요 (67의 if, 오늘의 throw)"),
       ("파일이 있나요?", "if (fs.existsSync(…)) 또는 try", "72에서는 if로 물었어요. try로 잡아도 돼요"),
       ("JSON 안이 규칙에 맞나요?", "try와 catch", "묻는 함수가 없어서 parse해 봐야 알아요"),
       ("부른 함수가 throw하나요?", "try와 catch", "함수 안에서 던진 오류는 부른 곳에서 잡아요")]
o.append(table(96, 200, 1728, ["이럴 때", "쓰는 것", "까닭"], [[e(a), e(b), e(c)] for a, b, c in IFR], [560, 560, 608], 30, 104,
               attrs=STAGGER(1, 80), mono=[1], colors={1: TRY}))
FX = 96
o.append(f'<div{rise(2)} style="position:absolute;left:{FX}px;top:760px;width:1728px;height:150px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:40px;padding:0 40px">'
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{THR};white-space:nowrap", "throw") + p(f"font-size:30px;color:{INK}", "오류를 내는 쪽")
         + p(f"font-size:40px;font-weight:700;color:{GRAY}", "→")
         + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{TRY};white-space:nowrap", "try") + p(f"font-family:{MONO};font-size:34px;font-weight:700;color:{CAT};white-space:nowrap", "catch") + p(f"font-size:30px;color:{INK}", "오류를 받는 쪽") + '</div>')
W("vsif", o, "if와 try는 언제 쓸까요? 수량처럼 내 코드가 직접 확인할 수 있으면 67의 if로 묻고, 안 되는 값이면 throw로 오류를 내요. 파일이 있는지는 72처럼 existsSync로 물어도 되고 try로 잡아도 돼요. JSON 안이 맞는지처럼 해 봐야 아는 것, 남이 만든 함수가 throw할 수 있는 것은 try와 catch로 받아요. throw는 오류를 내는 쪽, try와 catch는 받는 쪽이라고 기억해요.")
