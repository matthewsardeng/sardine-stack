# Video & Product Demo Production Craft

Distilled from `video-director`, `take-one`, `huashu-motion`, `argo`, `explainroo`, and `hyperframes`.

## 1. Gated 8-Phase Pipeline

Complete cheap planning gates before expensive rendering so direction fixes never leak into per-shot builds:

1. **Intake & Dials:** Lock aspect ratio, duration, audio tier, real assets, and primary tool (`take-one` default for demos/launch films; `argo`/`explainroo` for scripted real-app narrated walkthroughs; `hyperframes`/`huashu-motion` for Studio HTML-to-video).
2. **Treatment (`TREATMENT.md`):** One-sentence core idea, 0-3s hook copy, beat sheet with viewer reads, and sound plan. One subject, one claim, one turn.
3. **Numeric Timeline (`timeline.json`):** Name every scene and beat in seconds from a single clock (beat grid, designed grid, or real VO word timings). Validate totals and zero negative gaps before coding.
4. **Look Proof:** Render 2-4 full-resolution stills of the most distinct beats using the real drawing/capture code before animating the whole film.
5. **Shot Build:** Build shots one at a time on deterministic time `t`. Inspect transition strips across every cut.
6. **Sound & SFX:** Place music, voiceover, and SFX from the same timeline. Add crisp SFX on visible UI clicks, transitions, and title landings using `earshot` (or local audio assets).
7. **Render & Objective QA:** Render draft, then master; run every check in [qa-checklist.md](qa-checklist.md).
8. **Independent Critic & One Fix Round:** Review rendered stills/contact sheets against the treatment and reference with fresh eyes, fix ranked defects in one focused pass, and re-verify.

## 2. High-Leverage Directing Rules

- **Show the real product:** Capture real browser sessions, real UI states, and real brand marks. Redrawing an existing product UI in code reads as fake; reserve code for camera moves, zoom highlights, cursor choreography, typography, and transitions.
- **No static holds past ~4 seconds:** Keep motion where the viewer looks (gentle camera drift, live UI interaction, cursor movement, or a clean cut).
- **Muted comprehension:** Short spoken or sung hooks must appear on screen cleanly so a muted viewer still follows the entire story.
- **Face-safe layout:** Keep a clear bounding box around any human or character face (hairline to chin). Never drop cards, HUD panels, or captions over a face.
- **Vertical `9:16` is a recompose, not a crop:** Re-lay out typography, safe margins, and focal subjects for every delivered aspect ratio.
- **Music and sound drive cuts:** Lock major transitions and title hits to measured beat markers or VO pauses, and keep voiceover clear above music beds.
