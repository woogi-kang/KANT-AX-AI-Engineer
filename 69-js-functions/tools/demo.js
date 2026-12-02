// Real terminal output for the deck: every tools/samples/*.js is copied to /Users/haneul/js-basics/main.js
// (66's setup: one main.js, VS Code terminal) and run with `node main.js`. FORCE_COLOR=1 keeps the colors Node
// prints in a terminal (numbers yellow, undefined gray, functions cyan). Each output line keeps its ANSI color
// segments, its stream (out or err) and how many milliseconds after start it came.
// Writes tools/out/console.json and prints a plain log.
// Usage (in the chapter folder): node tools/demo.js   (needs the folder /Users/haneul/js-basics)
const { spawn } = require("child_process");
const fs = require("fs");
const path = require("path");

const SAMPLES = path.join(__dirname, "samples");
const OUT = path.join(__dirname, "out");
const WORK = "/Users/haneul/js-basics";
const ANSI = { 33: "num", 90: "dim", 36: "fn", 32: "str", 31: "red", 35: "mag" };

function segs(line) {
  // split one line into [text, kind] parts by its ANSI color codes
  const out = [];
  let kind = "txt";
  const re = /\x1b\[(\d+)m/g;
  let last = 0, m;
  while ((m = re.exec(line))) {
    if (m.index > last) out.push([line.slice(last, m.index), kind]);
    const c = Number(m[1]);
    kind = c === 39 || c === 0 ? "txt" : ANSI[c] || "txt";
    last = re.lastIndex;
  }
  if (last < line.length) out.push([line.slice(last), kind]);
  return out;
}

function run(code) {
  return new Promise((resolve) => {
    fs.writeFileSync(path.join(WORK, "main.js"), code);
    const t0 = Date.now();
    const lines = [];
    const child = spawn("node", ["main.js"], { cwd: WORK, env: { ...process.env, FORCE_COLOR: "1" } });
    const buf = { out: "", err: "" };
    const take = (stream) => (chunk) => {
      buf[stream] += chunk.toString("utf8");
      let i;
      while ((i = buf[stream].indexOf("\n")) >= 0) {
        lines.push({ stream, segs: segs(buf[stream].slice(0, i)), ms: Date.now() - t0 });
        buf[stream] = buf[stream].slice(i + 1);
      }
    };
    child.stdout.on("data", take("out"));
    child.stderr.on("data", take("err"));
    child.on("close", (status) => resolve({ lines, status }));
  });
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const result = {};
  const files = fs.readdirSync(SAMPLES).filter((f) => f.endsWith(".js") && !f.endsWith("-raw.js")).sort();
  for (const f of files) {
    const { lines, status } = await run(fs.readFileSync(path.join(SAMPLES, f), "utf8"));
    result[f.replace(/\.js$/, "")] = lines;
    console.log(`\n== ${f}  (exit ${status})`);
    for (const l of lines) {
      const when = l.ms > 900 ? `    (${(l.ms / 1000).toFixed(1)}초 뒤)` : "";
      console.log(`${l.stream === "err" ? "! " : ""}${l.segs.map((s) => s[0]).join("")}${when}`);
    }
  }
  console.log("\nNode.js", process.version);
  fs.writeFileSync(path.join(OUT, "console.json"), JSON.stringify(result, null, 1));
})();
