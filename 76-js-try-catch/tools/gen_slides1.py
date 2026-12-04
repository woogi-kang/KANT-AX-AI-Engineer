FOLD = " 오류 아래의 회색 at 줄 가운데 node:로 시작하는 Node 안쪽 기록은 한 줄로 줄였어요. main.js를 가리키는 at 줄은 그대로 뒀어요."


def bracket(ed, order, i0, i1, color, label=None, lx=None, attrs=""):
    """The block try, catch or finally owns: a bar in the editor's gutter beside lines i0..i1, and an optional label
    on the right of the first line (inside the dark editor, in the light version of the same color)."""
    y0, y1 = ed.ly(i0), ed.ly(i1) + ed.fs * ed.lh
    at = (fade(order) if order else "") + attrs
    out = [f'<div{at} style="position:absolute;left:{ed.left + 8}px;top:{y0 + 3:.0f}px;width:9px;height:{y1 - y0 - 6:.0f}px;border-radius:5px;background:{color}"></div>']
    if label:
        x = lx if lx is not None else ed.left + ed.w - 40 - tw(label, 24)
        out.append(p(f"position:absolute;left:{x:.0f}px;top:{ed.cy(i0) - 17:.0f}px;font-family:{SANS};font-size:24px;font-weight:700;line-height:34px;color:{LIGHT.get(color, color)};white-space:nowrap", e(label), at))
    return "".join(out)


def paint(ed, order, i, color, alpha=0.28, n=1):
    x, y, w, h = ed.band(i, n)
    return tint(order, x, y + 2, w - 8, h - 4, color, alpha, 6)


WHY_BOTTOM = 52   # the box sits in the same place on every slide: bottom left, clear of the copyright corner


def why(x, y, w, text, order=None):
    """The one-line "왜 이렇게 쓰나요?" box (CLAUDE.md 2-3). x, y, w are ignored: the place is fixed."""
    at = rise(order) if order else ""
    return (f'<div{at} style="position:absolute;left:96px;bottom:{WHY_BOTTOM}px;max-width:1420px;box-sizing:border-box;display:flex;align-items:baseline;gap:22px;background:#FFFFFF;border-radius:14px;border-left:8px solid {JSC};padding:18px 30px;box-shadow:0 10px 24px rgba(29,35,48,0.08)">'
            + p(f"font-size:24px;font-weight:700;color:{JSC};white-space:nowrap;flex:none;margin:0", "왜 이렇게 쓰나요?")
            + p(f"font-size:26px;line-height:1.4;color:{INK};word-break:keep-all;margin:0", text) + "</div>")


WHY_TOP = 1080 - WHY_BOTTOM - 76   # keep everything else above this line on slides with a why box


def trow(con, order, i, color, w=None):
    return box(order, con.left + 10, con.ry(i) + 2, w or con.w - 20, con.ys[i][1] - 4, color, 4, 8)


def tline(con, order, i, j, n, color, w):
    return box(order, con.left + 12, con.ly(i, j) - 2, w, con.lh * n + 4, color, 4, 8)


def jump(order, x1, y1, xr, y2, x2, color=RED, width=5, head=18):
    """A dashed route from (x1, y1) right to xr, down to y2, then left to x2, ending in an arrowhead."""
    at = fade(order) if order else ""
    return (f'<svg{at} viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none">'
            f'<g fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke-dasharray="12 10" d="M{x1:.0f},{y1:.0f} L{xr:.0f},{y1:.0f} L{xr:.0f},{y2:.0f} L{x2 + 4:.0f},{y2:.0f}"/>'
            f'<path d="M{x2 + head:.0f},{y2 - head * 0.6:.0f} L{x2:.0f},{y2:.0f} L{x2 + head:.0f},{y2 + head * 0.6:.0f}"/></g></svg>')


def flowbox(x, y, w, h, text, color, attrs="", mono=True, fs=28, bg="#FFFFFF", ink=None, dashed=False, tid=None):
    idt = f' id="{tid}"' if tid else ""
    return (f'<div{idt}{attrs} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border:3px {"dashed" if dashed else "solid"} {color};border-radius:12px;background:{bg};display:flex;align-items:center;padding:0 22px">'
            + p(f"font-family:{MONO if mono else SANS};font-size:{fs}px;font-weight:700;color:{ink or INK};white-space:nowrap", text) + '</div>')


