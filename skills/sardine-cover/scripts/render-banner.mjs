#!/usr/bin/env node
/**
 * Audit a README SVG banner and render light, dark, and reduced-motion PNGs
 * on GitHub's exact light (#ffffff) and cool dark (#0d1117) backgrounds.
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const positional = [];
let outDir = '';
let width = 1100;

for (let i = 0; i < args.length; i += 1) {
  const arg = args[i];
  if (arg === '--out' && args[i + 1]) {
    outDir = args[++i];
  } else if (arg === '--width' && args[i + 1]) {
    width = Number(args[++i]) || 1100;
  } else if (!arg.startsWith('-')) {
    positional.push(arg);
  }
}

if (positional.length === 0) {
  console.error('Usage: node render-banner.mjs <light-or-main.svg> [dark.svg] [--out <dir>] [--width 1100]');
  process.exit(1);
}

const mainSvg = path.resolve(positional[0]);
const darkSvg = positional[1] ? path.resolve(positional[1]) : mainSvg;

for (const svgPath of new Set([mainSvg, darkSvg])) {
  if (!fs.existsSync(svgPath)) {
    console.error(`[ERROR] SVG not found: ${svgPath}`);
    process.exit(1);
  }
}

function auditSvg(svgPath) {
  const src = fs.readFileSync(svgPath, 'utf8');
  const errors = [];
  const warnings = [];
  const animated = /@keyframes\b/i.test(src);

  if (/<script\b/i.test(src)) {
    errors.push('contains <script> tag (stripped by GitHub)');
  }
  if (/@import\b|fonts\.googleapis\.com|https?:\/\/[^"'\s)]+\.(?:css|woff2?|ttf|otf)/i.test(src)) {
    errors.push('contains external font/stylesheet URL (blocked by GitHub CSP)');
  }
  if (animated && !/prefers-reduced-motion/i.test(src)) {
    warnings.push('uses @keyframes without @media (prefers-reduced-motion: reduce)');
  }
  if (!/role=["']img["']/i.test(src)) {
    warnings.push('missing role="img"');
  }
  if (!/aria-label=|aria-labelledby=|<title\b/i.test(src)) {
    warnings.push('missing accessible label (aria-label or <title>)');
  }

  for (const err of errors) console.error(`${svgPath}: [ERROR] ${err}`);
  for (const warn of warnings) console.warn(`${svgPath}: [WARN] ${warn}`);

  return { errors, warnings, animated };
}

let hardErrors = 0;
let isAnimated = false;
for (const svgPath of new Set([mainSvg, darkSvg])) {
  const res = auditSvg(svgPath);
  hardErrors += res.errors.length;
  if (res.animated) isAnimated = true;
}

if (hardErrors > 0) {
  console.error(`FAIL: ${hardErrors} static SVG error(s)`);
  process.exit(1);
}

function findBrowser() {
  const envCandidates = [process.env.PLAYWRIGHT_MCP_EXECUTABLE_PATH, process.env.CHROME_PATH].filter(Boolean);
  for (const candidate of envCandidates) {
    if (fs.existsSync(candidate)) return candidate;
  }
  const names = ['chromium', 'chromium-browser', 'google-chrome', 'brave', 'brave-browser'];
  for (const name of names) {
    const res = spawnSync('which', [name], { encoding: 'utf8' });
    if (res.status === 0 && res.stdout.trim()) return res.stdout.trim();
  }
  return null;
}

const browser = findBrowser();
if (!browser) {
  console.log('INCONCLUSIVE: No Chromium/Chrome/Brave binary found for visual PNG capture (static SVG audit passed).');
  process.exit(0);
}

const targetOut = outDir ? path.resolve(outDir) : fs.mkdtempSync(path.join(os.tmpdir(), 'banner-verify-'));
fs.mkdirSync(targetOut, { recursive: true });
const profileDir = fs.mkdtempSync(path.join(os.tmpdir(), 'banner-profile-'));

function buildHarnessHtml(svgPath, bgHex, forceReducedMotion) {
  const srcUrl = pathToFileURL(svgPath).href;
  const reducedStyle = forceReducedMotion
    ? `<style>*, *::before, *::after { animation: none !important; transition: none !important; }</style>`
    : '';
  return `<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  ${reducedStyle}
  <style>
    html, body { margin: 0; padding: 0; background: ${bgHex}; }
    .canvas { max-width: 1012px; margin: 0 auto; padding: 32px; box-sizing: border-box; }
    img { display: block; width: 100%; height: auto; }
  </style>
</head>
<body>
  <div class="canvas">
    <img src="${srcUrl}" alt="Banner preview" />
  </div>
</body>
</html>`;
}

function capture(name, svgPath, bgHex, forceReducedMotion) {
  const htmlPath = path.join(targetOut, `${name}.html`);
  const pngPath = path.join(targetOut, `${name}.png`);
  fs.writeFileSync(htmlPath, buildHarnessHtml(svgPath, bgHex, forceReducedMotion), 'utf8');

  const flags = [
    '--headless=new',
    '--disable-gpu',
    '--no-sandbox',
    '--hide-scrollbars',
    `--user-data-dir=${profileDir}`,
    `--window-size=${width},420`,
    `--screenshot=${pngPath}`,
  ];
  if (forceReducedMotion) {
    flags.push('--force-prefers-reduced-motion');
  }
  flags.push(pathToFileURL(htmlPath).href);

  execFileSync(browser, flags, { stdio: 'pipe', timeout: 20000 });
  fs.unlinkSync(htmlPath);
  if (!fs.existsSync(pngPath) || fs.statSync(pngPath).size === 0) {
    throw new Error(`Empty screenshot generated at ${pngPath}`);
  }
  return pngPath;
}

try {
  const outputs = [];
  outputs.push(capture('banner-light-bg', mainSvg, '#ffffff', false));
  outputs.push(capture('banner-dark-bg', darkSvg, '#0d1117', false));
  if (isAnimated) {
    outputs.push(capture('banner-reduced-motion', mainSvg, '#ffffff', true));
  }
  console.log(`PASS: static SVG audit clean; rendered ${outputs.length} PNG(s) via ${path.basename(browser)}:`);
  for (const file of outputs) console.log(`  - ${file}`);
} finally {
  fs.rmSync(profileDir, { recursive: true, force: true });
}
