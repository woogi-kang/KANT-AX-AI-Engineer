# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("[ 10000, 4500, 5000, 900 ] 순서", "sort()가 숫자를 글자로 비교했어요", "sort((a, b) => a - b)"),
      ("sort 결과가 그대로예요", "중괄호를 열고 return을 뺐어요", "한 줄로 쓰거나 return을 적어요"),
      ("원본 배열이 바뀌었어요", "sort와 splice는 원본을 바꿔요", "[...xs].sort(…)로 복사해서 써요"),
      ("slice와 splice 결과가 달라요", "두 번째 숫자가 끝 번호인지 개수인지 달라요", "slice(1, 3) 끝 번호, splice(1, 3) 개수"),
      ("Reduce of empty array", "빈 배열인데 처음 값을 안 줬어요", "reduce((s, p) => s + p, 0)"),
      ("find 결과가 undefined", "조건에 맞는 칸이 없어요", "if (hit) { … }로 먼저 물어요"),
      ("Math.max(prices)가 NaN", "배열을 통째로 넘겼어요", "Math.max(...prices)"),
      ("b = a 뒤 a도 바뀌었어요", "같은 배열에 이름이 두 개예요", "const b = [...a]"),
      ("구조 분해 값이 undefined", "칸 순서나 키 이름이 달라요", "[a, b]는 순서, { name }은 키 이름")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:740px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1290px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii()
    rows_.append(f'<div style="height:80px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:644px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{26 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:550px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB}", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR}", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 이번 챕터의 함정은 대부분 오류 없이 결과만 이상하게 나와요. 숫자 정렬이 엉뚱하면 sort에 비교 함수를 넣었는지 봐요. 원본이 바뀌었다면 sort나 splice를 복사본에 썼는지 봐요. slice와 splice는 두 번째 숫자의 뜻이 달라요. reduce에서 빈 배열 오류가 나면 처음 값을 적어요. find 결과가 undefined면 꺼내기 전에 if로 물어요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("일부만 복사해서 새 배열로", "slice", "menus.slice(1, 3)", IDX),
      ("원래 배열에서 빼고 끼우기", "splice", "menus.splice(1, 2)", OR),
      ("순서대로 세우기 (숫자)", "sort", "prices.sort((a, b) => a - b)", TEAL),
      ("조건에 맞는 첫 칸 하나", "find", "cart.find((m) => m.name === \"라떼\")", GR),
      ("값 하나로 합치기", "reduce", "prices.reduce((s, p) => s + p, 0)", OR),
      ("복사하기, 이어 붙이기", "[...a]", "[...hot, ...cold]", DOTS),
      ("칸이나 키를 변수에 풀기", "구조 분해", "const [a, b] = xs;   const { name } = m;", DOTS)]
rows_ = []
for k, (when, what, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:90px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:600px;font-size:28px;color:{INK}", e(when))
                 + p(f"width:260px;font-family:{MONO if what[0].isascii() else SANS};font-size:30px;font-weight:700;color:{c}", e(what))
                 + p(f"flex:1;font-family:{MONO};font-size:26px;color:{SUB};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:196px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:870px;width:1728px;height:100px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{RED};white-space:nowrap", "기억할 것")
         + p(f"font-size:28px;line-height:1.45;color:{INK}", "sort, splice는 원본을 바꿔요. 숫자 sort에는 비교 함수를 꼭 넣어요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 일부만 새 배열로 가져올 때는 slice, 원래 배열에서 빼고 끼울 때는 splice를 써요. 숫자를 세울 때는 sort에 비교 함수를 넣고, 조건에 맞는 첫 칸은 find, 값 하나로 합칠 때는 reduce예요. 점 세 개는 복사와 이어 붙이기에 쓰고, 구조 분해는 칸이나 키를 변수로 한꺼번에 풀어요. sort와 splice는 원본을 바꾸니 필요하면 복사본에 써요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "배열 다루기에서 자주 쓰는 줄")
CA = [("일부 복사", "xs.slice(1, 3)   xs.slice(-2)"), ("빼고 끼우기", "xs.splice(1, 2)   xs.splice(1, 0, 값)"), ("숫자 오름차순", "xs.sort((a, b) => a - b)"),
      ("숫자 내림차순", "xs.sort((a, b) => b - a)"), ("복사해서 정렬", "[...xs].sort((a, b) => a - b)"), ("첫 칸 찾기", "xs.find((x) => 조건)"),
      ("하나라도 / 모두", "xs.some((x) => 조건)   xs.every((x) => 조건)"), ("합치기", "xs.reduce((s, x) => s + x, 0)")]
CB = [("복사", "const b = [...a];"), ("이어 붙이기", "const all = [...a, ...b];"), ("값으로 넘기기", "Math.max(...prices)"), ("칸 풀기", "const [a, b] = xs;"),
      ("건너뛰기", "const [, , c] = xs;"), ("나머지 모으기", "const [h, ...rest] = xs;"), ("키로 풀기", "const { name, price } = m;"), ("for...of에서", "for (const { name, qty } of cart)")]


def sheet(x, title, color, rows):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 78
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:78px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:210px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO};font-size:24px;color:{INK};white-space:pre", jsyn(b).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658").replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99")) + '</div>')
    return out


o += sheet(96, "자르기, 정렬, 찾기, 합치기", IDX, CA)
o += sheet(984, "펼치기와 구조 분해", DOTS, CB)
W("cheatsheet", o, "배열 다루기에서 자주 쓰는 줄을 한 장에 모았어요. 왼쪽은 자르기, 정렬, 찾기, 합치기고 오른쪽은 펼치기와 구조 분해예요. 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")
