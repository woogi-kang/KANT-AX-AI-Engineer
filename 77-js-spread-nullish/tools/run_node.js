// Runs every Prettier-formatted snippet (tools/out/NAME.js) the way the class does:
// copy it to ~/js-basics/main.js and type `node main.js` in the VS Code terminal.
// ~ is /Users/haneul so error paths look like a student's Mac. FORCE_COLOR=1 keeps the colors a terminal shows.
// Saves tools/out/node.json: { node, snippets: { NAME: { logs: [chunk...], stderr, code } } }
// Usage (chapter folder): node tools/run_node.js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, 'out');
const HOME = '/Users/haneul';
const DIR = path.join(HOME, 'js-basics');
fs.mkdirSync(DIR, { recursive: true });
const cap = path.join(DIR, '.cap.json');
const res = { node: process.version, cwd: '~/js-basics', snippets: {} };
const NODE_V = spawnSync('node', ['-v'], { cwd: DIR, encoding: 'utf8' }).stdout;
res.nodeV = NODE_V;
for (const f of fs.readdirSync(OUT).filter(f => f.endsWith('.js')).sort()) {
  const name = f.replace(/\.js$/, '');
  fs.copyFileSync(path.join(OUT, f), path.join(DIR, 'main.js'));
  const r = spawnSync('node', ['main.js'], {
    cwd: DIR, encoding: 'utf8',
    env: { ...process.env, HOME, FORCE_COLOR: '1', CAPTURE_FILE: cap, NODE_OPTIONS: '--require ' + path.join(__dirname, 'capture.cjs') },
  });
  const logs = JSON.parse(fs.readFileSync(cap, 'utf8'));
  if (logs.join('') !== r.stdout) throw new Error(name + ': chunks do not add up to stdout');
  res.snippets[name] = { logs, stderr: r.stderr, status: r.status };
  console.log(name.padEnd(10), JSON.stringify(r.stdout.replace(/\x1b\[[0-9;]*m/g, '')).slice(0, 110), r.stderr ? 'ERR' : '');
}
fs.rmSync(cap, { force: true });
fs.writeFileSync(path.join(OUT, 'node.json'), JSON.stringify(res, null, 1));
