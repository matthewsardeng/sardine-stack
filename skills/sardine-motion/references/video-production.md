# Video & Product Demo Production Craft

Hybrid studio pipeline combining editorial HTML/CSS/GSAP, `hyperframes`, `ffmpeg`, `take-one`, `reanimate`, `real-sound`, and `earshot`. Read alongside [taste-and-framing.md](taste-and-framing.md).

## 1. Gated 8-Phase Pipeline

Complete cheap planning and look-proof gates before expensive 60 fps rendering so direction fixes never leak into full renders:

1. **Intake & Dials:** Lock surface, aesthetic direction (adapted to the active project's real tokens), aspect ratio, duration, audio tier, real assets, and primary hybrid stack (`hyperframes` + GSAP + `ffmpeg` + `take-one` + `real-sound`/`earshot`).
2. **Treatment & Spec (`TREATMENT.md` / `SPEC.md`):** One-sentence core idea, 0-3s problem or value hook, beat sheet with viewer reads, sound plan, and explicit anti-clutter / zero-cutoff framing rules. One subject, one claim, one turn.
3. **Numeric Timeline (`timeline.json`):** Name every scene and beat in seconds from one single clock (BPM beat grid, designed grid, or measured VO word timings). Validate totals and zero negative gaps before coding.
4. **Gate 2 Full-Res Look Proof (Mandatory Pause Gate):** Render 6-9 full-resolution signature stills using the real capture and drawing code, and run the automated CDP framing audit (`0` clipping, `0` scrollbars, `0` face overlaps). Inspect every still via `read_file` and get human approval before animating or rendering full 60 fps video.
5. **Shot Build & Transitions:** Build shots deterministically as pure `f(t)` functions using local `@fontsource/*` fonts, real unclipped captures, scrubbed live-action/UI bursts, and purposeful transitions (dip cuts, editorial flashes, color floods, scene-clamped subframe whip-blurs, shared-element handoffs). Inspect transition strips across every cut.
6. **Real Sound & SFX (`real-sound` + `earshot`):** Place 100% real licensed music, voiceover, and foley/UI clicks from the same timeline clock. Align drops and stops to bar lines; verify realness (`p_real >= 0.77`), onset sync (`earshot sheet`), and loudness (`-14.0 +- 0.5 LUFS`, `<= -1.5 dBTP`).
7. **Master Render, Compression & Objective QA:** Render full-resolution master; when targeting a GitHub README, also export a clean compressed GitHub-ready MP4 (`H.264`, `yuv420p`, `+faststart`) via `ffmpeg`. Run every check in [qa-checklist.md](qa-checklist.md).
8. **Independent Fresh-Eyes Critic & One Fix Round:** Have a fresh-eyes reviewer inspect decoded frames from the final encoded MP4 against the treatment and taste contract, fix ranked defects in one focused pass, and re-verify.

## 2. High-Leverage Directing Rules

- **Show the real product intact:** Capture real browser/app sessions, real UI states, and exact brand marks with zero clipping or scrollbars. Never redraw an existing product UI in code when a real capture is possible.
- **No static holds past ~3.5 seconds:** Keep real motion inside every shot (scrubbed footage, live multi-frame UI bursts, subtle editorial camera drift, cursor choreography, or a clean cut), while keeping landed titles dead still during reads.
- **Muted comprehension:** Short hooks and story beats must read cleanly on screen so a muted viewer follows the entire film without sound.
- **Face-safe layout:** Measure face bounding boxes (`face-boxes.json`) and maintain `>= 40px` clearance around every human or character face. Never drop cards, HUD panels, stickers, or captions over a face.
- **Vertical `9:16` is a full recompose, never a crop:** Re-lay out typography, safe margins, and focal subjects for every delivered aspect ratio.
- **Music and sound drive cuts:** Lock major transitions and title hits to measured beat markers or VO pauses, and keep voiceover clearly intelligible over music beds.
