# Anti-Slop Visual Craft, Patterns & Copy

Use this module when designing, auditing, or distilling UI layouts and copy on top of `sardine-design`'s solid `#FFFFFF` / `#0A0A0A` high-contrast baseline.

## 1. Visual Slop Bans

- **Old AI defaults:** Unmotivated purple/indigo gradients, starter theme leftovers, gradient text, neon glows/blurs, stacked glassmorphism, sparkle icons hijacking search/toolbars, emojis-as-icons, stock Lucide feature icons (`Zap`, `Rocket`, `Shield`, `TrendingUp`), `> 2` box nesting levels, hardcoded `New`/`Beta`/`Hot` pills.
- **Calm AI defaults:**
  - **Muddy off-white / gray section washes:** Tinting page grounds `#FCFBF9` or alternating `#F7F8FA` gray bands instead of solid `#FFFFFF` (`#0A0A0A` dark) with crisp `1px` hairlines and high-contrast ink.
  - **Uniform card soup:** Identical rounded cards with `shadow-sm` everywhere; use unboxed `1px` hairlines directly on solid ground.
  - **Left accent stripes (`edge-stripe`):** Thick colored `border-left` bars on cards/rows (exempt blockquotes, alerts, toasts, focus rings, active nav rails, timeline rails).
  - **Pill & badge soup:** Bordered status pills, tag chips, provenance boxes, and category/count capsules anywhere in tables, headers, or cards. Use plain typography, inline color-paired text, Pebblicons icons, or visual gauges instead.
  - **Cramped text-wall dashboards:** Wall-to-wall multi-column text spreadsheets lacking outer whitespace (`>= 28-40px`), open gutters (`>= 20-28px`), focal hierarchy, or real-data visual encoding.
  - **Icon tiles on rows, decorative `01/02/03` numbering, circular status/bullet dots:** Strictly banned. Use plain text, `tabular-nums`, `#seq` indexes, or uniform geometric icons.
  - **Eyebrow / kicker spam & accent-word headlines:** `0` eyebrows in apps, max `1-2` on sites. Keep headers monochrome (no colored or italic-serif gimmick words).
  - **Template punctuation & cliché chrome:** Middle-dot metadata chains, trailing `->` arrows on every button, `"Welcome back, <Name>!"` + 3 sparkline KPI cards with no baseline (`+12%` vs what?), fake macOS 3-dot code headers, arbitrary pixel nudges, and subtitles restating headings.
- **Logo-Cover Test:** Cover the logo and product name. If the screen could belong unchanged to banking, fitness, and to-do apps, ground typography, density, and controls in the real domain.

## 2. Structural Patterns & Distillation

- **Never nest modals:** Replace stacked dialogs with inline searchable token/combobox inputs, `<details>` progressive disclosure, drawers/sheets, dedicated routes, or non-blocking undo toasts.
- **Zero pills & visual-first encoding:** Communicate status, provenance, and comparisons using clean typographic scale, inline semantic color + plain text, Pebblicons icons, and modular widget-like data visuals (radial arcs, Bézier flow diagrams, Pareto/scatter charts, proportional bars, stepped timelines) separated by generous negative space (`>= 20-28px`). Reserve bordered callout containers strictly for actionable system alerts or errors. Always pair color with text.
- **Full-row clickable nav lists:** Wrap master-detail rows in semantic `<a href>`/`<button>` (`min-height: 44px`) with a trailing `>`. Keep secondary actions (delete/menu) as distinct siblings. Exempt copyable/editable data grids.
- **Two-pass distillation:**
  - *Pass 1 (chrome):* Remove greeting banners, filler KPI rows, wrapper cards, duplicate actions, and dead margins.
  - *Pass 2 (row/copy):* Remove redundant filter tabs, repetitive row subtext, nominal badges, and restating subtitles.
- **Marketing (`Persuade`) rules:** Self-contained hero above the fold (`1280x800`, `1440x900`) with 5-second clarity and real product UI/spec; equal container edges; no apologetic captions (`"Illustration"`); real visuals only; purposeful 3D/shaders only.

## 3. Plain Copy & Truthfulness

- **Delete noise:** Cut narrating sentences (`"Click the button below to export"`), reassurance clutter (`"No credit card · Cancel anytime"` under every CTA), and cutesy nav labels (`"Room to breathe"` -> `Storage`).
- **Actionable labels:** Verb + object buttons (`Save API key`, `Export CSV`, `Place order`), never `Submit`, `Continue`, or `Learn more`. Specific errors: state what failed, why, and the next step (never `"Oops! Something went wrong!"`).
- **Hard bans:**
  - *Buzzwords:* `elevate`, `unlock`, `unleash`, `empower`, `harness`, `supercharge`, `seamless`, `effortless`, `cutting-edge`, `revolutionary`, `transformative`, `holistic`, `next-gen`, `world-class`, `best-in-class`, `game-changer`, `bespoke`, `synergy`, `leverage`, `reimagine`, `powerful`, `robust`, `all in one place`.
  - *Stock lines & residue:* `"In today's fast-paced world"`, `"Whether you're A or B"`, `"Join thousands of"`, `"Trusted by teams worldwide"`, `"Say goodbye to"`, `lorem ipsum`, `[Company Name]`, raw markdown.
  - *Punctuation & voice:* Zero `U+2014` em dashes, no exclamation-mark personality, no dead metaphors (`hub`, `ecosystem`, `journey`), no trailing `-ing` riders, zero virtue adjectives (`honest`, `calm`, `quiet`, `actually`, `thoughtful`, `intentional`), max 1 contrast frame, no staccato slogans (`"Plan. Track. Ship."`).
  - *AI default cast names (invented fixtures only):* `Elara`, `Priya`, `Okafor`, `Fieldnote`, `Kestrel`, `Halcyon`, `Brightloop`, `Acme`, `Northwind`, `Lumen`, `Nimbus`, `Apex`, `Zenith`, `Vertex`.
- **Over-correction traps:** Zero em dashes should yield colons/periods/parentheses (not comma splices); cutting hype should yield facts (not `"calm/quiet"`); being specific must never invent batch numbers or percentages.
- **Self-checks:** Read aloud (delete embarrassing lines) and swap a rival's name into the hero headline (if still true, sharpen differentiators).
- **Truthfulness invariants:** Failed fetch != empty state (show explicit error + `Retry`); never sum a single page as a global total; match freshness timestamps to reality (never call cached data `"Live"`); zero fabricated stats, testimonials, logos, or false privacy claims.
