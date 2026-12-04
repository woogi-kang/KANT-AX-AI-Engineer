// Runs every snippet the deck shows, the way the class does, and saves what the student would see.
// 1. Prettier formats each tools/snippets/NAME.js the way VS Code does on save (tools/out/NAME.js).
// 2. The formatted file is copied to ~/js-basics/main.js (~ is /Users/haneul so error paths look like a student's Mac)
//    and `node main.js` runs there. FORCE_COLOR=1 keeps the terminal colors.
//    capture.cjs records where each console call's output starts and ends, and when (seconds after start).
//    stderr is recorded with the time the process ended, since an uncaught error is the last thing printed.
// Saves tools/out/node.json. Usage (chapter folder): node tools/demo.js
const { execFileSync, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const SN = path.join(__dirname, 'snippets');
const OUT = path.join(__dirname, 'out');
const HOME = '/Users/haneul';
const DIR = path.join(HOME, 'js-basics');
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(DIR, { recursive: true });
const cap = path.join(DIR, '.cap.json');
const res = { node: process.version, nodeV: spawnSync('node', ['-v'], { encoding: 'utf8' }).stdout,
  prettier: execFileSync('prettier', ['--version']).toString().trim(), snippets: {} };
const only = process.argv[2];
if (only && fs.existsSync(path.join(OUT, 'node.json'))) Object.assign(res.snippets, JSON.parse(fs.readFileSync(path.join(OUT, 'node.json'), 'utf8')).snippets);
for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
  const name = f.replace(/\.js$/, '');
  if (only && name !== only) continue;
  const raw = fs.readFileSync(path.join(SN, f), 'utf8');
  fs.copyFileSync(path.join(SN, f), path.join(OUT, f));
  // A file with a syntax error can't be formatted: Prettier refuses, the file stays as typed, and its message is kept.
  const pr = spawnSync('prettier', ['--write', path.join(OUT, f)], { encoding: 'utf8' });
  const prettierErr = pr.status ? pr.stderr : '';
  const code = fs.readFileSync(path.join(OUT, f), 'utf8');
  fs.writeFileSync(path.join(DIR, 'main.js'), code);
  const start = Date.now();
  const r = spawnSync('node', ['main.js'], {
    cwd: DIR, encoding: 'utf8',
    env: { ...process.env, HOME, FORCE_COLOR: '1', CAPTURE_FILE: cap, NODE_OPTIONS: '--require ' + path.join(__dirname, 'capture.cjs') },
  });
  const total = (Date.now() - start) / 1000;
  const logs = fs.existsSync(cap) ? JSON.parse(fs.readFileSync(cap, 'utf8')) : [];
  fs.rmSync(cap, { force: true });
  if (logs.map(l => l.s).join('') !== r.stdout) throw new Error(name + ': chunks do not add up to stdout');
  res.snippets[name] = { raw, code, changed: raw !== code, prettierErr, logs, stderr: r.stderr, status: r.status, total };
  const flat = logs.map(l => `[${l.t.toFixed(1)}] ` + l.s.replace(/\x1b\[[0-9;]*m/g, '').trim()).join(' | ');
  console.log(name.padEnd(12), flat.slice(0, 160), r.stderr ? 'ERR ' + r.stderr.split('\n').find(l => /Error|error/.test(l)) : '', 'exit', r.status, total.toFixed(1) + 's');
}
fs.writeFileSync(path.join(OUT, 'node.json'), JSON.stringify(res, null, 1));
