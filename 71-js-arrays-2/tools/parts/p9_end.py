# ---------- order, toc, deck.json ----------
PARTS = [("Tool", IDX, "자르고 끼우기", "why", "cmp1"), ("Activity", TEAL, "줄 세우고 찾기", "sort1", "some"),
         ("Archive", OR, "하나로 합치기", "reducewhy", "reducecart"), ("Code", KEY, "펼치기와 구조 분해", "spread1", "py"),
         ("Warning", RED, "오류와 함정", "e-splice", "e-sortfn"), ("Star", GR, "실제 상황", "x-top3", "x-page")]
want = ["cover", "toc", "setup", "why", "slice1", "slice2", "splice1", "splice2", "cmp1",
        "sort1", "sort2", "sort3", "sort4", "sort5", "find", "some",
        "reducewhy", "reduce", "reducecart",
        "spread1", "spread2", "spread3", "destr1", "destr2", "destr3", "py",
        "e-splice", "e-reduce", "e-find", "e-sortfn",
        "x-top3", "x-total", "x-page",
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
    f.write("\n".join(t) + "\n<aside>" + e("1파트에서 배열의 일부를 잘라 내는 slice와 원래 배열에서 빼고 끼우는 splice를 봐요. 2파트는 sort로 줄 세우기와 숫자 정렬 함정, 조건에 맞는 첫 칸을 찾는 find, 하나라도 또는 모두 맞는지 묻는 some과 every예요. 3파트는 칸을 하나의 값으로 합치는 reduce예요. 4파트는 배열을 펼치는 점 세 개와 배열과 객체를 풀어서 변수에 담는 구조 분해예요. 5파트는 헷갈리기 쉬운 오류를 보고, 6파트는 인기 메뉴 순위, 장바구니 합계, 메뉴판 쪽 나누기로 연습해요.") + "</aside>\n</section>\n")
deck = {"v": 4, "createdOnFiles": {"v": 1, "at": "2026-12-03T06:00:00Z"}, "lists": "js", "title": "JS 6: 배열 다루기 2 (자르기, 정렬, 합치기, 풀어 쓰기)", "order": ORDER, "sections": SECTIONS,
        "faces": {"noto-sans-kr": {"family": "Noto Sans KR", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap"}},
        "designSystems": []}
with open(os.path.join(OUT, "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=2)
print(len(ORDER), "slides")
