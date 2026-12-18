---
name: sardine-motion
description: "Direct, animate, and verify product demos, launch videos, SVG/character animations, and HTML slide decks with a smart tool router and objective frame/audio QA."
license: MIT
metadata:
  version: "1.0.0"
---

# Sardine Motion

Direct, animate, and verify product demos, launch films, web/SVG motion graphics, and interactive HTML slide decks with deterministic timing and objective frame and audio QA.

## 1. Scope & Boundary with `sardine-design`

- **Use `sardine-motion` for:** Product demos, launch videos, explainers, ads, rendered MP4/WebM/GIF motion graphics, animated SVGs, logos, characters, reverse-engineered web animations, and 16:9 HTML slide decks.
- **Keep in `sardine-design`:** Standard app UI micro-interactions (`transform` and `opacity` only), design tokens, and A4 print/PDF documents. HTML slide decks inherit `sardine-design` tokens by default unless a custom brand is specified.

## 2. Intake & Per-Film Dials (One Round Max)

Before writing code or calling a render tool, lock the missing dials in at most one concise round:
1. **Surface:** Rendered video (MP4/WebM/GIF), web/SVG/Canvas component, or single-file HTML slide deck.
2. **Format & duration:** `16:9` (`1920x1080`, 30 or 60 fps) by default. Vertical `9:16` is always a full recompose, never a center crop.
3. **Audio:** Silent, SFX-only, music + SFX, or voiceover + music + SFX.
4. **Real assets first:** Capture real product screens, logos, and brand fonts first. Never redraw a real product UI in code when a real capture is possible.

## 3. Task-to-Tool Router

Use the matching specialized tool when installed locally; otherwise fall back cleanly to the portable HTML/CSS/SVG/GSAP/Playwright/`ffmpeg` workflow and built-in references:

| Task | Primary Route | Fallback / Notes |
| :--- | :--- | :--- |
| Product demos, launch films, ads, music videos | `take-one` (default studio + review room) | `hyperframes` or standalone HTML/GSAP/Playwright/`ffmpeg` |
| Scripted real-app narrated UI walkthroughs | `argo` (Playwright + Kokoro TTS) or `explainroo` (Kokoro + Whisper synced zooms) | `take-one` with real browser captures |
| Score-first beat-synced films & point-to-edit | `huashu-motion` (ABC score + click-frame edit) | `hyperframes` or `take-one` |
| Deterministic HTML-to-video Studio, templates, or cloning | `hyperframes` (`hyperframes-cli`, `hyperframes-registry`, `media-use`, `style-sampling`, `reverse-any-video`) | Standalone timeline HTML + Playwright + `ffmpeg` |
| Reverse-engineering live web, MP4, GIF, or Lottie motion | `reanimate` (record -> rebuild -> quantitative diff loop) | Frame contact sheets + manual timing trace |
| Alive 60 fps SVG, logo, icon, or character animation | `rossark-motion` (shared clock, pivots, live faces) | Built-in `references/web-svg-animation.md` |
| Sound effects (UI hits, clicks, foley, transitions) | `earshot` (CPU-only 922-sound procedural SFX + listening check) | Web Audio / `ffmpeg` synthesis |
| Interactive 16:9 HTML slide decks & presentations | Built-in `references/presentations.md` | Single-file zero-dependency HTML/CSS/JS + print PDF |
| Directing workflow & quantitative video QA | Built-in `references/video-production.md` + `references/qa-checklist.md` | Hand off final verdict to `sardine-verify` |

## 4. Core Directing & Motion Invariants

- **Plan in numbers first:** Define every scene and beat in seconds in one timeline (`timeline.json` or beat table). Picture, sound, captions, and QA checks all read from that single clock.
- **Deterministic frames:** Every rendered frame must be a pure function of timeline time `t`. Ban `Date.now()`, unseeded `Math.random()`, and uncontrolled timers in rendered timelines.
- **Show, don't tell:** Lead with real product footage or real assets. Muted viewers must follow the story via concise on-screen lines. Never place panels or captions over a hero face.
- **Alive motion physics:** Drive each scene from one shared clock with true geometric pivots, staggered follow-through, subtle continuous idle life, and smooth key-pose flow (zero dead stops between poses).

## 5. Progressive Disclosure Reference Map

Load only the reference needed for the active deliverable:
- **Demos, launch films & explainers:** Read [references/video-production.md](references/video-production.md).
- **Web, SVG, logo & character 60 fps animation:** Read [references/web-svg-animation.md](references/web-svg-animation.md).
- **Single-file 16:9 HTML presentations:** Read [references/presentations.md](references/presentations.md).
- **Objective render, timing & audio QA:** Read [references/qa-checklist.md](references/qa-checklist.md) and hand off final proof to `sardine-verify`.

**Iron Gate:** Never ship a video, animation, or slide deck without inspecting real rendered stills or contact sheets, verifying frame 0 and transitions, and confirming audio or `prefers-reduced-motion` behavior.
