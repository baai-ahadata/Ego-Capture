# Ego Capture

[![The two assembled Ego Capture headbands](docs/assets/readme/hero.jpg)](https://baai-ahadata.github.io/hardware/ego-capture.html)

**Put the camera where the eyes are — record hands, objects and timing in one take.**

Ego Capture is a head-mounted stereo-inertial capture device for egocentric data:
two synchronised cameras and a 6-axis IMU on a printed headband, recorded by an
Android phone over one USB-C cable and calibrated on Ubuntu. The capture app, both
shell geometries (STEP + STL), the AprilGrid targets and the calibration toolkit
are published.

Three parts make a unit: a catalogue stereo kit, one printed shell, one Android phone.

**Status:** hardware trial fit · APK pre-release (code20) · calibration candidate
[简体中文](README.zh-CN.md) · [Documentation](docs/README.md) · [Releases](docs/releases/README.md)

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

[![Parts, mainboard, cameras and the assembled headband](docs/assets/readme/build-2x2.jpg)](docs/hardware/assembly.md)

Pick 1116 rectangular or 25° curved, print the shells and assemble. The four
frames above are the whole build; the full photo sequence is in
[Hardware & assembly](docs/hardware/assembly.md).

### 2 · Record a test take — about 10 minutes

<a href="docs/capture/README.md"><img src="docs/assets/readme/capture-demo.gif" width="320" alt="Screen recording of the Ego Capture app recording a take"></a>

Install the APK, plug in one USB-C cable and record 20–30 seconds. The app writes
one session folder — both videos, IMU samples, timestamps and metadata.
*UI shown in Chinese; the app switches to English.*

### 3 · Calibrate before real data — about an hour

[![AprilGrid calibration target](docs/assets/readme/target.jpg)](docs/calibration/README.md)

Print the AprilGrid on A4 at 100% and run the Ubuntu app once per build. A test
recording before calibration is fine if you only want to check the hardware.

## Documentation

| Guide | What it covers |
|---|---|
| [Hardware](docs/hardware/README.md) | Bill of materials, sourcing, printing, connections |
| [Assembly](docs/hardware/assembly.md) | Both shell designs, step by step with photographs |
| [Capture](docs/capture/README.md) | APK, permissions, recording, copying and checking a take |
| [Calibration](docs/calibration/README.md) | Ubuntu app, camera / IMU / joint, targets |
| [Reference](docs/guides/DATA_FORMAT.md) | Data formats, timestamps, validation, architecture, build |
| [Troubleshooting](docs/guides/TROUBLESHOOTING.md) | Symptoms and the first checks to run |
| [Releases](docs/releases/README.md) | APK, Linux package, checksums, availability |

Full index: [docs/README.md](docs/README.md).

## Status and scope

| Area | State |
|---|---|
| Hardware | Trial fit — printed shells still need a physical build |
| Capture APK | Pre-release, debug-signed (code20) |
| Linux calibration | Candidate; reference results only |
| Verified | 46 JUnit tests, arm64 build, one 35 s phone recording, reference calibration runs |

Evidence and open items: [Validation](docs/guides/VALIDATION.md) ·
[Release audit](docs/guides/RELEASE_AUDIT.md).

## Repository layout

| Path | Contents |
|---|---|
| `app/` | Android capture app (Kotlin, UVC) |
| `docs/` | Hardware, capture, calibration, releases and guides |
| `third_party/` | Vendored UVC sources and their licenses |
| `scripts/` | Release and manifest tooling |

## Releases and license

- [Hardware release](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208) — STEP / STL shells
- [Capture APK](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk) — debug-signed pre-release
- [Calibration tool](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual) — Ubuntu package

Third-party components retain their respective licenses. The repository
currently has no single top-level license covering the full project.
