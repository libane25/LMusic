#!/usr/bin/env python3
"""Apply the LMusic branding to a clean YMusicV4 checkout.

This is a small, reproducible patch over the upstream GPL-3.0 source. It does
not alter authentication, account, networking, or playback implementation.
"""
from pathlib import Path

root = Path.cwd()
if not (root / "androidApp").is_dir():
    raise SystemExit("Run this script from the checked-out YMusicV4 source root.")

gradle = root / "androidApp/build.gradle.kts"
theme = root / "commonUi/src/commonMain/kotlin/io/ymusic/ui/Theme.kt"
strings = root / "androidApp/src/main/res/values/strings.xml"
settings = root / "settings.gradle.kts"
ffmpeg_build = root / "buildSrc/src/main/kotlin/FfmpegBuild.kt"


def replace_once(path: Path, old: str, new: str):
    data = path.read_text(encoding="utf-8")
    count = data.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence in {path}: {old!r}; found {count}")
    path.write_text(data.replace(old, new), encoding="utf-8")


replace_once(gradle, 'base { archivesName.set("YMusic-$appVersionName") }',
             'base { archivesName.set("LMusic-$appVersionName") }')
replace_once(gradle, 'applicationId = "io.ymusic.android"',
             'applicationId = "io.lmusic.android"')
replace_once(gradle, 'val appAbis = FfmpegBuild.ANDROID_ABIS',
             'val appAbis = listOf("arm64-v8a") // LMusic initial build target')
replace_once(theme, 'val DefaultAccent = Color(0xFFE8732A)',
             'val DefaultAccent = Color(0xFF7C4DFF) // LMusic deep violet')
replace_once(strings, '<string name="app_name">YMusic V4</string>',
             '<string name="app_name">LMusic</string>')
replace_once(settings, 'rootProject.name = "YMusicV4"',
             'rootProject.name = "LMusic"')
replace_once(ffmpeg_build,
             'val ANDROID_ABIS = listOf("armeabi-v7a", "arm64-v8a", "x86", "x86_64")',
             'val ANDROID_ABIS = listOf("arm64-v8a") // LMusic initial build target')

# Recolor only the existing launcher artwork from green to dark blue.
# Geometry, play glyph, and all other app colors remain unchanged.
rings = root / "androidApp/src/main/res/drawable/ic_launcher_rings.xml"
background = root / "androidApp/src/main/res/values/ic_launcher_background.xml"
ring_colors = {
    "#267C4E": "#123B70",
    "#2C8E5A": "#174A85",
    "#32A065": "#1C5A9B",
    "#39B170": "#236CB0",
    "#3FC37C": "#2C80C5",
}
ring_data = rings.read_text(encoding="utf-8")
for old_color, new_color in ring_colors.items():
    count = ring_data.count(old_color)
    if count < 1:
        raise SystemExit(f"Expected at least one {old_color} in {rings}")
    ring_data = ring_data.replace(old_color, new_color)
rings.write_text(ring_data, encoding="utf-8")
replace_once(background, "#267C4E", "#123B70")
print("Applied LMusic branding: app label, application ID, archive name, project name, purple accent, dark-blue launcher icon, ARM64-only native target.")
