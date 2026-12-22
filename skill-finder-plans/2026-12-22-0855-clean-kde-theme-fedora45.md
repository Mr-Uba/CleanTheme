# Task: Create a clean, professional KDE Plasma theme for Fedora 45
- Started: 2026-12-22 08:55
- Status: complete
- Trigger: /skill-finder create a theme for Fedora 45 / KDE, clean and professional, no extra or thick lines, Windows-like principles without a Windows look-alike

## Context
- System verified: Fedora Linux 45 (KDE Plasma Desktop Edition), plasmashell 6.8.4.
- Base themes present on system: /usr/share/plasma/desktoptheme/ (breeze-light, breeze-dark, default), /usr/share/color-schemes/ (BreezeLight.colors, BreezeDark.colors, BreezeClassic.colors).
- Design intent: Windows/Fluent-like principles translated to KDE, not copied visuals. Clear hierarchy, generous spacing, subtle 1px/hairline separation only where needed, consistent elevation and corner radius, restrained accent color, no thick or redundant borders.

## Workflow

1. [✓] [local] /research        Research Plasma 6 theme anatomy. Done. docs/research-plasma6-theme.md (945 lines, primary sources cited).
2. [✓] [local] /brainstorming   Design spec approved by user (Approach A overlay, both variants, restrained Fedora blue). DESIGN.md written and self-reviewed, no placeholders.
3. [✓] [none] KDE theme build   Built (attempt 2, after a missing-directory fix). 32 files under src/, plus install.sh, README.md, LICENSE. SVG approach changed on evidence: strip opacity to 0.35 and shadow groups to 0.6, geometry and radii untouched (see DESIGN.md principle 4).
4. [✓] [local] /design-audit    Audit complete. Measured WCAG contrast from the .colors files. 3 P1 findings (light semantic colors, accent on Window, header surface) fixed in an audit fix pass and re-verified: all Normal/Active/Link/semantic pairs pass AA in both variants. Report: docs/design-audit-2026-12-22.md (86/100). Audit skill is read-only for web audits; fixes were applied by the orchestrator immediately after, recorded here.
5. [✓] [none] Verify and install test  Installed to ~/.local/share, all 18 installed SVGZ parse, all metadata JSON valid, kpackagetool6 -s resolves clean-light, clean-dark, and both look-and-feel packages by name. Uninstall removed every CleanTheme file, reinstall restored them. Running plasmashell was not restarted.

## Handoffs

step 1 to step 2:
  output_artifacts: ["docs/research-plasma6-theme.md"]
  git_delta: 1 file added (docs/research-plasma6-theme.md), plus this plan file. Not a git repo.
  summary: Research complete from primary sources (local Fedora 45 files, invent.kde.org libplasma/plasma-desktop/breeze, docs.kde.org). Breeze desktopthemes are 3-file overlays with zero SVGs; default/ holds 122 SVGs as universal fallback. Thick borders are 6-unit edge slices plus shadow strokes in panel-background and dialogs/background, fixable by shrinking slices 6 to 2 and keeping the 1-unit strip. Qt app frames come from the Breeze QStyle and window borders from KWin BorderSize, neither controlled by desktoptheme SVGs. Recommendation: Breeze window decoration with BorderSize=Tiny, defer Aurorae and GTK fork.
  open_items: ["Whether kpackagetool6 -i requires KPackageStructure: Plasma/Theme", "solid vs translucent selector behaviour on 6.8.4", "Whether BorderSize=Tiny passes through look-and-feel defaults"]

step 2 to step 3:
  output_artifacts: ["DESIGN.md"]
  git_delta: 1 file added (DESIGN.md). Not a git repo.
  summary: Design approved by user before writing: Approach A (sparse overlay, both variants equal, restrained Fedora blue accent, thin SVG slices 6 to 2, Breeze decoration with Tiny border). DESIGN.md written at repo root per approved plan (brainstorming default spec path overridden by plan), self reviewed with no placeholders.
  open_items: ["kpackagetool6 KPackageStructure requirement unverified", "solid vs translucent selector behaviour unverified", "BorderSize passthrough via look-and-feel defaults unverified"]

