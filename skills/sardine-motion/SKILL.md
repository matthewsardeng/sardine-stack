---
name: sardine-motion
description: "Direct, animate, and verify product demos, launch films, animated README banners, SVG/character animations, and HTML slide decks using the local Remotion studio (~/.sardine-motion-studio), the approved Bright Studio 60 fps go-to style, earshot sound design and QA, and ffmpeg finishing."
license: MIT
metadata:
  version: "3.0.0"
---

# Sardine Motion

Produce crisp, human-centered 60 fps product demos and launch films using the permanent local Remotion studio at `~/.sardine-motion-studio`, matching the approved Lineproof V3 workflow, visual style, typography precision, and `earshot` audio pipeline.

## 1. Permanent Local Studio & Companion Stack

- **Studio root:** `~/.sardine-motion-studio`
- **Remotion engine:** `~/.sardine-motion-studio/engine/studio` (all `pnpm` and `remotion` commands run here; always pass `--browser-executable=/usr/bin/google-chrome-stable` on Linux and prepend `$HOME/.local/bin:$HOME/.cargo/bin:$HOME/.local/share/mise/shims` to `PATH`).
- **User style & rules (read first every run):**
  - `~/.sardine-motion-studio/1 My Style/my-style.md`
  - `~/.sardine-motion-studio/1 My Style/My Rules.md`
  - `~/.sardine-motion-studio/1 My Style/VOICE.md`
  - `~/.sardine-motion-studio/engine/kit/KIT.md` (use existing building blocks before inventing new ones)
- **Media & project folders:**
  - Built-in stock/gallery & base music/SFX: `0 What's Inside/` (`public/gallery/`, `public/sounds/`)
  - Reusable personal assets: `3 My Stuff/` (`engine/STUFF-INDEX.md`)
  - Reference study only (never embed inside videos): `2 Ideas I Like/` (`engine/library/INDEX.md`)
  - One folder per video: `4 My Videos/<yyyy-mm-dd Video Name>/` (`Material/`, `Plan.md`, `Preview Pictures/`, `Notes.md`, `<slug>.mp4`)
- **Companion skills & tools:**
  - `remotion-best-practices` (Remotion timing, sequences, spring math, rendering)
  - `remocn` / `desktop-kit` (optional prebuilt Remotion parts and Mac desktop scenes)
  - `rea-video` / `reverse-engineer-anything` (study pacing and motion of reference videos without copying copyrighted media)
  - `earshot` (`~/.agents/external-repos/earshot/.venv/bin/earshot`, `HF_HOME=~/.agents/external-repos/earshot/.cache/hf`, `EARSHOT_THREADS=3`) for generating cohesive dry SFX kits and measuring loudness, sync, and critique
  - `ffmpeg` / `ffprobe` for `bt709` `yuv420p` `+faststart` compression, contact sheets, and decoded-frame verification
- **License boundary:** Never copy Cash Kali's starter kit files or built-in backgrounds/sounds from `~/.sardine-motion-studio` into public repositories; keep them strictly in the local studio folder and commit only finished rendered videos.

## 2. Saved Go-To Style: Bright Studio Product Film

Default preset: `MY_STYLE.preset = "lineproof"` in `engine/studio/src/system/theme.ts` (for other brands, override only the accent/highlight colors in `theme.ts` while preserving the exact studio lighting, typography, and motion feel).

- **Canvas & lighting:** `1920x1080`, `60 fps` native (`BeatSequence` + `useFrame()` 30-beat-fps clock scaling). Bright sunlit wall (`StudioBg variant="studio"`), frosted `glass-panel-wide-2.jpg` on reveal scenes, pure `#FFFFFF` floating `StudioUiCard` + `ContactShadow` framing real unclipped 2x UI captures and rendered PDF pages.
- **Typography:**
  - `Plus Jakarta Sans` 800 for headlines and clean UI labels (`#0A0A0A` ink, `#4A4A4A` secondary text).
  - `Instrument Serif` italic (`1.08x`) for a single accent emphasis word per headline (`#16A34A` or active project accent).
  - `JetBrains Mono` for metrics, timestamps, and technical tokens.
