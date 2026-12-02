// Runs every main.js and REPL expression of chapter 67 with real Node.js and saves the terminal output with its colors.
// main.js: written to /Users/haneul/js-basics/main.js and run as `node main.js` inside a pseudo terminal (`script`),
// so Node colors values the way the VS Code terminal shows them (numbers and true yellow, undefined gray).
// REPL expressions: fed one by one to Node's own REPL (require("repl"), colors on), the same evaluator and printer
// that `node` with no file uses after the > prompt.
// Usage: node tools/demo_node.js   (writes tools/out/node.json)
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");
const { PassThrough } = require("stream");
const repl = require("repl");

const HERE = __dirname;
const DIR = "/Users/haneul/js-basics";
const cases = JSON.parse(fs.readFileSync(path.join(HERE, "cases.json"), "utf8"));
const COLORS = { 31: "red", 32: "green", 33: "yellow", 35: "magenta", 36: "cyan", 90: "gray" };

function segs(line) {
  const out = [];
  let color = null;
  const re = /\x1b\[(\d+)m/g;
  let last = 0, m;
  while ((m = re.exec(line))) {
    if (m.index > last) out.push([line.slice(last, m.index), color]);
    const c = Number(m[1]);
    color = c === 39 || c === 0 ? null : COLORS[c] || null;
    last = re.lastIndex;
  }
  if (last < line.length) out.push([line.slice(last), color]);
  return out;
}

fs.mkdirSync(DIR, { recursive: true });
const out = { node: process.version, files: {}, repl: {} };
for (const [id, code] of Object.entries(cases.files)) {
  fs.writeFileSync(path.join(DIR, "main.js"), code + "\n");
  let raw;
  try {
    raw = execFileSync("script", ["-qc", "node main.js", "/dev/null"], { cwd: DIR, encoding: "utf8" });
  } catch (err) {
    raw = err.stdout;
  }
  const lines = raw.replace(/\r/g, "").replace(/\n$/, "").split("\n").map(segs);
  out.files[id] = { code, lines };
}

(async () => {
  for (const [id, exprs] of Object.entries(cases.repl)) {
    const input = new PassThrough();
    const output = new PassThrough();
    let text = "";
    output.on("data", (d) => (text += d));
    const r = repl.start({ input, output, prompt: "> ", terminal: false, useColors: true });
    const res = [];
    for (const ex of exprs) {
      text = "";
      input.write(ex + "\n");
      await new Promise((ok) => setTimeout(ok, 60));
      const body = text.replace(/> $/, "").replace(/\n$/, "");
      res.push({ expr: ex, out: body.split("\n").map(segs) });
    }
    r.close();
    out.repl[id] = res;
  }
  fs.writeFileSync(path.join(HERE, "out", "node.json"), JSON.stringify(out, null, 1));
  const plain = (ls) => ls.map((l) => l.map((s) => s[0]).join("")).join(" / ");
  for (const [id, f] of Object.entries(out.files)) console.log(id.padEnd(12), plain(f.lines).slice(0, 160));
  for (const [id, rs] of Object.entries(out.repl)) console.log(id.padEnd(12), rs.map((r) => r.expr + " → " + plain(r.out)).join(" | "));
  console.log("Node", out.node);
})();
