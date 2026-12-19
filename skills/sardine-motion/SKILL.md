---
name: sardine-motion
description: "Direct, animate, and verify product demos, launch films, animated README banners, SVG/character animations, and HTML slide decks with editorial taste, a hybrid HyperFrames/FFmpeg pipeline, zero-cutoff framing, and executable visual/audio QA."
license: MIT
metadata:
  version: "2.2.0"
---

# Sardine Motion

Direct, animate, and verify product demos, launch films, animated README banners, web/SVG motion graphics, and 16:9 HTML slide decks with editorial restraint, deterministic timing, zero-cutoff framing, and executable QA.

## 1. Scope, Creative Exemption & Boundaries

- **Creative & Motion Craft Exemption:** Governed by `sardine-mode`'s Creative & Motion Craft Exemption. Cut visual clutter and AI slop, never artistic craft or studio tooling (`@fontsource`, GSAP, HyperFrames, `ffmpeg`, `real-sound`, `earshot`).
- **Boundary with `sardine-design`:** Standard app UI micro-interactions (`transform`/`opacity` only), app tokens, and A4 print PDFs stay in `sardine-design`. Film lighting, color grading curves, and rendered video belong here. HTML slide decks inherit `sardine-design` tokens unless a custom brand is specified.
- **Boundary with `sardine-readme`:** Animated or editorial README banners pair this skill with `sardine-readme`'s `references/banner-craft.md`.

## 2. Intake Dials (One Round Max)

Lock missing dials in at most one concise round before coding or rendering:
1. **Surface:** Rendered video (MP4/WebM/GIF), animated README SVG banner, web/SVG/Canvas component, or 16:9 HTML slide deck.
2. **Aesthetic Direction** (adapted to the active project's real tokens; details in [references/taste-and-framing.md](references/taste-and-framing.md)): *Editorial Cinema* (default), *Studio Product Film*, *Narrative / Brand Story Film*, or *Reference-Driven Custom*.
3. **Format & duration:** `16:9` (`1920x1080`, 60 fps) default; vertical `9:16` is always a full recompose.
4. **Audio tier:** Silent, SFX-only, real music + SFX, or voiceover + music + SFX.
5. **Real assets first:** Capture real product UI, exact brand marks, and local fonts (`@fontsource/*`) first.

## 3. Tool Orchestration & Router

**Ownership seam (`take-one` vs `hyperframes`):**
- Let **`take-one` lead** when producing a story-driven brand/launch film that needs creative strategy, script/voiceover, generated cinema plates, and a local review room.
- Let **`hyperframes` + GSAP lead** when building deterministic HTML/CSS/SVG/real-UI motion graphics, product showcases, typographic edits, and pixel-accurate camera/transition choreography.
- **Combine them cleanly:** `take-one` owns treatment, cinema plates, and review room; `hyperframes` + GSAP owns deterministic UI/editorial scenes; `ffmpeg` handles grading, muxing, and GitHub compression; `real-sound` + `earshot` owns licensed music, foley, and audio QA.

| Task | Primary Route | Portable Fallback |
| :--- | :--- | :--- |
| Flagship demos & launch films | Editorial HTML/CSS/GSAP + `hyperframes` + `ffmpeg` + `take-one` | Standalone timeline HTML + GSAP + CDP + `ffmpeg` |
| Reference motion cloning | `reanimate` / `reverse-any-video` | `ffmpeg` contact sheets + measured timing trace |
| Real music, foley & audio QA | `real-sound` + `earshot` | Licensed local audio + `ffmpeg` `ebur128` |
| Animated README banners & 60 fps SVGs | [references/web-svg-animation.md](references/web-svg-animation.md) + `sardine-readme` | Pure CSS `@keyframes` SVG + `prefers-reduced-motion` |
| Interactive 16:9 HTML slide decks | [references/presentations.md](references/presentations.md) | Single-file HTML/CSS/JS + print PDF |

## 4. Core Invariants (Single Source of Truth in References)

1. **Deterministic single clock:** Every frame is a pure function `f(t)` of `timeline.json` with local fonts and seeded grain (zero `Date.now()` or unseeded `Math.random()`).
2. **Zero-cutoff real UI & anti-clutter:** Show real unclipped captures with automated framing checks and zero decorative pills, eyebrow tags, 4-card telemetry grids, tilted 3D flat UI, or `U+2014` em dashes ([references/taste-and-framing.md](references/taste-and-framing.md)).
3. **Motion physics split:** Landed editorial titles and product UI stay **dead still** while read (`>= 0.5s + 0.3s/word`); continuous subtle idle life belongs strictly to organic SVG illustrations, mascots, and icons.
4. **Gate 2 Look Proof before 60 fps render:** Pause on full-resolution stills plus passing `scripts/check-framing.mjs` before encoding full video.
5. **Fresh-eyes decoded-MP4 & real-audio QA:** Verify decoded final-MP4 frames and real licensed audio before delivery ([references/qa-checklist.md](references/qa-checklist.md)).

## 5. Reference & Script Map

Load only what the active deliverable needs:
- **Taste, anti-clutter, capture/framing & hybrid craft:** [references/taste-and-framing.md](references/taste-and-framing.md)
- **8-phase pipeline & `timeline.json` schema:** [references/video-production.md](references/video-production.md)
- **60 fps organic SVG, logo & `reanimate` craft:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
- **Executable render, framing & audio QA:** [references/qa-checklist.md](references/qa-checklist.md) (hand off verdict to `sardine-verify`)
- **Bundled scripts** (run from this skill's installed directory `<sardine-motion-dir>/scripts/`): [scripts/validate-timeline.py](scripts/validate-timeline.py) and [scripts/check-framing.mjs](scripts/check-framing.mjs) (`--serve <project-dir>` for multi-scene HyperFrames compositions)

**Iron Gate:** Never ship a video, animated banner, or slide deck without running the applicable script/QA gates, inspecting real rendered stills or decoded MP4 frames, and verifying real audio or `prefers-reduced-motion`.
