# Cream Studio + Sardine Motion: Shot Patterns

All recipes assume a `1920x1080` `#main` canvas driven by a paused GSAP timeline (`gsap.timeline({ paused: true })`) exposed on `window.__timelines["main"]`. All cards stay straight (`0deg`), aligned to a shared `1600px` centered grid (`left: 160px`). Zero blur tweens, zero traffic-light dots, zero status dots, zero decorative pills, zero italic/serif swaps, zero `U+2014` em dashes.

## 1. Unified Warm Cream Canvas (Swappable Brand Accent)
```css
.cream-bg {
  background:
    radial-gradient(ellipse 56% 52% at 92% 8%, rgba(var(--accent-rgb), 0.14), transparent 70%),
    #F5F4EE;
}
```
Default accent is Gold (`#F2C200` / text `#B38000` / sweep `rgba(242, 194, 0, 0.34)`). Swap cleanly to each product's single real brand accent (for example, Pebble Teal `#0B7A6E` or Lineproof Emerald `#16A34A`).

## 2. Single-Font Headline + Animated Highlighter Sweep
Keep `Montserrat 900` (`-0.04em`) on the entire headline. Sweep a soft accent bar (`rgba(var(--accent-rgb), 0.22-0.34)`, `scaleX: 0 -> 1`) behind a single keyword, or draw a crisp descender-clear underline (`bottom: -6px; height: 5px`).

## 3. Static Liquid Glass Overlay (Zero Animated Blur Tweens)
Use frosted specular glass strictly as a **static** surface over crisp moving icons or cards so content visibly refracts underneath without per-frame `filter: blur()` tweens (`data-motion-blur` stays off):
```css
.liquid-glass-lens {
  background: linear-gradient(152deg, rgba(255, 255, 255, 0.62) 0%, rgba(245, 244, 238, 0.38) 55%, rgba(var(--accent-rgb), 0.08) 100%);
  backdrop-filter: blur(20px) saturate(200%);
  -webkit-backdrop-filter: blur(20px) saturate(200%);
  border: 2px solid rgba(255, 255, 255, 0.96);
  box-shadow: 0 34px 74px rgba(31, 30, 29, 0.13), inset 0 2px 0 rgba(255, 255, 255, 0.99);
}
```

## 4. Quiet Non-Rippled Brand Lockup
Rounded emblem holding the product's real mark. Enter with `scale: 0.94 -> 1.0` and `opacity: 0 -> 1` (`0.38s`, `expo.out`). Never draw expanding rings, halos, or pulses around icons.

## 5. Grounded Dark Prompt / CLI Window (No Traffic Lights)
Centered or split `#1A1B1F` window (`border: 1.5px solid #2C2E36`, `border-radius: 22px`) with a plain `JetBrains Mono` path header (`product / cli`), live typed prompt where caret stays flush via `textContent = str.slice(0, Math.round(n))`, and clean output rows. Keep long commands on one clean line. No red/yellow/green macOS dots.

## 6. Aligned 2x2 Signal Grid & Pre-Mounted Style Morph Grid
Four or more equal white cards (`#FFFFFF`, `border: 1.5px solid #E3DFD4`, `gap: 20-32px`, `border-radius: 20-24px`) in a strict `1600px` grid. For multi-variant or spotlight swaps, pre-mount every variant layer inside each tile and toggle via GPU `opacity` + `scale` (never swap `innerHTML` during scrubbed HyperFrames rendering).

## 7. Straight Horizontal Dotted-to-Accent Routing Conduit
One clean horizontal SVG dotted line (`#CFCBC0`, `stroke-dasharray="2 16"`) overlaid by a solid accent progress path (`pathLength="100"`, `stroke-dasharray="100 120"`, `stroke-dashoffset="110"`, `visibility: hidden` until animated) passing through evenly spaced nodes aligned directly above equal-height white cards.

## 8. Hairline-Divided Metrics Strip + Strikethrough Payoff
Single white container (`left: 160px`, `width: 1600px`, `4-5px` accent top bar, `1.5px solid #E3DFD4` vertical column dividers) displaying 3 to 4 clean `Montserrat 900` or `JetBrains Mono` numbers with concise labels beneath. Finish any friction hook with a crisp `#D94247` horizontal strike line (`scaleX: 0 -> 1`).

## 9. Quiet Outro Lockup
Same centered emblem + `Montserrat 900` wordmark + short two-part tagline with the closing word in darkened brand accent ink + unboxed `JetBrains Mono` repo URL. Settle silently while music fades smoothly over the final `3.0s`.
