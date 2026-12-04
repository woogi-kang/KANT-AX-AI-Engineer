
# =====================================================================================================================
# Part 2: try and catch, one piece at a time
# =====================================================================================================================
P2 = "2. try와 catch 하나씩"
o = [sec("flow")] + head(P2, "오류가 없으면 catch를 건너뛰고, 있으면 오류 난 줄 아래를 건너뛰어요")
CW = 852
for k, (name, lab, col) in enumerate([("flowok", "오류가 없을 때", GR), ("flowbad", "오류가 날 때 (끝 쉼표 하나만 달라요)", RED)]):
    x = 96 + k * (CW + 24)
    o.append(p(f"position:absolute;left:{x}px;top:190px;font-size:30px;font-weight:700;color:{col}", e(lab), rise(k + 1) if k else ""))
    ed = eds(name, x, 240, CW, 25, attrs=rise(k + 1) if k else "")
    o.append(ed.html())
    con = Term(x, ed.top + ed.h + 22, CW, term_rows(name), 25, attrs=rise(k + 1) if k else "")
    o.append(con.html())
    if k == 0:
        for i in (0, 1, 3, 4, 8):
            o.append(paint(ed, 1, i, GR, 0.30))
        o.append(paint(ed, 1, 6, GRAY, 0.55))
        o.append(tag(x + ed.end(6) - x + 24, ed.cy(6), "건너뜀", LIGHT[GRAY], 1, 24))
    else:
        for i in (0, 1, 6, 8):
            o.append(paint(ed, 2, i, GR, 0.30))
        o.append(paint(ed, 2, 3, RED, 0.45))
        o.append(paint(ed, 2, 4, GRAY, 0.55))
        o.append(ed.ringw(2, 0, "const text = '{\"shop\": \"우리 카페\"", ",", RED, 3))
        o.append(tag(x + ed.end(4) - x + 24, ed.cy(4), "건너뜀", LIGHT[GRAY], 2, 24))
        o.append(trow(con, 3, 1, CAT, ttw("3. catch로 왔어요", 25) + 30))
W("flow", o, "두 코드는 1번 줄의 쉼표 하나만 달라요. 왼쪽은 JSON이 맞아서 try 안의 줄이 끝까지 실행되고 catch 안의 3번 안내는 건너뛰어요. 오른쪽은 4번 줄 parse에서 오류가 나요. 그러면 try 안의 5번 줄은 실행하지 않고 곧장 catch로 가서 3번 안내를 찍어요. 두 경우 모두 마지막 4번 줄은 실행돼요. 초록은 실행한 줄, 회색은 건너뛴 줄, 빨강은 오류가 난 줄이에요. 번호를 붙여 찍으면 어느 길로 갔는지 터미널에서 바로 보여요." + REAL + PRET, ("p2", "try와 catch 하나씩"))

# error object
o = [sec("errobj")] + head(P2, "catch (error)의 error에는 오류 이름과 설명이 담겨요")
ed = eds("errobj", 96, 192, 1000, 22)
o.append(ed.html())
OX = 1140
o.append(p(f"position:absolute;left:{OX}px;top:196px;font-family:{MONO};font-size:28px;font-weight:700;color:{OBJ}", "error", rise(1)))
o.append(objbox(OX, 244, 684, [("name", '"SyntaxError"'), ("message", '"Expected property…"')], 28, rise(1), keyw=210))
o.append(why(OX, 430, 684, "오류도 70에서 배운 객체라서, 점을 찍어 error.name과 error.message로 꺼내요.", 3))
con = Term(96, ed.top + ed.h + 22, 1728, term_rows("errobj"), 19, lh=1.3)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=OBJ))
o.append(trow(con, 1, 0, OBJ, ttw("object", 19) + 30))
o.append(ed.lsp(2, 4, 2, bar=OBJ))
o.append(trow(con, 2, 1, OBJ, ttw("SyntaxError", 19) + 30))
o.append(trow(con, 2, 2, OBJ, ttw(plain(con.rows[2][1][0]), 19) + 30))
o.append(ed.lsp(3, 6, bar=GRAY))
o.append(trow(con, 3, 3, GRAY))
o.append(lspot_off(4))
o.append(tag(con.left + 1000, con.ly(3, 2) + con.lh / 2, "통째로 찍으면 at 줄까지 길게 나와요", LIGHT[GRAY], 4, 24))
W("errobj", o, "catch 옆 괄호 안의 error에는 무슨 오류가 났는지 담긴 값이 들어와요. typeof로 물어보면 object, 70에서 배운 객체예요. name에는 오류 종류 SyntaxError가, message에는 무엇이 틀렸는지 설명이 들어 있어요. 1번 글자에서 큰따옴표 키를 기대했는데 작은따옴표가 나왔다는 72의 그 메시지예요. error를 통째로 찍으면 오류 이름과 설명에 at 줄까지 길게 나와요. 사람에게 보여 줄 안내에는 보통 error.message만 써요." + REAL + PRET + FOLD)

