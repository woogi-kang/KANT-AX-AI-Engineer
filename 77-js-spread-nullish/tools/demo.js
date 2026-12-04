// Formats every snippet the way VS Code does on save (Prettier 3.8.1; a snippet with a syntax error is kept as typed and Prettier's message is saved) into tools/out/NAME.js,
// then run_node.js runs each file as `node main.js` in ~/js-basics and records the terminal output.
// Usage (chapter folder): node tools/demo.js && node tools/run_node.js
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const SN = path.join(__dirname, 'snippets');
const OUT = path.join(__dirname, 'out');
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
const meta = { prettier: execFileSync('prettier', ['--version']).toString().trim(), raw: {}, prettierErr: {} };
for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
  meta.raw[f.replace(/\.js$/, '')] = fs.readFileSync(path.join(SN, f), 'utf8');
  fs.copyFileSync(path.join(SN, f), path.join(OUT, f));
  try {
    execFileSync('prettier', ['--write', path.join(OUT, f)], { stdio: 'pipe' });
  } catch (err) {
    // a snippet with a syntax error stays as typed; keep Prettier's message (VS Code shows it on save)
    meta.prettierErr[f.replace(/\.js$/, '')] = err.stderr.toString();
  }
}
fs.writeFileSync(path.join(OUT, 'meta.json'), JSON.stringify(meta, null, 1));
console.log('formatted', Object.keys(meta.raw).length, 'snippets with Prettier', meta.prettier);
