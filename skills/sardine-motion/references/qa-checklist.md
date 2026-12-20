# Motion, Video, Banner & Presentation QA Checklist

Executable verification gates for the `~/.sardine-motion-studio` 60 fps Remotion + `earshot` + `ffmpeg` pipeline (plus animated SVG banners and HTML decks). Hand off final evidence and verdict to `sardine-verify`.

## 1. Pre-Render Code & Typecheck Gate

```bash
(cd "$HOME/.sardine-motion-studio/engine/studio" && pnpm run typecheck)
```
Require `0` TypeScript errors before rendering stills or video.

## 2. Gate 2 QC Stills & 1:1 Crops (Before Full 60 fps Render)

Render targeted stills at 60 fps render frames (`beatFrame * 2`) with `--browser-executable=/usr/bin/google-chrome-stable`:
- `Chat`: 3 arrival frames proving bubble 1 stays pixel-locked as bubbles 2 and 3 arrive, with zero orphan wraps.
- `Headline`: mid-entrance (proving left-to-right order with zero blank middle gap) + settled + 1:1 `ffmpeg` crop confirming flush serif/sans baseline alignment.
- `WordReveal`: settled + 1:1 `ffmpeg` crop confirming symmetric pill padding, zero bleed onto spaces, and clean vertical gap between wrapped lines.
- Transitions & clicks: overlap mid-frame, cursor click contact frame + 1:1 crop confirming tip sits dead-center on the target button, and settled modal frame.
- `Graph` / `Proof` / `Compare` / `Outro`: verify safe margins, zero card-to-caption overlap, single-line `Compare` text, and locked single-line `Steps` bar.

Inspect every still and crop via `read_file`. Fix defects and re-render affected stills before the full 60 fps encode.

## 3. Final Encoded MP4 Technical & Visual QA

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,nb_frames,duration,sample_rate,channels,bit_rate -of default=noprint_wrappers=1 "<dest.mp4>"
ffmpeg -y -i "<dest.mp4>" -vf "fps=12/<dur>,scale=640:-1,tile=4x3:padding=8:margin=8:color=0xEEEEEE" -frames:v 1 -update 1 /tmp/contact-sheet.png
```
Require:
- `1920x1080`, `60/1 fps`, `h264`, true `yuv420p` (`bt709`), `+faststart`, `aac` `48000 Hz` stereo, and `< 10 MB` for GitHub inline upload.
- Visually inspect the decoded 4x3 contact sheet and 3 decoded key frames (e.g., settled chat, UI showcase, cursor click ripple) via `read_file`.

## 4. `earshot` Audio QA

```bash
export HF_HOME="$HOME/.agents/external-repos/earshot/.cache/hf"
export EARSHOT_THREADS=3
EARSHOT="$HOME/.agents/external-repos/earshot/.venv/bin/earshot"
"$EARSHOT" measure --json "<dest.mp4>"
"$EARSHOT" timeline "<dest.mp4>" --cues cues.json --detail low
"$EARSHOT" critique "<dest.mp4>" --fast
```
Require:
- `0` clipped samples on every SFX WAV and on the final MP4.
- Final integrated loudness roughly `-14.0` to `-14.6 LUFS`, true peak `<= -0.9 dBTP` (decoded AAC) / `<= -1.0 dBTP` pre-encode.
- `earshot critique --fast`: `launch-grade`, `0` critical, `0` major, closing level in range (via gentle `~2.2 s` outro fade-out).
- `earshot timeline --cues`: all visual cues synced within `40 ms` (target median `|offset| <= 15 ms`).
- Note explicitly in reports when `--fast` skips `p_real` / `music_frac`.

## 5. Animated SVG Banners, Web Motion & HTML Decks

- **Animated SVG banners:** Run `node <sardine-readme-dir>/scripts/render-banner.mjs <svg> [dark.svg] --out /tmp/banner-verify` and inspect light, cool dark (`#0d1117`), and reduced-motion PNGs via `read_file`.
- **Web animations:** Verify 60 fps, `CLS = 0` at `1280x800` and `360px`, and clean `prefers-reduced-motion` static settle.
- **HTML slide decks:** Verify `1920x1080` stage fit, keyboard nav, URL hash persistence, and 1-slide-per-page `@media print` PDF output.
