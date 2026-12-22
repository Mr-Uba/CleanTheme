#!/bin/sh
# CleanTheme installer for Fedora 45 / KDE Plasma 6. User-local only, no sudo.
# Usage: ./install.sh          install
#        ./install.sh --uninstall   remove CleanTheme files only
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DATA=${XDG_DATA_HOME:-"$HOME/.local/share"}
THEMES="$DATA/plasma/desktoptheme"
SCHEMES="$DATA/color-schemes"
LOOKS="$DATA/plasma/look-and-feel"

if [ "${1:-}" = "--uninstall" ]; then
    rm -rf "$THEMES/clean-light" "$THEMES/clean-dark" "$THEMES/clean-navy"
    rm -f "$SCHEMES/CleanTheme.colors" "$SCHEMES/CleanThemeDark.colors" "$SCHEMES/CleanThemeNavy.colors"
    rm -rf "$LOOKS/org.cleantheme.light.desktop" "$LOOKS/org.cleantheme.dark.desktop" "$LOOKS/org.cleantheme.navy.desktop"
    echo "CleanTheme removed from $DATA"
    echo "To fully revert, re-select Breeze Light / Breeze Dark in System Settings."
    exit 0
fi

mkdir -p "$THEMES" "$SCHEMES" "$LOOKS"

cp "$ROOT/src/color-schemes/CleanTheme.colors" "$SCHEMES/"
cp "$ROOT/src/color-schemes/CleanThemeDark.colors" "$SCHEMES/"
cp "$ROOT/src/color-schemes/CleanThemeNavy.colors" "$SCHEMES/"

for theme in clean-light clean-dark clean-navy; do
    rm -rf "$THEMES/$theme"
    cp -R "$ROOT/src/desktoptheme/$theme" "$THEMES/$theme"
    # Compress SVG sources to the .svgz files Plasma loads.
    find "$THEMES/$theme" -name '*.svg' | while read -r svg; do
        gzip -9 -c "$svg" > "$svg.svgz.tmp"
        mv "$svg.svgz.tmp" "${svg%.svg}.svgz"
        rm "$svg"
    done
done

for pkg in org.cleantheme.light.desktop org.cleantheme.dark.desktop org.cleantheme.navy.desktop; do
    rm -rf "$LOOKS/$pkg"
    cp -R "$ROOT/src/look-and-feel/$pkg" "$LOOKS/$pkg"
done

echo "CleanTheme installed to $DATA"
echo "Activate: System Settings > Appearance > Global Theme > CleanTheme, CleanTheme Navy (or CleanTheme Dark),"
echo "or pick Plasma Style, Colors, and Window Decorations (Breeze, border size Tiny) separately."
echo "After changing Plasma Style, run: rm -rf ~/.cache/plasma* && plasmashell --replace"
