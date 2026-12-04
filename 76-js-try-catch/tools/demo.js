// Runs every snippet the deck shows, the way the class does, and saves what the student would see.
// 1. Prettier formats each tools/snippets/NAME.js the way VS Code does on save (tools/out/NAME.js). A snippet with a
//    syntax error can't be formatted: it stays as typed and Prettier's own message is kept (VS Code shows the same).
//    The JSON files a snippet starts with (tools/files/NAME/*.json) are formatted too, unless they are broken on purpose.
// 2. The formatted file is copied to ~/js-basics/main.js (~ is /Users/haneul so error paths look like a student's Mac),
//    the folder is emptied of .json files and filled with that snippet's starting files, and `node main.js` runs
//    (twice for xcart, which keeps its cart in a file between runs). FORCE_COLOR=1 keeps the terminal colors.
//    capture.cjs records where each console call's output starts and ends.
// 3. The .json files left in the folder after the run are saved too, so the slides can show what was written.
// Saves tools/out/node.json. Usage (chapter folder): node tools/demo.js
const { execFileSync, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const SN = path.join(__dirname, 'snippets');
const FILES = path.join(__dirname, 'files');
const OUT = path.join(__dirname, 'out');
const HOME = '/Users/haneul';
const DIR = path.join(HOME, 'js-basics');
const RUNS = { xcart: 2 };
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(DIR, { recursive: true });
const cap = path.join(DIR, '.cap.json');

const jsonIn = d => (fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith('.json') && !f.startsWith('.')).sort() : []);
const pretty = f => {
  const r = spawnSync('prettier', ['--write', f], { encoding: 'utf8' });
  return r.status === 0 ? null : r.stderr.trim();
};
const res = { node: process.version, nodeV: spawnSync('node', ['-v'], { encoding: 'utf8' }).stdout,
  prettier: execFileSync('prettier', ['--version']).toString().trim(), snippets: {} };

for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
  const name = f.replace(/\.js$/, '');
  const raw = fs.readFileSync(path.join(SN, f), 'utf8');
  fs.copyFileSync(path.join(SN, f), path.join(OUT, f));
  const prettierError = pretty(path.join(OUT, f));
  const code = fs.readFileSync(path.join(OUT, f), 'utf8');
  for (const j of jsonIn(DIR)) fs.rmSync(path.join(DIR, j));
  const before = {};
  for (const j of jsonIn(path.join(FILES, name))) {
    const tmp = path.join(OUT, '.' + name + '-' + j);
    fs.copyFileSync(path.join(FILES, name, j), tmp);
    let ok = true;
    try { JSON.parse(fs.readFileSync(tmp, 'utf8')); } catch { ok = false; }
    if (ok) pretty(tmp); // a file broken on purpose stays as typed (Prettier would quietly fix a trailing comma)
    before[j] = fs.readFileSync(tmp, 'utf8');
    fs.rmSync(tmp);
    fs.writeFileSync(path.join(DIR, j), before[j]);
  }
  fs.writeFileSync(path.join(DIR, 'main.js'), code);
  const runs = [];
  for (let k = 0; k < (RUNS[name] || 1); k++) {
    fs.rmSync(cap, { force: true });
    const r = spawnSync('node', ['main.js'], {
      cwd: DIR, encoding: 'utf8',
      env: { ...process.env, HOME, FORCE_COLOR: '1', CAPTURE_FILE: cap, NODE_OPTIONS: '--require ' + path.join(__dirname, 'capture.cjs') },
    });
    const logs = fs.existsSync(cap) ? JSON.parse(fs.readFileSync(cap, 'utf8')) : [];
    if (logs.join('') !== r.stdout) throw new Error(name + ': chunks do not add up to stdout');
    runs.push({ logs, stderr: r.stderr, status: r.status });
  }
  const after = {};
  for (const j of jsonIn(DIR)) after[j] = fs.readFileSync(path.join(DIR, j), 'utf8');
  res.snippets[name] = { raw, code, changed: raw !== code, prettierError, runs, before, after };
  const flat = runs.map(r => r.logs.join('').replace(/\x1b\[[0-9;]*m/g, '')).join(' || ');
  console.log(name.padEnd(11), JSON.stringify(flat).slice(0, 150), runs.some(r => r.stderr) ? 'ERR' : '', prettierError ? 'PRETTIER-ERR' : '', Object.keys(after).join(','));
}
fs.rmSync(cap, { force: true });
for (const j of jsonIn(DIR)) fs.rmSync(path.join(DIR, j));
fs.writeFileSync(path.join(OUT, 'node.json'), JSON.stringify(res, null, 1));
