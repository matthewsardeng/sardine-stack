# Motion, Video, Banner & Presentation QA Checklist

Objective verification bar for rendered films, animated README banners, web animations, and HTML slide decks. Hand off final evidence and verdict to `sardine-verify`.

## 1. Pre-Code Timeline & Asset Check (Videos & Demos)

- Every scene and beat has `duration > 0` and sums cleanly to the root duration in `timeline.json`.
- Zero negative gaps or unintended overlaps across picture, caption, and audio tracks.
- Every audio cue (music, VO, SFX) starts and ends within the root timeline bounds.
- All fonts are bundled locally (zero runtime CDN font fetches) and all product UI captures are scrollbar-free with full intact borders.

## 2. Automated Framing & Gate 2 Look Proof (Before Full 60 fps Render)

- **Automated CDP framing gate:** Run `check-framing` / `edge-audit` across every scene; require `0` clipping, `0` scrollbar, and `0` face-overlap violations (`>= 48px` UI breathing room, `>= 40px` face-box clearance).
- **Anti-clutter check:** Confirm zero uppercase eyebrow tags, decorative pill clusters, 4-card telemetry grids, pill-wrapped end-card URLs, 3D-tilted flat UI screenshots, floating HUD stickers over human footage, or `U+2014` em dashes.
- **Gate 2 Full-Res Look Proof:** Inspect 6-9 signature full-resolution stills via `read_file` and confirm visual sign-off before running a full 60 fps encode.

## 3. Decoded Master Video QA (MP4 / WebM / GIF)

- **Frame 0 check:** Inspect the exact first frame decoded from the final MP4 (`ffmpeg -i out.mp4 -vframes 1 frame0.png`). Never ship a blank, unstyled, or half-loaded opening frame.
- **Transition contact sheets:** Extract contact sheets across every cut, entrance, and exit (`ffmpeg` fps/tile filter) and inspect via `read_file` to confirm zero frame bleed on whip-blurs or cuts.
- **Freeze, drift & flash check:** Confirm zero unintended static holds past `~3.5s`, zero 1-frame visual glitches, and zero drifting/breathing motion on landed headlines or product UI cards.
- **Typography & contrast:** Verify hook text and captions are legible at target playback size (`>= 4.5:1` standard, `>= 7:1` dark-mode captions on `#000000`).
- **Face clearance:** Confirm no card, caption, or overlay overlaps a hero face in any delivered aspect ratio (`16:9` or `9:16`).
- **Loop seam (loops only):** Compare the final frame and frame 0 side by side to confirm seamless continuity.
- **Independent fresh-eyes review:** Have a fresh reviewer inspect decoded frames from the final encoded MP4 before delivery.

## 4. Audio QA (When Sound Exists)

- **100% realness & sync (`real-sound` + `earshot`):** Verify `earshot realness` (`p_real >= 0.77`), zero synthetic placeholder tones, and inspect `earshot sheet` for green onset sync on visual impacts.
- **Loudness & headroom:** Target integrated loudness `-14.0 +- 0.5 LUFS` with true peak `<= -1.5 dBTP` (measure via `earshot` or `ffmpeg -af ebur128`).
- **Critique gate:** Pass `earshot critique` at `launch-grade` (`0` critical, `0` major) with clean mix, zero clipping, zero unintended dead silence, and clear voiceover over music beds.

## 5. Animated SVG Banners, Web Motion & HTML Decks QA

- **Animated SVG README banners:** Render in headless Chromium/Playwright against both GitHub light (`#ffffff`) and cool dark (`#0d1117`) backgrounds, plus `@media (prefers-reduced-motion: reduce)`, and inspect screenshots via `read_file`. Confirm zero external font requests, zero `<script>` tags, and crisp `1px` hairlines.
- **Web animations:** Verify smooth 60 fps playback, `CLS = 0` at desktop (`1280x800`) and mobile (`360px`), and clean `prefers-reduced-motion` static settle.
- **HTML slide decks:** Verify `1920x1080` stage fit, keyboard navigation (`ArrowRight`, `ArrowLeft`, `G`, `N`, `Escape`), URL hash persistence, and clean 1-slide-per-page `@media print` PDF output.