# three kinds
o = [sec("kinds")] + head(P2, "어떤 오류든 catch가 잡아요. error.name으로 종류를 알아요")
ed = eds("kinds", 96, 186, 1000, 21, lh=1.32)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 16, 1728, term_rows("kinds"), 22)
o.append(con.html())
KD = [(1, 0, "SyntaxError", "JSON 규칙에 안 맞는 글자를 parse했어요", "72"), (6, 1, "TypeError", "undefined에서 값을 꺼내려 했어요", "70"), (11, 2, "ReferenceError", "만든 적 없는 이름을 썼어요", "66")]
for k, (li, ri, nm, ds, ch) in enumerate(KD):
    o.append(bracket(ed, k + 1, li, li + 2, TRY))
    y = ed.ly(li)
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:1140px;top:{y - 6:.0f}px;width:684px;display:flex;flex-direction:column;gap:6px">'
             + p(f"font-family:{MONO};font-size:32px;font-weight:700;color:{RED}", nm) + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all", e(ds) + f' <span style="color:{GRAY}">({ch}에서 봤어요)</span>') + '</div>')
    o.append(trow(con, k + 1, ri, RED, ttw(plain(con.rows[ri][1][0]), 22) + 30))
W("kinds", o, "지금까지 만난 오류 세 가지를 try 상자 세 개에 하나씩 넣었어요. 빈 글자를 parse하면 72에서 본 SyntaxError, 없는 칸 size에서 length를 꺼내면 70에서 본 TypeError, 만든 적 없는 price를 쓰면 66에서 본 ReferenceError예요. 셋 다 catch가 잡아서 프로그램이 끝까지 돌았어요. catch는 오류 종류를 가리지 않고 잡아요. 무슨 오류인지는 error.name과 error.message를 찍어 보면 알아요." + REAL + PRET)

# finally
o = [sec("finally")] + head(P2, "finally { }는 성공해도 실패해도 마지막에 꼭 실행돼요")
ed = eds("finally", 96, 196, 1040, 28)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 3, TRY, "try", lx=ed.left + 790))
o.append(bracket(ed, 1, 4, 5, CAT, "catch", lx=ed.left + 790))
o.append(bracket(ed, 1, 6, 7, FIN, "finally", lx=ed.left + 790))
con = Term(1180, 196, 644, term_rows("finally"), 22)
o.append(con.html())
o.append(trow(con, 2, 0, GR, ttw("메뉴: 라떼", 22) + 30))
o.append(trow(con, 2, 1, FIN, ttw("읽기 끝", 22) + 30))
o.append(trow(con, 3, 2, CAT, ttw("못 읽었어요: Unexpected end of JSON input", 22) + 30))
o.append(trow(con, 3, 3, FIN, ttw("읽기 끝", 22) + 30))
o.append(tag(1180, con.top + con.h + 36, "11번 줄: 성공 → try, finally", GR, 2, 26, lead=False))
o.append(tag(1180, con.top + con.h + 80, "12번 줄: 빈 글자라 실패 → catch, finally", CAT, 3, 26, lead=False))
o.append(why(96, ed.top + ed.h + 40, 1040, "어느 길로 가든 꼭 할 마무리를 try와 catch에 두 번 적지 않고 한 곳에 적어요.", 4))
W("finally", o, "catch 다음에 finally와 중괄호를 붙이면 그 안의 줄은 try가 성공해도, 실패해서 catch로 가도 마지막에 꼭 실행돼요. 메뉴를 읽는 loadMenu 함수를 두 번 불렀어요. 11번 줄은 JSON이 맞아서 try가 끝까지 돌고 finally의 읽기 끝이 찍혀요. 12번 줄은 빈 글자라 parse가 실패해서 catch로 갔다가 역시 읽기 끝이 찍혀요. try 안과 catch 안에 같은 줄을 두 번 적지 않고, 꼭 해야 할 마무리를 한 곳에 모아 둬요. finally는 필요할 때만 붙여요. try와 catch만 써도 돼요. 오늘 모든 장에서 finally는 보라로 그려요." + REAL + PRET)

