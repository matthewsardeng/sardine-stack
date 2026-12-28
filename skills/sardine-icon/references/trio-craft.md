# Sardine Icon: Trio Craft Guide & Optional Local Toolboxes

Load this reference during optical refinement or final multi-format export after the user selects a direction (A, B, C, or remix).

## 1. The 3-Version Trio Design Rules

- **Version A (`App-Icon Craft`):** Built for a squircle/platform icon container (`rx ~ 22%` preview mask, unrounded square master). Use crisp foreground + background separation, subtle directional lighting (soft vertical/diagonal gradient + clean inner rim), and legible geometry at `64px` and `1024px`. Never bake preview drop shadows or rounded masks inside the master SVG viewBox.
- **Version B (`Logo-Design Vector`):** Pure identity mark. One ownable metaphor, minimal geometric primitives, consistent stroke weights/radii, real negative space (`fill-rule="evenodd"`), zero `<text>` elements, zero SVG `<filter>` blur/glow, zero embedded rasters. Test monochrome and reversed readability at `16px`.
- **Version C (`Sardine Hybrid`):** Unites A's tactile app-icon presence with B's clean geometric silhouette and `sardine-design` discipline: single real brand accent + crisp neutral ink/surface, zero decorative glow/noise/slop, razor-sharp from `16px` favicon to `512px` squircle.

## 2. Optical Refinement Checklist

- **Scale survival:** Gaps and negative-space cuts must stay clearly open at `16px` and `24px`.
- **Optical overshoot:** Push curved and pointed edges `1-3%` past flat edges so they look optically aligned.
- **Optical centering:** Balance visual mass slightly above geometric center (`-1%` to `-2%` Y) when a mark is bottom-light.
- **Reversed thinning:** Thin light-on-dark marks slightly so irradiation does not bloat strokes.
- **Junctions & literalism:** Remove stray notches, slivers, and near-miss angles (stick to `0/15/30/45/60/90` deg where structural). Avoid clip-art literalism.

## 3. Optional Local Toolboxes (Invoked on Demand)

When installed on the machine, reuse these existing toolboxes instead of rewriting scripts:

- **Logo reference library & variant exporter (`logo-design`):**
  - Path: `~/.agents/external-repos/kaankiziltug__logo-design-skill/skills/logo-design/scripts/`
  - `search_library.py --subject <thing> --format paths` (1,400+ study marks, never trace)
  - `svg_audit.py <mark.svg>` (checks live text, rasters, filters, angles, tiny details)
  - `export_variants.py <mark.svg> --mono "#HEX" --icon-bg "#HEX" --web-icons` (favicon.ico, PNGs, webmanifest, mono/reversed SVGs)
- **Layered Apple Icon Composer packager (`app-icon-gen`):**
  - Path: `~/.agents/skills-archive/app-icon-gen/scripts/`
  - `author_icon.mjs` / `verify_icon_package.mjs` (Node.js 22+, `.icon/Assets` + `icon.json` for iOS/macOS/watchOS bundles)

## 4. Honesty & IP Notes

- Trademark clearance is outside design tooling; recommend a reverse-image and trademark database search for commercial launches.
- Construct custom letterforms as vector paths in final marks (no live `<text>`).
