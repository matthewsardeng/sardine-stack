#!/usr/bin/env node
/**
 * Zero-dependency CDP framing and anti-cutoff audit for HTML motion scenes,
 * including multi-scene HyperFrames iframe compositions via --serve <dir>.
 */

import fs from 'node:fs';
import http from 'node:http';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.mp4': 'video/mp4',
};

const args = process.argv.slice(2);
let target = '';
let serveDir = '';
let times = [0];
let width = 1920;
let height = 1080;
let margin = 48;
let faceBoxesPath = '';

for (let i = 0; i < args.length; i += 1) {
  const arg = args[i];
  if (arg === '--serve' && args[i + 1]) {
    serveDir = path.resolve(args[++i]);
  } else if (arg === '--times' && args[i + 1]) {
    times = args[++i].split(',').map((s) => Number(s.trim())).filter((n) => !Number.isNaN(n));
  } else if (arg === '--width' && args[i + 1]) {
    width = Number(args[++i]) || 1920;
  } else if (arg === '--height' && args[i + 1]) {
    height = Number(args[++i]) || 1080;
  } else if (arg === '--margin' && args[i + 1]) {
    margin = Number(args[++i]) || 48;
  } else if (arg === '--face-boxes' && args[i + 1]) {
    faceBoxesPath = path.resolve(args[++i]);
  } else if (!arg.startsWith('-') && !target) {
    target = arg;
  }
}

if (!target) {
  console.error(
    'Usage: node check-framing.mjs <url-or-file> [--serve <dir>] [--times 0,1.5,3] [--width 1920] [--height 1080] [--margin 48] [--face-boxes face-boxes.json]'
  );
  process.exit(1);
}

if (typeof globalThis.WebSocket !== 'function') {
  console.log('INCONCLUSIVE: Node 22+ built-in WebSocket is required for zero-dep CDP framing audit.');
  process.exit(2);
}

function findBrowser() {
  const envCandidates = [process.env.PLAYWRIGHT_MCP_EXECUTABLE_PATH, process.env.CHROME_PATH].filter(Boolean);
  for (const candidate of envCandidates) {
    if (fs.existsSync(candidate)) return candidate;
  }
  for (const name of ['chromium', 'chromium-browser', 'google-chrome', 'brave', 'brave-browser']) {
    const res = spawnSync('which', [name], { encoding: 'utf8' });
    if (res.status === 0 && res.stdout.trim()) return res.stdout.trim();
  }
  return null;
}

const browserBin = findBrowser();
if (!browserBin) {
  console.log('INCONCLUSIVE: No Chromium/Chrome/Brave binary found for CDP framing audit.');
  process.exit(2);
}

