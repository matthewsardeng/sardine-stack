# Motion, Video, Banner & Presentation QA Checklist

Executable verification gates for rendered films, animated README banners, web motion, and HTML decks. Hand off final evidence and verdict to `sardine-verify`.

## 1. Pre-Code Timeline Gate

```bash
python3 <sardine-motion-dir>/scripts/validate-timeline.py timeline.json
```
Confirm `0` errors (positive durations, zero gaps/overlaps, cue bounds intact, and static-hold warnings addressed).

## 2. Automated Framing & Gate 2 Look Proof (Before Full 60 fps Render)

```bash
node <sardine-motion-dir>/scripts/check-framing.mjs index.html --serve <project-dir> --times 0,1.5,3 --margin 48 [--face-boxes face-boxes.json]
```
- Require `0` clipping, `0` scrollbar, `0` broken-image, `0` external-font, and `0` face-overlap violations.
- Inspect one full-resolution Gate 2 still per distinct scene via `read_file` and confirm zero anti-clutter violations before running a full 60 fps render.

## 3. Decoded Master Video QA (MP4 / WebM / GIF)

- **Frame 0 & transition contact sheets:** Decode directly from the final encoded file:
  ```bash
  ffmpeg -y -i out.mp4 -vframes 1 /tmp/frame0.png
  ffmpeg -y -i out.mp4 -vf "fps=1,scale=480:-1,tile=4x4" /tmp/contact.png
  ```
  Inspect both via `read_file`: verify crisp frame 0, zero cut-frame bleed on whip-blurs, zero 1-frame glitches, zero static holds past `~3.5s`, dead-still landed titles, and `>= 4.5:1` (`>= 7:1` dark-mode) caption contrast.
- **Loop seam (loops only):** Compare final frame against frame 0 side by side.
- **Fresh-eyes review:** Run an independent reviewer on decoded final-MP4 frames before delivery.

## 4. Audio QA (When Sound Exists)

- **Realness & sync (`real-sound` + `earshot`):** Verify `earshot realness` (`>= 0.75`), zero synthetic placeholder tones, and inspect `earshot sheet` for green onset sync on visual hits.
- **Loudness & critique:** Verify `-14.0 +- 0.5 LUFS`, true peak `<= -1.5 dBTP` (`earshot` or `ffmpeg -i out.mp4 -af ebur128 -f null -`), and `earshot critique` `launch-grade` (`0` critical, `0` major).

## 5. Animated SVG Banners, Web Motion & HTML Decks

- **Animated SVG banners:** Run `node <sardine-readme-dir>/scripts/render-banner.mjs <svg> [dark.svg] --out /tmp/banner-verify` and inspect generated light, cool dark (`#0d1117`), and reduced-motion PNGs via `read_file`.
- **Web animations:** Verify 60 fps, `CLS = 0` at `1280x800` and `360px`, and clean `prefers-reduced-motion` static settle.
- **HTML slide decks:** Verify `1920x1080` stage fit, keyboard nav (`ArrowRight`, `ArrowLeft`, `G`, `N`, `Escape`), URL hash persistence, and 1-slide-per-page `@media print` PDF output.
