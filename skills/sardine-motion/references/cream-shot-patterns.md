# Cream Studio Bespoke (`v9.2.0`): Kinetic Building Blocks

Mix, invent, and combine these non-template building blocks to give every product a distinct, high-energy 60 fps film inside one unified Cream Studio visual language. Never repeat the same opening hook or act order across sibling videos.

All recipes assume a `1920x1080` `#main` canvas driven by a paused GSAP timeline (`gsap.timeline({ paused: true })`) exposed on `window.__timelines["main"]`. Initialize all hidden and starting transform states with immediate `gsap.set(...)` calls **outside** `tl` so frame 0 is exact with zero lint warnings. Zero blur tweens, zero `clip-path` curtains, zero colored `border-top`/`border-left`/side accent stripes on cards or callouts, zero traffic-light dots, zero status dots, zero decorative pills, zero `U+2014` em dashes.

## 1. Unified Warm Cream Canvas (Swappable Brand Accent)
```css
.cream-bg {
  background:
    radial-gradient(ellipse 56% 52% at 92% 8%, rgba(var(--accent-rgb), 0.12), transparent 70%),
    radial-gradient(ellipse 46% 42% at 8% 92%, rgba(242, 194, 0, 0.05), transparent 70%),
    #F5F4EE;
}
```
Stick to a strict 3-tone palette: warm cream `#F5F4EE`, matte obsidian `#141518` (strictly inside bezels/CLI/editor windows), neutral grays, and **ONE** real brand accent (+ one soft tint).

## 2. Soft Behind-Text Sweep (`.hl-em`) vs Outro-Only Underline (`.ul-em`)
Keep `Montserrat 900` (`-0.04em`) on the entire headline. **Do not underline every scene headline.** Use `isolation: isolate; z-index: 1` on `.hl-wrap` so `.hl-em` paints cleanly behind text with zero HyperFrames `negative_z_index` warning:
```css
.hl-wrap {
  position: relative;
  display: inline-block;
  isolation: isolate;
  z-index: 1;
}
.hl-em {
  position: absolute;
  left: -10px;
  right: -10px;
  top: 8%;
  bottom: 4%;
  background: rgba(var(--accent-rgb), 0.18);
  border-radius: 10px;
  transform-origin: 0 50%;
  z-index: -1;
}
/* Reserve strictly for rare / outro tagline emphasis */
.ul-em {
  position: absolute;
  left: 0;
  right: 0;
  bottom: -8px;
  height: 5px;
  border-radius: 3px;
  background: var(--accent);
  transform-origin: 0 50%;
}
```

## 3. Cold-Open Live SVG Blueprint / Vector Genesis (`stroke-dashoffset`)
Draw crisp geometric gridlines, keylines, or wireframe paths directly on frame 0 using exact `path.getTotalLength()` values initialized with `gsap.set(line, { strokeDasharray: len, strokeDashoffset: len })`. Pair the line draw with an oversized focal mark morphing or snapping onto the grid on each beat before compressing magnetically into the music drop.

## 4. Radial Orbital Burst & Counter-Scrolling Parallax Ribbons
On the music drop, launch pre-mounted tiles outward from center using polar offsets (`x: Math.cos(a) * r, y: Math.sin(a) * r`) with `ease: "expo.out"`, then hand off immediately into 2 to 3 full-width horizontal ribbons drifting in alternating directions (`x` tweens, GPU-only `transform`, zero DOM cloning during scrub) to sustain silky kinetic depth behind the hero lockup.

## 5. Diagonal Wave-Ripple Multi-Variant Grid (`stagger: { grid, from }`)
Pre-mount every variant layer inside an absolute stack so zero `innerHTML` mutations happen during scrubbing. On each style switch, sweep opacity and spring lift (`y: -6 -> 0`, `scale: 0.96 -> 1.0`) diagonally across the matrix using GSAP grid stagger:
```js
tl.fromTo(nextCells,
  { opacity: 0, y: 10, scale: 0.92 },
  { opacity: 1, y: 0, scale: 1, duration: 0.30, ease: "back.out(1.4)",
    stagger: { amount: 0.24, grid: [rows, cols], from: "start" } },
  tc
);
```

## 6. Optical Loupe Magnifier Over Precision Grid
Frame a circular static Liquid Glass lens (`border-radius: 50%`) translating smoothly across a showcase item while revealing an enlarged copy of the focal SVG over crisp hairline coordinates (`0`, `12`, `24` axes). Keep the glass blur static; animate only `x`, `y`, and `scale`.

## 7. Live SVG Bezier Signal-Router Node Graph
Connect a core hub node to downstream specialist nodes using quadratic or cubic `<path>` conduits. Keep subtle static base strokes in `#CFCBC0`, and overlay bright accent pulse paths whose `strokeDasharray: "64 " + len` sweeps `strokeDashoffset` from `64` to `-len` on each beat. Sync destination node glow (`borderColor`, `backgroundColor`, `scale: 1.0 -> 1.03 -> 1.0`) exactly to pulse arrival.

## 8. Parallel Concurrent Pipeline Lanes
Frame 3 to 4 horizontal lanes inside a matte `#141518` runner bezel. Drive each lane's `scaleX` progress bar concurrently with slightly offset durations (`0.9-1.4 s`), stagger crisp result telemetry on completion, and punctuate the finished run with a tilted border stamp (`scale: 1.38 -> 1.0, rotation: -6, ease: "back.out(1.5)"`).

## 9. Dark-Bezel GPU Curtain Wipe (Open Gutter Alignment)
Frame the sheet inside a `#141518` bezel (`#282A31` border, zero macOS traffic lights). Format content as **strict column grids or 2-column rows** so the sweeping accent divider stops cleanly in an **open gutter** (`~40-44%`) and never slices icons or characters in half. Mask purely with synchronized GPU `translateX`:
```js
const shift = x - STAGE_W;
gsap.set(maskEl, { x: shift });
gsap.set(maskInnerEl, { x: -shift });
gsap.set(dividerEl, { x });
```

## 10. Spatial Match-Cut Continuity & Ambient Finale
Instead of fading every act to blank cream, carry one anchor element across acts (e.g., zoom a hero tile into the grid wall, collapse a code window into the router hub, converge distributed harness nodes back into the wordmark emblem). Finish on a calm, centered lockup with gentle continuous ambient life (orbiting brand marks, hairline progress strip, or `scale: 1.0 -> 1.02` breath) through the exact end frame.

## 11. Static Liquid Glass Overlay (Optional)
Use strictly as a **static** frosted lens or dock over crisp moving tiles (never animate blur):
```css
.liquid-glass-lens {
  background: linear-gradient(152deg, rgba(255, 255, 255, 0.62) 0%, rgba(245, 244, 238, 0.38) 55%, rgba(var(--accent-rgb), 0.08) 100%);
  backdrop-filter: blur(20px) saturate(200%);
  -webkit-backdrop-filter: blur(20px) saturate(200%);
  border: 2px solid rgba(255, 255, 255, 0.96);
  box-shadow: 0 34px 74px rgba(31, 30, 29, 0.13), inset 0 2px 0 rgba(255, 255, 255, 0.99);
}
```
