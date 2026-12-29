---
name: sardine-motion
description: "60 fps Cream Studio Bespoke (cream-sardine-bespoke v9.2) product demos in HyperFrames (DOM, SVG, core GSAP), unique product-native choreography with high kinetic dynamism, upbeat drop-aligned music + tactile Foley, animated banners, SVG motion, HTML decks, and FFmpeg QA."
license: MIT
metadata:
  version: "9.2.0"
---

# Sardine Motion (v9.2.0 · `cream-sardine-bespoke`)

Build bold, ultra-dynamic, clutter-free 60 fps product demos in **HyperFrames (pure DOM + SVG + core `gsap.min.js`)** that share a cohesive **Cream Studio design language** (`#F5F4EE`, `Montserrat` + `JetBrains Mono`, tactile Foley, upbeat drop-aligned music) while giving **every product a completely bespoke, kinetic, product-native choreography**.

## 1. Anti-Template Mandate (Style Consistency, Never Layout Cloning)

**A consistent brand style does NOT mean reusing the same storyboard.** Never clone another product's opening hook, scene order, or transition cadence.

- **Ban chat-hook defaults:** A 2-bubble chat/message thread is strictly ONE option for message- or document-review products (e.g., Obelus). Never open an icon library, CLI tool, developer stack, or graphics engine with fake chat bubbles.
- **Invent a product-native visual metaphor:** Before writing HTML, pick an opening hook and signature mechanic derived from what the product actually *is*:
  - Icon/design system -> Live `24x24` SVG blueprint genesis, radial orbital bursts, counter-scrolling parallax ribbons, diagonal wave-ripple style walls, optical loupe magnifier.
  - Engineering/agent stack -> Live code-slop scanner purge, animated SVG bezier signal-router node graph (`stroke-dashoffset` pulses), parallel pre-commit pipeline lanes, terminal-to-harness fan-out bus.
  - Document/diff utility -> Human message friction hook, row-by-row scan beam, gutter-aligned dark-bezel curtain wipe, printable A4 report + SHA-256 stamp.
- **High continuous motion density (zero slide-deck fade-outs):** Prefer **spatial match-cuts**, zooming/expanding reveals, orbital bursts, wave staggers (`stagger: { grid, from }`), continuous parallax ribbons, live SVG `stroke-dashoffset` signal trails, and spring micro-life over static cards that fade out and fade in. Avoid multi-second frozen dead-stop holds while keeping text comfortably readable.

## 2. Visual, Palette & Highlight Contract (`cream-sardine-bespoke`)

- **Engine & determinism:** Pure GPU-composited **DOM + SVG + core `gsap.min.js`** (`window.__timelines["main"] = tl` synchronously, `media.autoProxy: false`, local bundled `gsap.min.js` + `@fontsource` `.woff2`). Set initial hidden/transform states via immediate `gsap.set(...)` outside the timeline so frame 0 is exact with `0` lint warnings. Pre-mount dynamic variant layers; never mutate `innerHTML` inside scrubbed callbacks. No Remotion, no `<canvas>` redraws, no GSAP Club plugins.
- **Canvas & surfaces:** Unified warm cream `#F5F4EE` with soft top-right accent glow (`rgba(accent, 0.11-0.15)`) and optional faint warm bottom-left counterbalance (`rgba(242, 194, 0, 0.05)`); zero full-screen dark polarity flips. Straight `0deg` elevated `#FFFFFF` cards (`1.5px solid #E3DFD4`). Optional **static Liquid Glass overlays** (`backdrop-filter: blur(20-24px) saturate(180%)` + crisp specular rim; never animate blur). Use `#141518` / `#1A1B1F` (`#282A31` border) strictly inside dark bezels, CLI, diff editors, or dark-preview windows with zero macOS traffic lights.
- **Strict 3-tone palette & plain English:** Charcoal ink (`#1F1E1D` / `#6E6C66`), **ONE swappable brand accent** per product (+ one soft tint of that accent), and muted red `#D94247` strictly for faults/strikethroughs. Never sprinkle stray secondary colors (no random amber/blue/purple walls). Single display/body font **`Montserrat`** (`500-900`, zero serif/italic swaps). Use **`JetBrains Mono`** (`500`, `700`) strictly for code, CLI, URLs, filenames, hashes, and tabular metrics. Write plain everyday words only; cut jargon like `"OOXML"`, `"pipeline"`, `"dB floor"`, `"keyframes"`.
- **Highlight discipline (NO underline spam):**
  - On scene headlines, emphasize keywords using **plain accent ink** OR a **soft behind-text highlight sweep** (`.hl-wrap` with `isolation: isolate; z-index: 1` and `.hl-em` at `z-index: -1` animating `scaleX: 0 -> 1` in `rgba(accent, 0.18-0.24)`).
  - **Reserve bottom underlines (`.ul-em`) strictly for rare/outro tagline emphasis.** Never underline every scene headline.
