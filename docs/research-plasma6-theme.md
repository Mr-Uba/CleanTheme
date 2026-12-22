# Plasma 6 Theme Research for CleanTheme

Research date: 2026-12-22. Target: Fedora 45, KDE Plasma 6.

**Method / sourcing rule.** Primary sources only: the local Fedora 45 system
files and official KDE sources (`invent.kde.org` KDE GitLab for
`documentation/develop-kde-org`, `plasma/libplasma`, `plasma/plasma-desktop`;
`docs.kde.org` end-user handbooks). Every factual claim below cites a local
path or a KDE URL. Statements labelled **Verified** were read/executed on this
machine; statements labelled **Inference** or **Recommendation** are reasoned
from verified facts and are *not* presented as documented behaviour. No blog
posts, store listings, or third-party tutorials were used.

---

## 0. Local environment (verified)

| Item | Value | Source |
|---|---|---|
| OS | Fedora Linux 45 (KDE Plasma Desktop Edition), `VERSION_ID=45` | `/etc/os-release` |
| `plasmashell` | 6.8.4 | `plasmashell --version` (executed) |
| KWin / Aurorae / libplasma RPMs | `kwin-6.8.4-3.fc45`, `aurorae-6.8.4-2.fc45`, `libplasma-6.8.4-2.fc45`, `plasma-breeze-6.8.4-1.fc45`, `kf6-kpackage-6.33.0` | `rpm -qa` (executed) |
| Desktopthemes present | `breeze-dark`, `breeze-light`, `default` | `/usr/share/plasma/desktoptheme/` |
| System color schemes | `BreezeClassic.colors`, `BreezeDark.colors`, `BreezeLight.colors` | `/usr/share/color-schemes/` |
| Look-and-feel packages | `org.kde.breeze.desktop`, `org.kde.breezedark.desktop`, `org.kde.breezetwilight.desktop`, `org.fedoraproject.fedora{,dark,light}.desktop` | `/usr/share/plasma/look-and-feel/` |
| `kpackagetool6` | present at `/usr/bin/kpackagetool6`; `kpackagetool5` absent | `which` (executed) |
| Current user config (context only) | `~/.config/kdeglobals` has `LookAndFeelPackage=Scratchy`; `~/.config/plasmarc` has no `[Theme]` group; `~/.config/kwinrc` `[org.kde.kdecoration2] library=org.kde.kwin.aurorae.v2` | `~/.config/kdeglobals`, `~/.config/plasmarc`, `~/.config/kwinrc` |

Two third-party user themes are installed locally and were used only as
*examples of real-world package shapes*: `~/.local/share/plasma/desktoptheme/{Ant-Dark,Scratchy}`,
`~/.local/share/color-schemes/{Ant-Dark,Scratchy}.colors`,
`~/.local/share/plasma/look-and-feel/{Ant-Dark,Scratchy}`,
`~/.local/share/aurorae/themes/{Ant-Dark,Scratchy}`.

---

## 1. Plasma 6 desktoptheme anatomy

### 1.1 Locations and folder = theme name

- **Verified:** System themes live in `/usr/share/plasma/desktoptheme/<name>/`;
  user themes in `~/.local/share/plasma/desktoptheme/<name>/`. Each theme is
  its own sub-folder named after the theme.
  [https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md]
- **Verified:** Plasma resolves a theme by that folder-name string.
  `ThemePrivate::settingsChanged()` reads `[Theme] name=` from `plasmarc`
  (default `"default"`) and `setThemeName()` locates
  `…/plasma/desktoptheme/<theme>/` via `QStandardPaths::GenericDataLocation`
  (which searches both `~/.local/share` and `/usr/share`).
  [https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp]

### 1.2 `metadata.json` fields (`KPlugin` / `X-Plasma-API`)

The documented example shape is:

```json
{
    "KPlugin": {
        "Authors": [{"Name": "…", "Email": "…"}],
        "Name": "Electrostorm",
        "Description": "…",
        "Id": "electrostorm",
        "Version": "0.1",
        "Category": "",
        "EnabledByDefault": true,
        "License": "GPL",
        "Website": ""
    },
    "X-Plasma-API": "5.0"
}
```

[https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md]

**Verified locally** (parsed with Python `json.load` on all three system
themes): every system desktoptheme `metadata.json` has exactly the top-level
keys `KPlugin` and `X-Plasma-API`, with `X-Plasma-API == "5.0"`, and inside
`KPlugin` the non-translated keys `Authors[]` (objects with `Name`/`Email`
plus many `Name[<locale>]`), `Category=""`, `Description` (+ locales),
`EnabledByDefault=true`, `Id`, `License="LGPL"`, `Name` (+ locales),
`Version="6.30.0"`, `Website="https://www.kde.org/"`.
Local paths: `/usr/share/plasma/desktoptheme/{default,breeze-light,breeze-dark}/metadata.json`.

Field notes:

- `Id` **should match the folder name** (developer docs, linked above), and
  `Version` should be bumped when SVGs change so Plasma refreshes its cache
  (same source).
- `X-Plasma-API` is parsed by libplasma (`apiMajor`/`apiMinor`); themes with
  `apiMajor < 5` get legacy colour-group behaviour.
  [https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp]
  **Inference:** keep `"5.0"` for CleanTheme to match the APIs current Breeze
  targets; there is no documented `"6.0"` value for desktopthemes in the
  sources fetched.
- **Anomaly (verified):** `breeze-light/metadata.json` has `"Id": "default"` —
  identical to `default/`'s `Id`, and *not* equal to its folder name.
  `kpackagetool6 -t Plasma/Theme -s breeze-light` prints `Plugin: default`
  with `Path: /usr/share/plasma/desktoptheme/breeze-light/` (executed).
  This confirms resolution is by folder/plasmarc name (see 1.1), while `Id`
  is plugin metadata that can collide. **Recommendation:** set CleanTheme's
  `Id` equal to its folder name and do not copy this quirk.
- **Verified:** none of the three system desktoptheme `metadata.json` files
  (nor the local `Scratchy` one) contains a top-level `"KPackageStructure"`
  key (parsed locally; `/usr/share/plasma/desktoptheme/*/metadata.json`,
  `~/.local/share/plasma/desktoptheme/Scratchy/metadata.json`).
  By contrast, look-and-feel packages *do* carry it:
  `"KPackageStructure": "Plasma/LookAndFeel"`
  (`/usr/share/plasma/look-and-feel/org.kde.breeze.desktop/metadata.json`),
  and Aurorae packages carry `"KWin/Aurorae"`
  (`~/.local/share/aurorae/themes/Scratchy/metadata.json`).
