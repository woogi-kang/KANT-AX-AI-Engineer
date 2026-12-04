# ---------- order, toc, deck.json ----------
PARTS = [("Code", SPR, "객체 펼치기", "why-copy", "obj3"), ("Archive", REST, "나머지 매개변수", "why-rest", "restspread"),
         ("Search", OPT, "값이 없을 수도 있을 때 ?.", "why-crash", "opt2"), ("Check", NUL, "값이 없을 때 채우기 ??", "why-default", "cmp"),
         ("Warning", RED, "오류와 함정", "e-rest", "e-mix"), ("Star", GR, "실제 상황", "x-order", "x-pay")]
want = ["cover", "toc", "setup",
        "why-copy", "recap71", "obj1", "obj2", "obj3",
        "why-rest", "rest1", "rest2", "restspread",
        "why-crash", "why-if", "opt1", "opt2",
        "why-default", "or1", "or-trap", "nullish1", "table", "combo", "cmp",
        "e-rest", "e-shallow", "e-opt", "e-mix",
        "x-order", "x-members", "x-pay",
        "trouble", "recap", "cheatsheet"]
FINAL = sorted(want) == sorted(ORDER)
if FINAL:
    ORDER[:] = want
else:
    print("missing:", [w for w in want if w not in ORDER], "extra:", [w for w in ORDER if w not in want])
page = {sid: i + 1 for i, sid in enumerate(ORDER)}
SECTIONS["intro"] = {"description": "들어가기", "start": "cover"}
if "trouble" in page:
    SECTIONS["end"] = {"description": "정리", "start": "trouble"}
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
    f.write("\n".join(t) + "\n<aside>" + e("1파트는 71의 배열 펼치기를 다시 보고 같은 점 세 개로 객체를 복사하고 합쳐요. 2파트는 인자를 몇 개든 배열로 모으는 나머지 매개변수예요. 3파트는 값이 없을 때 멈추는 프로그램을 ?.로 살리고, 4파트는 ?? 로 기본값을 채우면서 || 와 무엇이 다른지 봐요. 5파트는 자주 나는 오류 네 가지, 6파트는 주문서, 회원 명단, 쿠폰 계산으로 연습해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-04T05:00:00Z"}, "lists": "js", "title": "JS 12: 펼치기 2와 값이 없을 때 (?., ??)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
