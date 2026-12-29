---
name: sardine-motion
description: "60 fps Cream Studio + Obelus Hybrid (cream-sardine-hybrid v9.1) product demos in HyperFrames (DOM, SVG, core GSAP), upbeat drop-aligned music + tactile Foley, animated banners, SVG motion, HTML decks, and FFmpeg QA."
license: MIT
metadata:
  version: "9.1.0"
---

# Sardine Motion (v9.1.0 · `cream-sardine-hybrid`)

Build lively, calm, clutter-free 60 fps product demos in **HyperFrames (pure DOM + SVG + core `gsap.min.js`)** combining the **Cream Studio surface** (`#F5F4EE`, `Montserrat` + `JetBrains Mono`, tactile Foley) with **v8.1 Obelus choreography** (human friction hook, split live scan + animated cursor, dark-bezel gutter-aligned curtain wipe, animated rocker toggle or CLI, proof report with progress bar + stamp, and a quiet 3-step hairline outro).

## 1. Visual, Palette & Highlight Contract (`cream-sardine-hybrid`)

- **Engine & determinism:** Pure GPU-composited **DOM + SVG + core `gsap.min.js`** (`window.__timelines["main"] = tl` synchronously, `media.autoProxy: false`, local bundled `gsap.min.js` + `@fontsource` `.woff2`). Set initial hidden/transform states via immediate `gsap.set(...)` outside the timeline so frame 0 is exact with `0` lint warnings. Pre-mount dynamic variant layers; never mutate `innerHTML` inside scrubbed callbacks. No Remotion, no `<canvas>` redraws, no GSAP Club plugins.
- **Canvas & surfaces:** Unified warm cream `#F5F4EE` with soft top-right accent glow (`rgba(accent, 0.11-0.15)`) and optional faint warm bottom-left counterbalance (`rgba(242, 194, 0, 0.05)`); zero full-screen dark polarity flips. Straight `0deg` elevated `#FFFFFF` cards (`1.5px solid #E3DFD4`). Optional **static Liquid Glass overlays** (`backdrop-filter: blur(20-24px) saturate(180%)` + crisp specular rim; never animate blur). Use `#141518` / `#1A1B1F` (`#282A31` border) strictly inside dark bezels, CLI, or dark-preview windows with zero macOS traffic lights.
- **Strict 3-tone palette & plain English:** Charcoal ink (`#1F1E1D` / `#6E6C66`), **ONE swappable brand accent** per product (+ one soft tint of that accent), and muted red `#D94247` strictly for faults/strikethroughs. Never sprinkle stray secondary colors (no random amber/blue/purple walls). Single display/body font **`Montserrat`** (`500-900`, zero serif/italic swaps). Use **`JetBrains Mono`** (`500`, `700`) strictly for code, CLI, URLs, filenames, hashes, and tabular metrics. Write plain everyday words only; cut jargon like `"OOXML"`, `"pipeline"`, `"dB floor"`, `"keyframes"`.
- **Highlight discipline (NO underline spam):**
  - On scene headlines, emphasize keywords using **plain accent ink** OR a **soft behind-text highlight sweep** (`.hl-wrap` with `isolation: isolate; z-index: 1` and `.hl-em` at `z-index: -1` animating `scaleX: 0 -> 1` in `rgba(accent, 0.18-0.24)`).
  - **Reserve bottom underlines (`.ul-em`) strictly for rare/outro tagline emphasis.** Never underline every scene headline.
- **Icons (Pebblicons default):** Pull UI, device, and brand icons from **Pebblicons** (`/home/matt/Documents/Work/Pebblicons`, `node bin/pebblicons.mjs add <names> --variant <line|solid|two-tone|colour|hybrid|bulk> --format svg`) whenever icons are needed in motion shots, banners, or HTML decks so stroke weight and rounded geometry stay consistent across scenes.
- **Strict cleanliness:** Shared `1600px` centered grid (`left: 160px` on `1920x1080`), zero decorative eyebrows, zero slide counters (`01/05`), zero decorative pills/badges, zero circular status/bullet dots, zero icon halos/ripples, zero `U+2014` em dashes.

## 2. Living 7-Beat Choreography & Creative Variation Axes

Avoid static multi-card "pitch slides". Build **one focal stage per beat** with real choreographed micro-interactions and vary hooks/layouts across products:

1. **Hook (`0.00-3.50 s`):** 2-bubble relatable human friction thread (or bold friction headline + red strike, or cold-open product action).
2. **Hero Reveal (`3.50-6.80 s`, music drop lands here):** Centered elevated white card (or split hero), quiet icon (`scale 0.94 -> 1.0` + `opacity`, zero ripple), `.hl-em` behind-text sweep on one short phrase.
3. **Live Split Inspector / Style Showcase:** Split 2-column layout with stationary left headline + right interactive card: animated scan beam sweeping rows, pre-mounted variant crossfade, and curved SVG cursor (`getPointAtLength()`) gliding to click the target item with tactile `scale` press bounce.
4. **Dark-Bezel Curtain Wipe (`translateX` counter-translate):** `#141518` bezel framing a **strict 2-column tabular sheet** (labels left, values right) so the accent divider sweeps smoothly and rests cleanly in the **open center gutter** without ever slicing prose text in half. Never use `clip-path` curtains.
5. **Calm 2-Card Proof / CLI:** Left real table swap, light/dark stress tester, or `#141518` terminal typing; Right animated rocker toggle flipping ON + bouncing `0` privacy/dep counters.
6. **Proof Report / Dossier / Metrics:** Centered white report or 4-column hairline summary with staggered rows, filling accent progress bar (`0% -> 100%`), and bold tilted impact stamp (`scale 1.38 -> 1.0`, `back.out(1.5)`).
7. **Quiet 3-Step Hairline Outro:** Sliding accent bar across 3 short verbs (`Compare / Spot Edits / Export`), centered lockup, single `.ul-em` outro underline, unboxed `JetBrains Mono` repo URL, and gentle living breath (`scale 1.0 -> 1.02`) through the exact end frame.

