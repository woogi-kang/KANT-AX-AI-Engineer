"""Real Node.js output for the 66 deck.

Copies each tools/steps/*/main.js into /Users/haneul/js-basics (a folder named like a student's Mac) and runs
`node main.js` inside a pseudo terminal (`script`), so console.log colours come out the way the VS Code terminal shows
them. Also runs `node -v`, `pwd`, `ls`, `node mian.js` and the lines the deck types into the Node REPL (started with
useColors, the same writer the interactive REPL uses). Saves tools/out/node.json and prints a readable log.
Usage (in the chapter folder): python3 tools/node_demo.py
"""

import json, os, re, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = os.path.join(HERE, "steps")
WORK = "/Users/haneul/js-basics"
ANSI = re.compile(r"\x1b\[([0-9;]*)m")
NAMES = {"33": "yellow", "32": "green", "90": "grey", "31": "red", "36": "cyan", "35": "magenta", "1": "bold"}


def segs(line):
    """One terminal line to [{'c': colour, 's': text}]."""
    out, cur, pos = [], "", 0
    for m in ANSI.finditer(line):
        if m.start() > pos:
            out.append({"c": cur, "s": line[pos:m.start()]})
        code = m.group(1)
        cur = "" if code in ("39", "0", "22", "") else NAMES.get(code, cur)
        pos = m.end()
    if pos < len(line):
        out.append({"c": cur, "s": line[pos:]})
    return out


def tty(cmd):
    r = subprocess.run(["script", "-qec", cmd, "/dev/null"], cwd=WORK, capture_output=True, text=True)
    text = r.stdout.replace("\r\n", "\n").replace("\r", "")
    return [segs(l) for l in text.rstrip("\n").split("\n")]


def plain(lines):
    return ["".join(s["s"] for s in l) for l in lines]


os.makedirs(WORK, exist_ok=True)
for f in os.listdir(WORK):
    os.remove(os.path.join(WORK, f))
res = {"steps": {}, "cmds": {}, "repl": []}
for s in sorted(os.listdir(STEPS)):
    d = os.path.join(STEPS, s)
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d, "main.js")):
        continue
    shutil.copy(os.path.join(d, "main.js"), os.path.join(WORK, "main.js"))
    res["steps"][s] = {"code": open(os.path.join(d, "main.js")).read(), "lines": tty("node main.js")}
shutil.copy(os.path.join(STEPS, "hello", "main.js"), os.path.join(WORK, "main.js"))
for c in ["node -v", "pwd", "ls", "node mian.js"]:
    res["cmds"][c] = tty(c)

REPL = ['"안녕"', "4500", 'console.log("안녕")', 'let menu = "라떼"', "menu", "typeof menu", "typeof 4500", "typeof true",
        "typeof undefined", "typeof null", "True", '"아메리카노"[0]']
r = subprocess.run(["node", "-e", "require('repl').start({useColors: true, terminal: false})"], cwd=WORK,
                   input="\n".join(REPL) + "\n", capture_output=True, text=True)
chunks = r.stdout.split("> ")[1:]
for expr, ch in zip(REPL, chunks):
    res["repl"].append({"expr": expr, "lines": [segs(l) for l in ch.rstrip("\n").split("\n")]})
banner = subprocess.run(["script", "-qec", "node", "/dev/null"], cwd=WORK, input=".exit\n", capture_output=True, text=True)
res["banner"] = [l for l in banner.stdout.replace("\r", "").split("\n") if l.startswith(("Welcome", "Type"))]
res["node"] = plain(res["cmds"]["node -v"])[0]
json.dump(res, open(os.path.join(HERE, "out", "node.json"), "w"), ensure_ascii=False, indent=1)

print(res["node"])
for s, v in res["steps"].items():
    print(f"\n### {s}\n$ node main.js")
    print("\n".join(plain(v["lines"])))
for c, v in res["cmds"].items():
    print(f"\n$ {c}")
    print("\n".join(plain(v)))
print("\n### Node REPL")
print("\n".join(res["banner"]))
for x in res["repl"]:
    print(f"> {x['expr']}")
    print("\n".join(plain(x["lines"])))
