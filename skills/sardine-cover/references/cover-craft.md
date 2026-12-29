# Cover Craft Guide: README Banners & Website Embed Previews

Reference metrics and wiring rules for `sardine-cover`. Defaults can be overridden whenever the user requests another style or a project needs a distinct format.

## 1. Luminous Mist Diagonal (Unified Default)

Used by default for **both** project README hero banners (`1600x533`, `3:1` PNG) and website OG / social embed preview cards (`1200x630`, `1.91:1` PNG).

### Luminance Curve & Contrast Discipline
Maintain the full luminance arc from airy mist to deep obsidian so every sibling repository shares the same studio polish while keeping its own brand accent:
- **Top-left mist (`0%` to `14%`):** Bright pale tint of the brand hue (~85-92% lightness, e.g., `#CCF7EF`, `#B3F0C9`, `#F9D6D6`, `#F9E7A8`, `#CBF4E3`) plus a soft top-left radial spotlight so the glossy squircle app icon stands out sharply.
- **Upper-right brand glow:** Vibrant saturated accent radial glow behind the top edge of the product window.
- **Mid-left headline band (`45%` to `65%`):** Rich mid-to-dark brand shade (optional subtle left-center radial darken scrim) guaranteeing `>= 7:1` contrast behind pure `#FFFFFF` display type. Never allow pale mist to drift behind the upper line of white text.
- **Bottom obsidian ground (`82%` to `100%`):** Fall cleanly into `#050507` / `#060608` so the bottom descriptor and floating right-zone card anchor with crisp depth.
- **Anti-banding grain:** Overlay SVG `feTurbulence` fractal noise at `opacity: 0.042-0.048` with `mix-blend-mode: overlay`.

Avoid flat single-band washes where top-left and bottom-left sit close in lightness; those read muddy alongside high-contrast sibling banners.

### Left Zone Typography & Spacing (Strictly 3 Elements)
- **Element 1: Standalone glossy squircle app icon** (`62px` banner / `72px` OG, `border-radius: 15px` / `17px`, zero wordmark beside it, soft drop shadow + subtle top inner gloss).
- **Element 2: 2-line ALL-CAPS display headline** (`Figtree` `900`, `#FFFFFF`, `~68-72px` banner / `~62-64px` OG, `line-height: 0.96`, `letter-spacing: -0.025em`, `word-spacing: 0.04-0.05em`). Keep it to 3-5 punchy words (for example `ONE ICON.` / `SIX STYLES.`). Do not add a sub-paragraph under the headline.
- **Element 3: Tracked uppercase descriptor** (`bottom-left`, `12.5-13px`, weight `600`, `letter-spacing: 0.14em`, `rgba(255,255,255,0.80)`, prefixed with `APPNAME: ...`).

### Right Zone Product Window
- Pure `#FFFFFF` card (`border-radius: 16-18px`) with crisp header (neutral macOS dots, bold brand-accent app name + dark view label, monospace meta count on the right), deep soft shadow (`0 30px 72px rgba(2,10,10,0.56)`), and real assets/SVGs/screenshots from the repository.
- Overlapping secondary surfaces (mobile phone, dark theme dock, pose card, or export strip) must keep clean breathing room so rounded corners of primary content tiles are not clipped.
- For dark overlapping docks showing brand/monochrome icons, supply light/dark-adapted fills (never leave black icons invisible on `#0D1117`).

## 2. Saved Alternatives & Overrides

- **Dark Tactile Studio (`1600x533` PNG):** Deep brand-tinted charcoal backdrop with a sculpted physical domain prop sweeping behind a crisp floating white app window, glossy app icon + bold white wordmark lockup on top, and bold geometric white sentence-case headline below.
- **GitHub Profile READMEs (`<username>/<username>`):** Light/dark `<picture>` editorial SVG pairs (`1200x300`, `#fafaf8` light + `#0d1117` cool GitHub dark).
- **Animated pure-CSS SVG banners:** Available on explicit request (zero `<script>`, zero external `@import` fonts, `@media (prefers-reduced-motion: reduce)`).

## 3. Website Embed Preview Metadata (`index.html`)

Place the `1200x630` PNG at `public/og-preview.png` (and keep a matching copy under `assets/og-preview.png` if the repo mirrors assets there):

```html
<meta property="og:title" content="<Project>: <short value line>" />
<meta property="og:description" content="<1-sentence plain-English summary>" />
<meta property="og:type" content="website" />
<meta property="og:image" content="/og-preview.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="<Project>: <short value line>" />
<meta name="twitter:description" content="<1-sentence plain-English summary>" />
<meta name="twitter:image" content="/og-preview.png" />
```

## 4. Deterministic Rendering & Verification

- **Never invent garbled UI text:** Build HTML using real bundled local fonts (`@fontsource/figtree`, `@fontsource-variable/jetbrains-mono`), exact project icon SVGs, and Three.js WebGL when rendering 3D rigs.
- **Supersampled capture:** Capture at `2x` Retina (`--force-device-scale-factor=2`) with headless Chromium/Brave, then Lanczos downscale via `ffmpeg` to exact `1600x533` (banner) or `1200x630` (OG). Keep temporary HTML and scripts outside the target repository.
- **Zero AI-slop visuals:** Ban generic purple/blue blobs, decorative status-dot pills (`READY`/`LIVE`), invented telemetry claims, fake watermarks, and copyrighted third-party assets.
- **Verification checks:**
  - PNG covers: verify exact dimensions (`magick identify`), sample TL / mid-left / bottom hex values to confirm full-luminance contrast, and visually inspect every PNG via `read_file`.
  - SVG banners: run `node <sardine-cover-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify` and inspect light, cool dark (`#0d1117`), and reduced-motion PNGs.
