#!/usr/bin/env python3
"""Summarize Android UI structure for android-ui-design."""

from __future__ import annotations

import argparse
import os
from pathlib import Path


UI_PATTERNS = {
    "compose": ["@Composable", "MaterialTheme", "Scaffold(", "NavHost("],
    "xml_layout": ["<androidx.constraintlayout", "<LinearLayout", "<FrameLayout", "<androidx.recyclerview"],
    "theme": ["themes.xml", "styles.xml", "Color.kt", "Type.kt", "Shape.kt"],
    "layout_risk": ["imePadding", "navigationBarsPadding", "statusBarsPadding", "WindowInsets", "innerPadding", "Scaffold("],
    "ads": ["AdView", "BannerAd", "NativeAd", "AppOpenAd", "InterstitialAd", "RewardedAd", "com.google.android.gms.ads"],
    "inputs": ["TextField", "OutlinedTextField", "BasicTextField", "EditText", "KeyboardOptions", "imeAction"],
    "bottom_surfaces": ["NavigationBar", "BottomNavigation", "bottomBar", "ModalBottomSheet", "BottomSheet", "SnackbarHost"],
}

DEFAULT_EXCLUDES = {
    ".git",
    ".gradle",
    ".idea",
    ".kotlin",
    "build",
    "captures",
    "node_modules",
    "android-sdk",
    "flutter",
    "gradle",
    "npm-global",
}


def collect_files(root: Path, suffixes: tuple[str, ...], include_all: bool) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        if not include_all:
            dirnames[:] = [name for name in dirnames if name not in DEFAULT_EXCLUDES]
        base = Path(dirpath)
        for filename in filenames:
            if filename.endswith(suffixes):
                files.append(base / filename)
    return sorted(files)


def contains_any(path: Path, needles: list[str]) -> bool:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False
    return any(needle in text for needle in needles)


def relative_list(root: Path, files: list[Path], limit: int = 20) -> list[str]:
    rels = [str(p.relative_to(root)) for p in files]
    if len(rels) > limit:
        return rels[:limit] + [f"... {len(rels) - limit} more"]
    return rels


def looks_like_ui_path(path: Path) -> bool:
    parts = {part.lower() for part in path.parts}
    return bool(parts & {"ui", "presentation", "design", "components", "component", "theme", "view", "views", "widget"})


def looks_like_ad_file(path: Path) -> bool:
    lowered = str(path).lower()
    if any(part in lowered for part in ["/ads/", "/admob/", "/monetization/"]):
        return True
    return any(token in path.name.lower() for token in ["ad", "banner", "nativead", "interstitial", "rewarded"])


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize Android UI files and likely design-system sources.")
    parser.add_argument("project_root", nargs="?", default=".", help="Android project root")
    parser.add_argument("--include-all", action="store_true", help="include build, SDK, Gradle, Flutter, and dependency cache directories")
    args = parser.parse_args()

    root = Path(args.project_root).resolve()
    if not root.exists():
        parser.error(f"project root does not exist: {root}")

    kotlin = collect_files(root, (".kt",), args.include_all)
    java = collect_files(root, (".java",), args.include_all)
    layouts = collect_files(root, (".xml",), args.include_all)

    compose_files = [p for p in kotlin if contains_any(p, UI_PATTERNS["compose"])]
    layout_files = [p for p in layouts if "/res/layout/" in str(p) or "\\res\\layout\\" in str(p)]
    value_files = [p for p in layouts if "/res/values/" in str(p) or "\\res\\values\\" in str(p)]
    theme_like = [
        p for p in kotlin + layouts
        if p.name in UI_PATTERNS["theme"] or p.name in {"colors.xml", "dimens.xml", "typography.xml"}
    ]
    component_like = [
        p for p in kotlin
        if looks_like_ui_path(p)
        and any(token in p.name.lower() for token in ["button", "textfield", "toolbar", "appbar", "card", "dialog", "sheet", "row", "item"])
    ]
    all_source = kotlin + java + layouts
    layout_risk = [p for p in all_source if contains_any(p, UI_PATTERNS["layout_risk"])]
    ad_files = [p for p in all_source if looks_like_ad_file(p) and contains_any(p, UI_PATTERNS["ads"])]
    input_files = [p for p in all_source if contains_any(p, UI_PATTERNS["inputs"])]
    bottom_surface_files = [p for p in all_source if contains_any(p, UI_PATTERNS["bottom_surfaces"])]

    token_score = sum(bool(items) for items in [theme_like, component_like])
    if component_like and theme_like:
        maturity = "componentized"
    elif theme_like:
        maturity = "token-only"
    else:
        maturity = "low/unknown"

    print(f"Project: {root}")
    print(f"Kotlin files: {len(kotlin)}")
    print(f"Java files: {len(java)}")
    print(f"XML files: {len(layouts)}")
    if not args.include_all:
        print(f"Excluded directories: {', '.join(sorted(DEFAULT_EXCLUDES))}")
    print()
    print(f"Likely Compose files: {len(compose_files)}")
    for item in relative_list(root, compose_files):
        print(f"  - {item}")
    print()
    print(f"XML layout files: {len(layout_files)}")
    for item in relative_list(root, layout_files):
        print(f"  - {item}")
    print()
    print("Theme/token candidates:")
    for item in relative_list(root, theme_like):
        print(f"  - {item}")
    print()
    print("Component wrapper candidates:")
    for item in relative_list(root, component_like):
        print(f"  - {item}")
    print()
    print(f"Design-system maturity signal: {maturity} ({token_score}/2)")
    print()
    print("High-risk layout candidates:")
    print(f"  Layout/inset files: {len(layout_risk)}")
    for item in relative_list(root, layout_risk, limit=12):
        print(f"    - {item}")
    print(f"  Ad files: {len(ad_files)}")
    for item in relative_list(root, ad_files, limit=12):
        print(f"    - {item}")
    print(f"  Input/IME files: {len(input_files)}")
    for item in relative_list(root, input_files, limit=12):
        print(f"    - {item}")
    print(f"  Bottom surface files: {len(bottom_surface_files)}")
    for item in relative_list(root, bottom_surface_files, limit=12):
        print(f"    - {item}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
