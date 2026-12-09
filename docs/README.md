# Documentation & Setup

[← Project README](../README.md) · [简体中文](README.zh-CN.md) · [Hardware →](hardware.md)

Start with hardware → assembly → downloads in the [project README](../README.md#downloads) → target printing when needed → installation → recording/calculation → backup. Ordinary users do not need to clone source.

| Guide | Contents |
|---|---|
| [Hardware Setup](hardware.md) | Bill of materials, sourcing, printing, mounting, cables and space |
| [Assembly](assembly.md) | Both shell designs, step by step with photographs |
| [Capture & data](capture.md) | Android installation, recording, backup, data formats, output tree and troubleshooting |
| [Camera & IMU calibration](calibration.md) | Unified app, three modules, targets, imported data, required YAMLs, logs and result paths |
| [Validation & Limitations](validation.md) | Evidence, release gates and unproven claims |
| [Development Guide](development.md) | Architecture, repository layout, toolchain, build problems and contributions |

English files are the default; Chinese counterparts use the `.zh-CN.md` suffix. Original screenshots may show the older Chinese interface and are captioned accordingly. Dated status, handoff and interface notes were removed in the 2026-12 restructure; they remain in git history.

The [small installer snapshot](downloads/headband-calibration.zip) and [build provenance](validation.md#build-provenance) describe the bilingual PROCESS-WAIT source. Code20 and the full image-backed installer are published as public pre-releases; links and checksums live in the [project README Downloads](../README.md#downloads). Large APKs and images belong in Releases, not Git history.
