---
name: sardine-motion
description: "60 fps Cream Studio Bespoke (v9.2) HyperFrames demos: product-native kinetic choreography, upbeat drop-aligned music + tactile Foley, SVG motion, decks, FFmpeg QA."
license: MIT
metadata:
  version: "9.2.0"
---

# Sardine Motion (v9.2.0 · `cream-sardine-bespoke`)

Build bold, clutter-free 60 fps product demos in **HyperFrames (pure DOM + SVG + core `gsap.min.js`)** sharing the **Cream Studio design language** (`#F5F4EE`, `Montserrat` + `JetBrains Mono`, tactile Foley, upbeat drop-aligned music) with **unique, product-native choreography per project**.

## 1. Anti-Template Mandate (Style Consistency, Never Layout Cloning)

Never reuse another product's opening hook, scene order, or transition cadence.
- **Ban chat-hook defaults:** Fake 2-bubble chat threads belong strictly to message/document-review tools (e.g., Obelus), never icon libraries, CLIs, dev stacks, or graphics engines.
- **Product-native metaphor:** Derive opening hook and mechanic from what the product *is*: icon/design system (SVG blueprint draw, orbital burst, wave-ripple wall, optical loupe); engineering/agent stack (code-slop purge, SVG bezier signal router, parallel lanes, terminal fan-out); doc/diff utility (message friction hook, scan beam, curtain wipe, A4 report + SHA-256 stamp).
- **Continuous motion density:** Prefer spatial match-cuts, zooming reveals, orbital bursts, grid wave staggers, parallax ribbons, and `stroke-dashoffset` signal trails over fading slide-deck cards or long frozen holds. Keep text comfortably readable.

## 2. Visual, Palette & Highlight Contract (`cream-sardine-bespoke`)

- **Engine & determinism:** GPU DOM + SVG + core `gsap.min.js` (`window.__timelines["main"] = tl` synchronously, `media.autoProxy: false`, local `gsap.min.js` + `@fontsource` `.woff2`). Init hidden/transform states via immediate `gsap.set(...)` outside the timeline (`0` lint warnings). Pre-mount variants; never mutate `innerHTML` in scrubbed callbacks. No Remotion, `<canvas>` redraws, or Club plugins.
- **Canvas & surfaces:** `#F5F4EE` ground with top-right accent glow (`rgba(accent, 0.11-0.15)`) and faint bottom-left glow (`rgba(242, 194, 0, 0.05)`); zero dark polarity flips. `0deg` `#FFFFFF` cards (`1.5px solid #E3DFD4`). Optional **static Liquid Glass** (`backdrop-filter: blur(20-24px) saturate(180%)`, never animated). `#141518`/`#1A1B1F` (`#282A31` border) strictly inside dark bezels, CLIs, or diffs (no macOS dots).
- **Palette, type & plain copy:** Charcoal ink (`#1F1E1D` / `#6E6C66`), **ONE swappable brand accent** (+ one soft tint), and muted red `#D94247` strictly for faults/strikethroughs. **`Montserrat`** (`500-900`, no serif/italic swaps) for display/body; **`JetBrains Mono`** (`500`, `700`) strictly for code, CLI, URLs, filenames, hashes, and metrics. Plain everyday English only (cut jargon like `"OOXML"`, `"pipeline"`, `"dB floor"`, `"keyframes"`).
- **Highlight discipline:** Emphasize scene-headline keywords with **plain accent ink** or a **soft behind-text sweep** (`.hl-wrap` / `.hl-em` animating `scaleX: 0 -> 1` in `rgba(accent, 0.18-0.24)`). Reserve bottom underlines (`.ul-em`) strictly for rare/outro tagline emphasis.
- **Icons (Pebblicons default):** Pull UI/device/brand icons via `npx pebblicons add <names> --variant <line|solid|two-tone|colour|hybrid|bulk> --format svg` for consistent stroke weight and geometry.
- **Strict cleanliness:** Centered `1600px` grid (`left: 160px` on `1920x1080`). Zero colored `border-top`/`border-left`/side accent stripes, decorative eyebrows, slide counters (`01/05`), pills/badges, circular status/bullet dots, icon halos/ripples, or `U+2014` em dashes.