# =====================================================================================================================
# cover
# =====================================================================================================================
cov = [f'<section id="cover" data-transition="fade" style="background:{INK};color:#F6F5F1;font-family:{SANS};font-variant-ligatures:none;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">',
       '<p style="font-size:28px;font-weight:700;color:#F2C94C;letter-spacing:2px">풀스택 AI/AX 엔지니어 · 76</p>',
       f'<h1 id="cov-h1"{SLAM(1)} style="font-size:88px;font-weight:900;line-height:1.14;color:#F6F5F1">오류가 나도<br>멈추지 않게<br>예외 처리</h1>',
       '<p style="font-size:38px;line-height:1.45;color:#BFC6D4">try와 catch로 오류를 잡아 프로그램을 이어 가고<br>throw로 잘못된 값을 직접 막아요</p>']
CX = 1110
cov.append(f'<div{rise(2)} style="position:absolute;left:{CX}px;top:150px;width:620px;height:330px;box-sizing:border-box;border-radius:18px;border:3px solid #5B82D6;background:#232A39"></div>')
cov.append(p(f"position:absolute;left:{CX + 28}px;top:168px;font-family:{MONO};font-size:30px;font-weight:700;color:#8FB4F5", "try", rise(2)))
cov.append(f'<div{rise(2)} style="position:absolute;left:{CX + 28}px;top:226px;width:564px;height:84px;box-sizing:border-box;border-radius:12px;background:#2E3546;display:flex;align-items:center;padding:0 24px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#DCE3EF;white-space:nowrap", "fs.readFileSync(…)") + '</div>')
cov.append(f'<div{rise(3)} id="cov-bad" style="position:absolute;left:{CX + 28}px;top:330px;width:564px;height:84px;box-sizing:border-box;border-radius:12px;background:#3A2326;border:3px solid #E06A6A;display:flex;align-items:center;padding:0 24px;gap:18px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F3B0B0;white-space:nowrap", "JSON.parse(text)") + p("margin-left:auto;font-size:30px;font-weight:900;color:#E06A6A", "오류") + '</div>')
cov.append(jump(4, CX + 592, 372, CX + 680, 560, CX + 600, "#E0A24A", 5))
cov.append(f'<div{rise(4)} style="position:absolute;left:{CX}px;top:520px;width:600px;height:96px;box-sizing:border-box;border-radius:14px;border:3px solid #E0A24A;background:#3A2E1C;display:flex;align-items:center;padding:0 28px;gap:22px">'
           + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:#F5C77E", "catch") + p("font-size:28px;font-weight:700;color:#F5DDB5", "기본 설정으로 열어요") + '</div>')
cov.append(f'<div{rise(5)} style="position:absolute;left:{CX}px;top:680px;width:600px;height:96px;box-sizing:border-box;border-radius:14px;border:3px solid #4FB37A;background:#1D3326;display:flex;align-items:center;padding:0 28px">'
           + p("font-size:30px;font-weight:700;color:#A6E3BF", "주문은 계속 받아요") + '</div>')
cov.append(p(f"position:absolute;left:{CX + 300}px;top:624px;font-size:34px;font-weight:900;color:#4FB37A", "↓", rise(5)))
cov.append(shine(6, "cov-h1"))
W("cover", cov, "오류가 나도 프로그램이 멈추지 않게 만드는 예외 처리를 배워요. 지금까지는 오류가 한 번 나면 node main.js가 그 자리에서 멈췄어요. 오늘은 실패할 수 있는 줄을 try로 감싸고, 실패하면 catch에서 다른 길로 가게 해요. 성공해도 실패해도 꼭 할 일은 finally에 적어요. 마지막에는 수량 0 같은 잘못된 주문을 throw로 직접 막아요.")
ORDER.append("toc")

# =====================================================================================================================
# setup
# =====================================================================================================================
o = [sec("setup")] + head("들어가기", "66에서 만든 js-basics 폴더의 main.js를 node로 실행해요", WEB)
TREE = [("js-basics/", INK, 0, True, None), ("main.js", JSC, 1, False, "예제마다 바꿔 저장할 파일"), ("config.json", OR, 1, False, "1파트와 5파트에서 일부러 깨 둘 설정 파일"), ("cart.json", OR, 1, False, "5파트 코드가 만들 파일")]
for i, (n_, c_, d, folder, t_) in enumerate(TREE):
    y = 230 + i * 76
    s_ = ("▸ " if folder else "") + n_
    o.append(p(f"position:absolute;left:{96 + d * 56}px;top:{y}px;font-family:{MONO};font-size:34px;font-weight:700;line-height:64px;color:{c_};white-space:nowrap", e(s_), (rise(1) + DELAY(i * 60)) if i else ""))
    if t_:
        o.append(tag(96 + d * 56 + tw(s_, 34) + 30, y + 32, t_, c_, 1, 26))
st = Term(96, 580, 820, [("out", [NODE_V])], 28, cmd="node -v", attrs=rise(1))
o.append(st.html())
o.append(tag(96, st.top + st.h + 40, "66에서 설치한 Node.js 버전이 나오면 준비 끝이에요", GRAY, 1, 26, lead=False))
STEPS = [("VS Code에서 js-basics 폴더 열기", "File > Open Folder"), ("터미널 열기", "Terminal > New Terminal · Windows Ctrl+` · Mac control+`"),
         ("node main.js 치기", "결과는 그 터미널에 바로 나와요"), ("main.js를 고치고 저장한 뒤 다시 실행", "↑ 키를 누르면 앞 명령이 다시 나와요")]
for i, (t_, s2) in enumerate(STEPS):
    y = 240 + i * 160
    o.append(f'<div{rise(2 + i)} style="position:absolute;left:1010px;top:{y}px;width:810px;display:flex;flex-direction:row;align-items:center;gap:26px">'
             + num(i + 1, JSC, 40) + '<div style="display:flex;flex-direction:column;gap:4px">' + p(f"font-size:32px;font-weight:700;color:{INK};word-break:keep-all", e(t_)) + p(f"font-size:24px;color:{GRAY}", e(s2)) + '</div></div>')
o.append(caption("오늘은 일부러 오류를 내요. 빨간 글자가 나오면 맨 위 줄부터 읽어 봐요.", 940, 6))
W("setup", o, "66에서 만든 js-basics 폴더를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 터미널을 열어요. node -v를 쳐서 버전이 나오면 준비가 끝났어요. 예제마다 main.js 내용을 바꿔 저장하고 node main.js를 쳐요. 1파트와 5파트에서는 config.json을 일부러 깨 두고 실행해요. 오늘은 오류를 일부러 내는 날이라 빨간 글자가 자주 나와요. 66에서 배운 대로 맨 위 줄부터 읽으면 돼요." + " node -v 줄은 이 덱을 만든 Node.js로 실제로 친 결과예요.")

# =====================================================================================================================
# Part 1: a crash stops everything
# =====================================================================================================================
P1 = "1. 오류가 나면 멈춰요"
o = [sec("why")] + head(P1, "설정 파일 하나가 깨지면 프로그램이 통째로 멈춰요")
ed = eds("why", 96, 196, 1150, 26)
o.append(ed.html())
cj = fed("why", "config.json", 1286, 196, 538, 26, after=False)
o.append(cj.html())
o.append(cj.ringw(1, 3, '  "closeHour": 21', ",", RED, 4))
o.append(tag(1286, cj.top + cj.h + 34, "손으로 고치다 끝 쉼표를 남겼어요 (72)", RED, 1, 24, lead=False, w=538))
con = Term(96, ed.top + ed.h + 22, 1150, term_rows("why"), 20, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
o.append(ed.lsp(1, 3, bar=RED))
o.append(lspot_off(2))
o.append(tline(con, 2, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 20) + 16))
o.append(tline(con, 2, ER, 6, 1, RED, ttw(plain(con.rows[ER][1][6]), 20) + 16))
o.append(paint(ed, 3, 4, GRAY, 0.55, 2))
o.append(tag(1286, 640, "4번 줄에서 오류가 나서 5, 6번 줄은 실행되지 않았어요", GRAY, 3, 28, lead=False, w=538))
o.append(tag(1286, 790, "주문도 못 받고 프로그램이 끝났어요", RED, 3, 30, lead=False, w=538))
W("why", o, "우리 카페 프로그램이 켜질 때 config.json에서 영업 시간을 읽어요. 그런데 누가 파일을 손으로 고치다 맨 끝에 쉼표를 남겼어요. 72에서 본 것처럼 JSON은 끝 쉼표를 받지 않아서 4번 줄 JSON.parse가 SyntaxError를 내요. 터미널을 보면 첫 줄은 찍혔지만 영업 시간도, 주문을 받아요도 안 나왔어요. 오류가 한 번 나면 node는 그 자리에서 프로그램을 끝내요. 설정 파일 한 줄 때문에 가게 전체가 문을 닫은 셈이에요. 오늘은 이런 오류를 잡아서 프로그램을 이어 가는 법을 배워요." + REAL + PRET + FOLD, ("p1", "오류가 나면 멈춰요"))

o = [sec("ifcheck")] + head(P1, "파일이 있는지는 미리 물을 수 있어도, JSON이 맞는지는 해 봐야 알아요")
ed = eds("ifcheck", 96, 196, 1140, 28)
o.append(ed.html())
con = Term(96, ed.top + ed.h + 22, 1140, term_rows("ifcheck"), 19, lh=1.38)
o.append(con.html())
ER = len(con.rows) - 1
QX = 1290
QS = [("파일이 있나요?", "fs.existsSync → true", GR, "✓"), ("글자가 들어 있나요?", "text.length → 59", GR, "✓"), ("JSON 규칙에 맞나요?", "미리 묻는 함수가 없어요", RED, "?")]
for k, (q, a, c_, mk) in enumerate(QS):
    y = 220 + k * 170
    o.append(f'<div{rise(k + 1)} style="position:absolute;left:{QX}px;top:{y}px;width:534px;height:140px;box-sizing:border-box;border-bottom:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:26px">'
             + p(f"width:64px;height:64px;flex:none;border-radius:50%;background:{c_};color:#FFFFFF;font-size:36px;font-weight:900;line-height:64px;text-align:center", mk)
             + '<div style="display:flex;flex-direction:column;gap:6px">' + p(f"font-size:32px;font-weight:700;color:{INK}", e(q)) + p(f"font-family:{MONO if k < 2 else SANS};font-size:25px;font-weight:700;color:{c_}", e(a)) + '</div></div>')
o.append(trow(con, 1, 0, GR, ttw("파일이 있나요? true", 19) + 30))
o.append(trow(con, 2, 1, GR, ttw("글자가 몇 개? 59", 19) + 30))
o.append(tline(con, 3, ER, 4, 1, RED, ttw(plain(con.rows[ER][1][4]), 19) + 16))
o.append(note(QX, 760, 534, "그래서 이렇게 해요. 일단 parse해 보고, 실패하면 다른 길로 가요. 이것이 try와 catch예요.", INK, 30, rise(4)))
W("ifcheck", o, "67에서 배운 if로 미리 막으면 되지 않을까요? 파일이 있는지는 72의 fs.existsSync로 물을 수 있어요. 글자가 들어 있는지도 length로 알 수 있어요. 둘 다 통과했는데도 5번 줄 parse에서 멈췄어요. JSON 안이 규칙에 맞는지는 미리 물어보는 함수가 없어요. parse해 봐야 알아요. 서버에서 받은 글자, 사람이 고친 파일처럼 내 코드 밖에서 온 값은 늘 이래요. 그래서 일단 해 보고, 실패하면 다른 길로 가는 방법이 필요해요. 그게 try와 catch예요." + REAL + PRET + FOLD)

# big picture
o = [sec("big")] + head(P1, "try에서 오류가 나면 catch로 건너가고, 프로그램은 이어서 돌아요")
LX, RX0 = 96, 1000
o.append(p(f"position:absolute;left:{LX}px;top:200px;font-size:30px;font-weight:700;color:{GRAY}", "try 없이", rise(1)))
o.append(flowbox(LX, 260, 640, 92, "readFileSync(…)", GRAY, rise(1)))
o.append(arrow(LX + 320, 360, LX + 320, 410, GRAY, 1))
o.append(flowbox(LX, 420, 640, 92, "JSON.parse(text)", RED, rise(1), ink=RED))
o.append(p(f"position:absolute;left:{LX + 470}px;top:446px;font-size:30px;font-weight:900;color:{RED}", "오류", rise(1)))
o.append(p(f"position:absolute;left:{LX}px;top:552px;font-size:32px;font-weight:900;color:{RED}", "여기서 프로그램이 끝나요", rise(1)))
o.append(flowbox(LX, 640, 640, 92, 'console.log("주문을 받아요")', LINE, rise(1), ink="#B8BCC6"))
o.append(tag(LX, 780, "아래 줄은 실행되지 않아요", GRAY, 1, 26, lead=False))
o.append(f'<div{rise(2)} style="position:absolute;left:{RX0}px;top:200px;width:520px;height:400px;box-sizing:border-box;border:4px solid {TRY};border-radius:18px;background:#F3F6FD"></div>')
o.append(p(f"position:absolute;left:{RX0 + 26}px;top:214px;font-family:{MONO};font-size:32px;font-weight:700;color:{TRY}", "try { }", rise(2)))
o.append(flowbox(RX0 + 26, 270, 468, 92, "readFileSync(…)", GRAY, rise(2), fs=26))
o.append(flowbox(RX0 + 26, 420, 468, 92, "JSON.parse(text)", RED, rise(2), ink=RED, fs=26))
o.append(p(f"position:absolute;left:{RX0 + 390}px;top:445px;font-size:28px;font-weight:900;color:{RED}", "오류", rise(2)))
o.append(f'<div{rise(3)} style="position:absolute;left:1580px;top:380px;width:244px;height:220px;box-sizing:border-box;border:4px solid {CAT};border-radius:18px;background:#FDF6EC;display:flex;flex-direction:column;justify-content:center;gap:10px;padding:0 22px">'
         + p(f"font-family:{MONO};font-size:30px;font-weight:700;color:{CAT}", "catch { }") + p(f"font-size:26px;font-weight:700;line-height:1.4;color:{INK};word-break:keep-all", "실패하면 할 일") + '</div>')
o.append(arrow(RX0 + 500, 466, 1572, 466, RED, 3, 5))
o.append(f'<div{rise(4)} style="position:absolute;left:{RX0}px;top:700px;width:824px;height:92px;box-sizing:border-box;border:3px solid {GR};border-radius:12px;background:#FFFFFF;display:flex;align-items:center;padding:0 24px">'
         + p(f"font-family:{MONO};font-size:28px;font-weight:700;color:{INK};white-space:nowrap", 'console.log("주문을 받아요")') + p(f"margin-left:auto;font-size:26px;font-weight:700;color:{GR}", "이어서 실행") + '</div>')
o.append(arrow(RX0 + 260, 606, RX0 + 260, 690, GR, 4))
o.append(arrow(1702, 606, 1702, 690, GR, 4))
o.append(tag(RX0, 830, "오류가 없으면 catch는 건너뛰고 바로 아래로 가요", GRAY, 4, 26, lead=False))
o.append(caption("try는 해 볼 줄을 감싸는 상자, catch는 실패했을 때 갈 곳이에요.", 940, 5))
W("big", o, "오늘 배우는 흐름을 그림 한 장으로 봐요. 왼쪽은 지금까지예요. parse에서 오류가 나면 프로그램이 끝나서 아래 줄이 실행되지 않아요. 오른쪽은 try와 catch를 쓴 모양이에요. 실패할 수 있는 줄을 try 상자에 넣어요. 그 안에서 오류가 나면 프로그램을 끝내지 않고 catch 상자로 건너가요. catch에는 실패했을 때 할 일을 적어요. catch가 끝나면 상자 아래 줄을 이어서 실행해요. 오류가 없으면 catch는 통째로 건너뛰어요. 오류를 예상하고 미리 길을 만들어 두는 일을 예외 처리라고 불러요. 오늘 모든 장에서 try는 파랑, catch는 주황으로 그려요.")

# smallest
o = [sec("smallest")] + head(P1, "try { } 안에서 오류가 나면 catch (error) { }로 가요")
ed = eds("small", 96, 196, 1100, 29)
o.append(ed.html())
o.append(bracket(ed, 1, 1, 3, TRY))
o.append(tag(1240, ed.cy(2), "try: 해 볼 줄", TRY, 1, 30))
o.append(bracket(ed, 2, 4, 6, CAT))
o.append(tag(1240, ed.cy(5), "catch: 실패하면 할 일", CAT, 2, 30))
con = Term(96, ed.top + ed.h + 22, 1100, term_rows("small"), 27)
o.append(con.html())
o.append(trow(con, 2, 0, CAT, ttw("설정이 깨져서 건너뛰어요", 27) + 30))
o.append(trow(con, 3, 1, GR, ttw("주문을 받아요", 27) + 30))
o.append(tag(con.left + ttw("주문을 받아요", 27) + 70, con.cy(1), "멈추지 않고 다음 줄까지 실행했어요", LIGHT[GR], 3, 28))
o.append(why(1240, 610, 584, "parse가 될지는 해 봐야 알아서, 해 볼 일과 실패하면 할 일을 나눠 적어요.", 4))
W("smallest", o, "가장 짧은 예제예요. 끝 쉼표가 있는 JSON을 parse하는 줄을 try 다음 중괄호 안에 넣었어요. 그 뒤에 catch, 괄호 안에 error, 다시 중괄호를 적고 실패했을 때 찍을 말을 넣어요. 실행하면 parse가 실패해서 catch 안의 줄이 찍히고, 그다음 주문을 받아요까지 찍혀요. 1파트 첫 장과 달리 프로그램이 멈추지 않았어요. 왜 이렇게 두 상자로 쓸까요? parse가 성공할지는 실행해 보기 전엔 모르니까 성공할 때 할 일과 실패할 때 할 일을 미리 나눠 적어 두는 거예요. 괄호 안 error는 3파트까지 계속 써요. 이름은 바꿔도 되지만 수업에서는 error로 적어요." + REAL + PRET)
