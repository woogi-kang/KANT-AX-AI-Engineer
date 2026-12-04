
# =====================================================================================================================
# end: trouble, recap, cheatsheet
# =====================================================================================================================
o = [sec("trouble")] + head("막힐 때", "이렇게 나오면 여기를 봐요", RED)
TR = [("오류 한 번에 프로그램이 끝나요", "실패할 수 있는 줄이 try 밖에 있어요", "try { } catch (error) { }로 감싸요"),
      ("ReferenceError: cart is not defined", "try 안에서 만든 const를 밖에서 썼어요", "try 앞에 let으로 만들어 둬요"),
      ("catch가 엉뚱한 까닭만 찍어요", "오류 내용을 안 찍었어요", "error.message를 같이 찍어요"),
      ("주문 실패: undefined", "throw에 글자만 던졌어요", 'throw new Error("설명")'),
      ("SyntaxError: Unexpected token 'catch'", "try의 }를 안 닫았어요 (try가 못 잡아요)", "} catch (error) {로 고쳐요"),
      ("반복이 중간에 통째로 끝나요", "try가 반복 밖에 있어요", "try를 반복 안으로 옮겨요"),
      ("합계: 9999처럼 금액이 틀려요", "잘못된 값을 return -1로 알렸어요", "throw로 막고 catch로 받아요"),
      ("ENOENT: no such file or directory", "파일이 아직 없어요", "catch에서 빈 값으로 시작해요")]
