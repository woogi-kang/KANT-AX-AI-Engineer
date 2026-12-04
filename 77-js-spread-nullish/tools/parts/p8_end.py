# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("고친 적 없는 원래 객체가 바뀌었어요", "= 는 이름만 하나 더 붙여요", "const b = { ...a };"),
      ("덮어쓴 값이 안 바뀌었어요", "바꿀 키를 펼치기 앞에 적었어요", "{ ...base, size: \"L\" }"),
      ("안쪽 객체가 같이 바뀌어요", "펼치기는 한 겹만 복사해요", "안쪽도 { ...a.extra }로 펼쳐요"),
      ("Rest parameter must be last", "...를 맨 뒤가 아닌 곳에 적었어요", "function f(name, ...rest)"),
      ("NaN, 넷째 값이 사라짐", "매개변수 수를 미리 정했어요", "function total(...prices)"),
      ("Cannot read properties of undefined", "없는 값에서 또 꺼냈어요", "m.address?.city"),
      ("?.를 썼는데도 TypeError", "?.를 엉뚱한 자리에 붙였어요", "비어 있는 값 바로 뒤에 ?."),
      ("수량 0이 1이 됐어요", "|| 는 0도 기본값으로 바꿔요", "order.qty ?? 1"),
      ("Unexpected token '??'", "|| 와 ?? 를 괄호 없이 섞었어요", "(a || b) ?? c")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:800px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1340px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii()
    mono_c = c[0].isascii()
    rows_.append(f'<div style="height:80px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:704px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{24 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:540px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b))
                 + p(f"flex:1;font-family:{MONO if mono_c else SANS};font-size:{24 if mono_c else 26}px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 원래 객체가 같이 바뀌면 = 로 복사했는지 보고 { ...a }로 바꿔요. 덮어쓴 값이 안 바뀌면 바꿀 키를 펼치기 뒤에 적었는지 봐요. Cannot read properties of undefined가 나오면 오류 줄의 reading 뒤 이름 앞이 비어 있으니 그 앞에 ?.를 붙여요. 0이 기본값으로 바뀌면 || 를 ?? 로 바꿔요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("객체를 복사하기", "{ ...a }", "const mine = { ...base };", SPR),
      ("기본값 위에 옵션 덮어쓰기", "{ ...a, ...b }", "{ ...base, ...custom }", SPR),
      ("인자를 몇 개든 배열로 받기", "...rest", "function total(...prices) { }", REST),
      ("없을 수 있는 값에서 꺼내기", "?.", "m.address?.city", OPT),
      ("null, undefined일 때 기본값", "??", "m.phone ?? \"미등록\"", NUL),
      ("빈 글자, 0까지 기본값으로", "||", "name || \"손님\"", ORC)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:600px;font-size:30px;color:{INK}", e(when))
                 + p(f"width:300px;font-family:{MONO};font-size:32px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:28px;color:{SUB};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:196px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:100px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{JSC};white-space:nowrap", "다음 챕터")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "78에서는 기다렸다 실행하는 코드, 동기와 비동기를 배워요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 객체를 복사할 때는 { ...a }, 기본값 위에 옵션을 덮어쓸 때는 { ...a, ...b }예요. 인자를 몇 개든 받을 때는 매개변수에 ...를 붙여 배열로 모아요. 없을 수 있는 값에서 꺼낼 때는 ?., 값이 없을 때 기본값을 넣을 때는 ?? 를 써요. 빈 글자나 0까지 기본값으로 바꾸고 싶을 때만 || 를 써요. 다음 78에서는 동기와 비동기를 배워요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "펼치기와 값이 없을 때 자주 쓰는 줄")
CA = [("배열 이어 붙이기", "[...a, ...b]"), ("배열 복사", "const copy = [...a];"), ("값 하나씩 넘기기", "Math.max(...prices)"), ("객체 복사", "const b = { ...a };"),
      ("키 하나 바꾸기", "{ ...base, size: \"L\" }"), ("객체 합치기", "{ ...base, ...custom }"), ("나머지 모으기", "function f(...xs) { }"), ("앞은 따로", "function f(name, ...xs) { }")]
CB = [("없으면 멈추기", "m.address?.city"), ("메서드도", "m.phone?.slice(-4)"), ("없는 칸", "orders[5]?.length"), ("기본값", "m.phone ?? \"미등록\""),
      ("0은 그대로", "order.qty ?? 1"), ("꺼내고 채우기", "m.address?.city ?? \"-\""), ("이어서", "a ?? b ?? 1"), ("섞을 때 괄호", "(a || b) ?? 1")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 78
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:78px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:230px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO};font-size:25px;color:{INK};white-space:pre", jsyn(b).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99")) + '</div>')
    return out


o += sheet(96, "펼치기와 나머지 ...", SPR, CA)
o += sheet(984, "?. 와 ??", NUL, CB)
W("cheatsheet", o, "오늘 배운 줄을 한 장에 모았어요. 왼쪽은 점 세 개로 펼치고 모으는 줄, 오른쪽은 값이 없을 때 쓰는 ?.와 ?? 예요. 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")