- **Signature blocks (from `engine/studio/src/system/`):**
  - `Headline` (`typography.tsx`): left-to-right sequential reading order (never delay middle `*accent*` words) using `overflow: clip` and `display: flex; alignItems: baseline` so italic serif words sit flush on the sans baseline.
  - `Chat` (`blocks.tsx`): pre-reserved fixed top-down row slots (zero `return null` layout shifts), subtle sender labels, smooth typing-pill crossfades, single-line punchy copy.
  - `WordReveal` (`typography.tsx`, `look="marker"`): trailing space outside highlight span, symmetric mint `#BBF7D0` pill padding, zero `skewX` slant, generous row gap (`lineHeight: 1.44`, `marginBottom: fs * 0.16`).
  - `Checklist` + `StudioUiCard` + `ContactShadow`: progressive ticks beside real unclipped product UI.
  - `Sticker`: restrained tilted pill callouts (`accent` emerald or `card` white with accent ink) for key takeaways only.
  - `Compare`: Before/After cards (old way dims with red `x`; new way lifts with crisp accent border).
  - `Steps`: locked in place via `enterAt` with single-line labels (`width: 240`, `margin: "0 120px"`).
  - `StudioCursor` + ripple + spring modal overlay: when demonstrating a button click, measure the button's exact pixel center inside the screenshot, glide a crisp vector cursor to it, animate press scale + expanding accent ripple, and spring the modal in cleanly.
- **Camera & transitions:** Overlapping 10-beat `SceneTransition` blur-melt cross-dissolves (`opacity`, subtle `blur`, gentle `scale`), subtle `<Camera>` + `<Layer>` 2.5D parallax/push-in keeping real UI above footer captions, and dead-still holds while titles or UI are read. Never use abrupt mid-scene boolean swaps.
- **Audio signature:**
  - Calm studio bed (`music-chill.mp3`) with a gentle volume dip before the reveal beat and a `~2.2 s` outro fade-out (`afade=t=out:st=<end-2.2>:d=2.2:curve=qsin`).
  - Cohesive dry SFX kit generated via `earshot make` (e.g., `receive/cork` chat pop, `tick/wood` UI ticks, `click/trackpad` cursor click, `whoosh/airy` transition sweep, `tap/fingertip` card thump, `open/lift` felt piano brand resolve), measured with `earshot measure --json`, and placed with `CustomSfx` using each file's exact `peak_at` offset.

## 3. Mandatory 3-Stop Studio Workflow

1. **Stop 1, Plan (`Plan.md`):**
   - Create `4 My Videos/<yyyy-mm-dd Video Name>/` (`Material/`, `Preview Pictures/`).
   - Capture real 2x (`2560x1600`) UI screenshots and 200 dpi PDFs into `Material/`, then copy into `engine/studio/public/videos/<slug>/`.
   - Write a short plain-English scene list (`8` scenes, `~35-45 s`, simple words, zero `U+2014` em dashes) into `Plan.md`. Wait for user OK if not already approved.
2. **Stop 2, QC Preview Pictures & 1:1 Crops (Mandatory Before Full Render):**
   - Build scenes in `engine/studio/src/videos/<slug>/` and register in `src/Root.tsx` at `fps={60}` (`durationInFrames={BEAT_FRAMES * 2}`).
   - Run `pnpm run typecheck` inside `~/.sardine-motion-studio/engine/studio`.
   - Render key QC stills (60 fps render frame = `beatFrame * 2`): chat arrival frames (verify zero bubble drift), headline mid-entrance + settled, `WordReveal` settled, transition overlap frame, cursor click contact frame, modal open, compare win, and outro stepper frames.
   - Generate 1:1 `ffmpeg` crops of headline baseline, `WordReveal` highlighter spacing, and cursor tip contact, and inspect every image via `read_file`. Fix any drift, clipping, orphan wrap, or collision and re-verify before rendering.
