# CleanTheme

A clean, professional theme for Fedora 45 / KDE Plasma 6.8. It takes the
*principles* behind Windows-style design (clear hierarchy, separation by
surface tone instead of outlines, one restrained accent, consistent
elevation) and applies them to KDE without copying Windows visuals.

Design spec and tokens: [DESIGN.md](DESIGN.md). Research notes:
[docs/research-plasma6-theme.md](docs/research-plasma6-theme.md).

## What you get

- **CleanTheme** (light), **CleanTheme Navy** (navy blue based on
  #1E5BCF, pale pastel semantics, for people who find Dark too harsh
  and Light too bright),
  and **CleanTheme Dark** color schemes for apps and the Plasma shell,
  with a calmer Fedora-blue accent.
- **Clean Plasma Style** desktopthemes (`clean-light`, `clean-navy`,
  `clean-dark`) with
  softened frame lines: the heavy edge strips on panels, dialogs, and
  tooltips are reduced to a faint hairline, and frame shadows are lighter.
  Corner radii and spacing are inherited from Breeze.
- **Global Theme packages** that also set the Breeze window decoration
  with a Tiny border, so windows get thin frames too.

Deliberately not included (v1): a window-decoration fork, GTK themes,
icon themes, fonts. Qt app frames are drawn by the Breeze widget style
and window borders by KWin; this theme sets those through settings
instead of pretending theme files control them.

## Install

```sh
./install.sh
```

Installs user-locally to `~/.local/share` (no sudo). Then choose
**CleanTheme**, **CleanTheme Navy**, or **CleanTheme Dark** under System
Settings, Appearance, Global Theme, or set Plasma Style / Colors
separately. If you change the Plasma Style, refresh the shell:

```sh
rm -rf ~/.cache/plasma* && plasmashell --replace
```

## Uninstall

```sh
./install.sh --uninstall
```

Then re-select Breeze Light / Breeze Dark in System Settings.

## Accent color

You do not need extra files to change the accent. Plasma's built-in
picker applies to CleanTheme automatically: System Settings,
Appearance, Colors, Accent color (from wallpaper, or a custom color
of your choice). CleanTheme defines the standard accent roles
(DecorationFocus/Hover, active foreground, selection), and the
Breeze widget style reads its accent from those roles, so the picker
flows through to selections, focus rings, and active items.

Two limits to know. The picker changes accent elements only; it does
not re-tint surfaces. In CleanTheme Navy the surfaces stay navy
whatever accent is picked, and a clashing accent is possible. To
return to the CleanTheme accent, re-apply the Global Theme.

## Layout

```
src/color-schemes/     CleanTheme.colors, CleanThemeDark.colors, CleanThemeNavy.colors
src/desktoptheme/      clean-light/, clean-dark/ (SVG sources, gzipped on install)
src/look-and-feel/     org.cleantheme.{light,dark}.desktop/
```

## License

Derived from Breeze by the KDE Visual Design Group. CleanTheme is
released under the LGPL-2.0-or-later; see [LICENSE](LICENSE).
