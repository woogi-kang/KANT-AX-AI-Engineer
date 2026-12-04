
# =====================================================================================================================
# Part 4: errors and traps
# =====================================================================================================================
P4 = "4. 오류와 함정"
o = [sec("e-scope")] + head(P4, "try 안에서 만든 const는 try 밖에서 못 써요", RED)
o.append(p(f"position:absolute;left:96px;top:190px;font-size:30px;font-weight:700;color:{RED}", "틀린 코드"))
ed = eds("escope", 96, 240, CW, 22, lh=1.4)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 4, TRY))
o.append(ed.ringw(1, 3, "  ", "const cart", RED, 3))
o.append(ed.ringw(1, 7, "console.log(", "cart", RED, 3))
con = Term(96, ed.top + ed.h + 20, CW, term_rows("escope"), 20, lh=1.36)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 20) + 16))
FX = 96 + CW + 24
GRM = f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">'
fx = Ed(FX, 240, CW, code_lines("escopefix"), fs=22, lh=1.4, attrs=rise(3), raw_html={
    1: GRM + jsyn("let cart = [];") + '</span>',
    4: "&#160;&#160;" + GRM + jsyn("cart") + '</span>' + jsyn(" = JSON.parse(text);") })
o.append(p(f"position:absolute;left:{FX}px;top:190px;font-size:30px;font-weight:700;color:{GR}", "고친 코드", rise(3)))
o.append(fx.html())
fc = Term(FX, fx.top + fx.h + 20, CW, term_rows("escopefix"), 22, attrs=rise(3))
o.append(fc.html())
o.append(trow(fc, 3, 1, GR, ttw("0", 22) + 30))
o.append(note(FX, fc.top + fc.h + 26, CW, "try 앞에서 let으로 만들고, try 안에서는 값만 넣어요.", GR, 26, rise(3)))
W("e-scope", o, "try 안에서 const로 만든 cart를 try 밖 8번 줄에서 쓰면 ReferenceError가 나요. 69에서 배운 대로 중괄호 안에서 만든 let과 const는 그 중괄호 밖에서 보이지 않아요. try의 중괄호도 똑같아요. 고칠 때는 try 앞에서 let으로 cart를 먼저 만들어 빈 배열을 넣어 두고, try 안에서는 등호로 값만 바꿔 넣어요. 파일이 없으면 빈 배열 그대로 남아서 0이 찍혀요. 바꿔 넣어야 하니 const가 아니라 let이에요." + REAL + PRET + FOLD, ("p4", "오류와 함정"))

o = [sec("e-swallow")] + head(P4, "catch에서 오류 내용을 안 찍으면 엉뚱한 까닭을 믿게 돼요", RED)
for k, (name, lab, col) in enumerate([("eswallow", "안내만 찍을 때", RED), ("eswallowfix", "error.message도 찍을 때", GR)]):
    x = 96 + k * (CW + 24)
    ra = rise(2) if k else ""
    o.append(p(f"position:absolute;left:{x}px;top:190px;font-size:30px;font-weight:700;color:{col}", e(lab), ra))
    ed = eds(name, x, 240, CW, 25, attrs=ra)
    o.append(ed.html())
    o.append(ed.ringw(3, 2, "  const config = JSON.", "prase", RED, 3))
    con = Term(x, ed.top + ed.h + 22, CW, term_rows(name), 25, attrs=ra)
    o.append(con.html())
    if k == 0:
        o.append(trow(con, 1, 0, RED, ttw("설정 파일이 깨졌어요", 25) + 30))
        o.append(tag(x, con.top + con.h + 40, "1번 줄 JSON은 멀쩡한데 깨졌다고 해요", RED, 1, 28, lead=False, w=CW))
    else:
        o.append(trow(con, 2, 0, GR, ttw("못 읽었어요: JSON.prase is not a function", 25) + 30))
        o.append(tag(x, con.top + con.h + 40, "진짜 까닭: parse를 prase로 잘못 쳤어요 (TypeError)", GR, 3, 28, lead=False, w=CW))
