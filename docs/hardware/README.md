# Hardware Setup README

[简体中文](README.zh-CN.md) · [Project overview](../../README.md)

The project README has the current [materials list](../../README.md#bill-of-materials-and-sourcing), [printing files](../../README.md#3d-printable-enclosures), [1116 rectangular assembly](../../README.md#1116-rectangular-assembly), and [25° curved assembly](../../README.md#25-curved-assembly).

Reference USB ID is `1bcf:0b15`. Confirm connector orientation, pinout, and power ratings against the kit or vendor instructions. Matching appearance or USB ID alone does not establish compatibility.

## Connections

| Task | Connection and app |
|---|---|
| Daily capture | Headband → phone over OTG; Android capture app |
| Three calibration modules | Headband → Linux USB; unified calibration tool |
| Recompute existing data | Files on Linux; existing-recording workflow |

Use only one device-owning program at a time. Grant the requested permissions and confirm continuous stereo images before recording.

## Space and recording conditions

Initially allow at least 30 GiB for Linux deployment, plus recording/import space indicated by the app. This is a planning recommendation, not a hardware-derived minimum. Phone storage includes both raw Episodes and exports.

For stationary IMU recording, disable sleep, maintain power, use a stable surface and leave the cable slack. Do not touch the device or table. No forced level orientation or warm-up countdown is required. Two to three hours is recommended for long-term noise observation; custom durations are supported.

Next: [Downloads](../releases/README.md), [Target printing](../calibration-targets/README.md), [Capture](../capture/README.md), or [Calibration](../calibration/README.md).
