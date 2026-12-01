"""노트북 챕터(47~53)의 재생형 practice.json을 만들어요.
    python3 build_replay_nb.py 53-logistic-regression
챕터 tools/demo.sh가 실제 커널로 실행해 남긴 tools/demo.log를 읽어요.
- 맨 앞의 "$ 명령" 묶음: 설치 명령(uv add ...)과 출력
- "=== 이름: 제목" 장면 하나가 노트북 하나예요. 아래 "--- [번호] '코드'" 셀마다 실행 결과가 붙어요.
수강생이 친 코드가 수업 코드와 같으면 그 출력을 보여 줘요(실제로 실행하지는 않아요).
머신러닝은 브라우저에서 실행하지 않고 수업에서 실행한 출력을 보여 주는 재생형으로 정했어요.
그림은 덱에서 보여 주니 그림 줄(`<image saved ...>`, `<Figure ...>`)은 빼고, 그 셀에는 note를 달아요."""
import ast
import json
import os
import re
import sys

from deck import ROOT, Deck, write

STDERR = re.compile(r"^<stderr>(.*)$")


def clean_line(l):
    """데모를 돌린 컴퓨터의 경로는 지우고 경고 문장만 남겨요."""
    m = STDERR.match(l)
    if m:
        l = m.group(1)
        p = re.search(r"(site-packages/\S+|[\w/.\-]*pylabtools\.py\S*)", l)
        if p and not l.startswith("findfont"):
            l = "…/" + l[p.start():]
    l = re.sub(r"/tmp/[\w\-/]*?/(ml-basics|nb-check)", "~/ml-basics", l)
    l = re.sub(r"ROOT/(ml-basics|nb-check)", "~/ml-basics", l)
    return l


def parse(path):
    lines = open(path, encoding="utf8").read().split("\n")
    setup, scenes = [], []
    cur = None  # 지금 모으는 곳
    mode = "setup"
    for raw in lines:
        if raw.startswith("=== "):
            mode = "scene"
            name, _, title = raw[4:].partition(":")
            scenes.append({"name": name.strip(), "title": title.strip(), "cells": []})
            cur = None
            continue
        if mode == "setup":
            m = re.match(r"^\$ (.*)$", raw)
            if m:
                cur = {"cmd": m.group(1), "out": []}
                setup.append(cur)
            elif re.match(r"^(Python \d|scikit-learn \d)", raw):
                cur = None
            elif cur is not None:
                cur["out"].append(raw)
            continue
        m = re.match(r"^--- \[(\d+|None)\] (.*)$", raw)
        if m:
            cur = {"cmd": ast.literal_eval(m.group(2)), "out": []}
            scenes[-1]["cells"].append(cur)
        elif cur is not None:
            cur["out"].append(raw)
    return setup, scenes


def tidy(step):
    out, fig = [], False
    for l in step["out"]:
        if l.startswith("<image saved") or re.match(r"^<Figure size", l):
            fig = True
            continue
        if l.startswith("<stderr>findfont:") or "findfont:" in l:
            continue
        l = clean_line(l)
        if ("Warning:" in l or l.strip() == "warnings.warn(") and l in out:
            continue  # 같은 경고가 두 번 찍히는 줄은 한 번만
        if l.startswith("~/ml-basics/.venv/") and any(l.split("site-packages/", 1)[-1] in o for o in out):
            continue
        out.append(l)
    while out and out[-1] == "":
        out.pop()
    while out and out[0] == "":
        out.pop(0)
    s = {"cmd": step["cmd"], "out": out}
    if fig:
        s["note"] = "그림이 그려져요. 그림은 슬라이드에서 봐요."
    return s


def main():
    chapter = sys.argv[1]
    deck = Deck(chapter)
    setup, scenes = parse(os.path.join(ROOT, chapter, "tools", "demo.log"))
    cells, used = [], set()

    def add(cid, steps, title=None, whole=False):
        p = None
        # 맨 앞 셀은 장면마다 되풀이되는 준비 코드라서, 뒤 셀부터 거꾸로 덱에서 찾아요.
        # 오류 장면은 오류 문장이 실린 장이 더 정확해요.
        if cid.startswith(("e-", "err-")):
            for s in reversed(steps):
                msg = next((l.split(": ", 1)[1][:28] for l in s["out"] if re.match(r"^\w*(Error|Warning)\w*: ", l)), None)
                if msg and (p := deck.find(msg)):
                    break
        if cid.startswith(("e-", "err-")) and not p:
            # 오류 문장이 덱에 없으면 장면의 마지막 셀(그 장면만의 코드)이 덱에 있는지 봐요. 없으면 칸을 만들지 않아요.
            p = deck.find(steps[-1]["cmd"])
            if not p:
                return False
        for s in ([] if p else reversed(steps)):
            p = deck.find(s["cmd"])
            if p:
                break
        if not p:
            return False
        if title and not re.search("[가-힣]", title):
            title = None
        cid = re.sub(r"[^\w-]+", "-", cid).strip("-")
        cells.append({"id": cid, "page": p["no"], "title": title or p["title"], "part": deck.part(p["no"]), "steps": steps})
        return True

    # 설치 명령: 덱에 나오는 명령만
    st = []
    for s in setup:
        cmd = s["cmd"]
        if cmd.startswith(("uv --version", "uv init", "cd ", "uv add", "mkdir", "ls", "cp ")) and not cmd.startswith("cp "):
            while s["out"] and s["out"][-1] == "":
                s["out"].pop()
            out = [clean_line(x) for x in s["out"] if x != "" or True]
            st.append({"cmd": cmd, "out": [x for x in out if not x.startswith("Using CPython") and not x.startswith("Creating virtual")]})
    st = [s for s in st if any(deck.find(s["cmd"]) for _ in [0])]
    if st:
        add("setup", st, "필요한 패키지를 설치해요")

    for sc in scenes:
        steps = [tidy(c) for c in sc["cells"] if c["cmd"].strip()]
        if not steps:
            continue
        if sc["name"] == "main":
            # 수업 순서 그대로 한 노트북: 같은 쪽에 있는 셀끼리 칸 하나로 묶어요.
            groups, last = [], None
            for s in steps:
                p = deck.find(s["cmd"])
                if not p:
                    continue  # 덱에 나오지 않는 셀(뒤 챕터에서 쓰는 셀)은 이 챕터 칸에 넣지 않아요
                no = p["no"]
                if groups and no == last:
                    groups[-1].append(s)
                else:
                    groups.append([s])
                last = no
            for k, g in enumerate(groups, 1):
                add(f"main-{k}", g)
        else:
            add(sc["name"], steps, sc["title"] or None)
    ids = set()
    for c in cells:
        while c["id"] in ids:
            c["id"] += "-2"
        ids.add(c["id"])
    cells.sort(key=lambda c: c["page"])
    data = {"v": 1, "kind": "replay", "source": f"{chapter}/tools/demo.log(tools/demo.sh로 실제 uv와 Jupyter 커널에서 실행한 출력)", "cells": cells}
    n = sum(len(c["steps"]) for c in cells)
    print(f"{chapter}: 칸 {len(cells)}개, 단계 {n}개 -> {write(chapter, data)}")


main()
