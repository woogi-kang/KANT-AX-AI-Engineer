// Runs every tools/samples/*.js as ~/js-basics/main.js with `node main.js`, the way students run it
// in the VS Code terminal, and keeps what the terminal shows (colors included, because node colors
// numbers only when it writes to a terminal). `script` gives node a real terminal (pty).
// Samples named in HANG never finish (infinite loops): after 3 seconds we press Ctrl+C in that terminal.
// Usage: node tools/run.js tools/out/console.json [folder]
// The folder defaults to /Users/haneul/js-basics so error paths look like a Mac user's folder.
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const OUT = process.argv[2] || path.join(HERE, 'out', 'console.json');
const DIR = process.argv[3] || '/Users/haneul/js-basics';
const HANG = new Set(['infinite', 'e-wrong']);

function run(name) {
  return new Promise(resolve => {
    const t0 = Date.now();
    const child = spawn('script', ['-qec', 'node main.js', '/dev/null'], { cwd: DIR });
    const chunks = [];
    child.stdout.on('data', d => chunks.push(d));
    let killed = false;
    let timer = null;
    if (HANG.has(name)) {
      timer = setTimeout(() => { killed = true; child.stdin.write('\x03'); }, 3000);
    }
    child.on('close', () => {
      if (timer) clearTimeout(timer);
      const raw = Buffer.concat(chunks).toString('utf8').replace(/\r/g, '');
      resolve({ raw, killed, ms: Date.now() - t0 });
    });
  });
}

(async () => {
  fs.mkdirSync(DIR, { recursive: true });
  const version = require('child_process').execSync('node -v').toString().trim();
  const result = { node: version, dir: DIR, samples: {} };
  const names = fs.readdirSync(path.join(HERE, 'samples')).filter(f => f.endsWith('.js')).map(f => f.slice(0, -3)).sort();
  for (const name of names) {
    const code = fs.readFileSync(path.join(HERE, 'samples', name + '.js'), 'utf8');
    fs.writeFileSync(path.join(DIR, 'main.js'), code);
    const { raw, killed, ms } = await run(name);
    let lines = raw.split('\n');
    if (lines.length && lines[lines.length - 1] === '') lines.pop();
    const total = lines.length;
    // an infinite loop prints hundreds of thousands of lines: keep the first 40 and the last 5
    const keep = total > 60 ? { head: lines.slice(0, 40), tail: lines.slice(-5) } : null;
    result.samples[name] = { code, lines: keep ? keep.head : lines, tail: keep ? keep.tail : [], total, killed, ms };
    const plain = s => s.replace(/\x1b\[[0-9;]*m/g, '');
    console.log(name.padEnd(14), killed ? `Ctrl+C after ${total} lines` : '', (keep ? keep.head.slice(0, 3) : lines).map(plain).join(' | ').slice(0, 160));
  }
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  fs.writeFileSync(OUT, JSON.stringify(result, null, 1));
})();
