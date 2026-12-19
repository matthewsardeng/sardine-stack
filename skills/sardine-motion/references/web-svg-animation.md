# Web, SVG, Logo & Character 60 fps Animation Craft

Craft rules for alive 60 fps organic SVG motion and reference-matched micro-animations (`reanimate`). For animated README banner layout and GitHub SVG constraints, read `sardine-readme`'s `references/banner-craft.md`.

## 1. Alive 60 fps Physics (Organic Subjects, Mascots & Icons Only)

Apply these rules to living illustrations, mascots, and brand icons (never apply idle breathing, floating, or pulsing loops to landed editorial titles or product UI cards):

- **One shared scene clock:** Drive every moving part from one master loop or one-shot clock so rhythms stay coherent.
- **True geometric pivots:** Set `transform-origin` on real joints (hinge, shoulder, stem, center of mass) rather than bounding-box centers.
- **Staggered follow-through:** Offset trailing elements (secondary strokes, waveform bars, tails, particles) by 2-6 frames behind the primary action.
- **Subtle idle life:** Layer low-amplitude breathing, weight shifts, or natural blinks (never 1-frame flickers) on living marks while keeping adjacent copy steady.
- **Smooth flow through key poses:** Interpolate velocity continuously across poses instead of stopping dead at intermediate keyframes.
- **Anti-seam overlap:** Add slight sub-pixel overlap on adjacent filled SVG shapes so anti-aliasing hairlines never flash during rotation or scaling.
- **Decisive curves:** Prefer subtle amplitudes with strong easing (`cubic-bezier(0.23, 1, 0.32, 1)`) over exaggerated springs.

## 2. Reverse-Engineering Reference Motion (`reanimate` Loop)

1. **Capture:** Record the target animation at fixed FPS or extract frames via `ffmpeg` contact sheets so 1-3 frame timings are visible.
2. **Measure:** Log exact durations, stagger delays, easing curves, scale/translation deltas, and colors before coding.
3. **Rebuild:** Match the surface (pure CSS/SVG with zero runtime bloat for embedded web widgets and GitHub README banners; studio video timelines may use GSAP, HyperFrames, and local `@fontsource/*`).
4. **Diff:** Capture the rebuilt animation at the same FPS, compare side by side against the reference, and iterate until timing and visuals converge.

## 3. Accessibility & Performance Boundary

- Always include `@media (prefers-reduced-motion: reduce)` settling cleanly onto a readable static frame.
- Keep standard app UI controls on composite-only `transform` and `opacity` per `sardine-design`.
