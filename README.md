# Ego Capture

![The two assembled Ego Capture headbands](docs/examples/readme/hero.jpg)

**Put the camera where the eyes are — record hands, objects and timing in one take.**

A low-cost egocentric data-capture setup with the whole workflow accessible:
a printed shell, an Android capture app and Ubuntu calibration.

- **Low cost** — ≈¥1,200 in parts, phone excluded; no custom machining.
- **Open source** — capture app Apache-2.0; shell CAD (STEP + STL) CERN-OHL-S-2.0; calibration and guides accessible.
- **Plug in and record** — one USB-C cable; the phone records, Ubuntu calibrates.

<p align="center">
  <a href="docs/README.md">Documentation</a> · <a href="#downloads">Downloads</a> · <a href="https://baai-ahadata.github.io/hardware/ego-capture.html">Overview page</a>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a>
</p>

## Overview

| | |
|---|---|
| **Cameras** | 2 × 1920 × 1080, split from one 3840 × 1080 MJPEG stream |
| **Frame rate** | 29.24–29.65 fps per eye, measured (30 fps target) |
| **Field of view** | ≈ 100° diagonal per eye (module spec) |
| **IMU** | 6-axis, 200 Hz |
| **Recorder** | Android 12+, arm64-v8a, USB host / OTG; tested Huawei STG-AL00 |
| **Weight** | 107 g — 25° shell, assembled; ≈120 g with strap |
| **Storage** | ≈ 21 GB per recorded hour |
| **Outputs** | left/right MKV · frame timestamps · IMU CSV · session meta (+WAV when audio is valid) |
| **Calibration** | AprilGrid 6×6 · Kalibr on Ubuntu |
| **Shells** | 1116 rectangular · 25° curved (both trial fits) |
| **Parts** | ≈ ¥1,200, phone excluded |

Easy at every stage: **print the shell** from published files · **one cable** to capture ·
**print the target** and let the app solve · **one tap** to record.

*Frame rate, weight and storage are measured on the reference build; field of
view and IMU rate are module specs. Your print and camera batch will vary.*

## Quick start

You need the 2UQ2 stereo kit, one printed shell, an Android 12+ phone with USB
host / OTG, and Ubuntu for calibration.

### 1 · Build the headband — about an afternoon

<table>
  <tr>
    <td><img src="docs/examples/readme/steps/1-board.jpg" alt="Board and ribbons fastened to the rear cover"><br><strong>Board.</strong> Fasten the stereo module to the rear cover and latch both ribbons.</td>
    <td><img src="docs/examples/readme/steps/2-cameras.jpg" alt="Cameras seated in the front shell"><br><strong>Cameras.</strong> One behind each lens opening, ribbon left free to flex.</td>
  </tr>
  <tr>
    <td><img src="docs/examples/readme/steps/3-cover.jpg" alt="Cover lowered over the front shell"><br><strong>Cover.</strong> Lower it and check the USB-C plug clears the opening.</td>
    <td><img src="docs/examples/readme/steps/4-closed.jpg" alt="Closed headband, cover secured"><br><strong>Done.</strong> Cover secured — plug in and confirm both live views.</td>
  </tr>
</table>

Pick 1116 rectangular or 25° curved, print the shells and assemble. The four
frames above are the whole build; the full photo sequence is in
[Hardware & assembly](docs/assembly.md).

### 2 · Record a test take — about 10 minutes

<p align="center">
  <img src="docs/examples/readme/capture-demo.gif" width="320" alt="Screen recording of the Ego Capture app recording a take">
</p>

Install the APK, plug in one USB-C cable and record 20–30 seconds. The app writes
one session folder — both videos, IMU samples, timestamps and metadata.
See [Capture](docs/capture.md). *UI shown in Chinese; the app switches to English.*

### 3 · Calibrate before real data — about an hour

Print the AprilGrid on A4 at 100% and run the Ubuntu app once per build. See
[Calibration](docs/calibration.md). A test recording before calibration is fine
if you only want to check the hardware.

## Documentation

| Guide | What it covers |
|---|---|
| [Hardware](docs/hardware.md) | Bill of materials, sourcing, printing, connections |
| [Assembly](docs/assembly.md) | Both shell designs, step by step with photographs |
| [Capture](docs/capture.md) | APK, permissions, recording, copying and checking a take |
| [Calibration](docs/calibration.md) | Ubuntu app, camera / IMU / joint, targets |

Full index: [docs/README.md](docs/README.md).

## Repository layout

| Path | Contents |
|---|---|
| `app/` | Android capture app (Kotlin, UVC) |
| `docs/` | Flat guides, `examples/` media and `downloads/` files |
| `third_party/` | Vendored UVC sources and their licenses |
| `scripts/` | Release and download tooling |

## Downloads

Current public pre-release. Large packages live on the release pages, not in this
repository.

- **Android capture app** — [APK v0.3.9-code20](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk),
  debug-signed, SHA-256 on the release page. Install steps: [Capture](docs/capture.md#2-install-the-apk).
- **Linux calibration package** — [camera-easy-v1.9-bilingual](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual),
  `camera.zip` (~1.8 GB) with its checksum beside it. Install steps: [Calibration](docs/calibration.md#2-download-install-and-update).
- **Printable shells** — [hardware-2uq2-20261208](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208),
  STEP and STL. Materials and printing: [Hardware](docs/hardware.md).
- **Calibration targets** — [A4 and 700 mm PDF/YAML](docs/calibration.md#11-calibration-targets).

Maintainers confirm redistribution permissions before publication. Production
signing, fresh-machine installation and calibration accuracy are accepted
separately; keep raw recordings and test builds on the workstation.

## License

- Android capture app and scripts — [Apache-2.0](LICENSE).
- Shell CAD (STEP and STL) — [CERN-OHL-S-2.0](LICENSE-hardware).
- Vendored third-party sources keep their own licences; the YLX-2UQ2 stereo kit is not covered by these licences.

The guides and photographs are published alongside the project for reuse with
attribution.
