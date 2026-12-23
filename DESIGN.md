# CleanTheme design spec

Clean, professional KDE Plasma themes for Fedora 45 (Plasma 6.8), built from
Windows/Fluent design *principles* (hierarchy, tonal separation, restrained
accent, consistent elevation) without copying Windows visuals. Derived from
Breeze (LGPL), so this project is LGPL-2.0-or-later. Research basis:
`docs/research-plasma6-theme.md`.

## Products

- `CleanTheme` (light) and `CleanThemeDark` (dark): KDE color schemes
  (`*.colors`, complete role sets for apps + shell) plus sparse Plasma
  desktoptheme overlays. Equal polish in both variants.
- Look-and-feel packages setting the color scheme, desktoptheme, Breeze
  window decoration, and `BorderSize=Tiny`, included only if the local
  Plasma 6.8 look-and-feel defaults format confirms cleanly during the build;
  otherwise the install script offers the same settings as an explicit,
  optional `kwriteconfig6` step.
- `install.sh` / `uninstall.sh`: user-local install to `~/.local/share`,
  idempotent, no sudo. Uninstall removes only CleanTheme files.

## Principles

1. **Tone separates, outlines rarely do.** View, Window, and Button are
   tonal steps. A boundary gets at most a 1px hairline, and only where tone
   alone is not enough.
2. **Three elevation levels only:** view < window/button < dialog/popup.
   Depth from tonal step plus one soft shadow, never stacked borders.
3. **One accent, everything else neutral.** A restrained Fedora blue.
   The focus ring is the only 2px element in the system.
4. **No thick lines.** Plasma panel/dialog frames keep their 9-slice
   geometry and corner radii (the center slice is also 0.85 opacity, so
   slice thickness is not a tonal band; shrinking corners 6x6 to 2x2 would
   square off dialogs). The visible heavy line is the 1-unit edge-strip
   paths (0.85 opacity on panel bottom/left/right in Breeze) plus the
   shadow gradients, so CleanTheme softens strip opacity to 0.35 and
   shadow groups to 0.6. Qt app frames (Breeze QStyle) and KWin window
   borders are separate systems; the theme sets KWin `BorderSize=Tiny`
   and does not pretend desktoptheme SVGs control them.
5. **Inherit, do not reinvent.** Breeze corner radii, spacing metrics, and
   typography are inherited in v1. No pill shapes, no Fluent surfaces.

## Tokens (targets, verified by contrast audit in Step 4)

Normal-text foreground/background pairs must reach WCAG AA contrast
(4.5:1) in both variants; inactive/disabled text is exempt by design but
must stay legible at 3:1.

Light:

| Role | Value |
|---|---|
| Window background | #EFF0F1 (239,240,241) |
| View background | #FFFFFF (255,255,255) |
| Button background | #F7F7F7 (247,247,247) |
| Header background | #EFF0F1 (239,240,241), same as Window after line-dimming flattening; all header text pairs still pass AA at this tone |
| Foreground normal | #232629 (35,38,41) |
| Foreground inactive | #5F6B78 (95,107,120), darkened so inactive text passes AA |
| Accent / selection | #216FA3 (33,111,163), deepened after contrast audit |
| Link | #1E66A1 (30,102,161) |

Dark:

| Role | Value |
|---|---|
| Window background | #202328 (32,35,38) |
| View background | #1B1E21 (27,30,33), flattened toward Window for line dimming |
| Button background | #26292D (38,41,45) |
| Header background | #23262A (35,38,42) |
| Foreground normal | #FCFCFC (252,252,252) |
| Foreground inactive | #A1A9B1 (161,169,177) |
| Accent / selection | #1F4E6B (31,78,107) background, #7FB8E4 (127,184,228) for links/active text on dark |
| Link | #5EA9DD (94,169,221) |

Navy (added after dark was found too harsh and light too bright; surfaces
sit between the two, closer to dark in structure. After live feedback
that a neutral lighter-dark, then a soft blue-grey tint, were both
wrong, Navy surfaces now use the hue of #1E5BCF (219 degrees) at 50
percent saturation at the darkened lightness levels, so Navy is a navy
blue theme; the selection background is #1E5BCF itself):

| Role | Value |
|---|---|
| Window background | #20365F (32,54,95) |
| View background | #1C3054 (28,48,84) |
| Button background | #203660 (32,54,96) |
| Header background | #1E335A (30,51,90) |
| Foreground normal | #F5F6F7 (245,246,247) |
| Foreground inactive | #C3C9D1 (195,201,209) |
| Accent / selection | #1E5BCF (30,91,207) background, Link/Active #9BCEF2 (155,206,242) |
| Link | #9BCEF2 (155,206,242) |

Navy surfaces sit at mid luminance, where saturated Breeze semantic
colors cannot reach AA contrast. Navy therefore uses pale pastel
semantics (positive #8FE3B0, negative #FFB8AB, neutral #FFCF7D, visited
#D8BEF7), verified to pass AA on every Navy surface including inactive
text. The pale palette is also what makes the variant feel mild.

Semantic colors are Breeze-derived but adjusted after audits, enforced
by `tools/validate.py` in CI: light positive #1E7A46, neutral #B04E00,
negative #C0392B (Breeze originals failed AA on light surfaces); dark
negative #F0735C; light visited darkened to #743AB8 and dark visited
lightened to #D8BEF7 (Breeze visited failed AA in both); light inactive
darkened to #5F6B78. Selection-section semantics use pale tints in all
variants, since Breeze's dark-on-blue selection colors fail against
the deepened accent backgrounds.

Line dimming (after live Dolphin feedback): surface tones are flattened
so separator lines the Breeze QStyle derives from palette steps become
faint tonal shifts instead of visible lines. Dark View moved from
#141618 to #1B1E21 (Window/View step now 5 levels), Header and Button
moved down toward Window, alternate row shading steps narrowed, and the
`[WM]` decoration backgrounds matched to the window background so the
Tiny outer border blends in. Light mirrors this (Header equals Window
tone, Button aligned at #F7F7F7 in both scheme files, alternate steps
narrowed). Look-and-feel defaults also set
`ToolBarDrawItemSeparator=false` in breezerc. Focus rectangle and
selection outline are intentionally unchanged. All text pairs re-verified
at WCAG AA after flattening.

## Scope

In v1: `*.colors` schemes, desktoptheme `metadata.json`/`plasmarc`/`colors`,
thinned `widgets/panel-background` and `dialogs/background` SVG frames,
look-and-feel defaults if clean, install/uninstall scripts, README.

Out of scope: Aurorae window decoration, GTK theme fork, icon theme,
Kvantum style, fonts, SDDM/Plymouth. Each is a possible later package,
not a v1 deliverable.

## Risks and open questions

- `kpackagetool6 -i` may require `KPackageStructure: Plasma/Theme` even
  though shipped metadata omits it. Build includes the key only if local
  validation shows it is needed; install script falls back to plain copies.
- `solid/` vs `translucent/` selector behaviour on 6.8.4 is unverified;
  frame overrides are placed to match the Breeze `default` layout and
  verified by install test, not assumed.
- Whether `BorderSize=Tiny` passes through look-and-feel defaults is
  unverified (research open question). If it does not, the install script
  sets it directly and the README says so.