o.append(caption("catch에는 적어도 error.message를 같이 찍어요. 오류를 숨기면 고칠 곳을 못 찾아요.", 960, 4))
W("e-swallow", o, "왼쪽 catch는 어떤 오류가 나도 설정 파일이 깨졌어요만 찍어요. 그런데 1번 줄 JSON은 멀쩡해요. 진짜 까닭은 3번 줄에서 parse를 prase로 잘못 친 거예요. catch는 오류 종류를 가리지 않고 잡아서 이런 오타 오류까지 삼켜 버려요. 오른쪽처럼 error.message를 같이 찍으면 JSON.prase is not a function, 66에서 본 메서드 철자 오류라는 게 바로 보여요. catch를 쓸 때는 적어도 error.message를 같이 찍어 두는 습관을 들여요." + REAL + PRET)

o = [sec("e-throwstr")] + head(P4, "throw에 글자만 던지면 error.message가 undefined예요", RED)
ed = eds("ethrowstr", 96, 196, 1040, 30)
o.append(ed.html())
o.append(ed.ringw(1, 2, "    throw ", '"수량은 1 이상이어야 해요"', RED, 3))
o.append(ed.under(2, 9, '  console.log("주문 실패:", ', "error.message", RED, 5))
con = Term(1180, 196, 644, term_rows("ethrowstr"), 30)
o.append(con.html())
o.append(trow(con, 2, 0, RED, ttw("주문 실패: undefined", 30) + 30))
o.append(note(1180, con.top + con.h + 30, 644, "글자에는 message라는 칸이 없어요. 70에서 본 대로 없는 칸은 undefined예요.", RED, 28, fade(2)))
FY = ed.top + ed.h + 50
o.append(p(f"position:absolute;left:96px;top:{FY}px;font-size:28px;font-weight:700;color:{GR}", "고치기", rise(3)))
o.append(f'<div{rise(3)} style="position:absolute;left:96px;top:{FY + 46}px;width:1728px;height:84px;box-sizing:border-box;border-radius:12px;background:{ED_BG};display:flex;align-items:center;padding:0 28px">'
         + p(f"font-family:{MONO};font-size:30px;white-space:pre;color:{JS['punc']}", jsyn("    throw ") + f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">' + jsyn("new Error(") + '</span>' + jsyn('"수량은 1 이상이어야 해요"') + f'<span{MARK(3)} style="background:#1F8A4C66;border-radius:4px">' + jsyn(")") + '</span>' + jsyn(";")) + '</div>')
o.append(tag(96, FY + 180, "→ 주문 실패: 수량은 1 이상이어야 해요 (17쪽과 같은 출력)", GR, 3, 28, lead=False))
W("e-throwstr", o, "throw 뒤에는 글자도 던질 수 있어서 오류 없이 실행돼요. 그런데 catch에서 error.message를 찍으면 undefined가 나와요. 던진 것이 오류 객체가 아니라 그냥 글자라서 message라는 칸이 없거든요. 70에서 배운 대로 없는 칸을 꺼내면 undefined예요. 고칠 때는 글자를 new Error 괄호 안에 넣어서 던져요. 그러면 3파트에서 본 것처럼 주문 실패 뒤에 설명이 제대로 나와요. throw 뒤에는 늘 new Error를 붙여요." + REAL + PRET)

o = [sec("e-syntax")] + head(P4, "코드의 문법 오류는 try가 못 잡아요. 파일이 아예 실행되지 않아요", RED)
ed = eds("esyntax", 96, 196, 1100, 30)
o.append(ed.html())
o.append(ed.ringw(1, 4, "", "catch", RED, 3))
con = Term(96, ed.top + ed.h + 22, 1100, term_rows("esyntax"), 22, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
o.append(tline(con, 1, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 22) + 16))
o.append(note(1240, 196, 584, "1번 줄 \"프로그램을 켜요\"도 안 찍혔어요. node가 실행하기 전에 파일 전체를 읽다가 멈췄어요 (66).", RED, 28, fade(2)))
PE = NODE["snippets"]["esyntax"]["prettierError"].split("\n")[0].replace("[error] tools/out/esyntax.js: ", "")
o.append(note(1240, 460, 584, f"저장할 때 Prettier도 정리하지 못하고 알려 줘요: <span style=\"font-family:{MONO};font-size:22px\">{e(PE)}</span>", GRAY, 26, fade(3)))
o.append(p(f"position:absolute;left:1240px;top:700px;font-size:28px;font-weight:700;color:{GR}", "고치기", rise(4)))
o.append(f'<div{rise(4)} style="position:absolute;left:1240px;top:746px;width:584px;height:84px;box-sizing:border-box;border-radius:12px;background:{ED_BG};display:flex;align-items:center;padding:0 24px">'
         + p(f"font-family:{MONO};font-size:30px;white-space:pre;color:{JS['punc']}", f'<span{MARK(4)} style="background:#1F8A4C66;border-radius:4px">' + jsyn("}") + '</span>' + jsyn(" catch (error) {")) + '</div>')
o.append(tag(1240, 880, "try의 중괄호를 닫고 catch를 붙여요", GR, 4, 26, lead=False, w=584))
W("e-syntax", o, "try가 모든 오류를 잡는 건 아니에요. 4번 줄 끝에서 try의 중괄호를 닫지 않고 catch를 적었어요. 이런 코드 자체의 문법 오류는 node가 실행을 시작하기 전에 파일 전체를 읽다가 찾아내요. 그래서 1번 줄 프로그램을 켜요도 찍히지 않고 SyntaxError: Unexpected token catch로 멈춰요. 66에서 같은 이름을 두 번 만들었을 때 파일 전체가 실행되지 않았던 것과 같아요. try는 실행하다가 생기는 오류만 잡아요. 저장할 때 Prettier도 정리하지 못하고 오류를 알려 주니, 저장했는데 모양이 안 바뀌면 문법부터 봐요." + REAL + " 코드는 Prettier가 정리하지 못해서 친 모양 그대로예요." + FOLD)

# =====================================================================================================================
# Part 5: real situations
# =====================================================================================================================
P5 = "5. 실제 상황"
o = [sec("x-config")] + head(P5, "깨진 설정 파일은 잡고, 기본 설정으로 가게를 열어요", GR)
ed = eds("xconfig", 96, 196, 1130, 23)
o.append(ed.html())
o.append(bracket(ed, None, 2, 4, TRY))
o.append(bracket(ed, None, 5, 7, CAT))
cj = fed("xconfig", "config.json", 1266, 196, 558, 24, after=False)
o.append(cj.html())
o.append(cj.ringw(None, 3, '  "closeHour": 21', ",", RED, 4))
o.append(tag(1266, cj.top + cj.h + 34, "1파트 첫 장의 그 파일이에요", RED, None, 24, lead=False, w=558))
con = Term(96, ed.top + ed.h + 22, 1728, term_rows("xconfig"), 23)
o.append(con.html())
o.append(ed.lsp(1, 1))
o.append(ed.lsp(2, 4, bar=RED))
o.append(ed.lsp(3, 5, 3, bar=CAT))
o.append(lspot_off(4))
o.append(trow(con, 3, 0, CAT, ttw(plain(con.rows[0][1][0]), 23) + 30))
o.append(trow(con, 3, 1, CAT, ttw(plain(con.rows[1][1][0]), 23) + 30))
o.append(trow(con, 4, 2, GR, ttw(plain(con.rows[2][1][0]), 23) + 30))
o.append(trow(con, 4, 3, GR, ttw(plain(con.rows[3][1][0]), 23) + 30))
o.append(tag(1266, 560, "파일이 깨져도 가게는 열고, 왜 기본 설정인지도 알려 줘요", GR, 4, 28, lead=False, w=558))
W("x-config", o, "1파트 첫 장에서 프로그램을 멈춰 세운 config.json을 다시 읽어요. 이번에는 2번 줄에서 기본 설정을 let으로 먼저 만들어 둬요. try 안에서 파일을 읽고 parse해서 config를 바꿔 넣어요. 파일이 깨져 있으면 5번 줄 parse가 실패해서 catch로 가요. catch는 기본 설정으로 켠다는 안내와 까닭을 찍어요. config에는 2번 줄 기본 설정이 그대로 남아서 9시부터 21시로 가게를 열어요. 파일이 고쳐지면 try가 성공해서 파일에 적힌 설정을 써요. 실패해도 쓸 값을 try 앞에 let으로 먼저 만들어 두는 모양은 4파트 첫 장에서 봤어요." + REAL + PRET)

o = [sec("x-cart")] + head(P5, "장바구니 파일이 없으면 ENOENT를 잡고 빈 장바구니로 시작해요", GR)
ed = eds("xcart", 96, 190, 1130, 21, lh=1.38)
o.append(ed.html())
o.append(bracket(ed, None, 2, 4, TRY))
o.append(bracket(ed, None, 5, 7, CAT))
con = Term(96, ed.top + ed.h + 18, 1130, two_runs("xcart"), 20, lh=1.36)
o.append(con.html())
o.append(ed.lsp(1, 3, bar=TRY))
o.append(lspot_off(3))
o.append(trow(con, 1, 0, CAT, ttw("새 장바구니로 시작해요", 20) + 30))
o.append(trow(con, 1, 1, CAT, ttw(plain(con.rows[1][1][0]), 20) + 30))
o.append(trow(con, 3, 4, TRY, ttw("장바구니를 이어서 써요", 20) + 30))
o.append(explorer(1266, 196, 558, ["main.js", "cart.json"], new={"cart.json": rise(2)}))
o.append(tag(1266, 470, "첫 실행이 cart.json을 만들고, 두 번째 실행이 그 파일을 읽었어요", GRAY, 2, 26, lead=False, w=558))
o.append(note(1266, 640, 558, "72에서는 fs.existsSync로 먼저 물었어요. try로 잡으면 파일이 없을 때도, 깨져 있을 때도 빈 장바구니로 시작해요.", INK, 28, rise(3)))
W("x-cart", o, "72에서 만든 껐다 켜도 남는 장바구니를 try로 바꿨어요. 처음 실행할 때는 cart.json이 없어서 readFileSync가 72에서 본 ENOENT 오류를 내요. catch가 받아서 새 장바구니로 시작한다고 알리고, cart는 2번 줄의 빈 배열 그대로예요. 라떼를 넣고 파일에 저장해요. 두 번째 실행에서는 파일이 있어서 try가 끝까지 돌고 이어서 써요가 찍혀요. 72에서는 existsSync로 파일이 있는지 먼저 물었어요. try로 잡으면 파일이 없을 때뿐 아니라 내용이 깨져 있을 때도 빈 장바구니로 시작할 수 있어요." + REAL + PRET + " 파일 목록은 실행 뒤 폴더에 남은 파일로 그린 그림이에요.")

o = [sec("x-order")] + head(P5, "잘못된 주문은 throw로 막고, 나머지 주문은 계속 받아요", GR)
ed = eds("xorder", 96, 186, 1060, 21, lh=1.36)
o.append(ed.html())
o.append(bracket(ed, None, 18, 20, TRY))
o.append(bracket(ed, None, 21, 22, CAT))
con = Term(1196, 186, 628, term_rows("xorder"), 21)
o.append(con.html())
o.append(ed.lsp(1, 2, 3, bar=RED))
o.append(trow(con, 1, 1, RED, ttw(plain(con.rows[1][1][0]), 21) + 30))
o.append(ed.lsp(2, 5, 3, bar=RED))
o.append(trow(con, 2, 2, RED, ttw(plain(con.rows[2][1][0]), 21) + 30))
o.append(ed.lsp(3, 17, 7, bar=TRY))
o.append(trow(con, 3, 0, GR, ttw(plain(con.rows[0][1][0]), 21) + 30))
o.append(trow(con, 3, 3, GR, ttw(plain(con.rows[3][1][0]), 21) + 30))
o.append(lspot_off(4))
o.append(p(f"position:absolute;left:1196px;top:{con.top + con.h + 50}px;font-size:28px;font-weight:700;color:{GRAY}", "받은 주문 합계"))
o.append(p(f"position:absolute;left:1196px;top:{con.top + con.h + 90}px;font-family:{MONO};font-size:96px;font-weight:700;color:{GR}", "23500", ' id="sum2"' + COUNT(4)))
o.append(tag(1196, con.top + con.h + 250, "라떼 2잔 10000 + 아메리카노 3잔 13500", GRAY, 4, 26, lead=False, mono=False, w=628))
W("x-order", o, "주문 네 건 중 두 건이 잘못됐어요. 모카는 메뉴에 없고, 라떼 0잔은 수량이 틀렸어요. orderPrice는 메뉴에 없는 이름이면 4번 줄에서, 수량이 1보다 작으면 7번 줄에서 각각 다른 설명으로 오류를 던져요. 70에서 배운 in으로 메뉴에 있는지 묻고, 71에서 배운 구조 분해로 주문을 이름과 수량으로 나눠 담았어요. 반복 안의 try가 오류를 받아서 못 받은 까닭을 찍고 다음 주문으로 넘어가요. 그래서 맞는 두 건만 합계 23500원에 들어가요. 2파트에서 본 반복 안의 try, 3파트의 throw를 같이 쓴 모양이에요." + REAL + PRET)
