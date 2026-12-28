---
name: sardine-icon
description: "Design app icons, logos, and brand marks using a mandatory 3-version trio (App-Icon Craft, Logo-Design Vector, Sardine Hybrid) with proof sheet selection."
license: MIT
metadata:
  version: "1.0.0"
---

# Sardine Icon (v1.0.0)

Design crisp, ownable app icons, logos, and favicons by always delivering **three distinct directions** side-by-side and pausing for user selection before building export kits.

## 1. Fast Discovery

Inspect existing brand assets, palette tokens, and product metadata in the repo first. If no brief is provided, ask at most 3 short questions (product + 3 adjectives, primary brand accent, target platforms) or state concise assumptions and build the trio immediately.

## 2. Mandatory 3-Version Trio (Always Build All 3)

Write three real, distinct SVG files (`viewBox="0 0 256 256"`) before exporting anything:

1. **Version A (`v1-app.svg`: App-Icon Craft):** Layered, tactile platform app icon with clear foreground/background depth, subtle directional lighting, and clean silhouette for `1024px` and `64px` squircles. Keep preview masks/shadows outside the master SVG.
2. **Version B (`v2-logo.svg`: Logo-Design Vector):** Pure geometric brand mark built on one ownable metaphor, minimal vector primitives, real negative space (`fill-rule="evenodd"`), zero `<text>`, zero filters, zero rasters. Built to survive `16px` monochrome and reversed.
3. **Version C (`v3-sardine.svg`: Sardine Hybrid):** Fuses A's tactile app-icon presence + B's crisp geometric vector silhouette + `sardine-design` high-contrast discipline (single real brand accent, crisp neutral surface, zero AI-slop glow/bloat, razor-sharp from `16px` favicon to `512px` squircle).

## 3. Visual Proof Sheet & Selection Stop-Gate

Render all 3 versions side-by-side (`192px` hero, `64px` light/dark, `16px` light/dark + SVG primitive audit):
```bash
python3 <skill-dir>/scripts/trio-sheet.py \
  --a v1-app.svg --b v2-logo.svg --c v3-sardine.svg \
  --title "<Project> Icon Concepts" \
  --ideas "<one-line A>" "<one-line B>" "<one-line C>" \
  --out trio-sheet.png
```
Inspect `trio-sheet.png` via `read_file` and fix any clipping, weak `16px` gap, or imbalance before showing it. Present the sheet with 1 line per concept, 1 honest recommendation, and **STOP until the user picks A, B, C, or a remix**.

## 4. Final Export Package (Only After Selection)

After the user chooses (or approves a remix), export only what they need:
- Master vector `<slug>.svg`, `favicon.svg`, `icon-512.png`, `apple-touch-icon.png` (`180x180`), and optional monochrome/reversed SVGs.
- Optional native Apple `.icon` bundle or full logo kit via the local toolboxes documented in [references/trio-craft.md](references/trio-craft.md).

**Iron Gate:** Never skip rendering the 3-version trio sheet, never build full export kits before user selection, never ship live `<text>` or filters in final vector marks, and never copy trademarked library marks.
