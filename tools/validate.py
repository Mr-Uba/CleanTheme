#!/usr/bin/env python3
"""Validate CleanTheme sources.

Checks, with no third-party dependencies:
  1. WCAG AA contrast (4.5:1) for every text foreground role against its
     section background in each system color scheme.
  2. Focus decoration contrast >= 3:1 against key surfaces (WCAG 1.4.11).
  3. Desktoptheme `colors` parity with the matching system scheme for all
     shared keys, and a Selection BackgroundNormal in desktoptheme colors.
  4. metadata.json parses and KPlugin Id matches its folder name.
  5. Every SVG under desktopthemes is well-formed XML.
  6. Look-and-feel defaults reference an existing scheme and desktoptheme.

Exit code 0 if everything passes, 1 otherwise.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []


def check(ok, label, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail and not ok else ""))
    if not ok:
        FAILURES.append(label)


def parse_colors(path):
    scheme = {}
    section = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        m = re.match(r"\[(.+)\]\s*$", line)
        if m:
            section = m.group(1)
            scheme[section] = {}
            continue
        if "=" in line and section:
            key, value = line.split("=", 1)
            parts = value.strip().split(",")
            if len(parts) == 3:
                try:
                    scheme[section][key.strip()] = tuple(int(x) for x in parts)
                except ValueError:
                    pass
    return scheme


def luminance(rgb):
    def linear(v):
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (linear(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    l1, l2 = luminance(a), luminance(b)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


SECTIONS = [
    "Colors:Window", "Colors:View", "Colors:Button", "Colors:Header",
    "Colors:Header][Inactive", "Colors:Tooltip", "Colors:Selection",
    "Colors:Complementary",
]
FG_ROLES = [
    "ForegroundNormal", "ForegroundInactive", "ForegroundLink",
    "ForegroundActive", "ForegroundPositive", "ForegroundNegative",
    "ForegroundNeutral", "ForegroundVisited",
]

# 1 + 2: contrast in system schemes
schemes = {}
for path in sorted((ROOT / "src/color-schemes").glob("*.colors")):
    scheme = parse_colors(path)
    schemes[path.stem] = scheme
    bad = []
    for section in SECTIONS:
        if section not in scheme or "BackgroundNormal" not in scheme[section]:
            bad.append(f"{section}: missing BackgroundNormal")
            continue
        bg = scheme[section]["BackgroundNormal"]
        for role in FG_ROLES:
            if role in scheme[section]:
                r = ratio(scheme[section][role], bg)
                if r < 4.5:
                    bad.append(f"{section} {role} {r:.2f}:1")
    check(not bad, f"AA contrast: {path.name}", "; ".join(bad))
    bad_focus = []
    for section in SECTIONS[:6]:
        if section in scheme and "DecorationFocus" in scheme[section]:
            r = ratio(scheme[section]["DecorationFocus"],
                      scheme[section]["BackgroundNormal"])
            if r < 3.0:
                bad_focus.append(f"{section} {r:.2f}:1")
    check(not bad_focus, f"focus contrast >=3:1: {path.name}", "; ".join(bad_focus))

# 3: desktoptheme parity with system schemes
PAIRS = {
    "clean-light": "CleanTheme",
    "clean-dark": "CleanThemeDark",
    "clean-navy": "CleanThemeNavy",
}
for folder, scheme_name in PAIRS.items():
    dt_path = ROOT / "src/desktoptheme" / folder / "colors"
    if scheme_name not in schemes or not dt_path.exists():
        check(False, f"parity files exist: {folder}")
        continue
    dt = parse_colors(dt_path)
    sys_scheme = schemes[scheme_name]
    diffs = []
    for section, values in dt.items():
        if section == "General":
            continue
        for key, val in values.items():
            if section in sys_scheme and key in sys_scheme[section]:
                if sys_scheme[section][key] != val:
                    diffs.append(f"{section} {key}")
    check(not diffs, f"desktoptheme parity: {folder}", "; ".join(diffs))
    has_sel_bg = "BackgroundNormal" in dt.get("Colors:Selection", {})
    check(has_sel_bg, f"desktoptheme Selection BackgroundNormal: {folder}")

# 4: metadata JSON and Id == folder
for path in sorted(ROOT.glob("src/**/metadata.json")):
    try:
        meta = json.loads(path.read_text(encoding="utf-8"))
        pid = meta["KPlugin"]["Id"]
        check(pid == path.parent.name, f"metadata Id == folder: {path.parent.name}",
              f"Id={pid}")
    except Exception as exc:  # noqa: BLE001 - report any parse/shape problem
        check(False, f"metadata parses: {path}", str(exc))

# 5: SVG well-formedness
svg_bad = []
svg_files = sorted(ROOT.glob("src/**/*.svg"))
for path in svg_files:
    try:
        ET.parse(path)
    except Exception as exc:  # noqa: BLE001
        svg_bad.append(f"{path.relative_to(ROOT)}: {exc}")
check(not svg_bad, f"SVG well-formed ({len(svg_files)} files)", "; ".join(svg_bad))

# 6: look-and-feel defaults reference real scheme + desktoptheme
theme_folders = {p.name for p in (ROOT / "src/desktoptheme").iterdir() if p.is_dir()}
for defaults in sorted(ROOT.glob("src/look-and-feel/*/contents/defaults")):
    text = defaults.read_text(encoding="utf-8")
    m_scheme = re.search(r"ColorScheme=(\S+)", text)
    m_theme = re.search(r"\[plasmarc\]\[Theme\]\s*name=(\S+)", text)
    ok_scheme = bool(m_scheme) and m_scheme.group(1) in schemes
    ok_theme = bool(m_theme) and m_theme.group(1) in theme_folders
    check(ok_scheme and ok_theme,
          f"look-and-feel wiring: {defaults.parents[1].name}",
          f"scheme={m_scheme.group(1) if m_scheme else None} "
          f"theme={m_theme.group(1) if m_theme else None}")

print()
if FAILURES:
    print(f"FAILED: {len(FAILURES)} check(s)")
    sys.exit(1)
print("All checks passed.")
