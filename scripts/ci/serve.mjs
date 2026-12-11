// Serves the repo at http://localhost:8080/rileyfinck/ the way GitHub Pages does,
// including 404.html for missing paths. No dependencies.
//   node scripts/ci/serve.mjs [port]
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
const prefix = '/rileyfinck/';
const port = Number(process.argv[2] || process.env.PORT || 8080);
const types = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp',
  '.woff2': 'font/woff2', '.pdf': 'application/pdf', '.vcf': 'text/vcard', '.xml': 'application/xml',
  '.txt': 'text/plain', '.webmanifest': 'application/manifest+json',
};

async function file(path) {
  try {
    const s = await stat(path);
    if (s.isDirectory()) return file(join(path, 'index.html'));
    return { body: await readFile(path), type: types[extname(path)] || 'application/octet-stream' };
  } catch { return null; }
}

createServer(async (req, res) => {
  const url = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (url === '/rileyfinck') { res.writeHead(301, { Location: prefix }); return res.end(); }
  const rel = url.startsWith(prefix) ? url.slice(prefix.length) : null;
  const hit = rel !== null && !normalize(rel).startsWith('..') ? await file(join(root, rel)) : null;
  if (hit) { res.writeHead(200, { 'Content-Type': hit.type }); return res.end(hit.body); }
  const nf = await file(join(root, '404.html'));
  res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
  res.end(nf ? nf.body : 'Not found');
}).listen(port, () => console.log(`Serving http://localhost:${port}${prefix}`));
