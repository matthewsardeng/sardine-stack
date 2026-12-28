---
name: sardine-motion
description: "60 fps Cream Studio + Sardine Motion (cream-sardine-parked) product demos in HyperFrames (DOM, SVG, core GSAP), animated banners, SVG motion, HTML decks, blocky creamy Foley + drop-aligned music, and FFmpeg QA."
license: MIT
metadata:
  version: "9.0.0"
---

# Sardine Motion (v9.0.0 · `cream-sardine-parked`)

Build calm, tactile, clutter-free 60 fps product demos in **HyperFrames (pure DOM + SVG + core `gsap.min.js`)** using the parked Cream Studio + Sardine Motion preset, one swappable brand accent, plain English, distinct energy-matched music, and warm minimal real Foley.

## 1. Visual & Motion Contract (`cream-sardine-parked` Default)

- **Engine & determinism:** Pure GPU-composited **DOM + SVG + core `gsap.min.js`** (`window.__timelines["main"] = tl` synchronously, `media.autoProxy: false`, local bundled `gsap.min.js` + `@fontsource` `.woff2`). Pre-mount dynamic variant/spotlight layers; never mutate `innerHTML` inside scrubbed callbacks. No Remotion, no `<canvas>` redraws, no GSAP Club plugins.
- **Canvas & surfaces:** Unified warm cream `#F5F4EE` with soft top-right radial glow (`rgba(accent, 0.11-0.16)`); zero full-screen dark polarity flips. Straight `0deg` elevated `#FFFFFF` cards (`1.5px solid #E3DFD4`). Optional **static Liquid Glass overlays** (`backdrop-filter: blur(20-24px) saturate(180%)` + crisp specular rim; never animate blur and keep `data-motion-blur` off). Use `#1A1B1F` (`#2C2E36` border) strictly inside code/CLI/dark-preview windows with zero macOS traffic lights.
- **Palette & typography:** Charcoal ink (`#1F1E1D` / `#6E6C66`), **ONE swappable brand accent** per product (default Gold `#F2C200` / `#B38000` ink; or real product brand accent), and muted red `#D94247` strictly for faults/strikethroughs. Single display/body font **`Montserrat`** (`500-900`, zero serif/italic swaps; highlight via accent ink, soft sweep, or descender-clear underline). Use **`JetBrains Mono`** (`500`, `700`) strictly for code, CLI, URLs, and tabular metrics.
- **Strict cleanliness:** Shared `1600px` centered grid (`left: 160px` on `1920x1080`), zero decorative eyebrows, zero slide counters (`01/05`), zero decorative pills/badges, zero circular status/bullet dots, zero icon halos/ripples, zero `U+2014` em dashes.
- **Fast GPU glides only:** Overlapping `0.24-0.38 s` `transform` + `opacity` glides (`power3.in` out -> `expo.out` in). **No per-frame `filter: blur()` tweens, no `clip-path` curtains, no hard black/white/red strobes.** Introduce marks quietly (`scale 0.94 -> 1.0` + `opacity`). Hidden dashed SVG strokes use `stroke-dasharray="100 120" stroke-dashoffset="110"` and `visibility: hidden` until drawn.

## 2. Audio Profiles (`minimal_blocky_creamy_sfx` Default)

- **Default (`minimal_blocky_creamy_sfx`):** Source a **new, distinct, ear-audited track** per project (never reuse another demo's track; cache outside git in `~/.cache/sardine-motion/music/`, log attribution in `audio/CREDITS.md`). Match energy tier: *calm/utility* (chill electronic, minimalist tech, soft lo-fi), *warm/creative* (lo-fi Japanese chill, cozy acoustic-electronic, warm indie), or *upbeat/kinetic* (indie rock, dance-funk, funk-trap, sleek tech-house).
  - **Mix (~20% music / ~80% SFX):** Drop-align (`t_drop - t_reveal`), tuck bed softly (`-25.8` to `-28.5 LUFS`, `-2.5 dB` pocket at `2.4 kHz`, gentle micro-ducking, `3.0 s` cosine outro fade).
  - **Blocky & creamy Foley:** `3-6` auditioned real-Foley voices (warm `180-900 Hz` low-mid body, rolled-off `4.0-5.5 kHz` highs), zero whooshes, zero stacked layers, zero cartoon pops/drips, zero brittle metal clicks, 100% identical voice per repeated animation, silent transitions/underlines/progress bars/outros.
  - **Safety master:** `aresample=192000,alimiter=limit=-2.0dB:attack=2:release=45:level=disabled,aresample=48000` -> `<= -2.0 dBTP`, `0` clipped samples, `0.0 dB` mono collapse loss.
- **Optional alternatives:** `vo_free_minimal` (dry tactile Foley only, `-22` to `-14 dBFS` peaks, zero music) or `music_studio_foley` (legacy higher-energy `-14.2 LUFS` / `<= -1.2 dBTP` groove + studio Foley).

## 3. Build, Encode & 5-Point QA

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
1. `hyperframes lint` `0` errors / `0` SVG warnings; `1920x1080`, `60/1` fps, `yuv420p`, `color_range=tv`, full `bt709`, `< 10 MB`, `+faststart`.
2. `0` clipped samples, `<= -2.0 dBTP` (default profile), `0.0 dB` mono collapse loss.
3. `open-mograph` `Black flashes: 0`, `Edge bleeds: 0` (calm readable holds are intentional; never add artificial jitter).
4. Strict palette, zero eyebrows/pills/counters/traffic lights/status dots/icon ripples, zero `U+2014` em dashes.
5. Watch and listen to the decoded final MP4 + `qa/contact-sheet.png` via `read_file` to verify alignment, readability, glass refraction, and audio sync.

## 4. On-Demand References

- **Cream Studio shot patterns & Liquid Glass CSS:** [references/cream-shot-patterns.md](references/cream-shot-patterns.md)
- **Preset token contract JSON:** [references/cream-sardine-preset.json](references/cream-sardine-preset.json)
- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