# finally runs even after return
o = [sec("finret")] + head(P2, "return으로 함수가 끝나도 finally는 먼저 실행돼요")
ed = eds("finret", 96, 196, 1040, 28)
o.append(ed.html())
o.append(bracket(ed, None, 1, 3, TRY))
o.append(bracket(ed, None, 4, 5, CAT))
o.append(bracket(ed, None, 6, 7, FIN))
con = Term(1180, 196, 644, term_rows("finret"), 30)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=GR))
o.append(ed.lsp(2, 7, bar=FIN))
o.append(trow(con, 2, 0, FIN, ttw("읽기 끝", 30) + 30))
o.append(ed.lsp(3, 10, bar=GR))
o.append(trow(con, 3, 1, GR, ttw("라떼", 30) + 30))
o.append(lspot_off(4))
o.append(note(1180, con.top + con.h + 40, 644, "return이 함수를 끝내기 직전에 finally가 끼어들어요. 그래서 읽기 끝이 라떼보다 먼저 찍혀요.", INK, 28, fade(4)))
o.append(note(1180, con.top + con.h + 210, 644, "try 다음 줄에 적었다면 return 때문에 한 번도 실행되지 않아요.", GRAY, 26, fade(4)))
W("finret", o, "try 다음 줄에 적으면 되지 왜 finally가 따로 있을까요? 이 함수는 try와 catch 안에서 return으로 값을 돌려줘요. 69에서 배운 대로 return을 만나면 함수가 바로 끝나서 그 아래 줄은 실행되지 않아요. finally는 달라요. return이 함수를 끝내기 직전에 finally 안의 줄을 먼저 실행해요. 그래서 터미널에 읽기 끝이 먼저, 돌려받은 라떼가 다음에 찍혀요. 실패한 두 번째 호출도 읽기 끝 다음에 기본 메뉴가 찍혀요. 함수가 어떻게 끝나든 꼭 실행돼야 하는 줄이 finally 자리예요." + REAL + PRET)

# try inside or outside a loop
o = [sec("loop")] + head(P2, "반복 안에 try를 두면 하나가 실패해도 다음 칸으로 넘어가요")
top = Ed(96, 186, 1728, code_lines("inloop")[:1], fs=24, folder="두 파일 모두 1번 줄은 같아요")
o.append(top.html())
o.append(top.ringw(1, 0, "const texts = ['{\"name\": \"라떼\"}', ", '"{name: 모카}"', RED, 3))
for k, (name, lab, col) in enumerate([("inloop", "try가 반복 안에", GR), ("outloop", "try가 반복 밖에", RED)]):
    x = 96 + k * (CW + 24)
    o.append(p(f"position:absolute;left:{x}px;top:{top.top + top.h + 18}px;font-size:30px;font-weight:700;color:{col}", e(lab)))
    ed = Ed(x, top.top + top.h + 66, CW, code_lines(name)[1:], fs=20, start=2, lh=1.32)
    o.append(ed.html())
    if k == 0:
        o.append(bracket(ed, 2, 1, 6, TRY))
    con = Term(x, ed.top + ed.h + 18, CW, term_rows(name), 21)
    o.append(con.html())
    if k == 0:
        o.append(trow(con, 2, 1, CAT, ttw("건너뛰어요: {name: 모카}", 21) + 30))
        o.append(trow(con, 2, 2, GR, ttw("메뉴: 아메리카노", 21) + 30))
    else:
        o.append(trow(con, 3, 1, RED, ttw("멈췄어요: SyntaxError", 21) + 30))
        o.append(tag(con.left + ttw("멈췄어요: SyntaxError", 21) + 70, con.cy(1), "아메리카노는 읽지도 않았어요", LIGHT[THR], 3, 24))
W("loop", o, "메뉴 글자 세 개 중 가운데 모카가 깨져 있어요. 왼쪽은 try를 for 반복 안에 뒀어요. 칸마다 따로 해 보니까 모카에서 실패해도 catch가 건너뛰어요를 찍고 다음 칸 아메리카노로 넘어가요. 오른쪽은 try가 반복 전체를 감쌌어요. 모카에서 오류가 나면 반복을 통째로 빠져나와 catch로 가요. 아메리카노는 읽지도 못했어요. 칸마다 따로 해 보고 싶으면 try를 반복 안에 둬요. 하나라도 실패하면 전부 멈춰야 할 때는 밖에 둬요. 두 코드는 try의 자리만 달라요." + REAL + PRET)