3. **Stop 3, Full 60 fps Render, Audio QA & Decoded-MP4 Verification:**
   - Render master MP4, master loudness to `-14 LUFS`, apply outro fade + `-0.3 dB` true-peak headroom, verify via `earshot`, export GitHub-ready `< 10 MB` `yuv420p` `bt709` `+faststart` copy, extract a 4x3 contact sheet + decoded key frames from the final MP4, and inspect them via `read_file`.
   - Save fresh stills to `Preview Pictures/`, update `Notes.md`, and keep prior video versions backed up (`*V1.tsx`, `*V2.tsx`).

## 4. Exact Command Reference

```bash
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$HOME/.local/share/mise/shims:$PATH"
export HF_HOME="$HOME/.agents/external-repos/earshot/.cache/hf"
export EARSHOT_THREADS=3
EARSHOT="$HOME/.agents/external-repos/earshot/.venv/bin/earshot"
STUDIO="$HOME/.sardine-motion-studio/engine/studio"

# 1. Typecheck & QC still (frame = beatFrame * 2 at 60 fps)
(cd "$STUDIO" && pnpm run typecheck)
(cd "$STUDIO" && ./node_modules/.bin/remotion still <CompId> out/qc.png --frame=<N> --browser-executable=/usr/bin/google-chrome-stable --log=error)

# 2. Full 60 fps master render & loudness mastering
(cd "$STUDIO" && ./node_modules/.bin/remotion render <CompId> "../../4 My Videos/<Folder>/<slug>.mp4" --browser-executable=/usr/bin/google-chrome-stable --crf=19 --pixel-format=yuv420p --log=error)
(cd "$STUDIO" && node scripts/master.mjs "../../4 My Videos/<Folder>/<slug>.mp4")

# 3. Outro fade + true yuv420p bt709 faststart web copy (< 10 MB for GitHub)
ffmpeg -y -i "<mastered.mp4>" \
  -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -af "afade=t=out:st=<dur-2.2>:d=2.2:curve=qsin,volume=-0.3dB" -c:a aac -b:a 192k \
  -movflags +faststart "<dest.mp4>"

# 4. Audio QA (require 0 clipped samples, ~-14 to -14.6 LUFS, launch-grade)
"$EARSHOT" measure --json "<dest.mp4>"
"$EARSHOT" timeline "<dest.mp4>" --cues cues.json --detail low
"$EARSHOT" critique "<dest.mp4>" --fast

# 5. Stream probe & decoded contact sheet
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames,duration,sample_rate,channels -of default=noprint_wrappers=1 "<dest.mp4>"
ffmpeg -y -i "<dest.mp4>" -vf "fps=12/<dur>,scale=640:-1,tile=4x3:padding=8:margin=8:color=0xEEEEEE" -frames:v 1 -update 1 /tmp/contact-sheet.png
```

## 5. Non-Video Surfaces & References

- **Studio production steps:** [references/video-production.md](references/video-production.md)
- **Go-to style, framing & typography rules:** [references/taste-and-framing.md](references/taste-and-framing.md)
- **Executable render & audio QA checklist:** [references/qa-checklist.md](references/qa-checklist.md)
- **Animated README banners & 60 fps SVGs:** [references/web-svg-animation.md](references/web-svg-animation.md) + `sardine-readme`
- **Interactive 16:9 HTML slide decks:** [references/presentations.md](references/presentations.md)
- **Bundled portable helpers** (when working outside Remotion): [scripts/validate-timeline.py](scripts/validate-timeline.py) and [scripts/check-framing.mjs](scripts/check-framing.mjs)

**Iron Gate:** Never deliver a video without passing `tsc --noEmit`, inspecting full-res QC stills and 1:1 typography/cursor crops before rendering, verifying decoded frames from the final encoded MP4, and confirming measured `earshot` loudness, sync, and critique metrics.
