// Real Console output for the deck: every tools/samples/*.js runs as main.js of ~/js-basics/index.html
// (66's setup) in Playwright Chromium. Console messages and uncaught errors come from the Chrome DevTools
// Protocol, the same data the F12 Console draws. Writes tools/out/console.json and prints a log.
// Usage (in the chapter folder): NODE_PATH=$(npm root -g) node tools/demo.js
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const SAMPLES = path.join(__dirname, "samples");
const OUT = path.join(__dirname, "out");
const INDEX = `<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>JS 연습</title>
  </head>
  <body>
    <h1>JS 연습</h1>
    <script src="main.js"></script>
  </body>
</html>
`;

function fmtArg(a) {
  // the way the Console shows one argument of console.log
  if (a.type === "string") return { kind: "str", text: a.value };
  if (a.type === "number") return { kind: "num", text: a.description ?? String(a.value) };
  if (a.type === "boolean") return { kind: "num", text: String(a.value) };
  if (a.type === "undefined") return { kind: "undef", text: "undefined" };
  if (a.type === "function") {
    const d = a.description;
    return { kind: "fn", text: d.startsWith("function") ? "ƒ" + d.slice("function".length) : d };
  }
  return { kind: "other", text: a.description ?? String(a.value) };
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const result = {};
  const files = fs.readdirSync(SAMPLES).filter((f) => f.endsWith(".js") && !f.endsWith("-raw.js")).sort();
  for (const f of files) {
    const code = fs.readFileSync(path.join(SAMPLES, f), "utf8");
    const page = await browser.newPage();
    const cdp = await page.context().newCDPSession(page);
    await cdp.send("Runtime.enable");
    const t0 = Date.now();
    const lines = [];
    cdp.on("Runtime.consoleAPICalled", (ev) => {
      const fr = ev.stackTrace && ev.stackTrace.callFrames[0];
      lines.push({ type: "log", args: ev.args.map(fmtArg), line: fr ? fr.lineNumber + 1 : null, ms: Date.now() - t0 });
    });
    cdp.on("Runtime.exceptionThrown", (ev) => {
      const d = ev.exceptionDetails;
      const desc = d.exception && d.exception.description ? d.exception.description.split("\n")[0] : "";
      const text = d.text === "Uncaught" ? `Uncaught ${desc}` : d.text;
      lines.push({ type: "error", text, line: d.lineNumber + 1, ms: Date.now() - t0 });
    });
    await page.route("**/*", (route) => {
      const u = route.request().url();
      if (u.endsWith("/main.js")) return route.fulfill({ body: code, contentType: "text/javascript; charset=utf-8" });
      if (u.endsWith("/favicon.ico")) return route.fulfill({ status: 404, body: "" });
      return route.fulfill({ body: INDEX, contentType: "text/html; charset=utf-8" });
    });
    await page.goto("http://127.0.0.1:3000/index.html");
    await page.waitForTimeout(code.includes("setTimeout") ? 3600 : 300);
    result[f.replace(/\.js$/, "")] = lines;
    console.log(`\n== ${f}`);
    for (const l of lines) {
      const body = l.type === "log" ? l.args.map((a) => a.text).join(" ") : l.text;
      const when = l.ms > 900 ? `  (${(l.ms / 1000).toFixed(1)}초 뒤)` : "";
      console.log(`${l.type === "error" ? "✖ " : ""}${body}    main.js:${l.line}${when}`);
    }
    await page.close();
  }
  console.log("\nChromium", browser.version());
  await browser.close();
  fs.writeFileSync(path.join(OUT, "console.json"), JSON.stringify(result, null, 1));
})();
