// Preloaded through NODE_OPTIONS so the command stays `node main.js`. It only records where each
// console call's output starts and ends; the bytes are written through unchanged.
const fs = require('fs');
const chunks = [];
const orig = process.stdout.write.bind(process.stdout);
process.stdout.write = (c, ...rest) => { chunks.push(String(c)); return orig(c, ...rest); };
process.on('exit', () => fs.writeFileSync(process.env.CAPTURE_FILE, JSON.stringify(chunks)));
