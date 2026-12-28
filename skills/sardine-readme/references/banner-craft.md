# README Banner & Website Embed Craft Guide

Final default visual system for repository README banners and website OpenGraph / social preview cards. Both defaults can be overridden anytime when the user requests another style or a project requires a different format.

## 1. Two Final Defaults

### Default A: README Header Banner (`1600x533`, `3:1` PNG): Dark Tactile Studio
Used by default at the top of project `README.md` files:
- **Canvas:** Deep brand-tinted charcoal backdrop (`#140606`, `#041412`, `#04140A`, or project-matched near-black) with a soft brand radial wash behind the hero stage and subtle grain (`0.025`).
- **Tactile Domain Prop:** One sculpted, brand-colored physical motif sweeping diagonally behind the floating white UI window (e.g., anodized shutter ribbon, frosted linen/glass sheet, 3D voxel cube cluster, acoustic soundwaves, fiber trace arcs, superellipse tiles, or stacked architecture plates).
- **Left Zone (`~41%`):** Glossy squircle app icon + bold white wordmark lockup **on top**, followed below by a bold geometric white **sentence-case** headline stating the core outcome.
- **Right Zone (`~57%`):** Crisp white floating app window/stage honoring real platform flexibility (desktop window, desktop + overlapping mobile phone, real 3D WebGL/Three.js rig, specimen catalog, or modular graph).

### Default B: Website Embed Preview / OG Card (`1200x630`, `1.91:1` PNG): Luminous Mist Diagonal
Used by default for `<meta property="og:image">`, Twitter/X `summary_large_image` cards, and GitHub Repository Social Previews:
- **Canvas:** `164deg` top-left-to-bottom-right diagonal gradient moving from an airy luminous brand mist at top-left (plus a vibrant saturated upper-right glow), through rich mid-to-dark brand tones behind the headline for strong contrast, into deep obsidian black (`#060608`) grounding the bottom, with subtle film grain (`0.045`).
- **Left Zone (`~44%`):** **Standalone glossy squircle app icon** (`72px`, no wordmark beside it) top-left, heavy bold white **ALL-CAPS** display headline middle-left, and tracked uppercase descriptor with app-name prefix (`APPNAME: ...`) bottom-left.
- **Right Zone:** Layered light-mode product UI mockups/devices bleeding cleanly off the bottom and right edges with soft depth shadows.

### Exceptions & Overrides
- **GitHub Profile READMEs (`<username>/<username>`):** Continue to support light/dark `<picture>` editorial SVG pairs (`1200x300`, `#fafaf8` light + `#0d1117` cool GitHub dark) unless the user asks for Dark Tactile Studio.
- **Animated pure-CSS SVG banners:** Available on explicit request (zero `<script>`, zero external `@import` fonts, `prefers-reduced-motion: reduce`, verified via `scripts/render-banner.mjs`).

## 2. Deterministic Rendering & Verification Standards

- **Render deterministically, never invent garbled UI text:** Prefer headless Chromium/Brave (`2x` Retina supersampling -> `ffmpeg` Lanczos downscale to exact `1600x533` / `1200x630`) using bundled local fonts (e.g., `@fontsource/figtree`), exact project icon SVGs, and Three.js WebGL for 3D models.
- **Wire web metadata:** On web apps, place `og-preview.png` under `public/` and add `og:title`, `og:description`, `og:type`, `og:image`, `og:image:width` (`1200`), `og:image:height` (`630`), `twitter:card` (`summary_large_image`), and `twitter:image`.
- **Zero AI-slop visuals:** Ban generic purple/blue blobs, decorative status-dot pills (`READY`/`LIVE`), invented telemetry claims, fake watermarks, and copyrighted third-party assets.
- **Verification Gate:**
  - PNG banners & OG previews: verify exact pixel dimensions (`1600x533` or `1200x630`) and visually inspect every generated PNG via `read_file` for contrast, legibility, clipping, and accurate product representation.
  - SVG banners (Profile or explicit SVG override): run `node <sardine-readme-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify` and inspect light, cool dark (`#0d1117`), and reduced-motion PNGs.
