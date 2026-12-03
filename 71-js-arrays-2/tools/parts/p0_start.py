# =====================================================================================================================
# cover and setup
# =====================================================================================================================
M5 = ["아메리카노", "라떼", "모카", "녹차"]
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 71</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">배열 다루기<br>한 걸음 더</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">자르고, 줄 세우고, 합치고, 풀어 쓰기<br>slice, sort, reduce, 펼치기, 구조 분해</p>']
CX = 1090
cov.append(p(f"position:absolute;left:{CX}px;top:200px;font-family:{MONO};font-size:30px;font-weight:700;color:#8FB4F5", "menus", rise(2)))
for k, m in enumerate(M5):
    x = CX + k * 140
    cov.append(f'<div{rise(2)}{DELAY(k * 70)} style="position:absolute;left:{x}px;top:300px;width:132px;height:110px;border-radius:14px;background:#2B3242;border:3px solid {"#F2C94C" if k in (1, 2) else "#5B82D6"};display:flex;align-items:center;justify-content:center">'
               + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:#F6F5F1;white-space:nowrap", e(m)) + '</div>')
    cov.append(p(f"position:absolute;left:{x}px;top:254px;width:132px;text-align:center;font-family:{MONO};font-size:26px;font-weight:700;color:#8FB4F5", str(k), rise(2) + DELAY(k * 70)))
cov.append(p(f"position:absolute;left:{CX}px;top:470px;font-family:{MONO};font-size:30px;font-weight:700;color:#F2C94C", "menus.slice(1, 3)", rise(3)))
cov.append(p(f"position:absolute;left:{CX}px;top:540px;font-size:44px;font-weight:700;color:#F2C94C", "↓", rise(3)))
for k, m in enumerate(M5[1:3]):
    x = CX + (k + 1) * 140
    cov.append(f'<div{rise(3)} style="position:absolute;left:{x}px;top:620px;width:132px;height:110px;border-radius:14px;background:#2B3242;border:3px solid #F2C94C;display:flex;align-items:center;justify-content:center">'
               + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:#F6F5F1;white-space:nowrap", e(m)) + '</div>')
cov.append(p(f"position:absolute;left:{CX}px;top:770px;font-family:{MONO};font-size:30px;font-weight:700;color:#7FD6DC", "prices.reduce((sum, p) => sum + p, 0)", rise(4)))
cov.append(p(f"position:absolute;left:{CX}px;top:830px;font-family:{MONO};font-size:34px;font-weight:700;color:#7FD6DC", "→ 15000", rise(4)))
cov.append(shine(5, "cov-h1"))
W("cover", cov, "70에서 배열 만들기, 번호로 꺼내기, push와 pop, map과 filter를 배웠어요. 이번에는 배열을 한 걸음 더 다뤄요. 일부만 잘라 내고, 줄 세우고, 하나의 값으로 합치고, 배열을 펼치고 풀어서 변수에 담는 법이에요. 우리 카페 메뉴와 장바구니로 연습해요.")
ORDER.append("toc")

o = [sec("setup")] + head("들어가기", "70에서 쓰던 js-basics 폴더의 main.js를 그대로 써요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "오늘도 이 파일 하나를 고쳐요")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 80
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, JSC, 1, 26))
st = Term(96, 440, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("main.js 내용을 예제로 바꾸고 저장하기", "저장하면 Prettier가 줄을 정리해요"), ("node main.js 치기", "고친 뒤에는 ↑ 키로 앞 명령을 다시 불러요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("예제마다 main.js를 바꿔 저장하고 node main.js로 실행해요. 결과는 터미널에 나와요.", 940, 6))
W("setup", o, "70에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. node -v로 버전이 나오는지 확인해요. 예제마다 main.js 내용을 바꾸고 저장한 뒤 node main.js를 쳐요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요. 같은 명령은 위 화살표 키로 다시 불러요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")
