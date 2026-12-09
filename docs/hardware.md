# Hardware Setup

[← Project README](../README.md) · [Docs index](README.md) · [简体中文](hardware.zh-CN.md) · [Assembly →](assembly.md)

Bill of materials, sourcing and printable shells for the 2UQ2 headband. The
[assembly guide](assembly.md) has the step-by-step photographs for both designs.

## Bill of materials and sourcing

| Item | Qty | What to check |
|---|---:|---|
| 3D-printed inner and outer shells | 1 each | [Download STEP / STL](#3d-printable-enclosures). Use matching parts from one design. |
| YLX-2UQ2 stereo kit | 1 | Left and right cameras, one mainboard with IMU and two compatible ribbon cables. Confirm 3840 × 1080 MJPEG stereo output and IMU over UVC XU. |
| Fasteners and head strap | 1 set each | Match the screws, mounting posts and strap attachment points to the hardware. |
| USB data cable | 1 | Use a data-capable cable to connect the headband to the phone or computer. |

Ask the supplier to confirm that the board, camera pair, ribbons and firmware are compatible. [YLX website](https://ylxzn.com/) · [YLX-2UQ2 inquiry page](https://chanpin.gongchang.com/show/906649336/) · [Email YLX](mailto:yinglongxin@ylxzn.com)

## 3D-printable enclosures

**Trial-fit revisions. Physical fit still needs verification.** Each ZIP contains matching inner and outer shells in both STEP and STL.

| Design | Download | Assembly |
|---|---|---|
| **1116 rectangular** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip) | [6 illustrated steps](assembly.md#1116-rectangular-assembly) |
| **25° curved** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip) | [4 illustrated steps](assembly.md#25-curved-assembly) |

[Both designs in one ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-shells-20261208.zip) · [SHA-256 checksums](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/SHA256SUMS) · [Hardware release](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)

1. Choose matching inner and outer shells. Import STL files in millimetres for slicing. Use STEP for design changes.
2. With power disconnected, check lens openings, USB-C plug clearance and ribbon routing before fastening the shell.
3. Connect the phone. Cover each lens in turn and check that the corresponding preview responds and both keep updating. Recalibrate stereo and camera–IMU after changing camera geometry.

<details>
<summary>Checksum and hardware specifications</summary>

Keep the downloaded hardware ZIPs and checksum file in the same folder. Check that the selected ZIP reports OK.

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

The reference USB ID is `1bcf:0b15`. Video is 3840 × 1080 MJPEG, split into two 1920 × 1080 views. IMU data comes from the headband over a UVC extension unit (XU). Secure the mainboard and both cameras during joint calibration recording. Moving the board may change camera–IMU extrinsics. The stereo USB workflow and the four-camera Orange Pi / ROS workflow are maintained separately.

</details>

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

Next: [Assembly](assembly.md), [Downloads](../README.md#downloads), [Calibration targets](calibration.md#11-calibration-targets), [Capture](capture.md), or [Calibration](calibration.md).

---

[Docs index](README.md) · [Assembly →](assembly.md)
