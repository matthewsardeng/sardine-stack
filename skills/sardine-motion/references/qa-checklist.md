# Motion, Video & Presentation QA Checklist

Distilled from `video-director`, `take-one`, `reanimate`, and `earshot`. Hand off final evidence and verdict to `sardine-verify`.

## 1. Pre-Code Timeline Check (Videos & Demos)

- Every scene and beat has `duration > 0` and sums cleanly to the root duration.
- Zero negative gaps or unintended overlaps across tracks.
- Every audio cue (music, VO, SFX) starts and ends within the root timeline bounds.

## 2. Rendered Video Visual QA (MP4 / WebM / GIF)

- **Frame 0 check:** Inspect the exact first frame (`ffmpeg -i out.mp4 -vframes 1 frame0.png`). Never ship a blank, unstyled, or half-loaded opening frame.
- **Transition contact sheets:** Extract contact sheets across every cut, entrance, and exit (`ffmpeg` fps/tile filter) and inspect them via `read_file`.
- **Freeze & flash check:** Confirm zero accidental static holds past ~4 seconds and zero 1-frame visual glitches.
- **Typography & contrast:** Verify hook text and captions are legible at target playback size with strong contrast (`>= 4.5:1` for body/captions).
- **Face clearance:** Confirm no card, caption, or HUD panel overlaps a hero face in any delivered aspect ratio (`16:9` or `9:16`).
- **Loop seam (loops only):** Compare the final frame and frame 0 side by side to confirm seamless continuity.

## 3. Audio QA (When Sound Exists)

- **Loudness & headroom:** Target integrated loudness around `-14` to `-16 LUFS` with true peak `< -1 dBTP` (measure via `ffmpeg -af ebur128` or `earshot`).
- **Clean mix:** Zero clipping, zero unintended dead silence, and voiceover clearly intelligible over music beds.
- **Sync:** Verify SFX hits land on their exact visual impact frames.

## 4. Web Animation & HTML Presentation QA

- Verify smooth 60 fps playback and zero layout shift (`CLS = 0`) at desktop (`1280x800`) and mobile (`360px`) viewports (or `1920x1080` stage for decks).
- Verify `@media (prefers-reduced-motion: reduce)` settles cleanly to a readable end state.
- For HTML decks, verify keyboard navigation (`ArrowRight`, `ArrowLeft`, `G`, `N`, `Escape`), URL hash persistence, and clean 1-slide-per-page `@media print` PDF output.