step 3 to step 4:
  output_artifacts: ["src/color-schemes/CleanTheme.colors", "src/color-schemes/CleanThemeDark.colors", "src/desktoptheme/clean-light/", "src/desktoptheme/clean-dark/", "src/look-and-feel/org.cleantheme.light.desktop/", "src/look-and-feel/org.cleantheme.dark.desktop/", "install.sh", "README.md", "LICENSE"]
  git_delta: 32 files added under src/, plus install.sh, README.md, LICENSE. Not a git repo.
  summary: Theme built from Breeze. Complete color schemes with Fedora-blue accent tokens, sparse desktoptheme overlays with metadata, plasmarc FallbackTheme=default, and softened SVG frames (edge strips normalized to 0.35 opacity, shadow groups 0.6). Look-and-feel packages set Breeze decoration with BorderSize=Tiny. JSON and SVG parse checks passed in the build.
  open_items: ["Contrast audit pending (step 4)", "Install test pending (step 5)"]

step 4 to step 5:
  output_artifacts: ["docs/design-audit-2026-12-22.md"]
  git_delta: 4 color files modified by audit fixes (src/color-schemes/*.colors, src/desktoptheme/clean-*/colors), DESIGN.md token updates, 1 file added (audit report). Not a git repo.
  summary: Design audit scored 86/100. Three P1 contrast failures in inherited/adjusted tokens were fixed and re-measured to AA pass in both variants. Remaining P2s: light inactive text at 3.69 to 4.21 to 1 (deliberate muting, Breeze inherited), light header tone close to window, GTK apps unchanged in v1.
  open_items: ["Install test pending (step 5)"]

step 5 to done:
  output_artifacts: ["~/.local/share/plasma/desktoptheme/clean-light/", "~/.local/share/plasma/desktoptheme/clean-dark/", "~/.local/share/color-schemes/CleanTheme.colors", "~/.local/share/color-schemes/CleanThemeDark.colors", "~/.local/share/plasma/look-and-feel/org.cleantheme.light.desktop/", "~/.local/share/plasma/look-and-feel/org.cleantheme.dark.desktop/"]
  git_delta: 0 files changed in repo during install test (files installed outside repo, then uninstall and reinstall tested cleanly)
  summary: Install test passed. KDE (kpackagetool6) resolves both Plasma Styles and both Global Themes by name. Uninstall removed only CleanTheme files and reinstall restored them. Theme is installed user-locally but not activated; the user activates it in System Settings.
  open_items: ["User to activate CleanTheme in System Settings and visually check panels, dialogs, KRunner, lock screen", "BorderSize=Tiny passthrough via Global Theme defaults still unverified live"]

## Decisions

- 2026-12-22 08:55 user approved task statement (Proceed).
- 2026-12-22 08:55 no workflow pattern matched at 60 percent or more, ad hoc decomposition used.
- 2026-12-22 08:55 catalog searches for "KDE Plasma theme" and "Linux desktop theme" returned no matches. "design tokens" search found ux-ui-agent-skills-design-tokens (https://skills-hub.ai/skills/ux-ui-agent-skills-design-tokens), a web/DTCG skill with no KDE build step, recorded as a gap rather than an install.
- 2026-12-22 08:55 plan drafted, awaiting approval.
- 2026-12-22 08:55 user approved plan, chain executed.
- 2026-12-22 09:05 step 1 research complete, handoff recorded.
- 2026-12-22 09:10 step 2 design approved by user (Approach A, both variants, Fedora blue), DESIGN.md written.
- 2026-12-22 09:20 step 3 build complete on attempt 2. SVG slice shrinking replaced with strip and shadow softening on measured evidence (center slice also 0.85 opacity; shrinking corners would break inherited radii).
- 2026-12-22 09:30 step 4 audit complete, 3 P1 contrast fixes applied and re-verified to AA.
- 2026-12-22 09:35 step 5 install, recognition, uninstall, reinstall all verified. Plan status complete.
- 2026-12-22 09:40 user chose later on saving the workflow as a skill. Marker: ask again if the KDE theme chain is repeated.
