# Bright Studio Style, Typography & Framing Rules

Go-to visual contract extracted from the approved Lineproof V3 demo rendered in `~/.sardine-motion-studio`. Adapt the accent color to the active project via `engine/studio/src/system/theme.ts` while keeping the studio clarity, typography precision, and smooth choreography intact.

## 1. Go-To Visual System (`MY_STYLE.preset = "lineproof"`)

- **Bright Studio Surface:** `StudioBg variant="studio"` (clean sunlit white `#FFFFFF` to `#F2F4F3`). On reveal beats, layer `gallery/glass-panel-wide-2.jpg` (`opacity: 0.42`) with a gentle continuous scale breathe (`1.0 -> 1.04`).
- **Floating Product Cards:** `StudioUiCard` (`#FFFFFF` frame, `12px` padding, `28px` outer radius, `18px` inner screen radius, `shadow.float`, subtle `1px` border) paired with `ContactShadow`.
- **Color Palette:** `#0A0A0A` primary ink, `#4A4A4A` secondary text, `#737373` muted labels, `#16A34A` primary accent, `#4ADE80` bright positive highlight, `#BBF7D0` marker sweep. Avoid heavy all-black slide decks unless explicitly requested.
- **Typography:**
  - `Plus Jakarta Sans` 800 for headlines, UI labels, and single-line `Steps`/`Chat`/`Compare` text.
  - `Instrument Serif` italic (`1.08x` scale, `400` weight) strictly for accent emphasis words inside `Headline`.
  - `JetBrains Mono` for metrics, timestamps, and technical identifiers.
  - Fonts live locally in `engine/studio/public/fonts/` (zero external CDN requests).

## 2. Non-Negotiable Block & Alignment Fixes

1. **`Headline` (reading order + baseline lock):**
   - Animate words strictly left-to-right (`start + wordIdx++ * stagger`). Never delay `*accent*` words past subsequent words.
   - Use `display: "flex"; alignItems: "baseline"` on each line and `overflow: "clip"` (not `overflow: "hidden"`) on each word mask box so `Instrument Serif` italic aligns flush on the `Plus Jakarta Sans` baseline with zero clipping.
2. **`WordReveal` (symmetric highlighter pills):**
   - Render trailing spaces **outside** the highlighted word wrapper so single key words never bleed onto the next word.
   - Use zero `skewX` slant, symmetric horizontal padding (`-fs * 0.14`), clean rounded corners (`fs * 0.18`), and generous row gap (`lineHeight: 1.44`, `marginBottom: fs * 0.16`) so multi-line pills never touch vertically.
3. **`Chat` (zero layout jump):**
   - Never conditionally `return null` for future bubbles inside a flex column. Pre-reserve every row's exact final height from frame 0 in a top-aligned container so settled bubbles stay pixel-locked as replies arrive.
   - Use subtle sender labels (`ISP Support` / `You`), compact typing-dots pill crossfade, and concise single-line text (no orphan words).
4. **`Steps` (locked bar + single-line labels):**
   - Separate initial entrance (`enterAt`) from active step transition (`at`) so advancing `1 -> 2 -> 3` never flashes or drops the bar.
   - Use `width: 240` per label column (`margin: "0 120px"` track) and `whiteSpace: "nowrap"`.
5. **Restrained `Sticker` callouts:**
   - Use tilted `Sticker` pills (`accent` emerald or `card` white with accent ink) sparingly (at most 1-2 per UI showcase scene) for genuine human takeaways (`Lower is faster`, `Router healthy`, `Verified offline`). Keep decorative badge spam, fake telemetry grids, and uppercase eyebrow tags banned.

## 3. Real UI Capture, Framing & Motion Physics

- **Unclipped real captures only:** Capture at 2x (`2560x1600`) with scrollbars hidden and render inside `StudioUiCard` (`padding: 12px`) with all 4 rounded corners intact. Never redraw fake dashboards.
- **Keep zoomed UI clear of footer captions:** Keep `<Camera>` zoom moderate (`<= 1.12x` on full-card scenes) so cards and stickers never collide with headlines or bottom captions.
- **Overlapping transitions:** Wrap scenes in `SceneTransition` with `OVERLAP = 10` beat frames (slightly faster exit fade than entry fade) using smooth `opacity`, gentle `blur`, and subtle `scale`. Never cut abruptly via a mid-scene boolean state flip.
- **Cursor-driven interactions:** Place `StudioCursor` and emerald click ripple inside the exact inner screen bounds of `StudioUiCard` so `<Camera>` motion moves card, button, cursor, ripple, and spring modal together in lockstep.
- **Prose hygiene:** Plain everyday English and zero `U+2014` em dashes everywhere.
