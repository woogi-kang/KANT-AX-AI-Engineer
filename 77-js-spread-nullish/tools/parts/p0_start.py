# =====================================================================================================================
# cover and setup
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 77</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">펼치기 2와<br>값이 없을 때</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">객체 펼치기, 나머지 매개변수,<br>?. 옵셔널 체이닝, ?? 기본값</p>']
CX, CW = 1060, 300


def cov_card(x, y, title, rows, col, order, cid=None, kind="rise", src=None):
    at = (fly(order, src) if kind == "fly" else rise(order))
    i_ = f' id="{cid}"' if cid else ""
    body = "".join(p(f"font-family:{MONO};font-size:26px;line-height:44px;color:#F6F5F1;white-space:nowrap", f'<span style="color:#C9B8F5">{e(k)}</span>: {e(v)}') for k, v in rows)
    return (f'<div{i_}{at} style="position:absolute;left:{x}px;top:{y}px;width:{CW}px;box-sizing:border-box;border-radius:14px;background:#2B3242;border:3px solid {col};padding:14px 22px">'
            + p(f"font-family:{MONO};font-size:24px;font-weight:700;color:{col};margin-bottom:6px", e(title)) + body + '</div>')


cov.append(cov_card(CX, 170, "base", [("size", '"M"'), ("milk", '"우유"')], "#8FB4F5", 2))
cov.append(cov_card(CX + CW + 60, 170, "custom", [("milk", '"귀리"')], "#F2C94C", 2))
cov.append(p(f"position:absolute;left:{CX}px;top:400px;font-family:{MONO};font-size:30px;font-weight:700;color:#C9B8F5", "{ ...base, ...custom }", rise(3)))
cov.append(cov_card(CX, 470, "order", [("size", '"M"'), ("milk", '"귀리"')], "#C9B8F5", 3))
cov.append(p(f"position:absolute;left:{CX}px;top:730px;font-family:{MONO};font-size:30px;font-weight:700;color:#7FD6A0", 'm.phone ?? "미등록"', rise(4)))
cov.append(p(f"position:absolute;left:{CX}px;top:790px;font-family:{MONO};font-size:34px;font-weight:700;color:#7FD6A0", "→ 미등록", rise(4)))
cov.append(shine(5, "cov-h1"))
W("cover", cov, "71에서 배열을 점 세 개로 펼쳐 봤어요. 이번에는 같은 점 세 개로 객체를 펼쳐 기본 주문에 고객 옵션을 덮어쓰고, 함수가 인자를 몇 개 받든 배열로 모으는 나머지 매개변수를 배워요. 뒤 절반은 값이 없을 때예요. 없는 값에서 속성을 꺼내다 멈추는 프로그램을 ?.로 살리고, ??로 \"미등록\" 같은 기본값을 채워요.")
ORDER.append("toc")

o = [sec("setup")] + head("들어가기", "66부터 쓰던 js-basics 폴더의 main.js를 그대로 써요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "오늘도 이 파일 하나를 고쳐요")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 80
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, JSC, 1, 26))
st = Term(96, 440, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "v22 이상이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("main.js 내용을 예제로 바꾸고 저장하기", "저장하면 Prettier가 줄을 정리해요"), ("node main.js 치기", "고친 뒤에는 ↑ 키로 앞 명령을 다시 불러요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("예제마다 main.js를 바꿔 저장하고 node main.js로 실행해요. 결과는 터미널에 나와요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 열어요. node -v로 버전이 나오는지 확인해요. 예제마다 main.js 내용을 바꾸고 저장한 뒤 node main.js를 쳐요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요. 같은 명령은 위 화살표 키로 다시 불러요. node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")