o.append(p(f"position:absolute;left:96px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "보이는 것"))
o.append(p(f"position:absolute;left:800px;top:196px;font-size:26px;font-weight:700;color:{GRAY}", "까닭"))
o.append(p(f"position:absolute;left:1380px;top:196px;font-size:26px;font-weight:700;color:{GR}", "고치기"))
rows_ = []
for k, (a, b, c) in enumerate(TR):
    mono_a = a[0].isascii() and ":" in a
    rows_.append(f'<div style="height:86px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:704px;box-sizing:border-box;padding-right:24px;font-family:{MONO if mono_a else SANS};font-size:{23 if mono_a else 28}px;font-weight:700;color:{RED}", e(a))
                 + p(f"width:580px;box-sizing:border-box;padding-right:24px;font-size:26px;line-height:1.4;color:{SUB};word-break:keep-all", e(b))
                 + p(f"flex:1;font-size:26px;line-height:1.4;font-weight:700;color:{GR};word-break:keep-all", e(c)) + '</div>')
o.append(f'<div{STAGGER(1, 60)} style="position:absolute;left:96px;top:244px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
W("trouble", o, "막혔을 때 보는 표예요. 오류 한 번에 프로그램이 끝나면 그 줄을 try로 감쌌는지 봐요. try 밖에서 cart is not defined가 나오면 try 앞에 let으로 만들어 둬요. catch가 엉뚱한 까닭을 찍으면 error.message를 같이 찍어서 진짜 오류를 봐요. message가 undefined면 throw에 new Error를 붙였는지 봐요. Unexpected token catch는 try의 중괄호를 안 닫은 문법 오류라 try가 잡지 못해요. 반복이 통째로 끝나면 try를 반복 안으로 옮겨요. ENOENT는 파일이 없다는 뜻이라 catch에서 빈 값으로 시작하면 돼요.", ("end", "정리"))

o = [sec("recap")] + head("정리", "이럴 때 이걸 써요")
RC = [("실패할 수 있는 줄을 해 볼 때", "try { … }", TRY),
      ("실패하면 다른 길로 갈 때", "catch (error) { … }", CAT),
      ("무슨 오류인지 볼 때", "error.name  error.message", CAT),
      ("성공해도 실패해도 꼭 할 마무리", "finally { … }", FIN),
      ("잘못된 값을 그 자리에서 막을 때", 'throw new Error("설명");', THR),
      ("미리 물어볼 수 있을 때", "if (조건) { … }", GRAY)]
rows_ = []
for k, (when, code, c) in enumerate(RC):
    rows_.append(f'<div style="height:96px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                 + p(f"width:760px;font-size:30px;color:{INK}", e(when))
                 + p(f"flex:1;font-family:{MONO};font-size:30px;font-weight:700;color:{c};white-space:pre", e(code)) + '</div>')
o.append(f'<div{STAGGER(1, 70)} style="position:absolute;left:96px;top:200px;width:1728px;display:flex;flex-direction:column">' + "".join(rows_) + '</div>')
o.append(f'<div{rise(2)} style="position:absolute;left:96px;top:830px;width:1728px;height:130px;box-sizing:border-box;border-radius:16px;background:#FFFFFF;border:2px solid {LINE};display:flex;flex-direction:row;align-items:center;gap:28px;padding:0 36px">'
         + p(f"font-size:28px;font-weight:700;color:{WEB};white-space:nowrap", "이어서")
         + p(f"font-size:28px;line-height:1.45;color:{INK};word-break:keep-all", "throw는 오류를 내는 쪽, try와 catch는 받는 쪽이에요. 78 동기와 비동기에서도 try와 catch를 그대로 써요.") + '</div>')
W("recap", o, "오늘 배운 것을 언제 쓰는지로 정리해요. 실패할 수 있는 줄은 try로 감싸고, 실패하면 갈 길을 catch에 적어요. 무슨 오류인지는 error.name과 error.message로 봐요. 성공해도 실패해도 꼭 할 마무리는 finally에 적어요. 잘못된 값은 throw new Error로 그 자리에서 막아요. 미리 물어볼 수 있는 것은 if로 먼저 물어요. 78 동기와 비동기에서 기다리는 일이 실패할 때도 try와 catch를 그대로 써요.")

o = [sec("cheatsheet", bg="#FFFFFF")] + head("한 장 요약", "예외 처리에서 자주 쓰는 모양")
CA = [("해 보기", "try {"), ("실패하면", "} catch (error) {"), ("마무리", "} finally {"), ("닫기", "}"),
      ("오류 이름", "error.name"), ("오류 설명", "error.message"), ("오류 만들기", 'new Error("설명")'), ("오류 던지기", 'throw new Error("설명");')]
CB = [("오류가 나면", "try 안의 아래 줄은 건너뛰어요"), ("오류가 없으면", "catch는 건너뛰어요"), ("finally", "return해도 꼭 실행돼요"), ("try 안의 const", "try 밖에서 안 보여요 (let은 앞에)"),
      ("catch 안", "error.message를 같이 찍어요"), ("throw 뒤", "늘 new Error(\"설명\")"), ("반복 안의 try", "실패한 칸만 건너뛰어요"), ("문법 오류", "try가 못 잡아요")]


def light(s):
    return (jsyn(s).replace("color:#D4D4D4", f"color:{INK}").replace("color:#9CDCFE", "color:#001080").replace("color:#CE9178", "color:#A31515").replace("color:#B5CEA8", "color:#098658")
            .replace("color:#DCDCAA", "color:#795E26").replace("color:#569CD6", "color:#0000FF").replace("color:#C586C0", "color:#AF00DB").replace("color:#4EC9B0", "color:#267F99").replace("color:#4FC1FF", "color:#0070C1"))


def sheet(x, title, color, rows, code=True):
    out = [p(f"position:absolute;left:{x}px;top:192px;font-size:32px;font-weight:900;color:{color}", title)]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 84
        body = light(b) if code else e(b)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:840px;height:84px;display:flex;flex-direction:row;align-items:center;border-top:2px solid {LINE}">'
                   + p(f"width:240px;flex:none;font-size:24px;font-weight:700;color:{SUB}", e(a))
                   + p(f"flex:1;font-family:{MONO if code else SANS};font-size:{25 if code else 26}px;color:{INK};white-space:pre", body) + '</div>')
    return out


o += sheet(96, "모양", TRY, CA)
o += sheet(984, "기억할 것", RED, CB, code=False)
W("cheatsheet", o, "예외 처리에서 자주 쓰는 모양을 한 장에 모았어요. 왼쪽은 try, catch, finally와 throw new Error를 적는 모양이고, 오른쪽은 실행 순서와 자주 하는 실수예요. 실습하다 모양이 기억나지 않으면 이 장을 열어 봐요. PDF로 받아 두면 인쇄해서 옆에 두기 좋아요.")

# ---------- order and toc ----------
PARTS = [("Warning", RED, "오류가 나면 멈춰요", "why", "smallest"), ("Tool", TRY, "try와 catch 하나씩", "flow", "loop"),
         ("PaperPlane", THR, "throw로 직접 오류 내기", "noerr", "vsif"), ("Wrench", RED, "오류와 함정", "e-scope", "e-syntax"), ("Star", GR, "실제 상황", "x-config", "x-order")]
want = ["cover", "toc", "setup", "why", "ifcheck", "big", "smallest",
        "flow", "errobj", "kinds", "finally", "finret", "loop",
        "noerr", "newerr", "throw", "catchthrow", "vsreturn", "vsif",
        "e-scope", "e-swallow", "e-throwstr", "e-syntax",
        "x-config", "x-cart", "x-order",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
SECTIONS["p5"] = {"description": "실제 상황", "start": "x-config"}
t = [f'<section id="toc" data-transition="fade" style="background:#F6F5F1;color:{INK};font-family:{SANS};font-variant-ligatures:none;padding:96px;display:flex;flex-direction:column">',
     f'<h2 style="position:absolute;left:96px;top:72px;font-size:64px;font-weight:700;line-height:1.15;color:{INK}">오늘의 순서</h2>']
for i, (ic, c, h, a, b) in enumerate(PARTS):
    x, y = 96 + (i // 3) * 884, 230 + (i % 3) * 190
    rng = f"{page.get(a, 0)}–{page.get(b, 0)}쪽"
    t.append(f'<div{rise(1)}{DELAY(i * 70)} style="position:absolute;left:{x}px;top:{y}px;width:844px;height:160px;display:flex;flex-direction:row;align-items:center;gap:28px;border-bottom:2px solid {LINE}">'
             f'<p style="width:70px;font-size:72px;font-weight:900;color:{c}">{i + 1}</p><x-icon name="{ic}" style="width:52px;height:52px;color:{c}"></x-icon>'
             f'<p style="flex:1;font-size:40px;font-weight:700;color:{INK}">{e(h)}</p><p style="font-size:28px;color:{GRAY}">{rng}</p></div>')
t.append(f'<p style="position:absolute;left:96px;top:880px;font-size:30px;color:{SUB}">{page.get("setup", 0)}쪽은 준비, {page.get("trouble", 0)}–{page.get("cheatsheet", 0)}쪽은 막힐 때와 정리, 한 장 요약이에요.</p>')
with open(os.path.join(OUT, "toc.html"), "w") as f:
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 오류 한 번에 프로그램이 멈추는 장면과 try, catch의 큰 그림이에요. 2파트는 어느 줄이 실행되고 건너뛰는지, error에 든 이름과 설명, finally, 반복 안의 try를 하나씩 봐요. 3파트는 수량 0 같은 잘못된 값을 throw new Error로 직접 막고, return -1이나 if와 비교해요. 4파트는 try 안의 const, 오류를 숨기는 catch, 글자만 던지는 throw, try가 못 잡는 문법 오류예요. 5파트는 깨진 설정 파일, 없는 장바구니 파일, 잘못된 주문을 실제로 처리해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T05:00:00Z"}, "lists": "js", "title": "JS 11: 예외 처리 (try, catch, finally, throw)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