- **Icons (Pebblicons default):** Pull UI, device, and brand icons from **Pebblicons** (`/home/matt/Documents/Work/Pebblicons`, `node bin/pebblicons.mjs add <names> --variant <line|solid|two-tone|colour|hybrid|bulk> --format svg`) whenever icons are needed in motion shots, banners, or HTML decks so stroke weight and rounded geometry stay consistent across scenes.
- **Strict cleanliness:** Shared `1600px` centered grid (`left: 160px` on `1920x1080`), zero colored `border-top`/`border-left`/side accent stripes on cards, panels, or callouts (use uniform neutral hairlines or whitespace instead), zero decorative eyebrows, zero slide counters (`01/05`), zero decorative pills/badges, zero circular status/bullet dots, zero icon halos/ripples, zero `U+2014` em dashes.

## 3. Kinetic Craft & Motion Rules

- **Smooth tweens & elastic tactility:** Animate state changes with smooth `0.18-0.38 s` GSAP property tweens (`backgroundColor`, `color`, `x`, `y`, `scale`, `rotation`, `opacity`, `strokeDashoffset`), never 1-frame `className` flashes on big cards. Use `power3.out`/`expo.out` glides, `back.out(1.4-1.7)` spring pops on reveals/stamps, and `power3.inOut` spatial camera moves. Zero per-frame `filter: blur()` tweens, zero `clip-path` wipes, zero strobes.
- **Bespoke 5-to-7 act arc:** Scale act count and durations freely to match the music drop (`3.2-3.8 s` typical drop landing) and story:
  1. **Cold-open kinetic hook** (unique per product: SVG vector draw, live code purge, physical metaphor, or human thread only when message-native).
  2. **Drop reveal** (orbital burst, stack assembly, zooming card expansion, or parallax launch aligned strictly to the music drop).
  3. **2 to 3 escalating kinetic hero acts** (wave-ripple morph grids, optical loupes, live SVG node routers, gutter-aligned dual-theme curtains, parallel lane runners, CLI-to-artifact fan-outs).
  4. **Proof / culmination** (staggered telemetry, progress sweep to `100%`, crisp tilted impact stamp).
  5. **Living finale** (quiet centered lockup + product-native ambient motion such as orbiting marks, hairline step bar, or subtle breathing scale `1.0 -> 1.02` through the exact final frame).

## 4. Audio Profiles (`upbeat_tactile_sfx` Default)

- **Default (`upbeat_tactile_sfx`):** Source a **new, distinct, ear-audited track** per project (cache outside git in `~/.cache/sardine-motion/music/`, log attribution in `audio/CREDITS.md`). Aim for **upbeat and energetic without being hectic** (melodic electronic, funky guitar, bouncy jazzy groove, chill-pop).
  - **Mix (~30% lively music / ~70% crisp tactile Foley):** Drop-align (`t_drop - t_reveal`), bed at **`-24.0` to `-26.5 LUFS`** (`highpass=55`, `lowpass=4800-5000`, `-2.5 dB` pocket at `2.4 kHz`, gentle micro-ducking on hits, `2.6-3.0 s` cosine outro fade).
  - **Micro-synced Foley:** `3-6` auditioned real-Foley voices (`tick/fs528561.ogg`, `mouse_click_1113.mp3`, `toggle_rocker_on.wav`, `typing_1392.mp3`, `stamp_press.wav`, `thump_soft.wav`), rolled off at `4.2-4.8 kHz`, zero whooshes, zero stacked layers, zero cartoon pops/drips, identical voice per repeated action. Sync every cue directly to a real kinetic hit (grid lock, ripple click, signal pulse arrival, lane pass, stamp land).
  - **Safety master:** `aresample=192000,alimiter=limit=-2.0dB:attack=2:release=45:level=disabled,aresample=48000` -> `<= -2.0 dBTP`, `0` clipped samples, `0.00 dB` mono collapse loss.
- **Optional alternatives:** `minimal_blocky_creamy_sfx` (quieter `-28.5 LUFS` bed + softer 4.0 kHz SFX) or `vo_free_minimal` (dry tactile Foley only, zero music).

## 5. Build, Encode & 5-Point QA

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
4. Strict 3-tone palette, soft `.hl-em` sweeps (no headline underline spam), zero prose/icon slicing inside curtain wipes, zero eyebrows/pills/counters/traffic lights/status dots/icon ripples, zero `U+2014` em dashes.
5. Watch and listen to the decoded final MP4 + `qa/contact-sheet.png` via `read_file` before delivery, confirming the choreography feels bespoke, alive, and distinct from sibling demos.

## 6. On-Demand References

- **Bespoke kinetic building blocks & Liquid Glass CSS:** [references/cream-shot-patterns.md](references/cream-shot-patterns.md)
- **Preset token contract JSON:** [references/cream-sardine-preset.json](references/cream-sardine-preset.json)
- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
