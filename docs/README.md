# Documentation & Setup

[简体中文](README.zh-CN.md) · [Project overview](../README.md)

Start with hardware → assembly → release downloads → target printing when needed → installation → recording/calculation → backup. Ordinary users do not need to clone source.

| Guide | Contents |
|---|---|
| [Release Downloads](releases/README.md) | Availability, APK, complete Linux ZIP, checksums and installation |
| [Hardware Setup](hardware/README.md) | Bill of materials, sourcing, printing, mounting, cables and space |
| [Assembly](hardware/assembly.md) | Both shell designs, step by step with photographs |
| [Calibration Targets](calibration-targets/README.md) | Original PDF/YAML pairs, actual-size printing and measurement |
| [Data Capture App README](capture/README.md) | Android installation, permissions, short recording and complete backup |
| [Camera & IMU Calibration App README](calibration/README.md) | Unified app, three modules, imported data, required YAMLs, logs and result paths |
| [Data Formats](guides/DATA_FORMAT.md) | File contracts, fields, units and time semantics |
| [Validation & Limitations](guides/VALIDATION.md) | Evidence, tested scope and unproven claims |
| [Development Guide](guides/DEVELOPMENT.md) | Source branches, toolchain and contribution workflow |
| [Troubleshooting](guides/TROUBLESHOOTING.md) | Symptoms, checks and the first things to try |
| [Architecture Review](guides/ARCHITECTURE.md) | Modules, data flow and findings |
| [Final Review](guides/FINAL_REVIEW.md) | Remaining build, installation and publication gates |

English files are the default; Chinese counterparts use the `.zh-CN.md` suffix. Original screenshots may show the older Chinese interface and are captioned accordingly. Historical status/handoff files remain for traceability and are not current onboarding instructions.

The [small installer snapshot](downloads/headband-calibration.zip) and [build manifest](downloads/BUILD_MANIFEST.json) describe the bilingual PROCESS-WAIT source. Code20 and the full image-backed installer are built local candidates; public availability is tracked on the download page. Large APKs/images belong in Releases, not Git history.

- [Project Directory Tree](guides/PROJECT_TREE.md)

- [Capture Output Directory Tree](guides/OUTPUT_TREE.md)