- **Doc discrepancy (flagged):** the Plasma 6 porting page says "a
  manifest.json file is required … `"KPackageStructure": "Plasma/LookAndFeel"`",
  but in context that paragraph is about *Global Themes*
  (look-and-feel packages), not desktopthemes.
  [https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-porting-to-plasma6.md]
  The installed `plasma_theme` package-structure plugin does register the
  type name `Plasma/Theme` with parent app `org.kde.plasmashell`
  (`strings /usr/lib64/qt6/plugins/kf6/packagestructure/plasma_theme.so`,
  executed locally).
- **Legacy format:** pre-KF6 themes used `metadata.desktop`. libplasma still
  reads it as a fallback with a deprecation warning (`metaDataForTheme()` in
  `theme_p.cpp`, URL in 1.1; also
  [https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md]).
  Verified example: `~/.local/share/plasma/desktoptheme/Ant-Dark/` has *only*
  `metadata.desktop` (no `metadata.json`) and still resolves via
  `kpackagetool6 -t Plasma/Theme -s Ant-Dark` (executed). **Recommendation:**
  ship `metadata.json` only.

### 1.3 `plasmarc` (per-theme INI config)

`plasmarc` sits next to `metadata.json` and holds the settings that used to
live in `[Settings]`/`[ContrastEffect]`/… sections of `metadata.desktop`
([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md);
loader in
[theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp):
`configForTheme()` prefers `plasmarc`, falls back to `metadata.desktop`).

Documented/verified groups:

| Group / key | Meaning | Source |
|---|---|---|
| `[Settings] FallbackTheme=<folder>` | Inherit missing SVGs from another theme first; chain is followed, then `default` is always appended last | theme_p.cpp (URL §1.1); theme-details.md |
| `[ContrastEffect] enabled, contrast, intensity, saturation` | Ask KWin Background Contrast effect to improve text readability behind translucent panels/dialogs (disabled by default) | theme-details.md; theme_p.cpp `processContrastSettings()` |
| `[BlurBehindEffect] enabled` | Disable blur-behind (enabled by default since Plasma 5.57) | theme-details.md; theme_p.cpp |
| `[AdaptiveTransparency] enabled=true` | Panel/dialog adaptive opacity behaviour | theme_p.cpp `processAdaptiveTransparencySettings()`; present in all local Breeze `plasmarc` files |
| `[Wallpaper] defaultWallpaperTheme, defaultFileSuffix, defaultWidth, defaultHeight` | Default wallpaper package/size if user has not chosen one | theme-details.md; local `/usr/share/plasma/desktoptheme/{default,breeze-light,breeze-dark}/plasmarc` all contain exactly `[Wallpaper] defaultWallpaperTheme=Next, defaultFileSuffix=.png, defaultWidth=1920, defaultHeight=1080` + `[AdaptiveTransparency] enabled=true` |

Example of a non-Breeze `plasmarc` shape (verified):
`~/.local/share/plasma/desktoptheme/Scratchy/plasmarc` additionally has
`[ContrastEffect] enabled=false, contrast=0.2, intensity=0.6, saturation=10`.

### 1.4 Directory layout and which SVGs exist

Documented layout
([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md),
[theme-elements.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-elements.md)):

```
<theme>/
  metadata.json     # required in practice (see §1.2)
  plasmarc          # optional INI config (§1.3)
  colors            # optional colour scheme for Plasma elements (§2)
  dialogs/          # dialog backgrounds
  widgets/          # plasmoid/panel widget SVGs
  icons/            # optional tray/status SVGs (deprecated in Plasma 6, see below)
  opaque/           # variants for non-compositing (X11 only)
  solid/            # solid variants (adaptive-transparency/opaque panels)
  translucent/      # variants preferred when blur/background-contrast is active
  wallpapers/       # optional wallpaper packages shipped with the theme
```

**Verified locally:** `/usr/share/plasma/desktoptheme/default/` contains
122 `.svgz` files total: 43 in `widgets/`, 66 in `icons/`, plus
`dialogs/background.svgz`, `weather/wind-arrows.svgz`, and the
opaque/solid/translucent variants listed in §1.5. File format is `.svgz`
(gzipped SVG) for all system files; plain `.svg` is also accepted by the
loader (theme-details.md; the `Scratchy`/`Ant-Dark` user themes mix both,
e.g. `~/.local/share/plasma/desktoptheme/Ant-Dark/widgets/clock.svg`).

The 43 files in `default/widgets/` (verified `ls`):

```
actionbutton        action-overlays     analog_meter      arrows
background          bar_meter_horizontal bar_meter_vertical branding
busywidget          button              calendar          checkmarks
clock               configuration-icons containment-controls dragger
frame               glowbar             lineedit          line
listitem            margins-highlight   media-delegate    menubaritem
monitor             notes               pager             panel-background
picker              plasmoidheading     plot-background   radiobutton
scrollbar           scrollwidget        slider            switch
tabbar              tasks               timer             toolbar
tooltip             translucentbackground viewitem
```

(all `.svgz`; path `/usr/share/plasma/desktoptheme/default/widgets/`).
Element IDs inside each file (e.g. `normal-topleft`, `hover-hint-top-margin`,
`ClockFace`, `vertical-line`) are catalogued in the official Theme Elements
Reference ([theme-elements.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-elements.md)).
Recommended minimal set to start from (same source): `dialogs/background`,
`widgets/{arrows,background,button,containment-controls,panel-background,plasmoidheading,tasks,tooltip}`.

`icons/` status in Plasma 6: the elements reference carries an alert that
desktoptheme tray icons were deprecated in Plasma 6 in favour of the icon
theme ([theme-elements.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-elements.md),
"icons/ folder" section). **Inference:** CleanTheme should not ship
`icons/*.svgz`; rely on the Breeze icon theme.

### 1.5 How Breeze itself is structured locally (the key finding)

**Verified** (`find` on all three dirs):

- `default/` — the full Breeze SVG theme (122 `.svgz`, `metadata.json`,
  `plasmarc`). **It has no `colors` file.**
  Path: `/usr/share/plasma/desktoptheme/default/`.
- `breeze-light/` and `breeze-dark/` — **only three files each**:
  `metadata.json`, `plasmarc`, `colors`. No SVGs at all.
  Paths: `/usr/share/plasma/desktoptheme/breeze-light/`,
  `/usr/share/plasma/desktoptheme/breeze-dark/`.

**Verified mechanism:** all SVGs are optional; a missing SVG falls back
through the theme's `FallbackTheme` chain and finally to `default`
([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md);
`fallbackThemes` construction + append of `"default"` in
[theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp)).
The quickstart states this explicitly: "`breeze-light/` and `breeze-dark/`
only have a `colors` file and a pair of metadata files and inherit everything
else from the `default/` theme"
([quickstart.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md)).

Variant subdirs in `default/` (verified `ls -R`):

```
opaque/      dialogs/background.svgz
             widgets/{panel-background,tooltip}.svgz
solid/       dialogs/background.svgz
             widgets/{background,panel-background,tooltip}.svgz
translucent/ dialogs/background.svgz
             widgets/{background,panel-background,tooltip}.svgz
```