function startStaticServer(rootDir) {
  return new Promise((resolve, reject) => {
    const srv = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
      const safeRel = path.normalize(urlPath).replace(/^(\.\.(\/|\\|$))+/, '');
      let filePath = path.join(rootDir, safeRel === '/' ? 'index.html' : safeRel);
      if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
        filePath = path.join(filePath, 'index.html');
      }
      if (!filePath.startsWith(rootDir) || !fs.existsSync(filePath)) {
        res.writeHead(404);
        res.end('Not Found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    srv.on('error', reject);
    srv.listen(0, '127.0.0.1', () => {
      const addr = srv.address();
      resolve({ server: srv, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

const faceBoxes = faceBoxesPath && fs.existsSync(faceBoxesPath)
  ? JSON.parse(fs.readFileSync(faceBoxesPath, 'utf8'))
  : null;

const profileDir = fs.mkdtempSync(path.join(os.tmpdir(), 'framing-audit-'));
let server = null;
let child = null;
let ws = null;

function launchBrowser() {
  return new Promise((resolve, reject) => {
    child = spawn(
      browserBin,
      [
        '--headless=new',
        '--disable-gpu',
        '--no-sandbox',
        '--remote-debugging-port=0',
        `--user-data-dir=${profileDir}`,
        'about:blank',
      ],
      { stdio: ['ignore', 'pipe', 'pipe'] }
    );

    let stderrBuf = '';
    const timer = setTimeout(() => reject(new Error('Timed out waiting for CDP DevTools URL')), 15000);

    child.stderr.on('data', (chunk) => {
      stderrBuf += chunk.toString('utf8');
      const match = stderrBuf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (match) {
        clearTimeout(timer);
        resolve(match[1]);
      }
    });

    child.on('exit', (code) => {
      clearTimeout(timer);
      reject(new Error(`Browser exited early with code ${code}: ${stderrBuf.trim()}`));
    });
  });
}

class CdpClient {
  constructor(socket) {
    this.socket = socket;
    this.id = 0;
    this.pending = new Map();
    socket.addEventListener('message', (event) => {
      const msg = JSON.parse(event.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message));
        else resolve(msg.result);
      }
    });
  }

  send(method, params = {}, sessionId = undefined) {
    const id = ++this.id;
    const payload = { id, method, params };
    if (sessionId) payload.sessionId = sessionId;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.socket.send(JSON.stringify(payload));
    });
  }
}

async function main() {
  let targetUrl = '';
  if (serveDir) {
    const started = await startStaticServer(serveDir);
    server = started.server;
    const cleanPath = /^https?:\/\//i.test(target)
      ? new URL(target).pathname
      : '/' + target.replace(/^\/+/, '');
    targetUrl = `${started.baseUrl}${cleanPath}`;
  } else {
    targetUrl = /^https?:\/\/|^file:\/\//i.test(target) ? target : pathToFileURL(path.resolve(target)).href;
  }

  const wsUrl = await launchBrowser();
  ws = new WebSocket(wsUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener('open', resolve, { once: true });
    ws.addEventListener('error', reject, { once: true });
  });

  const cdp = new CdpClient(ws);
  const { targetId } = await cdp.send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await cdp.send('Target.attachToTarget', { targetId, flatten: true });

  await cdp.send('Page.enable', {}, sessionId);
  await cdp.send('Runtime.enable', {}, sessionId);
  await cdp.send(
    'Emulation.setDeviceMetricsOverride',
    { width, height, deviceScaleFactor: 1, mobile: false },
    sessionId
  );

  await cdp.send('Page.navigate', { url: targetUrl }, sessionId);
  await new Promise((r) => setTimeout(r, 800));

  const auditFn = `(async (t, cfg) => {
    if (window.__readyPromise && typeof window.__readyPromise.then === 'function') {
      await Promise.race([window.__readyPromise, new Promise((r) => setTimeout(r, 5000))]);
    }
    if (typeof window.__hfSeek === 'function') await window.__hfSeek(t);
    else if (typeof window.renderAt === 'function') await window.renderAt(t);
    else if (typeof window.__seek === 'function') await window.__seek(t);
    else if (typeof window.seekTo === 'function') await window.seekTo(t);
    else if (window.__timeline && typeof window.__timeline.pause === 'function') window.__timeline.pause(t, false);
    else if (window.__tl && typeof window.__tl.time === 'function') window.__tl.time(t);

    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));

    const violations = [];
    const describe = (el, prefix) => {
      const id = el.id ? '#' + el.id : '';
      const cls = typeof el.className === 'string' && el.className.trim()
        ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.')
        : '';
      return (prefix ? prefix + ' > ' : '') + el.tagName.toLowerCase() + id + cls;
    };

    const auditDoc = (doc, win, ox, oy, prefix) => {
      const isVisible = (el) => {
        const style = win.getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden' || parseFloat(style.opacity) < 0.05) return false;
        const r = el.getBoundingClientRect();
        return r.width > 1 && r.height > 1;
      };

      for (const el of doc.querySelectorAll('*')) {
        if (!isVisible(el)) continue;
        const style = win.getComputedStyle(el);
        const scrollY = (style.overflowY === 'auto' || style.overflowY === 'scroll') && el.scrollHeight > el.clientHeight + 2;
        const scrollX = (style.overflowX === 'auto' || style.overflowX === 'scroll') && el.scrollWidth > el.clientWidth + 2;
        if (scrollY || scrollX) {
          violations.push({ kind: 'scrollbar', el: describe(el, prefix), detail: el.scrollWidth + 'x' + el.scrollHeight + ' > ' + el.clientWidth + 'x' + el.clientHeight });
        }
      }

      for (const img of doc.querySelectorAll('img')) {
        if (!isVisible(img)) continue;
        if (!img.complete || img.naturalWidth === 0) {
          violations.push({ kind: 'broken-image', el: describe(img, prefix), detail: img.getAttribute('src') || 'missing src' });
        }
      }

      if (win.performance && typeof win.performance.getEntriesByType === 'function') {
        for (const entry of win.performance.getEntriesByType('resource')) {
          if (/fonts\\.googleapis\\.com|fonts\\.gstatic\\.com|use\\.typekit\\.net/i.test(entry.name)) {
            violations.push({ kind: 'external-font', el: prefix || 'resource', detail: entry.name });
          }
        }
      }

      const targets = doc.querySelectorAll('[data-frame-check], img:not([data-fullbleed]), h1, h2, h3');
      for (const el of targets) {
        if (!isVisible(el) || el.closest('[data-fullbleed]')) continue;
        const raw = el.getBoundingClientRect();
        const r = { left: raw.left + ox, top: raw.top + oy, right: raw.right + ox, bottom: raw.bottom + oy, width: raw.width, height: raw.height };
        // Full-bleed background plates covering >= 98% of viewport are intentionally edge-to-edge
        if (el.tagName === 'IMG' && r.width >= cfg.width * 0.98 && r.height >= cfg.height * 0.98) continue;
        // Skip elements parked completely offscreen during inactive transition beats
        if (r.right <= 0 || r.left >= cfg.width || r.bottom <= 0 || r.top >= cfg.height) continue;

        if (r.left < cfg.margin - 0.5 || r.top < cfg.margin - 0.5 || r.right > cfg.width - cfg.margin + 0.5 || r.bottom > cfg.height - cfg.margin + 0.5) {
          violations.push({
            kind: 'margin-violation',
            el: describe(el, prefix),
            detail: 'rect=[' + Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.right) + ',' + Math.round(r.bottom) + '] outside margin=' + cfg.margin,
          });
        }

        let p = el.parentElement;
        while (p && p !== doc.body && !el.closest('[data-allow-clip]')) {
          const ps = win.getComputedStyle(p);
          if (ps.overflow === 'hidden' || ps.overflowX === 'hidden' || ps.overflowY === 'hidden') {
            const pr = p.getBoundingClientRect();
            if (raw.left < pr.left - 1 || raw.top < pr.top - 1 || raw.right > pr.right + 1 || raw.bottom > pr.bottom + 1) {
              violations.push({ kind: 'clipped', el: describe(el, prefix), detail: 'clipped by ' + describe(p, prefix) });
              break;
            }
          }
          p = p.parentElement;
        }
      }

      if (Array.isArray(cfg.faceBoxes)) {
        const pad = 40;
        for (const el of doc.querySelectorAll('[data-frame-check], h1, h2, h3')) {
          if (!isVisible(el)) continue;
          const raw = el.getBoundingClientRect();
          const r = { left: raw.left + ox, top: raw.top + oy, right: raw.right + ox, bottom: raw.bottom + oy };
          for (const box of cfg.faceBoxes) {
            const overlap = !(r.right < box.x - pad || r.left > box.x + box.width + pad || r.bottom < box.y - pad || r.top > box.y + box.height + pad);
            if (overlap) {
              violations.push({ kind: 'face-overlap', el: describe(el, prefix), detail: 'within 40px of face box' });
            }
          }
        }
      }

      for (const frame of doc.querySelectorAll('iframe')) {
        if (!isVisible(frame)) continue;
        try {
          if (frame.contentDocument && frame.contentWindow) {
            const fr = frame.getBoundingClientRect();
            const label = frame.id || frame.getAttribute('data-scene') || frame.getAttribute('src') || 'iframe';
            auditDoc(frame.contentDocument, frame.contentWindow, ox + fr.left, oy + fr.top, prefix ? prefix + ' > ' + label : label);
          }
        } catch {
          // Ignore cross-origin iframes
        }
      }
    };

    auditDoc(document, window, 0, 0, '');
    return violations;
  })`;

  let totalViolations = 0;
  for (const t of times) {
    const expr = `${auditFn}(${JSON.stringify(t)}, ${JSON.stringify({ width, height, margin, faceBoxes })})`;
    const { result, exceptionDetails } = await cdp.send(
      'Runtime.evaluate',
      { expression: expr, awaitPromise: true, returnByValue: true },
      sessionId
    );
    if (exceptionDetails) {
      throw new Error(`Page evaluation failed at t=${t}: ${exceptionDetails.text}`);
    }
    const violations = result.value || [];
    for (const v of violations) {
      console.error(`[FAIL t=${t}s] ${v.kind} on ${v.el}: ${v.detail}`);
      totalViolations += 1;
    }
  }

  if (totalViolations > 0) {
    console.error(`FAIL: ${totalViolations} framing violation(s) across ${times.length} timestamp(s)`);
    process.exitCode = 1;
  } else {
    console.log(`PASS: 0 framing violations across ${times.length} timestamp(s) (${width}x${height}, margin=${margin}px)`);
  }
}

try {
  await main();
} catch (err) {
  console.error(`[ERROR] ${err.message}`);
  process.exitCode = 1;
} finally {
  if (ws && ws.readyState === WebSocket.OPEN) ws.close();
  if (child && !child.killed) child.kill('SIGKILL');
  if (server) server.close();
  fs.rmSync(profileDir, { recursive: true, force: true });
}
