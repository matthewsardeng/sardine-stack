---
name: sardine-motion
description: "Direct, animate, and verify product demos, launch films, animated README banners, SVG/character animations, and HTML slide decks with editorial taste, a hybrid HyperFrames/FFmpeg pipeline, zero-cutoff framing, and objective visual/audio QA."
license: MIT
metadata:
  version: "2.0.0"
---

# Sardine Motion

Direct, animate, and verify product demos, launch films, animated README banners, web/SVG motion graphics, and interactive HTML slide decks with editorial restraint, deterministic timing, zero-cutoff framing, and objective visual and audio QA.

## 1. Scope, Creative Exemption & Boundaries

- **Creative & Motion Craft Exemption:** `sardine-motion` is governed by `sardine-mode`'s Creative & Motion Craft Exemption. Optimize for visual hierarchy, editorial typography, cinema lighting, purposeful motion, and real licensed audio. Cut visual clutter and AI slop, never artistic craft or studio tooling (`@fontsource`, GSAP, HyperFrames, `ffmpeg`, `real-sound`, `earshot`).
- **Use `sardine-motion` for:** Product demos, launch films, explainers, rendered MP4/WebM/GIF motion graphics, animated README banners, animated SVGs, logos, characters, reverse-engineered web animations, and 16:9 HTML slide decks.
- **Boundary with `sardine-design`:** Standard app UI micro-interactions (`transform` and `opacity` only), app design tokens, and A4 print/PDF documents stay in `sardine-design`. Film lighting, color grading curves, and rendered video belong here. HTML slide decks inherit `sardine-design` tokens by default unless a custom brand is specified.
- **Boundary with `sardine-readme`:** Animated or editorial README banners pair `sardine-motion`'s SVG craft with `sardine-readme`'s `references/banner-craft.md`.

## 2. Intake & Per-Project Dials (One Round Max)

Before writing code or rendering, lock missing dials in at most one concise round:
1. **Surface:** Rendered video (MP4/WebM/GIF), animated README banner SVG, web/SVG/Canvas component, or single-file 16:9 HTML slide deck.
2. **Aesthetic Direction** (always adapted to the active project's real tokens, never hardcoded to a single brand):
   - *Editorial Cinema (Default):* Restrained editorial typography + tactile neutral/charcoal/OLED contrast worlds + natural cinema lighting.
   - *Studio Product Film:* High-DPI real product captures and recordings, macro optical zooms (`1.3x-2.0x`), tactile studio lighting, kinetic editorial typography, real foley on beats.
   - *Narrative / Brand Story Film:* Human-first problem hook and cinema plates (`take-one`), with the product entering as resolution.
   - *Reference-Driven Custom:* Match a user-provided reference URL, video, or brand system (`reanimate` / `style-sampling`) while keeping all Universal Craft Invariants.
3. **Format & duration:** `16:9` (`1920x1080`, 60 fps) by default. Vertical `9:16` is always a full recompose, never a center crop.
4. **Audio tier:** Silent, SFX-only, real music + SFX, or voiceover + music + SFX.
5. **Real assets first:** Capture real product screens, exact brand marks, and local brand fonts (`@fontsource/*`) first. Never redraw a real product UI in code when a real capture is possible.

## 3. Task-to-Tool Router

Combine installed specialized tools into a cohesive studio pipeline; fall back cleanly to standalone HTML/CSS/SVG/GSAP/Playwright/`ffmpeg` when a tool is absent:

| Task | Primary Hybrid Route | Portable Fallback / Notes |
| :--- | :--- | :--- |
| Flagship demos & launch films | Editorial HTML/CSS/GSAP + `hyperframes` (`hyperframes-cli`, `hyperframes-registry`, `style-sampling`, `media-use`) + `ffmpeg` + `take-one` | Standalone deterministic timeline HTML + GSAP + Playwright/CDP + `ffmpeg` |
| Reference motion cloning / reverse-engineering | `reanimate` / `reverse-any-video` (record -> measure -> rebuild -> frame diff) | `ffmpeg` contact sheets + measured timing trace |
| Real licensed music, foley, UI SFX & audio QA | `real-sound` + `earshot` (real recordings, BPM grid, `p_real`, LUFS, `earshot sheet`, `earshot critique`) | Licensed local recordings + `ffmpeg` `ebur128` |
| Animated README banners & 60 fps web/SVG motion | `references/web-svg-animation.md` + `sardine-readme`'s `references/banner-craft.md` | Pure CSS `@keyframes` SVG + `prefers-reduced-motion` |
| Interactive 16:9 HTML slide decks | `references/presentations.md` | Single-file zero-dependency HTML/CSS/JS + print PDF |
| Editorial taste, framing gates & objective QA | `references/taste-and-framing.md` + `references/video-production.md` + `references/qa-checklist.md` | Hand off final verdict to `sardine-verify` |

## 4. Universal Craft Invariants

- **Plan in numbers & pure `f(t)` determinism:** Define every scene and beat in seconds in one single-clock timeline (`timeline.json`). Every rendered frame must be a pure function of timeline time `t` with bundled local fonts and seeded grain. Ban `Date.now()`, unseeded `Math.random()`, and uncontrolled timers.
- **Zero-cutoff real-UI captures & framing gate:** Capture real UI with scrollbars hidden, tall CDP viewports, and generous padding; render with `object-fit: contain` and `>= 48px` outer breathing room; require `0` clipping, `0` scrollbar, and `0` face-overlap violations from an automated framing audit before full rendering.
- **Anti-clutter floor:** Zero uppercase eyebrow tags, decorative pills/chips, 4-card telemetry grids, pill-wrapped end-card URLs, 3D-tilted flat UI screenshots, floating HUD stickers over human cinema footage, neon RGB clashes, or `U+2014` em dashes.
- **Motion physics split (no contradiction):**
  - *Editorial typography & landed product UI:* Arrive crisp (blur-in, clean mask, or analytical closed-form spring), then **stay dead still** while read (`>= 0.5s + 0.3s/word`); never float, breathe, or pulse landed titles or UI cards. Never hold a static shot past `~3.5s` without real shot/UI motion.
  - *Organic SVG illustrations, mascots & brand icons:* Drive from one shared clock with true geometric pivots, staggered follow-through, subtle continuous idle life (e.g., natural blinks), and clean `prefers-reduced-motion` static settle.
- **Staged human-in-the-loop gates:** Always pause at **Gate 2 Full-Res Look Proof** (signature stills + automated framing audit) before rendering full 60 fps video, and run an **independent fresh-eyes Reviewer** on decoded frames from the final encoded MP4 before delivery.

## 5. Progressive Disclosure Reference Map

Load only the references needed for the active deliverable:
- **Editorial taste, anti-clutter, framing & hybrid pipeline:** Read [references/taste-and-framing.md](references/taste-and-framing.md).
- **8-phase video & demo production pipeline:** Read [references/video-production.md](references/video-production.md).
- **Web, SVG, logo, banner & character 60 fps animation:** Read [references/web-svg-animation.md](references/web-svg-animation.md).
- **Single-file 16:9 HTML presentations:** Read [references/presentations.md](references/presentations.md).
- **Objective render, framing, timing & audio QA:** Read [references/qa-checklist.md](references/qa-checklist.md) and hand off final proof to `sardine-verify`.

**Iron Gate:** Never ship a video, animated banner, or slide deck without passing the automated framing/zero-cutoff gate, inspecting real rendered stills or decoded MP4 frames, verifying frame 0 and transitions, and confirming real audio or `prefers-reduced-motion` behavior.
