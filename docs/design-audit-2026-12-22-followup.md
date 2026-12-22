# Design Audit Report: CleanTheme follow-up (2026-12-22)

Follow-up to `docs/design-audit-2026-12-22.md`, run after the initial
commit (`4cd08b8`). Read-only audit. Contrast measured from the actual
`.colors` values. Line weights scanned across all shipped SVG frames.
Live rendering was not measured: CleanTheme is installed but not yet
activated on this machine (no `ColorScheme` key set in `kdeglobals`),
so panel/dialog appearance is inspected, not visually verified.

**Overall Score**: 85/100 (Good)
**Files Audited**: 39 repository files (32 under `src/`, plus DESIGN.md, README.md, install.sh, LICENSE), installed copies spot-checked identical to `src/`
**Findings**: 0 P0, 0 P1, 3 P2, 4 P3

### Category Scores

| Category | Score | Key Issue |
|---|---|---|
| Accessibility | 82/100 | Light inactive text 3.69:1 on Window (deliberate muting) |
| Theming | 88/100 | Selection-token drift between system schemes and desktoptheme `colors` |
| Anti-patterns | 90/100 | Editor leftover elements in copied Breeze SVGs (never rendered) |
| Performance | N/A | Previews are 960x540 PNGs, 4.6-5.2 KB; frames compress like Breeze |
| Responsive | N/A | Desktop theme, no viewport layout |

### P0 / P1 Findings

None open. Re-measured after the previous audit's fixes: every
Normal/Link/Active/Positive/Negative/Neutral pair on Window, View,
Button, Header (both states), and Tooltip passes WCAG AA (4.5:1) in
both variants. Focus decoration also passes WCAG 1.4.11 non-text
contrast (3:1): 4.76:1 against Window and 5.43:1 against View in light;
6.16:1 and 7.08:1 in dark.

### P2 Findings

1. **Light inactive text below AA if used for real content**:
   `src/color-schemes/CleanTheme.colors:37` ForegroundInactive
   #707D8A is 3.69:1 on Window and 4.21:1 on View. Inactive components
   are exempt under WCAG, and the muting is by design, but it fails if
   inactive-colored text carries meaning. **Fix** (optional): darken to
   about #5F6B78.
2. **Light header tone is close to window**: header #ECEEF0 vs window
   #EFF0F1 (`DESIGN.md:56`). The header/window step is only 3 levels;
   separation relies on the view surface. Acceptable, confirm visually.
3. **GTK and Qt widget frames unchanged**: GTK apps keep Breeze GTK and
   Qt frames keep the Breeze QStyle, so those surfaces will not carry
   the CleanTheme accent. Known v1 scope limit (DESIGN.md), not a defect.

### P3 Findings

1. **Selection-token drift in desktoptheme `colors`**:
   `src/desktoptheme/clean-light/colors:67` and the dark equivalent have
   no Selection BackgroundNormal and use bright semantic foregrounds
   (Positive #27AE60 class values) where the system schemes use darker
   selection-specific ones. Inherited Breeze truncation, rarely visible,
   but the two files disagree. **Fix**: add Selection
   BackgroundNormal (light 33,111,163; dark 31,78,107) and copy the
   system selection semantic foregrounds into both desktoptheme files.
   Related minor drift: light Button BackgroundNormal is 252,252,252 in
   the system scheme but 247,247,247 in the desktoptheme file.
2. **Editor leftovers in frame SVGs**: e.g.
   `src/desktoptheme/clean-light/widgets/panel-background.svg:96`
   (`path838`, yellow fill, 2-unit stroke) and `:140` (`text1204`, a red
   Impact-font design note about mask corners). Both are root-level
   elements outside every slice/shadow group, verified by ancestor
   inspection, so Plasma FrameSVG never renders them. Present in 9 of
   the shipped SVGs inherited from Breeze. **Fix** (optional hygiene):
   delete root-level elements that are not defs/styles/hint/mask/slice
   groups, then re-run install test.
3. **Generated preview mocks**: `contents/previews/preview.png` in both
   look-and-feel packages are simple generated rectangles (960x540),
   not screenshots. Replace after live activation.
4. **Solid panel variants have no hairline**: Breeze `solid/` frames
   ship no edge strips, so solid panels/dialogs have no boundary line
   at all. Consistent with the thin-line brief; may blend into a
   same-toned wallpaper.

### Quick Wins (< 30 min each)

- Align desktoptheme selection tokens with the system schemes (finding P3-1).
- Strip root-level editor elements from the 9 inherited SVGs (P3-2).
- Darken light ForegroundInactive to #5F6B78 (P2-1).

### Comparison to Previous Audit

Previous overall: 86/100. This audit: 85/100. No regressions: the theme
sources are unchanged since the fixes verified in the first audit, and
all P1 fixes still measure as passing. The 1-point difference is from
deeper inspection finding token drift and SVG leftovers that the first
audit did not scan for. Still outstanding from before: live visual
activation check (theme installed, not yet activated).
