# Design Audit Report: CleanTheme (2026-12-22)

Adapted from the design-audit skill to a KDE theme: web categories
(responsive, web performance) do not apply directly and are marked N/A.
Contrast was measured from the actual `.colors` values (WCAG 2.x relative
luminance), not estimated. Line weights were inspected in the SVG sources.

**Overall Score**: 86/100 (Good)
**Files Audited**: 32 source files under `src/` (2 color schemes, 2 desktoptheme `colors`, 18 SVG frames, 4 metadata/defaults sets, 2 previews)
**Findings**: 0 P0, 0 P1 open (3 P1 found and fixed in the audit pass), 3 P2, 2 P3

### Category Scores

| Category | Score | Key Issue |
|---|---|---|
| Accessibility | 82/100 | Light inactive text 3.69-4.21:1 (deliberately muted) |
| Theming | 90/100 | Tokens consistent; light header surface is close in tone to window |
| Anti-patterns | 92/100 | Thick frame lines removed; no gradients/glass/pill shapes added |
| Performance | N/A | Theme files are small; SVGZ frames compress like Breeze |
| Responsive | N/A | Desktop theme, no viewport layout |

### P1 Findings (found, fixed in audit pass)

1. **Light semantic colors failed AA on light surfaces**: Breeze
   ForegroundPositive #27AE60 was 2.87:1 and ForegroundNeutral #F67400
   was 2.83:1 on View; Negative was 4.26:1.
   **Fix applied**: light Positive #1E7A46 (5.35:1 on View),
   Neutral #B04E00 (5.34:1), Negative #C0392B (5.44:1);
   dark Negative #F0735C (passes on all dark surfaces, lowest 4.88:1).
2. **Light accent on Window was 4.08:1**: **Fix applied**: accent
   deepened #2A7AB0 to #216FA3 (4.76:1 on Window, 5.43:1 on View,
   white-on-selection 5.43:1).
3. **Light Header surface broke the above**: on Breeze header #DEE0E2 the
   fixed colors were 4.03-4.11:1. **Fix applied**: header background
   lightened to #ECEEF0 (all pairs 4.59:1 or better).

After fixes, every Normal/Active/Link/Positive/Negative/Neutral pair on
Window, View, Button, Header, and Tooltip surfaces passes WCAG AA
(4.5:1) in both variants, verified by recomputation.

### P2 / P3 Findings

- **P2, Accessibility**: light ForegroundInactive is 3.69:1 on Window
  and 4.21:1 on View. Inactive text is intentionally muted (WCAG exempts
  inactive components), but it is below AA if used for real content.
  Inherited from Breeze (#707D8A). Fix if desired: darken to ~#5F6B78.
- **P2, Theming**: light Header (#ECEEF0) is only 3 levels darker than
  Window (#EFF0F1). Separation relies on the view/header tonal step
  instead. Acceptable, watch in live use.
- **P2, Scope**: GTK applications keep the Breeze GTK theme and Qt frames
  keep the Breeze QStyle. Expected in v1 (see DESIGN.md), but GTK apps
  will not match CleanTheme accent exactly.
- **P3, Anti-patterns**: solid Plasma variants have no edge strips at
  all in Breeze, so solid panels/dialogs have no hairline. Consistent,
  but panels may blend into a same-toned wallpaper.
- **P3, Theming**: look-and-feel previews are simple generated mocks,
  not screenshots of the installed theme.

### Quick Wins (< 30 min each)

- Darken light ForegroundInactive to #5F6B78 if inactive labels feel faint.
- Replace generated previews with real screenshots after install test.

### Comparison to Previous Audit

None. First audit.
