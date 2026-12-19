# Editorial Taste, Zero-Cutoff Framing & Hybrid Pipeline Craft

Single source of truth for aesthetic direction, anti-clutter bans, zero-cutoff UI capture, and motion grammar. Always inherit the active project's own tokens rather than hardcoding a single brand.

## 1. Aesthetic Direction Families (Adapt to Project Tokens)

- **Editorial Cinema (Default):** Pair restrained contrast worlds (warm tactile neutral, deep charcoal, or pure OLED black + the project's single disciplined accent) with natural 35mm/50mm cinema lighting unified through one film S-curve (true black floor, zero milky wash, zero neon RGB clashes). Pair a single-weight editorial serif (`Newsreader`, `Instrument Serif`, or brand display face; `1.10-1.15` line-height, sentence case, no trailing headline periods, at most ONE italic or accent-colored word per headline) with clean sans (`Inter` or brand sans, `<= 6` words secondary line) and tabular mono strictly for authentic technical tokens or plain URLs.
- **Studio Product Film:** High-DPI real product captures and screen recordings (never fake redrawn mockups), crisp macro optical zooms (`1.3x-2.0x`), tactile light/dark studio lighting, kinetic editorial typography, and real foley on beats.
- **Narrative / Brand Story Film:** Human-first problem hook with cinema-lit plates and restrained editorial titles; introduce the product as concrete resolution and close with a clean human payoff callback.
- **Reference-Driven Custom:** Match a user-provided reference URL, video, or brand system (`reanimate` / `style-sampling`) while enforcing Sections 2-5 below.

**Offline fonts:** Bundle all fonts locally (e.g., `@fontsource/*` `.woff2`). Never rely on external CDN font requests during headless rendering.

## 2. Hard Anti-Clutter Ban List

Enforce in `SPEC.md` and automated audits:
- Zero uppercase eyebrow tags (`01 / ...`, category stamp prefixes).
- Zero decorative pills, status badges, or chip clusters around headlines or footage.
- Zero 4-card telemetry/stat grids explaining backend features (use one live waveform, real trace, or real UI proof instead).
- Zero rounded pill wrappers around end-card URLs (render URLs as clean plain type or monospace directly on canvas).
- Zero tilted 3D screenshots of flat product UI (keep flat UI flat and architectural).
- Zero floating UI stickers, docked corner watermarks, or HUD overlays over human cinema footage.
- Zero soft blue/purple glow clouds, ambient drifting orbs, or generic glassmorphism.
- Zero repeated card-grid explainer slides (vary visual grammar across acts).
- Zero `U+2014` em dashes across scripts, captions, specs, credits, and social copy.

## 3. Zero-Cutoff Real-UI Capture & Framing Contract

- **Scrollbar-free full-height CDP captures:** Inject CSS hiding scrollbars (`::-webkit-scrollbar { display: none }`) and use tall headless viewports (`1200-1600px`) before capturing modals, sheets, or cards so all 4 rounded corners and borders stay 100% intact.
- **Generous capture padding:** Expand clip rects by `+20px` clean canvas margin on all 4 sides (zero sibling border peeks).
- **Unclipped composition framing:** Render every UI PNG with `object-fit: contain` (never `cover` or tight `overflow: hidden` cropping) and preserve `>= 48px` outer breathing room inside `1920x1080` (`>= 64px` horizontal / `>= 56px` vertical safe editorial margins).
- **Single-state honesty:** Capture one intact state/card at a time; ensure multi-device scenes agree in state.
- **Dense & mobile UI legibility:** Isolate hero controls at `1.3x-2.0x` scale (`Isolate -> Return`), size dense modals to `~85%` frame height with subtle push-ins, and maintain `>= 7:1` dark-mode caption contrast.
- **Human face clearance:** Record face boxes (`face-boxes.json`) and keep `>= 40px` clearance from every face box.

## 4. Motion Grammar & Transitions With a Cause

- **Landed titles & product UI stay dead still:** Reveal headlines with crisp blur-in or clean masks, then hold completely motionless while read (`>= 0.5s + 0.3s/word`). Never float, breathe, pulse, or drift landed titles or UI cards. Keep exits `40-50%` shorter than entrances.
- **Analytical springs & intentional easing:** Use closed-form springs or long-tailed ease-outs (`expo.out` / `power4.out`) for arrivals; reserve linear strictly for progress bars, rotations, and counters.
- **Purposeful transitions:** Use (1) clean dark dip cuts (`~0.35s` with audio stop-down), (2) editorial warm flash / paper turn on musical drops, (3) farthest-corner color floods (`~0.32-0.35s`), or (4) directional whip-blurs (subframe shutter averaging clamped strictly inside scene boundaries so cut frames never bleed) and tightly masked shared-element handoffs.
- **Real motion inside every shot:** Deterministically scrub live-action clips and multi-frame UI bursts by timeline time `t`. Never hold a static still past `~3.5s`.

## 5. Hybrid Pipeline Craft

- **HyperFrames registry blocks:** Install components (`blur-in`, `focus-blur-resolve`, `editorial-flash-overlay`, `directional-wipe`, `agent-cursor`, `grain-overlay`) as editable source; remap CSS variables to the active project's tokens and strip decorative pills or badges.
- **FFmpeg finishing:** Handle unified film S-curve grading, subframe shutter blending, real clip extraction, contact sheets, audio muxing, and GitHub-ready compressed MP4 exports (`H.264`, `yuv420p`, `+faststart`).
- **Real licensed audio (`real-sound` + `earshot`):** Never ship synthetic placeholder tones. Align licensed music to a BPM grid with bar-line drops/stops, layer real foley and UI clicks, and target `earshot realness` `>= 0.75`, `-14.0 +- 0.5 LUFS`, true peak `<= -1.5 dBTP`, green onset sync on `earshot sheet`, and `launch-grade` on `earshot critique`.
