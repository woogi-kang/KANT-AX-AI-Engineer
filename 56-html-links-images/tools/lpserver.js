// A small stand-in for VS Code Live Preview's server, used only to take the deck's browser shots.
// It serves one folder at http://127.0.0.1:3000/ like Live Preview does, and answers a missing file with
// the same "File not found" page that Live Preview 0.4.20 writes (src/server/serverUtils/contentLoader.ts,
// createPageDoesNotExist), so the 404 slide shows that page's real words.
// Usage: node tools/lpserver.js <folder> [port]
const http = require('http');
const fs = require('fs');
const path = require('path');
const root = path.resolve(process.argv[2]);
const port = +(process.argv[3] || 3000);
const TYPES = { '.html': 'text/html; charset=UTF-8', '.png': 'image/png', '.jpg': 'image/jpeg', '.css': 'text/css' };
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
http.createServer((req, res) => {
  let rel = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
  if (rel.endsWith('/')) rel += 'index.html';
  const abs = path.join(root, rel);
  fs.readFile(abs, (err, data) => {
    if (err) {
      const body = `
		<!DOCTYPE html>
		<html>
			<head>
				<title>File not found</title>
			</head>
			<body>
				<h1>File not found</h1>
				<p>The file <b>"${esc(abs)}"</b> cannot be found. It may have been moved, edited, or deleted.</p>
			</body>
		</html>
		`;
      res.writeHead(404, { 'Content-Type': 'text/html; charset=UTF-8' });
      return res.end(body);
    }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(abs)] || 'application/octet-stream' });
    res.end(data);
  });
}).listen(port, '127.0.0.1', () => console.log(`serving ${root} at http://127.0.0.1:${port}/`));
