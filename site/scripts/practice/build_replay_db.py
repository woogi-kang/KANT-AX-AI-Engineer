"""32 데이터베이스 기초의 재생형 practice.json을 만들어요.
    python3 build_replay_db.py 32-database-basics
tools/out.json(tools/demo.py가 실제 MySQL 8.4와 PostgreSQL 18 클라이언트 화면에서 담은 줄)을 읽어요.
장면마다 MySQL 칸과 PostgreSQL 칸을 따로 만들고, 프롬프트(mysql>, cafe=#)는 step의 ps로 그대로 보여 줘요.
수강생이 친 문장이 수업 문장과 같으면 그 아래 나온 화면을 보여 줘요(실제로 실행하지는 않아요)."""
import json
import os
import re
import sys

from deck import ROOT, Deck, write

PRIMARY = re.compile(r"^(mysql>|\S+=[#>]) ?(.*)$")
CONT = re.compile(r"^(?:    -> |    '> |\S+\([#>] |\S+-[#>] |\S+'[#>] )(.*)$")
LABEL = {"my": "MySQL", "pg": "PostgreSQL"}


def steps_of(lines):
    steps, cur = [], None
    for l in lines:
        m = PRIMARY.match(l)
        if m:
            cur = {"cmd": m.group(2), "out": [], "ps": m.group(1), "_open": True}
            steps.append(cur)
            continue
        if cur is None:
            continue
        c = CONT.match(l)
        if c and cur["_open"]:
            cur["cmd"] += "\n" + c.group(1)
            continue
        cur["_open"] = False
        cur["out"].append(l)
    for s in steps:
        s.pop("_open")
        while s["out"] and s["out"][-1] == "":
            s["out"].pop()
    return [s for s in steps if s["cmd"].strip()]


def main():
    chapter = sys.argv[1]
    deck = Deck(chapter)
    scenes = json.load(open(os.path.join(ROOT, chapter, "tools", "out.json"), encoding="utf8"))
    cells = []
    for name, per in scenes.items():
        if not isinstance(per, dict) or not ("my" in per or "pg" in per):
            continue
        for db in ("my", "pg"):
            if db not in per:
                continue
            steps = steps_of(per[db])
            p = next((pg for pg in deck.pages if pg["id"] in (name, "s-" + name)), None)
            for s in steps:
                if p:
                    break
                p = deck.find(re.sub(r"\s*\n\s*", " ", s["cmd"]))
                if p:
                    break
            if not steps or not p:
                continue
            cells.append({"id": f"{name}-{db}", "page": p["no"], "title": f"{LABEL[db]}: {p['title']}", "part": deck.part(p["no"]), "steps": steps})
    cells.sort(key=lambda c: (c["page"], c["id"]))
    data = {"v": 1, "kind": "replay", "source": f"{chapter}/tools/out.json(tools/demo.py로 실제 mysql:8.4, postgres:18 클라이언트에서 실행한 화면)", "cells": cells}
    print(f"{chapter}: 칸 {len(cells)}개, 문장 {sum(len(c['steps']) for c in cells)}개 -> {write(chapter, data)}")


main()
