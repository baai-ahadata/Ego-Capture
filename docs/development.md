# Development Guide

[[English]](development.md) [[中文]](development.zh-CN.md)

[[Docs index]](README.md) [[Previous: Calibration]](calibration.md) [[Next: Validation]](validation.md)

Ordinary users should use [Downloads](../README.md#downloads). This repository owns Android capture; [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools) owns Linux calibration. Android source/documentation and Linux source are reviewed in their respective repository branches/PRs, without automatic merges to main.

## Source versions

Published Android code19 corresponds to `feat/single-page-code19`, commit `755dbe3cfd0a8d2dbf24c0f4b46b9aba37bb0b4b`. Do not infer main's source version from a new homepage.

```bash
git clone --branch feat/english-default-code20 \
  https://github.com/EgoOneLabs/Ego-Capture.git
cd Ego-Capture
```

The current code20 review branch is `feat/english-default-code20`; it changes fresh-install language defaults and retains explicit saved preferences. It is not yet a published APK. Preserve uncommitted work before changing checkouts.

## Android build

| Tool | Baseline |
|---|---|
| JDK | 17 |
| Gradle wrapper | 8.7 |
| Android Gradle Plugin | 8.6.1 |
| Kotlin | 1.9.24 |
| SDK | compile/target 35, minimum 31 |
| NDK | 27.3.13750724, according to project configuration |

Install/configure the SDK and `ANDROID_HOME`, then run:

```bash
./gradlew :app:testDebugUnitTest :app:assembleDebug
```

Output: `app/build/outputs/apk/debug/app-debug.apk`. Initial Gradle/Maven/SDK downloads require network access. Download failures are not headband failures. Use the same signing identity for an in-place update; do not advise uninstalling before backing up app data. Successful compilation still requires device checks for permissions, preview, recording, export and language switching.

Code20 was subsequently built on the reference workstation with this toolchain: all 46 JUnit tests passed. The debug APK and certificate were checked; phone runtime evidence and remaining limits are recorded in [Validation](validation.md).

## Linux source and package

Current PROCESS-WAIT source is on `feat/calibration-bilingual-20261115`. UI catalogs are separate from data; switching does not reload or modify parameters, paths or raw logs.

The checked-in [small installer](downloads/headband-calibration.zip) and [build provenance](validation.md#build-provenance) describe the bilingual PROCESS-WAIT source. The local final package contains code20 plus the full image-backed Linux installer; its hashes must be refreshed together after future source changes. The complete suite also includes a verified historical Kalibr image, whose provenance is retained separately.

```bash
# Check an existing installer without installing it.
unzip -oq headband-calibration.zip camera.run
bash camera.run --check
```

Source modules and responsibilities are described in [Architecture](#architecture). Do not modify solver algorithms as part of documentation/localization work.

## Contributions and publication

Keep ordinary usage guides in English `README.md`, with complete Chinese `README.zh-CN.md` counterparts. Use English UI as the fresh-install default while respecting explicit language choices. Preserve third-party licenses and original diagnostics.

Every PR should state the trigger, resulting behavior, tests and remaining limits. Never force-push over others' work, write directly to main or auto-merge. Do not upload private datasets or device parameters as defaults. The project-wide license and third-party redistribution scope still require maintainer decisions.

## Repository media

Screenshots and README images live in `examples/`. `examples/calibration` and
`examples/capture` hold the original app screenshots, `examples/assembly` the
build photographs, and `examples/readme` the landing-page assets. The README GIF
is a screen recording of the app, cropped and scaled from the original capture:

```bash
ffmpeg -ss 36 -t 10 -i capture-source.mp4 \
  -vf "crop=580:1140:0:140,scale=360:-1:flags=lanczos,fps=10,split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3" \
  -loop 0 docs/examples/readme/capture-demo.gif
```

## Architecture

Two applications share one headband and keep separate contracts. Android owns
USB acquisition, preview, recording, export and lifecycle. One Linux application
owns all three calibration modules, jobs, logs and results; Kalibr, ROS and Docker
remain external dependencies with their own licences. The two USB paths run
separately: a phone session is not implicitly a synchronized Linux BAG.

| Component | Ownership |
|---|---|
| Android capture | `app/`: USB, preview, recording, export and lifecycle |
| Linux calibration | Ego-Calib-Tools: capture/import, jobs, logs, results and environment |
| Solvers | Kalibr, ROS, Docker and existing libraries; retain provenance/licenses |
| Documentation | `docs/`: flat guides, examples and downloads |

A source review of code20 (2026-11-15) found the module split adequate. Current
priorities are release-first onboarding, exact APK branch/commit tracking,
cross-repository package consistency, explicit input contracts and a project-wide
licence decision.

## Repository layout

```text
Ego-Capture/
├── app/src/              Android capture
├── third_party/uvcandroid/
├── scripts/releases/     publish, download and check tooling
└── docs/
    ├── *.md              flat guides, English + .zh-CN
    ├── examples/         assembly, calibration, capture and README media
    └── downloads/        installer snapshot, checksum, targets/
```

## Data handoff

Retain device ID, assembly state, software versions, measured geometry and input
provenance. If large media, BAGs or images are stored separately, record their
paths and SHA-256 hashes. A small review archive does not replace an original-data
backup.

## Build problems

If Gradle fails before compilation, check JDK 17 and the SDK/NDK paths, first-time
dependency downloads and whether the environment can open local sockets. Keep
`local.properties` machine-local and never commit signing keys.

---

[← Calibration](calibration.md) · [Docs index](README.md) · [Validation →](validation.md)
