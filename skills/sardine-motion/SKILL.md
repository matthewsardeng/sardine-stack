---
name: sardine-motion
description: "60 fps HyperFrames product demos (DOM, SVG, core GSAP), animated banners, SVG motion, HTML decks, continuous audio, and FFmpeg QA."
license: MIT
metadata:
  version: "8.1.0"
---

# Sardine Motion (v8.1.0)

Build calm, smooth, clutter-free 60 fps product demos in **HyperFrames (pure DOM + SVG + core `gsap.min.js`)** using one unified palette, plain everyday English, real continuous music, sparse UI Foley, and FFmpeg.

## 1. Non-Negotiable Core Rules

- **Engine:** Pure GPU-composited **DOM + SVG + core `gsap.min.js`**. Register `window.__timelines["main"] = tl` synchronously. No Remotion, no `video-use`, no `<canvas>` redraws, no GSAP Club plugins.
- **Smooth transitions only:** Keep each video on one cohesive home canvas (Sunlit Porcelain, Warm Paper, or Matte Obsidian) with overlapping `0.30-0.38 s` GPU `transform` + `opacity` glides. **No full-screen `clip-path` curtains, no per-frame animated `filter: blur()`, and no harsh black/white/red strobe cuts.**
- **Unified 3-tone palette:** Lock **Light Studio + Obsidian + ONE Brand Accent** (plus neutral grays and one soft tint of that accent). Never add random secondary colors (no stray green, blue, purple, amber, or pink).
- **Single-font plain English:** Use **`Plus Jakarta Sans` 800** (`-0.04em`) for every headline and highlighted word. Highlight strictly by accent color, soft accent tint, or clean accent underline (zero serif/italic swaps). Use plain everyday words only; ban jargon like `"hiss"`, `"dB floor"`, `"keyframes"`, `"pipeline"`. Reserve `JetBrains Mono` only for URLs or code inside app windows.
- **Zero clutter & zero bloat:** No decorative badges, pills, eyebrow tags (`CURSOR ENGINE · 60 FPS`, `100% LOCAL`), slide counters (`01/05`), corner reticles, telemetry chips, or boxed URL pills. Every element must earn its space.
- **Zero app-icon ripples:** Introduce icons with a quiet `scale 0.94 -> 1.0` + `opacity` lockup. Never draw expanding rings, halos, or pulses around app icons.
- **Zero `U+2014` em dashes** anywhere in copy, notes, or scripts. Verify all platforms, license, and repo URL against the real repository.

## 2. Creative Variation Axes (No Two Demos Look Identical)

Keep Section 1 invariants locked, then pick fresh combinations matched to each product so demos never clone one template:

- **Home canvas & mood (pick 1):** Sunlit Porcelain (`#FFFFFF` to `#F5F5F3`), Warm Archival Paper (`#F7F5F0`), or Matte Obsidian Darkroom (`#0B0B0E`), paired with the product's single real brand accent.
- **Opening hook (vary per product):** Relatable UI friction preview (cross-fade to a *static* pre-blurred duplicate layer when showing blur, never tweening `filter: blur()`), short 2-3 bubble conversation, bold single-sentence problem statement, or direct product-in-action cold open.
- **Proof layouts (mix 2-4 to fit real features, never copy-paste one sequence):** Grounded full-width app window, split 2-column verb + interactive card (headline untouched by inner zoom, cursor locked via `getPointAtLength()`), localized before/after slider, click-to-zoom focus view, simple toggle or state swap, bold tilted impact stamp, or calm 2-card comparison.
- **Emphasis, pacing & outro variety:** Rotate single-font emphasis (accent color, symmetric soft-tint sweep, or descender-clear underline), vary pacing (`18-24 s` tight launch cut vs `30-40 s` walkthrough), and vary the quiet non-rippled outro (centered lockup, hairline 3-step strip, or split mark + one plain metadata line).

## 3. Smooth Real Audio (Never Stitch Tiny Notes)

- **Use one real continuous music track matched to the product mood** (calm studio bed, warm acoustic bed, or upbeat continuous track, such as a user-provided track or licensed studio bed extended cleanly with a 120 ms equal-power crossfade on a bar boundary, a gentle dip before the brand reveal, and a `2.0-2.5 s` outro fade-out). Never commit third-party starter-kit `.mp3` files into public repos.
- **Layer only 5-8 dry `earshot` UI Foley SFX** (`click/trackpad`, `toggle/rocker_on`, `whoosh/airy`, `tap/fingertip`, `stamp/press`, `open/lift`, `camera/shutter`) on the moments that matter. **Never stitch dozens of one-shot synth/drum notes into a choppy fake song.**
- Master to **`-14.2 LUFS` / `<= -1.0 dBTP` (`0` clipped samples)** via 2-pass FFmpeg `loudnorm` -> `assets/master.wav`, then map single-pass AAC stereo `48 kHz` into the final MP4.

## 4. Build, Encode & 5-Point QA

```bash
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$HOME/.local/share/mise/shims:$PATH"
export HF_HOME="$HOME/.agents/external-repos/earshot/.cache/hf"
export EARSHOT_THREADS=3
EARSHOT="${EARSHOT_BIN:-$HOME/.agents/external-repos/earshot/.venv/bin/earshot}"
EARSHOT_PY="${EARSHOT_PY:-$HOME/.agents/external-repos/earshot/.venv/bin/python}"
OM_CLI="${OPEN_MOGRAPH_CLI:-$HOME/.gemini/config/skills/open-mograph/scripts/open_mograph_cli.py}"

./node_modules/.bin/hyperframes lint
./node_modules/.bin/hyperframes render --fps 60 --quality high --output out/master.mp4

ffmpeg -y -i out/master.mp4 -i assets/master.wav \
  -map 0:v -map 1:a \
  -vf "scale=in_range=tv:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -x264-params "colorprim=bt709:transfer=bt709:colormatrix=bt709" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart \
  out/final-1080p60.mp4

ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,color_range,color_space,color_primaries,color_transfer,sample_rate,channels -show_entries format=duration,size -of default=noprint_wrappers=1 out/final-1080p60.mp4
"$EARSHOT" measure out/final-1080p60.mp4 --json
"$EARSHOT" critique out/final-1080p60.mp4
"$EARSHOT_PY" "$OM_CLI" benchmark out/final-1080p60.mp4
ffmpeg -y -i out/final-1080p60.mp4 -vf "fps=12/<dur>,scale=640:360,tile=4x3" -frames:v 1 out/contact-sheet.png
```

Verify before delivery:
1. `hyperframes lint` `0` errors; `1920x1080`, `60/1` fps, `yuv420p`, `color_range=tv`, full `bt709`, `< 10 MB`, `+faststart`.
2. `0` clipped samples, `-14.0` to `-14.8 LUFS`, `<= -1.0 dBTP`, `earshot critique` `launch-grade` (`0` critical, `0` major). Never replace a smooth continuous studio track with choppy stitched stems just to chase `p_real`.
3. `open-mograph` `Black flashes: 0`, `Edge bleeds: 0` (calm readable holds are intentional; never add artificial jitter).
4. Zero stray non-palette hexes, zero serif/italic swaps, zero badges/pills/eyebrows/counters, zero icon ripples, zero jargon, zero em dashes.
5. Inspect decoded `out/contact-sheet.png` and key beat frames via `read_file`.

## 5. Other Formats

- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md)
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
