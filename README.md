# LMusic

Unofficial ARM64 Android community build based on [ymusic-io/YMusicV4](https://github.com/ymusic-io/YMusicV4), pinned to `release-v4.0.29`.

## Branding changes

- App label and APK filename: **LMusic**
- Application ID: `io.lmusic.android`
- Default accent: deep violet (`#7C4DFF`)
- Original upstream layout and application implementation are retained.
- Initial CI build target: Android ARM64 (`arm64-v8a`).

## Build

Open **Actions → Build LMusic Android APK → Run workflow**. The workflow checks out the pinned upstream source and FFmpeg build dependency, applies the reproducible patch in `scripts/rebrand.py`, and uploads the APK as a workflow artifact.

## Important

This is an unofficial fork and is not affiliated with or endorsed by YMusic or YouTube. The upstream project explicitly warns users to be cautious with modified builds. Do not enter Google credentials into unofficial builds unless you have reviewed and trust the source and build. This workflow does not modify authentication or networking code. The resulting APK is debug-signed for testing and will not update an official YMusic installation in place.

YMusicV4 is licensed under GPL-3.0 (with the upstream `kmpCommon/` and `kmpHttp/` subtrees under Apache-2.0). See the upstream license files and retain all notices when redistributing. This repository provides the branding patch and build instructions; the corresponding upstream source is available at the pinned public tag above.