Semantics ([theme-elements.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-elements.md),
"opaque/solid/translucent folders"): only top-level-window backgrounds
(dialogs + panel + tooltip) belong in these folders; `opaque/` = compositing
off (X11 only — Wayland cannot disable compositing), `solid/` = compositing
on but must not render transparent, `translucent/` = preferred when
Background Contrast/blur is available and more transparency is safe.
**Verified usage of `solid/` in Plasma 6:** `Panel.qml` loads
`imagePath: "solid/widgets/panel-background"` for its opaque panel items and
`"widgets/panel-background"` for translucent ones
([https://invent.kde.org/plasma/plasma-desktop/-/raw/master/desktoppackage/contents/views/Panel.qml]).
In libplasma master, `updateKSvgSelectors()` sets only the `translucent`
selector when the blur watcher reports Background Contrast active
([theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp));
**inference:** `solid/` is selected by explicit `imagePath`, not by the
selector mechanism, while `translucent/` is selector-driven — verify at
build/test time which variants a given element actually picks up.

### 1.6 Background SVG format (9-slice) and colour-scheme classes

Most background SVGs are a 9-slice frame: `topleft/top/topright`,
`left/center/right`, `bottomleft/bottom/bottomright`. Border elements are
painted at native size; `center` is scaled (or tiled with
`hint-tile-center`). Optional `shadow-[position]` and `mask-[position]`
frames, cardinal-direction prefixes (`north-…` etc.), and hint elements
(`hint-stretch-borders`, `hint-no-border-padding`,
`hint-apply-color-scheme`, `hint-compose-over-border`,
`hint-[direction]-margin`, `hint-[direction]-shadow`) control rendering.
([background-svg.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/background-svg.md))

Colours inside SVGs are not hard-coded per theme variant: elements carry
CSS classes from the embedded `<style id="current-color-scheme">` block —
e.g. `.ColorScheme-Background`, `.ColorScheme-Text`,
`.ColorScheme-Highlight`, `.ColorScheme-ViewBackground`,
`.ColorScheme-ButtonBackground` — which KSvg replaces with the active
colour scheme's values. **Verified** by decompressing
`/usr/share/plasma/desktoptheme/default/widgets/{panel-background,background,frame,tooltip,line,button,lineedit}.svgz`
(`gzip -dc`, style block of each starts with `id="current-color-scheme"`).
KSvg only colourises an SVG that contains the `hint-apply-color-scheme`
element ([quickstart.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md),
"Theme Colors").

---

## 2. Colour scheme format (`*.colors` and desktoptheme `colors`)

### 2.1 Two related files, two consumers

| File | Location | Consumer |
|---|---|---|
| System colour scheme `BreezeLight.colors` / `BreezeDark.colors` | `/usr/share/color-schemes/` | All Qt/KDE applications *and* Plasma shell (via the active scheme in `kdeglobals` `[General] ColorScheme=`) |
| User colour scheme `<Name>.colors` | `~/.local/share/color-schemes/` (verified: `Ant-Dark.colors`, `Scratchy.colors` exist there) | Same, user-installed |
| Desktoptheme `colors` (no extension) | inside the desktoptheme folder, e.g. `/usr/share/plasma/desktoptheme/breeze-dark/colors` | Plasma shell elements only; overrides the system scheme for Plasma UI |

Evidence: libplasma locates `<theme>/colors`; if found it opens it as the
theme's `KSharedConfig`, otherwise `colors = nullptr` and `KColorScheme`
falls back to the application/system palette
([theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp),
`setThemeName()`). The developer docs summarise: "Plasma Styles can also
include their own color scheme that overrides the systemwide color scheme
for Plasma UI elements" and "If the `colors` file is omitted, Plasma will
use the current Plasma system colors"
([https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/_index.md];
[quickstart.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md)).
Desktoptheme `colors` uses the *same* file format as `*.colors`
([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md),
"Colors" section).

### 2.2 Sections and keys (verified from the shipped Breeze files)

Full system file: `/usr/share/color-schemes/BreezeLight.colors` (207 lines;
`BreezeDark.colors` is the same shape). Parsed structure (Python
`configparser`, executed):

```
[ColorEffects:Disabled]    7 keys
[ColorEffects:Inactive]    9 keys
[Colors:Button]           12 keys
[Colors:Complementary]    12 keys
[Colors:Header]           12 keys
[Colors:Header][Inactive] 12 keys
[Colors:Selection]        12 keys
[Colors:Tooltip]          12 keys
[Colors:View]             12 keys
[Colors:Window]           12 keys
[General]                 55 keys (BreezeLight) — mostly Name[<locale>]
[KDE]                      1 key:  contrast=4
[WM]                       6 keys
```

Per-set colour roles (all sets share the same role names; values are
comma-separated `R,G,B`):

```
BackgroundNormal, BackgroundAlternate,
ForegroundNormal, ForegroundInactive, ForegroundActive,
ForegroundLink, ForegroundVisited,
ForegroundPositive, ForegroundNegative, ForegroundNeutral,
DecorationFocus, DecorationHover
```

(`/usr/share/color-schemes/BreezeLight.colors`, e.g. lines 29–41 for
`[Colors:Button]`.)

Set meanings (official handbook): **View** = lists/trees/text inputs;
**Window** = window elements that are not buttons/views; **Button** =
buttons and similar; **Selection** = selected text/items; **Tooltip** =
tooltips; **Complementary** = alternative-scheme areas, usually dark
background for light schemes (lock/logout/fullscreen)
([https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/colors/index.html]).
`Header`/`Header][Inactive` are additional sets present in the files
(verified above) used for titlebars/headerbars per
[theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md)
colour list.

Other sections (verified, `BreezeLight.colors`):

- `[ColorEffects:Disabled]` — `Color, ColorAmount, ColorEffect,
  ContrastAmount, ContrastEffect, IntensityAmount, IntensityEffect`
  (lines 9–16). `[ColorEffects:Inactive]` — same keys plus
  `ChangeSelectionColor=true`, `Enable=false` (lines 18–27).
  **Caution (documented):** when copying a scheme into a desktoptheme
  `colors` file, *omit* `[ColorEffects:Disabled]` and
  `[ColorEffects:Inactive]`
  ([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md),
  "Colors"). Note the shipped Breeze desktoptheme `colors` files *do*
  contain them (verified) — the doc advice and the shipped files differ;
  treat the doc advice as the safer rule for a new theme and test.
- `[General]` — `ColorScheme=BreezeLight` (must match the file basename
  without `.colors` — verified pattern across both system files),
  `Name=Breeze Light` (+ ~50 `Name[<locale>]`), `shadeSortColumn=true`
  (lines 141–196).
- `[KDE]` — `contrast=4` (lines 198–199). This is also mirrored to
  `~/.config/kdeglobals` `[KDE] contrast=4` on this machine (verified).
- `[WM]` — `activeBackground, activeBlend, activeForeground,
  inactiveBackground, inactiveBlend, inactiveForeground` (lines 201–207).
  **Open question:** no source fetched for this research confirms which
  Plasma 6 component still consumes `[WM]` (it is *not* in the
  "currently actively used" list in theme-details.md). Keep the section
  (harmless, present in both Breeze variants) but do not rely on it
  driving the Breeze window decoration without a runtime test (see §7).

**Required keys:** no fetched source publishes a strict required-key list.
theme-details.md instead lists the keys libplasma "currently actively
uses" per set (verified subset worth guaranteeing):

- `[Colors:Window]` `ForegroundNormal`→TextColor,
  `BackgroundNormal`→BackgroundColor, `DecorationHover`→HighlightColor
  (note: docs map HighlightColor to `DecorationHover`; libplasma source
  maps `Theme::HighlightColor` to *Selection* `BackgroundNormal` —
  [theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp)
  `color()` switch. Flagged discrepancy; both keys should be set sensibly.)
- `[Colors:Button]` `ForegroundNormal`, `ForegroundActive`,
  `BackgroundNormal`
- `[Colors:View]` `ForegroundLink`, `ForegroundVisited`,
  `ForegroundNormal`, `ForegroundInactive`, `DecorationFocus`,
  `DecorationHover`
- `[Colors:Header]` `ForegroundNormal`, `BackgroundNormal`
- `[Colors:Selection]` `ForegroundNormal`, `BackgroundNormal`
- `[Colors:Tooltip]` `ForegroundNormal`, `ForegroundInactive`,
  `BackgroundNormal`
- `[Colors:Complementary]` same roles as Window (lock/logout screens)

([theme-details.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md),
"Colors" section.) **Inference:** because truncated desktoptheme `colors`
files ship and work (next paragraph), missing keys degrade to
`KColorScheme` defaults rather than hard failures — but a *complete*
12-role × 8-set file is the safe template. Best starting point: copy
`/usr/share/color-schemes/BreezeLight.colors` (or `BreezeDark.colors`)
and edit values; System Settings → Appearance → Colors can also generate
a file into `~/.local/share/color-schemes/<name>.colors` (documented in
theme-details.md).

### 2.3 Desktoptheme `colors` ≠ system `*.colors` (verified diff)

`diff` of `/usr/share/plasma/desktoptheme/breeze-light/colors` vs
`/usr/share/color-schemes/BreezeLight.colors` (executed) shows the
desktoptheme copy is a *reduced* variant:

- No SPDX header block.
- Every `[Colors:*]` set has 9 keys instead of 12: missing
  `DecorationFocus`, `DecorationHover`, `ForegroundActive`.
- `[Colors:Selection]` has only 8 keys: also missing `BackgroundNormal`
  (light variant only; dark desktoptheme `colors` *does* have Selection
  `ForegroundNormal=252,252,252` but still no `BackgroundNormal`).
- `[Colors:Button] BackgroundNormal=247,247,247` (desktoptheme) vs
  `252,252,252` (system scheme).
- `[General]` has only 3 keys (`ColorScheme=Breeze Light` — note the
  space, *not* matching any `.colors` basename — `Name`, `shadeSortColumn`)
  vs 55 keys (all locales) in the system file.

Same pattern verified for dark (`breeze-dark/colors` vs `BreezeDark.colors`).
**Implication (inference):** for CleanTheme, ship *both* a complete
system-style `<Name>.colors` (for apps + `kdeglobals ColorScheme=`) and a
desktoptheme `colors` derived from it (for shell elements), keeping values
identical unless a deliberate shell-only difference is wanted. Do not copy
the truncated-key pattern blindly.

### 2.4 How Plasma Style, colour scheme, QStyle and decoration relate

A Global Theme (look-and-feel) `contents/defaults` file wires independent
components together. Verified from
`/usr/share/plasma/look-and-feel/org.kde.breeze.desktop/contents/defaults`
(full file):

```ini
[kdeglobals][KDE]
widgetStyle=Breeze
[kdeglobals][General]
ColorScheme=BreezeLight
[kdeglobals][Icons]
Theme=breeze
[plasmarc][Theme]
name=default
[Wallpaper]
Image=Next
[kcminputrc][Mouse]
cursorTheme=breeze_cursors
[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze
[ksplashrc][KSplash]
Theme=org.kde.breeze.desktop
```

Key observations (all verified by reading the six local look-and-feel
`defaults` files):

- `[kdeglobals][General] ColorScheme=` picks the *system* `.colors`
  (apps + shell-if-no-desktoptheme-`colors`).
- `[plasmarc][Theme] name=` picks the *desktoptheme folder* (`default`,
  `breeze-dark`, …). The three Breeze variants show the components are
  independent: `org.kde.breezedark.desktop` pairs `ColorScheme=BreezeDark`
  with `name=default` (relying on the system scheme for shell colours),
  while `org.kde.breezetwilight.desktop` pairs `ColorScheme=BreezeLight`
  with `name=breeze-dark` (shell forced to the dark desktoptheme colours).
- `[kdeglobals][KDE] widgetStyle=Breeze` selects the Qt widget *style*
  (QStyle plugin `/usr/lib64/qt6/plugins/styles/breeze6.so`, verified via
  `rpm -ql plasma-breeze-qt6`) — this, not the desktoptheme, draws buttons/
  menus/line-edits inside Qt applications.
- `[kwinrc][org.kde.kdecoration2] library=/theme=` selects the window
  decoration plugin (`org.kde.breeze` → `/usr/lib64/qt6/plugins/org.kde.kdecoration3/org.kde.breeze.so`).
- The official handbook confirms a Global Theme bundles these components
  (layout, colour scheme, application style, Plasma style, window
  decoration, icons, cursors, splash/lock/login, wallpaper) and that
  components can also be applied individually in System Settings
  ([https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/lookandfeel/index.html]).

---

## 3. Installing and activating a user theme

### 3.1 File placement (documented + verified)

- Desktoptheme: copy folder to `~/.local/share/plasma/desktoptheme/<name>/`
  ([quickstart.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md),
  step 1: `cp -r /usr/share/plasma/desktoptheme/default ~/.local/share/plasma/desktoptheme/`,
  rename, edit `metadata.json`, strip `Name[<locale>]` translations you
  don't provide). Verified live examples: `Scratchy`, `Ant-Dark` in
  `~/.local/share/plasma/desktoptheme/`.
- Colour scheme: `~/.local/share/color-schemes/<Name>.colors` (verified
  locally; also the save target documented in theme-details.md §2.2).
- Look-and-feel (Global Theme): `~/.local/share/plasma/look-and-feel/<id>/`
  with `metadata.json` (`"KPackageStructure": "Plasma/LookAndFeel"`,
  `KPlugin.Id` e.g. `org.kde.breeze.desktop`) + `contents/defaults`,
  `contents/layouts/`, `contents/previews/`, optional `contents/splash/`
  (verified: `/usr/share/plasma/look-and-feel/org.kde.breeze.desktop/`).

### 3.2 `kpackagetool6`

**Verified** (`kpackagetool6 --help`, `--list-types`, executed):

- Package types include `Plasma/Theme → plasma/desktoptheme/`,
  `Plasma/LookAndFeel → plasma/look-and-feel/`,
  `KWin/Aurorae → aurorae/themes/`, `KWin/Decoration → kwin/decorations/`.
- Options: `-t <type>`, `-i/--install <path>`, `-u/--upgrade <path>`,
  `-l/--list`, `-s/--show <name>`, `-r/--remove <name>`, `-g/--global`,
  `-p/--packageroot <path>`, `--hash <path>`.

**Verified anomaly:** `kpackagetool6 -t Plasma/Theme -l` printed only the
header `Listing KPackageType: Plasma/Theme in ~/.local/share/plasma/desktoptheme/`
and no entries, even though `Scratchy` (valid `metadata.json`) and
`Ant-Dark` are present there — while `-s Scratchy` and `-s Ant-Dark` both
resolve correctly with full paths. **Inference:** folder-copy installation
(the documented quickstart method) is sufficient for libplasma discovery
(by folder name, §1.1); whether `kpackagetool6 -i` *requires* a
`"KPackageStructure": "Plasma/Theme"` key that the shipped Breeze
`metadata.json` files lack is **unverified — test during build** (see §7).
`kpackagetool6 -t Plasma/LookAndFeel -l` correctly listed the user
packages `Ant-Dark`, `Scratchy`, and `-t KWin/Aurorae -l` listed only
`Scratchy` (the one with `metadata.json`; legacy `metadata.desktop`-only
`Ant-Dark` Aurorae was not listed) — all executed locally.

### 3.3 Activation / testing

Documented test loop
([quickstart.md](https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md),
"Testing the Theme"):

1. Copy theme folder to `~/.local/share/plasma/desktoptheme/`.
2. Choose it in System Settings → Appearance → Plasma Style, *or* set
   `~/.config/plasmarc` `[Theme] name=<folder>` (libplasma's watcher reads
   exactly this — [theme_p.cpp](https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp)).
   May require restarting Plasma.
3. After editing SVGs: `rm -r ~/.cache/plasma*`, then restart shell with
   `plasmashell --replace` (via KRunner). Bump `Version` in
   `metadata.json` when SVGs change (theme-details.md).
4. Test `opaque/` variants with compositing off — X11 only
   (`Alt+Shift+F12`); on Wayland there is no compositing-off mode
   (quickstart.md).

For a full Global Theme, apply via System Settings → Appearance →
Global Theme; the component-chooser lets you apply only some components
([lookandfeel handbook](https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/lookandfeel/index.html)).
Local look-and-feel `defaults` show the persisted result:
`[kdeglobals][KDE] LookAndFeelPackage=<id>` (verified in
`~/.config/kdeglobals`: `LookAndFeelPackage=Scratchy`).

---

## 4. Window decoration scope

### 4.1 Breeze decoration (compiled plugin, config-only control)

- The Breeze decoration is a binary KDecoration plugin, not theme files:
  `/usr/lib64/qt6/plugins/org.kde.kdecoration3/org.kde.breeze.so` with
  config module `kcm_breezedecoration.so` (verified via `rpm -ql plasma-breeze`).
  A look-and-feel selects it with `library=org.kde.breeze`, `theme=Breeze`
  (§2.4).
- Its settings live in `breezerc`, schema
  `/usr/share/config.kcfg/breeze-decoration.kcfg` (verified full read):
  - `[Common]` `ShadowStrength` (25–255, default 255), `ShadowSize`
    (`ShadowNone|Small|Medium|Large|VeryLarge`, default `ShadowLarge`),
    `ShadowColor`, `OutlineCloseButton=false`, `OutlineEnabled=true`,
    `RoundedCorners=true`.
  - `[Windeco]` `BorderSize` enum `BorderNone|BorderNoSides|BorderTiny|
    BorderNormal|BorderLarge|BorderVeryLarge|BorderHuge|BorderVeryHuge|
    BorderOversized` — **but the kcfg comment states this entry is used
    only for per-window exceptions; the global default is set by KWin**
    (kept in sync with KWin's enumeration). `ButtonSize` enum
    `ButtonTiny|ButtonSmall|ButtonDefault|ButtonLarge|ButtonVeryLarge`
    (default `ButtonDefault`), `TitleAlignment`, `DrawBorderOnMaximizedWindows=false`,
    `HideTitleBar=false`.
- The global KWin-side setting is in
  `/usr/share/config.kcfg/kwindecorationsettings.kcfg`: group
  `org.kde.kdecoration2` in `kwinrc`, keys `library` (default
  `org.kde.breeze`), `theme` (default `Breeze`), `BorderSize`
  (default `Normal`), `BorderSizeAuto` (default `true` = "use theme's
  default window border size"), button layout keys, etc.

**Recommendation (from the above verified facts + design intent):** v1
should *not* ship a window decoration. Use Breeze decoration and set a
thin global border through the look-and-feel `defaults` file with
`[kwinrc][org.kde.kdecoration2] BorderSize=Tiny` (and optionally
`BorderSizeAuto=false` so the value is honoured) and/or
`[breezerc][Windeco] ButtonSize=ButtonSmall`. The defaults-file mechanism
for arbitrary `kwinrc` keys is verified for `library`/`theme` (§2.4);
that `BorderSize` passes through the same mechanism is **inference —
verify in the build test** (§7). This keeps titlebar buttons, shadows and
maximised-window handling on the well-tested compiled plugin.

### 4.2 Aurorae (SVG decoration engine) — deferred option

- Aurorae is an SVG/QML decoration engine: QML components in
  `/usr/share/kwin/aurorae/` (`Decoration.qml`, `AuroraeButton.qml`, …),
  plugins `org.kde.kwin.aurorae.so` / `.v2.so` in
  `/usr/lib64/qt6/plugins/org.kde.kdecoration3/` (verified via
  `rpm -ql aurorae`). Package type `KWin/Aurorae → aurorae/themes/`
  (`kpackagetool6 --list-types`, executed). **No system Aurorae themes are
  installed** — `/usr/share/aurorae/themes/` does not exist (verified).
- A theme is a folder `~/.local/share/aurorae/themes/<Name>/` containing
  per-element SVGs and a `<Name>rc` layout file. Verified shape from the
  two installed user themes (`~/.local/share/aurorae/themes/{Scratchy,Ant-Dark}`):
  `decoration.svg, close.svg, minimize.svg, maximize.svg, restore.svg,
  alldesktops.svg, keepabove.svg, keepbelow.svg`, `<Name>rc` with
  `[General]` (text colours, `Shadow=`, `TitleAlignment=`, button layout
  `LeftButtons=XIA`, …) and `[Layout]` (`BorderLeft/Right/Bottom=`,
  `TitleHeight=`, `TitleEdgeTop/Bottom/Left/Right=`, `ButtonWidth/Height=`,
  `Padding*=`), plus `metadata.json`
  (`"KPackageStructure": "KWin/Aurorae"`, `KPlugin.Id=<Name>`) in the
  modern example. The package-structure plugin expects the element names
  `decoration, close, minimize, maximize, restore, alldesktops, keepabove,
  keepbelow, shade, help` (`strings …/kwin_aurorae.so`, executed).
- Activation: look-and-feel `defaults` set
  `[kwinrc][org.kde.kdecoration2] library=org.kde.kwin.aurorae` and
  `theme=__aurorae__svg__<Name>` (verified in both local user
  look-and-feel `defaults` files; this machine's own `kwinrc` uses
  `library=org.kde.kwin.aurorae.v2`). KNewStuff adoption runs
  `/usr/libexec/plasma-apply-aurorae` (`/usr/share/knsrcfiles/aurorae.knsrc`).

**Trade-off (recommendation):** Aurorae gives pixel control of the
titlebar and a true hairline (`BorderBottom=1`-style layout values, as in
`Ant-Darkrc`: `BorderLeft/Right/Bottom=1`) that the Breeze plugin cannot
express — but it replaces the entire decoration (metrics, buttons,
shadows, maximised behaviour) with a second SVG system to maintain, and
the Fluent-like goal ("thin border, subtle elevation") is mostly
achievable with Breeze + `BorderSize=Tiny` + small shadow. **Defer Aurorae
to a possible v2**; revisit only if visual testing shows the Breeze
titlebar is the remaining thick/redundant element.

### 4.3 GTK theme scope

Verified locally: Breeze GTK themes are full CSS+asset packages —
`/usr/share/themes/Breeze/{gtk-3.0,gtk-4.0}/gtk.css` (+ `gtk-dark.css`),
`assets/` (PNG widget/arrow/button assets), `window_decorations.css`,
`settings.ini` with `gtk-modules=colorreload-gtk-module`; same for
`Breeze-Dark`. (`rpm -ql breeze-gtk-gtk3/4`, `ls /usr/share/themes/Breeze`, executed.)
The user's `~/.config/gtk-3.0/settings.ini` has `gtk-theme-name=Breeze`
with modules `colorreload-gtk-module:window-decorations-gtk-module`;
`~/.config/gtk-4.0/settings.ini` on this machine has *no*
`gtk-theme-name` line (verified `cat` of both).

**Verified negative:** none of the six local look-and-feel `defaults`
files (§2.4) contains any GTK-theme key — a Plasma Global Theme does not
select the GTK theme through that mechanism. (**Inference:** GTK theme
selection happens via `~/.config/gtk-*/settings.ini`, written by
GNOME Tweaks/libadwaita tooling or the `gtkconfig` kded module present at
`/usr/lib64/qt6/plugins/kf6/kded/gtkconfig.so`.)

**Recommendation:** do *not* ship `gtk-3.0`/`gtk-4.0` in v1. Forking
Breeze's GTK CSS+PNG assets is the largest maintenance surface of any
option considered, for apps that mostly follow `colorreload`. Ship the
Plasma style + colour scheme, rely on Breeze/Breeze-Dark GTK, and only
revisit if GTK apps visibly clash after colour testing.

---

## 5. Border / line control — where thick lines actually come from

There are **three independent layers**; a desktoptheme only controls the
first. Confusing them is the main risk for this project.

### 5.1 Layer 1 — Plasma shell SVGs (desktoptheme) ← CleanTheme controls this

Decompressed Breeze geometry (verified, `gzip -dc` + element inspection):

- `widgets/panel-background.svgz` and `dialogs/background.svgz` share the
  same frame construction:
  - `top`/`bottom` slices: `<rect height="6" width="32">` at 0.85 opacity,
    class `ColorScheme-Background`, translated to the frame edges
    (`translate(6,10)` / `translate(6,48)` etc.).
  - `left`/`right` slices: `<rect width="6" height="32">`, same style.
  - Corners: 6×6 paths, e.g. `topleft`: `M 0,6 H 6 V 0 C 2,0 0,2 0,6 Z`
    (radius 2 inside the 6×6 corner).
  - The visible 1 px edge line is a *separate filled path* inside each
    slice, e.g. top: `M 0,0 V 1 H 32 V 0 Z` at 0.5 opacity (panel) — i.e.
    a 1-unit-tall filled strip along the outer edge, not a stroke.
  - `hint-*-margin` elements are 4×4 rects; `hint-*-inset` rects are
    ~0-height (9.99e-09) — margins/insets, not painted borders.
  - Each file also carries `shadow-side` / `shadow-corner` gradients and
    shadow strokes (`stroke-width:5.72866`, black) — the drop shadow that
    visually thickens panel/dialog edges.
  Paths: `/usr/share/plasma/desktoptheme/default/widgets/panel-background.svgz`,
  `/usr/share/plasma/desktoptheme/default/dialogs/background.svgz`
  (same construction verified in `widgets/tooltip.svgz`).
- `widgets/background.svgz`: edge slices are 4 units thick
  (`top` rect `height="4"`, plus 2-unit filled edge path
  `M 4,127 V 129 H 62 V 127 Z`); `shadow-hint-*-margin` at 14 units.
- `widgets/frame.svgz`: hints are 6 (top/bottom) / 2 (left/right) units;
  one shadow element uses `stroke-width:6`.
- `widgets/line.svgz` is already hairline: `vertical-line`/`horizontal-line`
  are 1×1 rects, class `ColorScheme-Frame`, `fill:currentColor`.
- `widgets/button.svgz`, `widgets/lineedit.svgz`: strokes are ~1 unit
  (`stroke-width:1`, `0.999…`), i.e. these shell elements are not the
  thick-line source.

**Therefore (verified facts → conclusion):** the perceived "thick border"
in Plasma shell surfaces comes from (a) the 6-unit (panel/dialog) or
4-unit (widget background) edge *slices* painted at 0.85 opacity,
(b) the 1-unit 0.5-opacity edge strip on the outer rim, and (c) the
shadow gradients/strokes — **not** from a 2 px stroke width somewhere.
Editing `stroke-width` alone will do almost nothing.

### 5.2 Layer 2 — Qt widget style Breeze (QStyle) ← NOT controlled by desktoptheme

`widgetStyle=Breeze` → `/usr/lib64/qt6/plugins/styles/breeze6.so`
(settings schema `/usr/share/config.kcfg/breeze.kcfg`, verified full read):
`[Common]` shadow settings only; `[Style]` contains animation toggles,
`MenuOpacity`, `ViewDrawFocusIndicator`, `ToolBarDrawItemSeparator`,
`DockWidgetDrawFrame=false`, `SidePanelDrawFrame=false`, etc. **There is
no border-width entry in the schema** (verified). Qt application buttons,
menus, line-edits, scrollbars and frames are drawn by this C++ style from
the active colour scheme; the desktoptheme's `button.svgz`/`lineedit.svgz`
only affect Plasma shell QML elements that explicitly load them. Anything
thick in *Qt apps* cannot be/thinned by CleanTheme's desktoptheme —
**inference:** it must be accepted as-is, or addressed via colour scheme
values (e.g. making frame-adjacent colours closer) rather than geometry.

### 5.3 Layer 3 — KWin window border ← decoration config (§4.1)

Global `BorderSize` enum (KWin), per-window exceptions and `ButtonSize`
(Breeze kcfg), shadow size/strength. This layer controls the window frame
the eye sees around every app window; it is the correct place for
"thin/hairline window border", via `BorderSize=Tiny` (or `BorderNone`
for borderless-with-shadow) rather than any SVG.

### 5.4 Minimal-change approach for CleanTheme (recommendation, grounded in §5.1–5.3)

Ship a *sparse* desktoptheme that overrides only the background SVGs and
inherits everything else from `default` via the verified fallback (§1.5):

1. Copy (decompress) only: `widgets/panel-background.svgz`,
   `dialogs/background.svgz`, `widgets/tooltip.svgz`,
   `widgets/background.svgz`, `widgets/translucentbackground.svgz`,
   `widgets/frame.svgz` (only if frame look is targeted), and their
   `solid/` + `translucent/` counterparts for panel/dialog/tooltip/background.
2. In each 9-slice file, shrink edge slices symmetrically:
   panel/dialog/tooltip `top/bottom height 6→2`, `left/right width 6→2`,
   corners 6×6→2×2 (radius path adjusted); keep the 1-unit outer edge
   strip at the new outer rim (this becomes the hairline).
   Keep slice-width consistency: `topleft/top/topright` equal heights,
   `topright/right/bottomright` equal widths, etc. (quickstart sanity
   check, §1.6 source).
3. Update `hint-[direction]-margin` rects (and `hint-*-inset` if present)
   to match the new slice thickness so content padding shrinks with the
   border instead of leaving a gap.
4. Reduce/remove the `shadow-side`/`shadow-corner` gradient strokes
   (the 5.72866-width strokes) for a flatter elevation; keep a subtle
   shadow only on dialogs/tooltips if desired.
5. Do **not** touch `line.svgz` (already 1 px), `button.svgz`,
   `lineedit.svgz`, `slider.svgz` etc. in v1 — they inherit from `default`.
6. Set `[Settings] FallbackTheme=default` explicitly in `plasmarc`
   (redundant with the built-in append, but self-documenting; mechanism
   verified in §1.3).
7. Handle window borders and Qt-app frames via §4.1/§5.2 settings, not SVGs.

---

## 6. Licensing note (Breeze derivation)

**Verified locally:**

- All three Breeze desktoptheme `metadata.json` files declare
  `"License": "LGPL"` (`/usr/share/plasma/desktoptheme/*/metadata.json`).
- The colour schemes carry precise SPDX headers:
  `# SPDX-License-Identifier: LGPL-2.0-or-later` plus
  `SPDX-FileCopyrightText` lines for the KDE contributors
  (`/usr/share/color-schemes/BreezeLight.colors` lines 1–7,
  `BreezeDark.colors` likewise).
- The `plasma-breeze` RPM ships several licence texts
  (`/usr/share/licenses/plasma-breeze/{GPL-2.0-only,GPL-2.0-or-later,GPL-3.0-only,MIT,BSD-3-Clause,CC0-1.0,LicenseRef-KDE-Accepted-GPL}.txt`)
  because the repo mixes components under different licences; the
  desktoptheme/colour-scheme parts are the LGPL ones above.
- Decompressed Breeze SVGs do **not** carry a per-file copyright/SPDX
  header (verified: `panel-background.svgz` begins with the Inkscape
  creation comment only).

**What deriving a theme requires (general LGPL obligations — not legal
advice):** keep the existing copyright notices and the LGPL text with the
derived work, license the derivative under LGPL-2.0-or-later (the version
the colour-scheme headers grant), and provide the corresponding source —
for SVG themes the (decompressed) SVGs *are* the source, so ship/edit
`.svg` sources and compress to `.svgz` for installation. Concretely for
CleanTheme: (a) include an `LGPL-2.0-or-later` `LICENSE` file, (b) copy
the SPDX copyright header block from `BreezeLight.colors` into the new
`.colors` file and add your own copyright line, (c) set
`"License": "LGPL"` / authors in `metadata.json` keeping the KDE VDG
attribution for derived files, (d) note in the README that the theme is
derived from Breeze (KDE VDG). This matches how the local example themes
declare themselves (e.g. `Scratchy` `metadata.json`: `"License": "LGPL"`,
verified). If in doubt, keep the notices and ask — do not strip them.

---

## 7. Open questions (unverified — resolve during build/test)

1. **`kpackagetool6 -i` requirements for `Plasma/Theme`:** does install
   require `"KPackageStructure": "Plasma/Theme"` in `metadata.json`
   (absent in all shipped Breeze themes, §1.2), and why did `-l` print an
   empty user listing while `-s` resolves (§3.2)? Test with a copy of
   `default/` in a scratch dir before relying on `-i` in the installer.
2. **`solid/` vs `translucent/` selection in Plasma 6.8.4:** `solid/` is
   requested by explicit `imagePath` in `Panel.qml` (verified); whether
   KSvg's selector mechanism also auto-selects `translucent/` for dialog/
   tooltip backgrounds on this exact version needs a runtime check
   (disable blur/background-contrast and observe).
3. **`[WM]` section consumer:** who reads `activeBackground` etc. in
   Plasma 6 — Breeze decoration, KWin, or nobody? Test by changing values
   in a scratch scheme and watching titlebars.
4. **Look-and-feel `defaults` passthrough:** confirm
   `[kwinrc][org.kde.kdecoration2] BorderSize=Tiny` and
   `[breezerc][Windeco] ButtonSize=…` written via a Global Theme actually
   land in `kwinrc`/`breezerc` and take effect (§4.1 inference).
5. **`breeze-light` duplicate `Id="default"`:** does System Settings'
   Plasma Style page key themes by `Id` (collision risk) or by folder?
   CleanTheme will use folder==Id regardless; noted only to avoid copying
   the anomaly.
6. **GTK theme selection path:** confirm how `gtk-theme-name` gets written
   (gtkconfig kded module vs external tooling) before deciding CleanTheme
   never touches GTK (§4.3 inference).
7. **`ColorScheme-Frame` class mapping** (used by `line.svgz`): which
   colour-scheme role feeds the `Frame` class in KSvg's
   `current-color-scheme` substitution? Not in the fetched docs; check
   KSvg source if line colour needs control.

---

---

## References (primary sources used)

Local filesystem (Fedora 45, Plasma 6.8.4): `/usr/share/plasma/desktoptheme/`,
`/usr/share/color-schemes/`, `/usr/share/plasma/look-and-feel/*/contents/defaults`,
`/usr/share/config.kcfg/{breeze,breeze-decoration,kwindecorationsettings}.kcfg`,
`/usr/share/themes/Breeze*`, `/usr/share/kwin/aurorae/`,
`/usr/share/knsrcfiles/aurorae.knsrc`, `/usr/libexec/plasma-apply-aurorae`,
`/usr/lib64/qt6/plugins/{styles/breeze6.so,org.kde.kdecoration3/,kf6/packagestructure/}`,
`kpackagetool6 --help/--list-types` output, RPM database (`rpm -qa/-ql`),
`~/.config/{kdeglobals,kwinrc,plasmarc}`, `~/.config/gtk-{3,4}.0/settings.ini`,
user examples under `~/.local/share/{plasma/desktoptheme,plasma/look-and-feel,color-schemes,aurorae/themes}`.

KDE GitLab (invent.kde.org):

- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/quickstart.md
- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-details.md
- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-elements.md
- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/background-svg.md
- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/theme/theme-porting-to-plasma6.md
- https://invent.kde.org/documentation/develop-kde-org/-/raw/master/content/docs/plasma/_index.md
- https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/theme.cpp
- https://invent.kde.org/plasma/libplasma/-/raw/master/src/plasma/private/theme_p.cpp
- https://invent.kde.org/plasma/plasma-desktop/-/raw/master/desktoppackage/contents/views/Panel.qml

KDE documentation (docs.kde.org):

- https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/lookandfeel/index.html
- https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/colors/index.html

---

## Build checklist for CleanTheme (one page)

Design intent guardrails: hierarchy/spacing/subtle elevation via colour
and slice geometry; no copied Fluent/Windows assets or shapes; hairline =
1-unit edge strip; decoration thinness via KWin settings, not decoration
fork. Folder name == `Id` == plasmarc `[Theme] name` (recommendation §1.2).

```
CleanTheme/                                      (repo root)
  LICENSE                                        LGPL-2.0-or-later text (§6)
  README.md                                      derivation + attribution note (§6)
  docs/research-plasma6-theme.md                 this file
  Makefile  (or install.sh)                      install/uninstall targets (§3)
  src/desktoptheme/clean-{light,dark}/           Plasma Styles (§1, §5.4) — light first
    metadata.json                                KPlugin{Authors,Name,Description,Id==folder,
                                                 Version,Category:"",EnabledByDefault:true,
                                                 License:"LGPL",Website} + X-Plasma-API:"5.0"
    plasmarc                                     [Settings]FallbackTheme=default
                                                 [Wallpaper]… (copy Breeze values)
                                                 [AdaptiveTransparency]enabled=true
                                                 [ContrastEffect]… (optional, test)
                                                 [BlurBehindEffect]… (optional)
    colors                                       derived from Breeze{Light,Dark}.colors,
                                                 complete 12-role sets, SPDX header (§2.3, §6)
    dialogs/background.svg                       (source) → .svgz installed
    widgets/panel-background.svg                 6→2 slices, shadow reduced (§5.4)
    widgets/tooltip.svg
    widgets/background.svg                       4→2 slices
    widgets/translucentbackground.svg            (only if targeted)
    solid/{dialogs/background,widgets/{panel-background,tooltip,background}}.svg
    translucent/{dialogs/background,widgets/{panel-background,tooltip,background}}.svg
    [no icons/, no other widgets/ — inherit from default via fallback (§1.4–1.5)]
  src/color-schemes/Clean{Light,Dark}.colors     complete system schemes (§2.2);
                                                 [General]ColorScheme==basename
  src/look-and-feel/org.cleantheme.{light,dark}.desktop/
    metadata.json                                "KPackageStructure":"Plasma/LookAndFeel",
                                                 KPlugin{Id==folder,Name,Version,License:…}
    contents/defaults                            [kdeglobals][General]ColorScheme=CleanLight
                                                 [kdeglobals][KDE]widgetStyle=Breeze
                                                 [kdeglobals][Icons]Theme=breeze (v1)
                                                 [plasmarc][Theme]name=clean-light
                                                 [kwinrc][org.kde.kdecoration2]
                                                   library=org.kde.breeze, theme=Breeze,
                                                   BorderSize=Tiny, BorderSizeAuto=false  (§4.1, test §7.4)
                                                 [breezerc][Windeco]ButtonSize=ButtonSmall (test)
                                                 [Wallpaper]Image=Next (v1)
                                                 [kcminputrc][Mouse]cursorTheme=breeze_cursors
                                                 [ksplashrc][KSplash]Theme=org.kde.breeze.desktop (v1)
    contents/previews/preview.png                screenshot (required for nice listing; test)
    contents/layouts/org.kde.plasma.desktop-layout.js   copy Breeze/Fedora one (optional v1)
  aurorae/                                       DEFERRED v2 (§4.2) — do not ship in v1
  gtk-3.0/ gtk-4.0/                              DEFERRED (§4.3) — do not ship in v1
```

Install / test sequence:

```
make install-user        → copies to ~/.local/share/plasma/desktoptheme/,
                           ~/.local/share/color-schemes/,
                           ~/.local/share/plasma/look-and-feel/
kpackagetool6 -t Plasma/Theme -s clean-light          # sanity (§3.2; -l anomaly §7.1)
kpackagetool6 -t Plasma/LookAndFeel -s org.cleantheme.light.desktop
# activate pieces individually first:
System Settings → Appearance → Plasma Style → Clean Light
System Settings → Appearance → Colors → CleanLight
System Settings → Window Decorations → Breeze, border size Tiny (§4.1)
# or apply the Global Theme and pick components (§3.3)
rm -r ~/.cache/plasma*; plasmashell --replace         # after SVG edits (§3.3)
# visual test matrix: panel (all 4 edges, floating on/off, adaptive on/off),
# dialogs/KRunner, tooltips, desktop widgets, lock screen (Complementary),
# Qt app (Breeze QStyle unchanged — expected, §5.2), GTK app (Breeze GTK — expected, §4.3)
# revert path: re-select Breeze Light / delete ~/.local/share/plasma/desktoptheme/clean-*
```

---