- **Smooth tweens only (NO abrupt snaps):** Animate state changes with smooth `0.20-0.36 s` GSAP property tweens (`backgroundColor`, `color`, `x`, `y`, `scale`, `opacity`), never 1-frame `className` flashes on big cards. Overlapping `0.28-0.36 s` `power2.in`/`power3.in` out -> `power3.out`/`expo.out` in glides. Zero per-frame `filter: blur()` tweens, zero `clip-path` wipes, zero strobes.

## 3. Audio Profiles (`upbeat_tactile_sfx` Default)

- **Default (`upbeat_tactile_sfx`):** Source a **new, distinct, ear-audited track** per project (cache outside git in `~/.cache/sardine-motion/music/`, log attribution in `audio/CREDITS.md`). Aim for **upbeat and energetic without being hectic** (melodic electronic, funky guitar, bouncy jazzy groove, chill-pop).
  - **Mix (~30% lively music / ~70% crisp tactile Foley):** Drop-align (`t_drop - t_reveal`), bed at **`-24.0` to `-26.5 LUFS`** (`highpass=55`, `lowpass=4800`, `-2.5 dB` pocket at `2.4 kHz`, gentle micro-ducking on hits, `2.6-3.0 s` cosine outro fade).
  - **Micro-synced Foley:** `3-5` auditioned real-Foley voices (`tick/fs528561.ogg`, `mouse_click_1113.mp3`, `toggle_rocker_on.wav`, `typing_1392.mp3`, `stamp_press.wav`, `thump_soft.wav`), rolled off at `4.2-4.8 kHz`, zero whooshes, zero stacked layers, zero cartoon pops/drips, identical voice per repeated action. Sync every cue to a real visual action (scan-row hit, cursor click, toggle flip, stamp land).
  - **Safety master:** `aresample=192000,alimiter=limit=-2.0dB:attack=2:release=45:level=disabled,aresample=48000` -> `<= -2.0 dBTP`, `0` clipped samples, `0.00 dB` mono collapse loss.
- **Optional alternatives:** `minimal_blocky_creamy_sfx` (quieter `-28.5 LUFS` bed + softer 4.0 kHz SFX) or `vo_free_minimal` (dry tactile Foley only, zero music).

## 4. Build, Encode & 5-Point QA

```bash
./node_modules/.bin/hyperframes lint
./node_modules/.bin/hyperframes render --fps 60 --quality high --output renders/master-raw.mp4

ffmpeg -y -i renders/master-raw.mp4 -i assets/master.wav \
  -map 0:v -map 1:a \
  -vf "scale=in_range=tv:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -x264-params "colorprim=bt709:transfer=bt709:colormatrix=bt709" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart \
  renders/final-1080p60.mp4

ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,color_range,color_space,color_primaries,color_transfer,sample_rate,channels -show_entries format=duration,size -of default=noprint_wrappers=1 renders/final-1080p60.mp4
"$EARSHOT" measure renders/final-1080p60.mp4 --json
# Default OM_CLI: $HOME/.agents/external-repos/Chrixtia__open-mograph/skills/open-mograph/scripts/open_mograph_cli.py
"$EARSHOT_PY" "$OM_CLI" benchmark renders/final-1080p60.mp4
ffmpeg -y -i renders/final-1080p60.mp4 -vf "fps=12/<dur>,scale=640:360,tile=4x3" -frames:v 1 qa/contact-sheet.png
```

Verify before delivery (bump `_v02`, `_v03`; never overwrite prior takes):
1. `hyperframes lint` `0` errors and `0` initial-state warnings; `1920x1080`, `60/1` fps, `yuv420p`, `color_range=tv`, full `bt709`, `< 10 MB`, `+faststart`.
2. `0` clipped samples, `<= -2.0 dBTP`, `0.00 dB` mono collapse loss.
3. `open-mograph` `Black flashes: 0`, `Edge bleeds: 0`.
4. Strict 3-tone palette, soft `.hl-em` sweeps (no headline underline spam), zero prose slicing inside curtain wipes, zero eyebrows/pills/counters/traffic lights/status dots/icon ripples, zero `U+2014` em dashes.
5. Watch and listen to the decoded final MP4 + `qa/contact-sheet.png` via `read_file` before delivery.

## 5. On-Demand References

- **Hybrid shot patterns & Liquid Glass CSS:** [references/cream-shot-patterns.md](references/cream-shot-patterns.md)
- **Preset token contract JSON:** [references/cream-sardine-preset.json](references/cream-sardine-preset.json)
- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
