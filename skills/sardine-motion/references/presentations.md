# Single-File HTML Presentations

Build calm, legible, zero-dependency 16:9 HTML slide decks that present smoothly in any browser and export cleanly to PDF.

## 1. Stage & Architecture

- **Single self-contained file:** Author as one portable `.html` file (inline CSS/JS, local relative assets only if needed) unless the project already uses a slide framework.
- **16:9 viewport-scaled stage:** Design on a `1920x1080` logical canvas scaled cleanly to fit any viewport with zero scrollbars and zero horizontal overflow (`overflow: hidden` in presentation mode).
- **Token inheritance:** Inherit `sardine-design` Airy Editorial tokens by default (crisp paper or dark charcoal stage, `1px` hairlines, restrained accent, zero decorative glows or badge walls), or override with the project's brand palette.

## 2. Navigation & Presenter Ergonomics

- **Full keyboard support:** `ArrowRight` / `Space` / `PageDown` (next), `ArrowLeft` / `PageUp` (previous), `Home` / `End` (first/last), `G` (slide overview grid), `N` (toggle speaker notes drawer), `Escape` (exit grid/notes).
- **URL hash sync:** Sync active slide index with `location.hash` (`#slide-1`) so reloads and direct links land on the exact slide.
- **Minimal chrome:** Thin hairline progress bar at the viewport edge and a subtle `tabular-nums` slide counter (`03 / 12`).

## 3. Slide Craft & Motion

- **One claim per slide:** Lead with a clear sentence-case headline, generous whitespace, and at most one focal visual, diagram, or concise list (`<= 5` bullets).
- **Distance legibility:** Keep body text large and high-contrast (`>= 4.5:1`); never shrink type to cram extra paragraphs onto a slide.
- **Purposeful choreography:** Use crisp SVG or GSAP step animations only when they clarify a sequence, architecture flow, or before/after comparison.
- **Reduced motion:** Under `@media (prefers-reduced-motion: reduce)`, snap slide changes and animated diagrams immediately to their settled end state.

## 4. Clean PDF Export (`@media print`)

- Configure `@page { size: 16in 9in; margin: 0; }` (or landscape A4) so every slide prints as one exact page (`break-after: page`).
- Hide interactive chrome, reveal all stepped diagram states in their final settled form, and verify the exported PDF pages visually before shipping.
