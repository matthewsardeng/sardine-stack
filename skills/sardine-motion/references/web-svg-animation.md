# Web, SVG, Logo, Banner & Character Animation Craft

Distilled for 60 fps web motion, animated README banners, and reference-matched micro-animations (`reanimate`). For README banner layout and GitHub SVG constraints, also read `sardine-readme`'s `references/banner-craft.md`.

## 1. Alive 60 fps Physics (Organic Subjects, Mascots & Icons)

Apply alive physics strictly to organic subjects, mascots, brand marks, and expressive SVG illustrations (never apply idle breathing, floating, or pulsing loops to landed editorial headlines or product UI cards):

- **One shared scene clock:** Drive every part of a character, logo, or banner loop from one master loop or one-shot clock so rhythms stay coherent.
- **True geometric pivots:** Set `transform-origin` on real joints (shoulder, hinge, base stem, center of mass) rather than bounding-box centers.
- **Staggered follow-through:** Offset trailing elements (hair, tails, badges, secondary strokes, waveform bars) by 2-6 frames behind the primary action.
- **Continuous idle life (organic/mascot elements only):** Layer subtle low-amplitude breathing, weight shifts, or realistic blinks (never 1-frame flickers) on living icons/characters while keeping adjacent text and UI cards steady.
- **Smooth flow through key poses:** Interpolate velocity continuously across pose sequences instead of easing to zero at every intermediate pose.
- **Anti-seam overlap:** Add slight sub-pixel overlap on adjacent filled SVG shapes so anti-aliasing hairlines never flash during rotation or scaling.
- **Small amplitudes, decisive curves:** Prefer subtle, controlled motion with strong easing curves (`cubic-bezier(0.23, 1, 0.32, 1)`) over exaggerated bouncy springs.

## 2. Reverse-Engineering Existing Animations (`reanimate` Loop)

When matching an existing live site, MP4, GIF, or Lottie animation:

1. **Capture the reference:** Record the target animation at a fixed frame rate (or extract frames with `ffmpeg` into a contact sheet) so subtle 1-3 frame timings and 2% drifts are visible.
2. **Measure before coding:** Record exact durations, stagger delays, easing curves, scale/translation deltas, and colors from the frames.
3. **Rebuild cleanly:** Implement with clean HTML/CSS/SVG/GSAP/Canvas suited to the surface (keep embedded web widgets and GitHub README SVG banners pure CSS/SVG with zero runtime bloat; studio video timelines may freely use GSAP, HyperFrames, and local `@fontsource/*` packages).
4. **Record and diff the copy:** Capture the rebuilt component at the same frame rate, compare side by side against the reference, and iterate until timing and visual deltas converge.

## 3. Accessibility & Performance Boundary

- Always implement `@media (prefers-reduced-motion: reduce)` so animated logos, README banners, heroes, and illustrations settle cleanly onto a readable static frame.
- Keep standard app UI controls (buttons, drawers, tabs) on composite-only `transform` and `opacity` per `sardine-design`. Reserve SVG path morphing, pure-CSS banner loops, and Canvas/WebGL stages for dedicated graphic surfaces.