## 3. Kinetic Craft & 5-to-7 Act Arc

- **Smooth tweens:** Use `0.18-0.38 s` GSAP tweens (`backgroundColor`, `color`, `x`, `y`, `scale`, `rotation`, `opacity`, `strokeDashoffset`), never 1-frame `className` flashes. Easing: `power3.out`/`expo.out` glides, `back.out(1.4-1.7)` pops/stamps, `power3.inOut` camera moves. Zero per-frame `filter: blur()` tweens, `clip-path` wipes, or strobes.
- **Arc (scale freely to music drop at ~`3.2-3.8 s`):** (1) Unique cold-open kinetic hook -> (2) drop-aligned reveal -> (3) 2-3 escalating hero acts -> (4) proof/culmination (`100%` sweep, crisp tilted stamp) -> (5) living finale (centered lockup + ambient motion through final frame).

## 4. Audio Profiles (`upbeat_tactile_sfx` Default)

- **Default (`upbeat_tactile_sfx`):** New ear-audited track per project (`~/.cache/sardine-motion/music/`, log in `audio/CREDITS.md`); upbeat without feeling hectic.
  - **Mix (~30% music / ~70% Foley):** Drop-align (`t_drop - t_reveal`), bed at **`-24.0` to `-26.5 LUFS`** (`highpass=55`, `lowpass=4800-5000`, `-2.5 dB` pocket at `2.4 kHz`, micro-ducking on hits, `2.6-3.0 s` cosine outro fade).
  - **Foley:** `3-6` auditioned real-Foley voices rolled off at `4.2-4.8 kHz`, zero whooshes, zero stacked layers, zero cartoon pops, identical voice per repeated action, synced directly to kinetic hits.
  - **Master limiter:** `aresample=192000,alimiter=limit=-2.0dB:attack=2:release=45:level=disabled,aresample=48000` -> `<= -2.0 dBTP`, `0` clipped samples, `0.00 dB` mono collapse loss.
- **Alternatives:** `minimal_blocky_creamy_sfx` (`-28.5 LUFS` bed + softer `4.0 kHz` SFX) or `vo_free_minimal` (dry Foley only, zero music).

## 5. Build, Encode & 5-Point QA

```bash
./node_modules/.bin/hyperframes lint
./node_modules/.bin/hyperframes render --fps 60 --quality high --output renders/master-raw.mp4
ffmpeg -y -i renders/master-raw.mp4 -i assets/master.wav -map 0:v -map 1:a \
  -vf "scale=in_range=tv:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -x264-params "colorprim=bt709:transfer=bt709:colormatrix=bt709" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart renders/final-1080p60.mp4
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,color_range,color_space,color_primaries,color_transfer,sample_rate,channels -show_entries format=duration,size -of default=noprint_wrappers=1 renders/final-1080p60.mp4
"$EARSHOT" measure renders/final-1080p60.mp4 --json
# Set OM_CLI to your open_mograph_cli.py path
"$EARSHOT_PY" "$OM_CLI" benchmark renders/final-1080p60.mp4
ffmpeg -y -i renders/final-1080p60.mp4 -vf "fps=12/<dur>,scale=640:360,tile=4x3" -frames:v 1 qa/contact-sheet.png
```

Bump `_v02`/`_v03` (never overwrite prior takes) and verify: (1) `0` lint errors/warnings, `1920x1080`, `60/1` fps, `yuv420p`, `color_range=tv`, `bt709`, `< 10 MB`, `+faststart`; (2) `0` clipped samples, `<= -2.0 dBTP`, `0.00 dB` mono collapse loss; (3) `Black flashes: 0`, `Edge bleeds: 0`; (4) strict 3-tone palette, soft `.hl-em` sweeps, zero slicing/eyebrows/pills/counters/traffic lights/status dots/ripples/em dashes; (5) watch & listen to final MP4 + `qa/contact-sheet.png` via `read_file`.

## 6. On-Demand References

- **Bespoke kinetic blocks & Liquid Glass CSS:** [references/cream-shot-patterns.md](references/cream-shot-patterns.md)
- **Preset token contract JSON:** [references/cream-sardine-preset.json](references/cream-sardine-preset.json)
- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
