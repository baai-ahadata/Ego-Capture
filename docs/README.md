# Documentation & Setup

[简体中文](README.zh-CN.md) · [Project overview](../README.md)

Start with hardware → assembly → release downloads → target printing when needed → installation → recording/calculation → backup. Ordinary users do not need to clone source.

| Guide | Contents |
|---|---|
| [Release Downloads](releases.md) | Availability, APK, complete Linux ZIP, checksums and installation |
| [Hardware Setup](hardware.md) | Bill of materials, sourcing, printing, mounting, cables and space |
| [Assembly](assembly.md) | Both shell designs, step by step with photographs |
| [Capture & data](capture.md) | Android installation, recording, backup, data formats, output tree and troubleshooting |
| [Camera & IMU calibration](calibration.md) | Unified app, three modules, targets, imported data, required YAMLs, logs and result paths |
| [Validation & Limitations](validation.md) | Evidence, release gates and unproven claims |
| [Development Guide](development.md) | Architecture, repository layout, toolchain, build problems and contributions |

English files are the default; Chinese counterparts use the `.zh-CN.md` suffix. Original screenshots may show the older Chinese interface and are captioned accordingly. Dated status, handoff and interface notes were removed in the 2026-12 restructure; they remain in git history.

The [small installer snapshot](downloads/headband-calibration.zip) and [build provenance](validation.md#build-provenance) describe the bilingual PROCESS-WAIT source. Code20 and the full image-backed installer are built local candidates; public availability is tracked on the download page. Large APKs/images belong in Releases, not Git history.

