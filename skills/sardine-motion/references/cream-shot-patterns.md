# Cream Studio + Obelus Hybrid (`v9.1.0`): Shot Patterns

All recipes assume a `1920x1080` `#main` canvas driven by a paused GSAP timeline (`gsap.timeline({ paused: true })`) exposed on `window.__timelines["main"]`. Initialize all hidden and starting transform states with immediate `gsap.set(...)` calls **outside** `tl` so frame 0 is exact with zero lint warnings. Zero blur tweens, zero `clip-path` curtains, zero traffic-light dots, zero status dots, zero decorative pills, zero `U+2014` em dashes.

## 1. Unified Warm Cream Canvas (Swappable Brand Accent)
```css
.cream-bg {
  background:
    radial-gradient(ellipse 56% 52% at 92% 8%, rgba(var(--accent-rgb), 0.12), transparent 70%),
    radial-gradient(ellipse 46% 42% at 8% 92%, rgba(242, 194, 0, 0.05), transparent 70%),
    #F5F4EE;
}
```
Stick to a strict 3-tone palette: warm cream `#F5F4EE`, matte obsidian `#141518` (strictly inside bezels/CLI windows), neutral grays, and **ONE** real brand accent (+ one soft tint).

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

## 3. 2-Bubble Human Friction Hook
Left white bubble (`border-radius: 26px 26px 26px 8px`) with sender + relatable quote + muted mono file reference, followed at `~1.35s` by a crisp right dark bubble (`#141518`, `#F5F4EE` text, `border-radius: 26px 26px 8px 26px`). Morph the top headline cleanly via `y` + `opacity`.

## 4. Split Live Inspector + Scan Beam + `getPointAtLength()` Cursor
Stationary left headline (`left: 160px; width: 540px`) paired with right interactive `#FFFFFF` window (`left: 760px; width: 1000px`). Sweep a `2px` accent scan beam vertically (`y: 0 -> rowBottom`), tweening each row's `backgroundColor`, `color`, strikethrough `scaleX`, and new value `opacity`/`x` sequentially as the beam passes. Glide a crisp SVG cursor along a quadratic `<path>` via `cursorPath.getPointAtLength(t * pathLen)` and tap the target item with a tactile `scale: 0.95 -> 1.0` bounce.

## 5. Dark-Bezel GPU Curtain Wipe (Open Gutter Alignment)
Frame the sheet inside a `#141518` bezel (`#282A31` border, zero macOS traffic lights). Format content as **strict 2-column rows** (labels on the left, values on the right) so the sweeping `#14B8A6`/accent divider stops in the **open center gutter** (`~42%`) and never slices characters in half. Mask purely with synchronized GPU `translateX`:
```js
const shift = x - STAGE_W;
gsap.set(maskEl, { x: shift });
gsap.set(maskInnerEl, { x: -shift });
gsap.set(dividerEl, { x });
```

## 6. Calm 2-Card Proof (Toggle + Table Swap or CLI)
Two equal `#FFFFFF` cards (or one `#141518` terminal card + one `#FFFFFF` card) side-by-side (`1600px` centered grid). Glide the cursor onto a rocker switch (`backgroundColor` + knob `x` tween) and bounce key `0` metrics smoothly in accent ink. Type CLI commands cleanly on one line via `textContent = cmd.slice(0, Math.round(n))`.

## 7. Proof Report / Dossier + Tilted Stamp + Filling Progress Bar
Centered elevated `#FFFFFF` card displaying staggered finding rows, monospace SHA-256 hashes or summary stats, a crisp `scaleX: 0 -> 1` accent progress bar (`0% -> 100%`), and a tilted border stamp landing with `scale: 1.38 -> 1.0, rotation: -6, ease: "back.out(1.5)"`.

## 8. Quiet 3-Step Hairline Outro (Living Breath)
Top hairline strip with 3 short verbs (`Compare / Verify / Export`) and a sliding accent indicator bar (`x` tween), quiet centered emblem (`scale 0.94 -> 1.0`, zero ripple) + `Montserrat 900` wordmark + tagline with the single `.ul-em` underline + unboxed `JetBrains Mono` repo URL. Wrap inner content in `#outro-breath` and apply a gentle `scale: 1.0 -> 1.02` (`sine.inOut`) through the exact end frame.

## 9. Static Liquid Glass Overlay (Optional)
Use strictly as a **static** frosted lens over crisp moving tiles (never animate blur):
```css
.liquid-glass-lens {
  background: linear-gradient(152deg, rgba(255, 255, 255, 0.62) 0%, rgba(245, 244, 238, 0.38) 55%, rgba(var(--accent-rgb), 0.08) 100%);
  backdrop-filter: blur(20px) saturate(200%);
  -webkit-backdrop-filter: blur(20px) saturate(200%);
  border: 2px solid rgba(255, 255, 255, 0.96);
  box-shadow: 0 34px 74px rgba(31, 30, 29, 0.13), inset 0 2px 0 rgba(255, 255, 255, 0.99);
}
```
