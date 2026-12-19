#!/usr/bin/env node
/**
 * Zero-dependency CDP framing and anti-cutoff audit for HTML motion scenes.
 * Checks scrollbars, broken images, external runtime font requests,
 * safe-margin clipping, and optional face-box clearance across timestamps.
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
let target = '';
let times = [0];
let width = 1920;
let height = 1080;
let margin = 48;
let faceBoxesPath = '';

for (let i = 0; i < args.length; i += 1) {
  const arg = args[i];
  if (arg === '--times' && args[i + 1]) {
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
    'Usage: node check-framing.mjs <url-or-file> [--times 0,1.5,3] [--width 1920] [--height 1080] [--margin 48] [--face-boxes face-boxes.json]'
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

const targetUrl = /^https?:\/\/|^file:\/\//i.test(target) ? target : pathToFileURL(path.resolve(target)).href;
const faceBoxes = faceBoxesPath && fs.existsSync(faceBoxesPath)
  ? JSON.parse(fs.readFileSync(faceBoxesPath, 'utf8'))
  : null;

const profileDir = fs.mkdtempSync(path.join(os.tmpdir(), 'framing-audit-'));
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
  await new Promise((r) => setTimeout(r, 600));

  const auditFn = `(async (t, cfg) => {
    if (typeof window.__seek === 'function') await window.__seek(t);
    else if (typeof window.seekTo === 'function') await window.seekTo(t);
    else if (window.__tl && typeof window.__tl.time === 'function') window.__tl.time(t);
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));

    const violations = [];
    const describe = (el) => {
      const id = el.id ? '#' + el.id : '';
      const cls = typeof el.className === 'string' && el.className.trim()
        ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.')
        : '';
      return el.tagName.toLowerCase() + id + cls;
    };

    const isVisible = (el) => {
      const style = getComputedStyle(el);
      if (style.display === 'none' || style.visibility === 'hidden' || parseFloat(style.opacity) < 0.05) return false;
      const r = el.getBoundingClientRect();
      return r.width > 1 && r.height > 1;
    };

    for (const el of document.querySelectorAll('*')) {
      if (!isVisible(el)) continue;
      const style = getComputedStyle(el);
      const scrollY = (style.overflowY === 'auto' || style.overflowY === 'scroll') && el.scrollHeight > el.clientHeight + 2;
      const scrollX = (style.overflowX === 'auto' || style.overflowX === 'scroll') && el.scrollWidth > el.clientWidth + 2;
      if (scrollY || scrollX) {
        violations.push({ kind: 'scrollbar', el: describe(el), detail: el.scrollWidth + 'x' + el.scrollHeight + ' > ' + el.clientWidth + 'x' + el.clientHeight });
      }
    }

    for (const img of document.querySelectorAll('img')) {
      if (!isVisible(img)) continue;
      if (!img.complete || img.naturalWidth === 0) {
        violations.push({ kind: 'broken-image', el: describe(img), detail: img.getAttribute('src') || 'missing src' });
      }
    }

    for (const entry of performance.getEntriesByType('resource')) {
      if (/fonts\\.googleapis\\.com|fonts\\.gstatic\\.com|use\\.typekit\\.net/i.test(entry.name)) {
        violations.push({ kind: 'external-font', el: 'resource', detail: entry.name });
      }
    }

    const targets = document.querySelectorAll('[data-frame-check], img:not([data-fullbleed]), h1, h2, h3');
    for (const el of targets) {
      if (!isVisible(el) || el.closest('[data-fullbleed]')) continue;
      const r = el.getBoundingClientRect();
      if (r.left < cfg.margin - 0.5 || r.top < cfg.margin - 0.5 || r.right > cfg.width - cfg.margin + 0.5 || r.bottom > cfg.height - cfg.margin + 0.5) {
        violations.push({
          kind: 'margin-violation',
          el: describe(el),
          detail: 'rect=[' + Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.right) + ',' + Math.round(r.bottom) + '] outside margin=' + cfg.margin,
        });
      }
      let p = el.parentElement;
      while (p && p !== document.body && !el.closest('[data-allow-clip]')) {
        const ps = getComputedStyle(p);
        if (ps.overflow === 'hidden' || ps.overflowX === 'hidden' || ps.overflowY === 'hidden') {
          const pr = p.getBoundingClientRect();
          if (r.left < pr.left - 1 || r.top < pr.top - 1 || r.right > pr.right + 1 || r.bottom > pr.bottom + 1) {
            violations.push({ kind: 'clipped', el: describe(el), detail: 'clipped by ' + describe(p) });
            break;
          }
        }
        p = p.parentElement;
      }
    }

    if (Array.isArray(cfg.faceBoxes)) {
      const pad = 40;
      for (const el of document.querySelectorAll('[data-frame-check], h1, h2, h3')) {
        if (!isVisible(el)) continue;
        const r = el.getBoundingClientRect();
        for (const box of cfg.faceBoxes) {
          const overlap = !(r.right < box.x - pad || r.left > box.x + box.width + pad || r.bottom < box.y - pad || r.top > box.y + box.height + pad);
          if (overlap) {
            violations.push({ kind: 'face-overlap', el: describe(el), detail: 'within 40px of face box' });
          }
        }
      }
    }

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
  fs.rmSync(profileDir, { recursive: true, force: true });
}
