// Runs every main.js and Console expression of chapter 67 in real Chromium and saves what DevTools would show.
// main.js: index.html loads it at the end of body, served on 127.0.0.1:3000 like Live Preview.
// Console lines come from the DevTools protocol (Runtime.consoleAPICalled, Runtime.exceptionThrown).
// Console expressions run with Runtime.evaluate in REPL mode, the same call the Console panel makes.
// Usage: node tools/demo.js   (writes tools/out/console.json)
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const HERE = __dirname;
const cases = JSON.parse(fs.readFileSync(path.join(HERE, "cases.json"), "utf8"));
const INDEX = '<!doctype html>\n<html lang="ko">\n  <head>\n    <meta charset="UTF-8" />\n    <title>JS 연습</title>\n  </head>\n  <body>\n    <h1>JS 연습</h1>\n    <script src="main.js"></script>\n  </body>\n</html>\n';
let current = "";
const server = http.createServer((req, res) => {
  if (req.url.startsWith("/main.js")) {
    res.writeHead(200, { "Content-Type": "text/javascript; charset=utf-8" });
    res.end(current);
  } else {
    res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    res.end(INDEX);
  }
});

function arg(o) {
  if (o.type === "string") return { t: "string", v: o.value };
  if (o.type === "number") return { t: "number", v: o.unserializableValue || String(o.value) };
  if (o.type === "boolean") return { t: "boolean", v: String(o.value) };
  if (o.type === "undefined") return { t: "undefined", v: "undefined" };
  if (o.subtype === "null") return { t: "null", v: "null" };
  return { t: o.type, v: o.description || String(o.value) };
}
function replShow(o) {
  if (o.type === "string") return { t: "string", v: "'" + o.value + "'" };
  return arg(o);
}

(async () => {
  await new Promise((r) => server.listen(3000, "127.0.0.1", r));
  const browser = await chromium.launch();
  const out = { files: {}, repl: {} };
  for (const [id, code] of Object.entries(cases.files)) {
    current = code + "\n";
    const page = await browser.newPage();
    const cdp = await page.context().newCDPSession(page);
    const lines = [];
    cdp.on("Runtime.consoleAPICalled", (ev) => lines.push({ kind: "log", args: ev.args.map(arg), line: ev.stackTrace && ev.stackTrace.callFrames[0] ? ev.stackTrace.callFrames[0].lineNumber + 1 : null }));
    cdp.on("Runtime.exceptionThrown", (ev) => {
      const d = ev.exceptionDetails;
      lines.push({ kind: "error", text: d.text + " " + (d.exception ? d.exception.description.split("\n")[0] : ""), line: d.lineNumber + 1 });
    });
    await cdp.send("Runtime.enable");
    await page.goto("http://127.0.0.1:3000/index.html?" + id);
    await page.waitForTimeout(150);
    out.files[id] = { code, lines };
    await page.close();
  }
  const page = await browser.newPage();
  await page.goto("http://127.0.0.1:3000/index.html");
  const cdp = await page.context().newCDPSession(page);
  for (const [id, exprs] of Object.entries(cases.repl)) {
    out.repl[id] = [];
    for (const ex of exprs) {
      const r = await cdp.send("Runtime.evaluate", { expression: ex, replMode: true, objectGroup: "console" });
      out.repl[id].push({ expr: ex, result: r.exceptionDetails ? { t: "error", v: "Uncaught " + r.exceptionDetails.exception.description.split("\n")[0] } : replShow(r.result) });
    }
  }
  out.chromium = browser.version();
  await browser.close();
  server.close();
  fs.writeFileSync(path.join(HERE, "out", "console.json"), JSON.stringify(out, null, 1));
  for (const [id, f] of Object.entries(out.files)) console.log(id.padEnd(12), f.lines.map((l) => (l.kind === "log" ? l.args.map((a) => a.v).join(" ") : l.text) + " @" + l.line).join(" | "));
  for (const [id, rs] of Object.entries(out.repl)) console.log(id.padEnd(12), rs.map((r) => r.expr + " → " + r.result.v).join(" | "));
  console.log("Chromium", out.chromium);
})();
