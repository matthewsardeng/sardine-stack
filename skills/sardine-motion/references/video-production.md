# Video & Product Demo Production Pipeline

Gated 8-phase pipeline for the hybrid editorial HTML/GSAP + `hyperframes` + `ffmpeg` + `take-one` + `real-sound`/`earshot` stack. Read [taste-and-framing.md](taste-and-framing.md) for visual/motion craft and [qa-checklist.md](qa-checklist.md) for verification gates.

## 1. Gated 8-Phase Pipeline

Complete cheap planning and look-proof gates before expensive 60 fps rendering:

1. **Intake & Dials:** Lock surface, aesthetic direction, aspect ratio, duration, audio tier, real assets, and `take-one` vs `hyperframes` lead.
2. **Treatment & Spec (`TREATMENT.md` / `SPEC.md`):** One-sentence core idea, 0-3s hook, beat sheet, and sound plan. One subject, one claim, one turn.
3. **Numeric Timeline (`timeline.json`):** Define every scene, beat, and audio cue on one single clock, then validate with `python3 <sardine-motion-dir>/scripts/validate-timeline.py timeline.json`.
4. **Gate 2 Full-Res Look Proof (Mandatory Pause):** Render one full-res still per distinct scene using real captures/code, pass `node <sardine-motion-dir>/scripts/check-framing.mjs index.html --serve . --times <t1,t2,...>`, inspect every still via `read_file`, and confirm human sign-off before 60 fps rendering.
5. **Shot Build & Transitions:** Build pure `f(t)` scenes with local fonts, unclipped captures, scrubbed clips/bursts, and purposeful transitions; inspect cut strips across every seam.
6. **Real Sound & SFX (`real-sound` + `earshot`):** Place licensed BPM-aligned music, voiceover, and real foley/UI clicks from the same clock.
7. **Master Render & Delivery:** Render master; when delivering for a GitHub README, also export a clean compressed MP4 (`H.264`, `yuv420p`, `+faststart`) via `ffmpeg`. Run [qa-checklist.md](qa-checklist.md).
8. **Fresh-Eyes Critic & One Fix Round:** Have an independent reviewer inspect decoded frames from the final encoded MP4 against the treatment, fix ranked defects in one pass, and re-verify.

## 2. Minimal `timeline.json` Schema Skeleton

Compatible with `scripts/validate-timeline.py`:

```json
{
  "format": { "width": 1920, "height": 1080, "fps": 60, "durationSec": 12.0 },
  "scenes": [
    {
      "id": "S01",
      "startSec": 0.0,
      "endSec": 6.0,
      "durationSec": 6.0,
      "beats": [{ "timeSec": 0.0, "action": "Open plate" }, { "timeSec": 2.8, "action": "Cut" }],
      "cues": [{ "id": "s01:hit", "timeSec": 2.8, "kind": "foley" }]
    },
    { "id": "S02", "startSec": 6.0, "endSec": 12.0, "durationSec": 6.0, "hasMotion": true }
  ]
}
```

## 3. Directing Pacing Rules

- **Muted comprehension:** Short hooks and story beats must read cleanly on screen without sound.
- **No static holds past ~3.5s:** Keep real shot/UI motion active while landed headlines stay dead still during reads.
- **Vertical `9:16` is a full recompose:** Re-lay out typography, margins, and focal subjects per aspect ratio.
- **Music drives cuts:** Lock major transitions and title landings to measured bar/beat markers or VO pauses.
