// Runs every snippet the deck shows, the way the class does it.
// 1. Prettier formats tools/snippets/NAME.js the way VS Code does on save (tools/out/NAME.js).
//    A snippet with a syntax error can't be formatted: it is kept as typed and Prettier's message is saved.
// 2. The formatted file is copied to ~/js-basics/main.js and run with `node main.js`.
//    ~ is /Users/haneul so error paths look like a student's Mac. FORCE_COLOR=1 keeps the terminal colors.
// 3. The Python comparisons (tools/py/NAME.py) are run with python3.
// Saves tools/out/node.json: { nodeV, prettier, snippets: { NAME: { code, logs: [chunk...], stderr, prettierErr } }, py: {...} }
// Usage (chapter folder): node tools/run_node.js
const { spawnSync, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const SN = path.join(__dirname, 'snippets');
const OUT = path.join(__dirname, 'out');
const PY = path.join(__dirname, 'py');
const HOME = '/Users/haneul';
const DIR = path.join(HOME, 'js-basics');
fs.mkdirSync(DIR, { recursive: true });
fs.mkdirSync(OUT, { recursive: true });
const cap = path.join(DIR, '.cap.json');
const res = { prettier: execFileSync('prettier', ['--version']).toString().trim(), snippets: {}, py: {} };
res.nodeV = spawnSync('node', ['-v'], { cwd: DIR, encoding: 'utf8' }).stdout;
for (const f of fs.readdirSync(SN).filter(f => f.endsWith('.js')).sort()) {
  const name = f.replace(/\.js$/, '');
  const raw = fs.readFileSync(path.join(SN, f), 'utf8');
  fs.writeFileSync(path.join(OUT, f), raw);
  const pr = spawnSync('prettier', ['--write', path.join(OUT, f)], { encoding: 'utf8' });
  const prettierErr = pr.status ? pr.stderr.replace(/\x1b\[[0-9;]*m/g, '').replace('tools/out/' + f, 'main.js').replace(path.join(OUT, f), 'main.js') : null;
  const code = fs.readFileSync(path.join(OUT, f), 'utf8');
  fs.copyFileSync(path.join(OUT, f), path.join(DIR, 'main.js'));
  const r = spawnSync('node', ['main.js'], {
    cwd: DIR, encoding: 'utf8',
    env: { ...process.env, HOME, FORCE_COLOR: '1', CAPTURE_FILE: cap, NODE_OPTIONS: '--require ' + path.join(__dirname, 'capture.cjs') },
  });
  const logs = fs.existsSync(cap) ? JSON.parse(fs.readFileSync(cap, 'utf8')) : [];
  fs.rmSync(cap, { force: true });
  if (logs.join('') !== r.stdout) throw new Error(name + ': chunks do not add up to stdout');
  res.snippets[name] = { raw, code, changed: raw !== code, prettierErr, logs, stderr: r.stderr, status: r.status };
  console.log(name.padEnd(10), JSON.stringify(r.stdout.replace(/\x1b\[[0-9;]*m/g, '')).slice(0, 150), r.stderr ? 'ERR ' + r.stderr.split('\n').find(l => /Error/.test(l)) : '', prettierErr ? 'PRETTIER ' + prettierErr.split('\n')[0] : '');
}
for (const f of fs.existsSync(PY) ? fs.readdirSync(PY).filter(f => f.endsWith('.py')).sort() : []) {
  const r = spawnSync('python3', [f], { cwd: PY, encoding: 'utf8' });
  res.py[f.replace(/\.py$/, '')] = { code: fs.readFileSync(path.join(PY, f), 'utf8'), out: r.stdout, err: r.stderr };
  console.log('py', f, JSON.stringify(r.stdout));
}
res.python = spawnSync('python3', ['--version'], { encoding: 'utf8' }).stdout.trim();
fs.writeFileSync(path.join(OUT, 'node.json'), JSON.stringify(res, null, 1));
