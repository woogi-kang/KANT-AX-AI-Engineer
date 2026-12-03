// Runs every snippet the deck shows, the way the class does, and saves what the student would see.
// 1. Prettier formats each tools/snippets/NAME.js the way VS Code does on save (tools/out/NAME.js),
//    and the JSON files a snippet starts with (tools/files/NAME/*.json).
// 2. The formatted file is copied to ~/js-basics/main.js (~ is /Users/haneul so error paths look like a student's Mac),
//    the folder is emptied of .json files and filled with that snippet's starting files, and `node main.js` runs
//    (twice for xcart, which keeps its cart in a file between runs). FORCE_COLOR=1 keeps the terminal colors.
//    capture.cjs records where each console call's output starts and ends.
// 3. The .json files left in the folder after the run are saved too, so the slides can show what was written.
// 4. tools/py/*.py run with python3 for the Python comparison.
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
const res = { node: process.version, nodeV: spawnSync('node', ['-v'], { encoding: 'utf8' }).stdout,
  prettier: execFileSync('prettier', ['--version']).toString().trim(), snippets: {}, py: {} };

for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
  const name = f.replace(/\.js$/, '');
  const raw = fs.readFileSync(path.join(SN, f), 'utf8');
  fs.copyFileSync(path.join(SN, f), path.join(OUT, f));
  execFileSync('prettier', ['--write', path.join(OUT, f)], { stdio: 'pipe' });
  const code = fs.readFileSync(path.join(OUT, f), 'utf8');
  for (const j of jsonIn(DIR)) fs.rmSync(path.join(DIR, j));
  const before = {};
  for (const j of jsonIn(path.join(FILES, name))) {
    execFileSync('prettier', ['--write', path.join(FILES, name, j)], { stdio: 'pipe' });
    before[j] = fs.readFileSync(path.join(FILES, name, j), 'utf8');
    fs.writeFileSync(path.join(DIR, j), before[j]);
  }
  fs.writeFileSync(path.join(DIR, 'main.js'), code);
  const runs = [];
  for (let k = 0; k < (RUNS[name] || 1); k++) {
    const r = spawnSync('node', ['main.js'], {
      cwd: DIR, encoding: 'utf8',
      env: { ...process.env, HOME, FORCE_COLOR: '1', CAPTURE_FILE: cap, NODE_OPTIONS: '--require ' + path.join(__dirname, 'capture.cjs') },
    });
    const logs = JSON.parse(fs.readFileSync(cap, 'utf8'));
    if (logs.join('') !== r.stdout) throw new Error(name + ': chunks do not add up to stdout');
    runs.push({ logs, stderr: r.stderr, status: r.status });
  }
  const after = {};
  for (const j of jsonIn(DIR)) after[j] = fs.readFileSync(path.join(DIR, j), 'utf8');
  res.snippets[name] = { raw, code, changed: raw !== code, runs, before, after };
  const flat = runs.map(r => r.logs.join('').replace(/\x1b\[[0-9;]*m/g, '')).join(' || ');
  console.log(name.padEnd(10), JSON.stringify(flat).slice(0, 120), runs.some(r => r.stderr) ? 'ERR' : '', Object.keys(after).join(','));
}
fs.rmSync(cap, { force: true });
for (const j of jsonIn(DIR)) fs.rmSync(path.join(DIR, j));

for (const f of fs.readdirSync(path.join(__dirname, 'py')).filter(f => f.endsWith('.py')).sort()) {
  const r = spawnSync('python3', [f], { cwd: path.join(__dirname, 'py'), encoding: 'utf8' });
  res.py[f.replace(/\.py$/, '')] = { code: fs.readFileSync(path.join(__dirname, 'py', f), 'utf8'), out: r.stdout, stderr: r.stderr };
  console.log(f, r.stdout.trim());
}
res.python = spawnSync('python3', ['--version'], { encoding: 'utf8' }).stdout.trim();
fs.writeFileSync(path.join(OUT, 'node.json'), JSON.stringify(res, null, 1));
