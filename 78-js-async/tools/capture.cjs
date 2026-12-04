// Preloaded through NODE_OPTIONS so the command stays `node main.js`. It records where each console call's output
// starts and ends and how many seconds after start it appeared; the bytes are written through unchanged.
const fs = require('fs');
const t0 = process.hrtime.bigint();
const chunks = [];
const orig = process.stdout.write.bind(process.stdout);
process.stdout.write = (c, ...rest) => { chunks.push({ s: String(c), t: Number(process.hrtime.bigint() - t0) / 1e9 }); return orig(c, ...rest); };
process.on('exit', () => fs.writeFileSync(process.env.CAPTURE_FILE, JSON.stringify(chunks)));
