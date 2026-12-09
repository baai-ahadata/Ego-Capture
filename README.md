# Ego Capture

![The two assembled Ego Capture headbands](docs/examples/readme/hero.jpg)

**Put the camera where the eyes are — record hands, objects and timing in one take.**

Ego Capture is a head-mounted stereo-inertial capture device for egocentric data:
two synchronised cameras and a 6-axis IMU on a printed headband, recorded by an
Android phone over one USB-C cable and calibrated on Ubuntu. The capture app, both
shell geometries (STEP + STL), the AprilGrid targets and the calibration toolkit
are published.

Three parts make a unit: a catalogue stereo kit, one printed shell, one Android phone.

**Status:** hardware trial fit · APK pre-release (code20) · calibration candidate
[简体中文](README.zh-CN.md) · [Documentation](docs/README.md) · [Downloads](#downloads) · [Overview page](https://baai-ahadata.github.io/hardware/ego-capture.html)

## Overview

| | |
|---|---|
| **Cameras** | 2 × 1920 × 1080, 30 fps target, stereo over UVC |
| **IMU** | 6-axis, 200 Hz, via the UVC extension unit |
| **Recorder** | Android 12+, arm64-v8a, USB host / OTG |
| **Calibration** | AprilGrid 6×6 · Kalibr on Ubuntu |
| **Shells** | 1116 rectangular · 25° curved (both trial fits) |
| **Parts** | ≈ US$100–200, phone excluded |
| **Reference build** | ≈ 120 g · 5 V from the phone · ~3 h per 64 GB |

Easy at every stage: **buy or print** the parts · **one cable** to capture ·
**print the target** and let the app solve · **one tap** to record.

*Weight, power and recording time are typical values from the reference build;
measure your own.*

## Quick start

You need the 2UQ2 stereo kit, one printed shell, an Android 12+ phone with USB
host / OTG, and Ubuntu for calibration.

### 1 · Build the headband — about an afternoon

![Parts, mainboard, cameras and the assembled headband](docs/examples/readme/build-2x2.jpg)

Pick 1116 rectangular or 25° curved, print the shells and assemble. The four
frames above are the whole build; the full photo sequence is in
[Hardware & assembly](docs/assembly.md).

### 2 · Record a test take — about 10 minutes

<img src="docs/examples/readme/capture-demo.gif" width="320" alt="Screen recording of the Ego Capture app recording a take">

Install the APK, plug in one USB-C cable and record 20–30 seconds. The app writes
one session folder — both videos, IMU samples, timestamps and metadata.
See [Capture](docs/capture.md). *UI shown in Chinese; the app switches to English.*

### 3 · Calibrate before real data — about an hour

![AprilGrid calibration target](docs/examples/readme/target.jpg)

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

## Status and scope

| Area | State |
|---|---|
| Hardware | Trial fit — printed shells still need a physical build |
| Capture APK | Pre-release, debug-signed (code20) |
| Linux calibration | Candidate; reference results only |
| Verified | 46 JUnit tests, arm64 build, one 35 s phone recording, reference calibration runs |

Evidence and open items: [Validation](docs/validation.md).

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

Third-party components retain their respective licenses. The repository currently
has no single top-level license covering the full project.
