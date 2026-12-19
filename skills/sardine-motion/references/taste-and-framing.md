# Editorial Taste, Zero-Cutoff Framing & Hybrid Pipeline Craft

Reusable directing, framing, typography, motion, and audio standards distilled from production cuts. Adapt every color and typeface to the active project's own design tokens rather than hardcoding a single brand.

## 1. Aesthetic Direction Families (Adapt to Active Brand Tokens)

Choose one primary direction at intake and anchor it in the active project's real palette, logo, and product UI:

- **Editorial Cinema (Default):** Pair editorial restraint (warm neutral paper, deep charcoal, or pure OLED black contrast worlds with the project's single disciplined accent) with natural 35mm/50mm cinema lighting unified through one film S-curve (true black floor `YMIN=16`, zero milky wash, zero neon RGB clashes). Pair a single-weight editorial serif (e.g., `Newsreader`, `Instrument Serif`, or the brand's display face; tight `1.10-1.15` line-height, sentence case, no trailing headline periods, at most ONE italic or accent-colored emphasis word per headline) with clean sans (`Inter` or brand sans, `<= 6` words secondary line) and tabular mono strictly for authentic technical tokens or plain URLs.
- **Studio Product Film:** High-DPI real product captures and live screen recordings (never fake redrawn mockups), crisp macro optical zooms (`1.3x-2.0x`), tactile light/dark studio lighting, kinetic editorial typography, and real foley on beats.
- **Narrative / Brand Story Film:** Human-first problem hook with cinema-lit plates and restrained editorial titles; introduce the product as the concrete resolution and close with a clean human payoff callback.
- **Reference-Driven Custom:** Extract exact motion grammar, easing, color grading, and rhythm from a user-provided reference URL, video, or brand system (`reanimate` / `style-sampling`) while preserving every Universal Craft Invariant below.

**Offline font contract:** Bundle all fonts locally (e.g., `@fontsource/*` `.woff2` files). Never depend on external CDN font requests during headless rendering.

## 2. Hard Anti-Clutter Ban List

Enforce these bans in `SPEC.md` and automated framing/DOM audits:

- **Zero uppercase eyebrow tags** (no `01 / HEADSET ON`, `ON-DEVICE ENGINE`, or category stamp prefixes).
- **Zero decorative pills, status badges, or chip clusters** around headlines or footage.
- **Zero 4-card telemetry/stat grids** explaining backend features; show one live waveform, real trace, or real UI proof instead.
- **Zero rounded pill wrappers around end-card URLs**; render URLs in clean plain type or monospace directly on canvas.
- **Zero tilted 3D screenshots of flat product UI**; keep flat UI flat and architectural.
- **Zero floating UI stickers, docked corner watermarks, or HUD overlays** placed over human cinema footage.
- **Zero soft blue/purple glow clouds, ambient drifting orbs, or generic glassmorphism.**
- **Zero repeated card-grid explainer slides**; vary visual grammar across acts.
- **Zero `U+2014` em dashes** across scripts, captions, specs, credits, and social copy.

## 3. Zero-Cutoff Real-UI Capture & Framing Contract

Every product frame must show the real product intact, never a redrawn fake mockup and never a half-cropped window:

- **Scrollbar-free, full-height headless CDP captures:** Inject CSS hiding scrollbars (`::-webkit-scrollbar { display: none }`) and size tall viewports (`1200-1600px`) before capturing modals, sheets, or cards so all 4 rounded corners and borders stay 100% intact.
- **Generous capture padding:** Expand CDP clip rects by `+20px` clean canvas margin on all 4 sides (zero sibling border peeks).
- **Unclipped composition framing:** Render every captured UI PNG with `object-fit: contain` (never `cover` or tight `overflow: hidden` cropping) and preserve `>= 48px` outer breathing room inside `1920x1080` (`>= 64px` horizontal and `>= 56px` vertical safe editorial margins for UI and titles).
- **Single-state honesty:** Capture one intact card or state at a time rather than cropped stack headers. Ensure multi-device scenes agree (never show zero connected devices on one screen while relaying to a paired screen next to it).
- **Mobile & dense UI legibility:** Isolate hero controls at `1.3x-2.0x` scale (`Isolate -> Return`), size dense modals to `~85%` of frame height with subtle editorial push-ins, and maintain `>= 7:1` dark-mode caption contrast on `#000000`.
- **Human face clearance:** Record face bounding boxes (`face-boxes.json`) and keep typography strictly inside verified negative-space zones with `>= 40px` clearance from every face box.
- **Automated geometry gate:** Run a CDP framing audit (`check-framing` / `edge-audit`) across every scene before full rendering; require `0` clipping, `0` scrollbar, and `0` face-overlap violations.

## 4. Motion Grammar & Transitions With a Cause

- **Landed titles & product UI stay dead still:** Reveal headlines with crisp blur-in (`blur(6px) -> 0`, tight word stagger) or clean masks, then hold completely motionless while the viewer reads (`>= 0.5s + 0.3s/word`). Never float, breathe, pulse, or drift landed titles or UI cards. Keep exits `40-50%` shorter than entrances.
- **Analytical closed-form springs & intentional easing:** Use closed-form springs or long-tailed ease-outs (`expo.out` / `power4.out`) for arrivals; reserve linear strictly for progress bars, rotations, and counters.
- **Four purposeful transition families:**
  1. **Clean dark dip cuts** (`~0.35s` with audio stop-down).
  2. **Editorial warm flash / paper turn** on musical drops or major act shifts.
  3. **Farthest-corner color floods** (`~0.32-0.35s` snappy spring) for clean theme or world transitions.
  4. **Directional whip-blurs** (`SUB=4` or `SUB=8` subframe shutter averaging clamped strictly inside scene boundaries so cut frames never bleed) and tightly masked **shared-element handoffs** (mask controls strictly to their bounds so zero capture box ghosts over emerging UI).
- **Real motion inside every shot:** Scrub live-action clips (`15-60fps` sequences) and multi-frame UI bursts deterministically by timeline time `t`. Never hold a static still past `~3.5s`.

## 5. Hybrid Pipeline (Editorial HTML + HyperFrames + FFmpeg + Real Audio)

- **HyperFrames registry blocks as editable craft:** Install blocks/components (`blur-in`, `focus-blur-resolve`, `editorial-flash-overlay`, `directional-wipe`, `agent-cursor`, `grain-overlay`) as editable source; always remap CSS custom properties to the active project's tokens and strip any decorative pills or badges.
- **FFmpeg finishing & delivery:** Use `ffmpeg` for unified film S-curve grading, subframe shutter blending, real clip frame extraction, contact sheets, audio muxing, and GitHub-ready compressed MP4 exports (`H.264`, `yuv420p`, `+faststart`, sized cleanly for README playback).
- **100% real licensed audio (`real-sound` + `earshot`):** Never ship synthetic placeholder tones. Align a refined rhythmic or editorial track to a clean BPM grid with bar-line drops and stops, layer real CC0/licensed foley and UI clicks, and verify via `earshot realness` (`p_real >= 0.77`), integrated loudness `-14.0 +- 0.5 LUFS`, true peak `<= -1.5 dBTP`, `earshot sheet` green onset sync, and `earshot critique` verdict `launch-grade` (`0` critical, `0` major).
