# Web, SVG, Logo & Character Animation Craft

Distilled from `rossark-motion` and `reanimate`.

## 1. Alive 60 fps Animation Physics

Avoid mechanical "slideshow" animation where parts teleport, freeze at every keyframe, or move in robotic lockstep:

- **One shared scene clock:** Drive every part of a character, logo, or scene from one master loop or one-shot clock so rhythms stay coherent.
- **True geometric pivots:** Set `transform-origin` on real joints (shoulder, hinge, base stem, center of mass) rather than bounding-box centers.
- **Staggered follow-through:** Offset trailing elements (hair, tails, badges, secondary strokes, particles) by 2-6 frames behind the primary action.
- **Continuous idle life:** Alive subjects never freeze completely. Layer subtle low-amplitude breathing, weight shifts, or realistic blinks (never 1-frame flickers).
- **Smooth flow through key poses:** Interpolate velocity continuously across pose sequences instead of easing to zero at every intermediate pose.
- **Anti-seam overlap:** Add slight sub-pixel overlap on adjacent filled SVG shapes so anti-aliasing hairlines never flash during rotation or scaling.
- **Small amplitudes, decisive curves:** Prefer subtle, controlled motion with strong easing curves over exaggerated bouncy springs.

## 2. Reverse-Engineering Existing Animations (`reanimate` Loop)

When matching an existing live site, MP4, GIF, or Lottie animation:

1. **Capture the reference:** Record the target animation at a fixed frame rate (or extract frames with `ffmpeg` into a contact sheet) so subtle 1-3 frame timings and 2% drifts are visible.
2. **Measure before coding:** Record exact durations, stagger delays, easing curves, scale/translation deltas, and colors from the frames.
3. **Rebuild in clean code:** Implement with minimal HTML/CSS/SVG/GSAP/Canvas (no bloated runtime dependencies).
4. **Record and diff the copy:** Capture the rebuilt component at the same frame rate, compare side by side against the reference, and iterate until timing and visual deltas converge.

## 3. Accessibility & Performance Boundary

- Always implement `@media (prefers-reduced-motion: reduce)` so animated logos, heroes, and illustrations settle cleanly onto a readable static frame.
- Keep standard app UI controls (buttons, drawers, tabs) on composite-only `transform` and `opacity` per `sardine-design`. Reserve SVG path morphing and Canvas/WebGL loops for dedicated graphic stages.
