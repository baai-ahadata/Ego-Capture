# Ego Capture

**[Android APK and availability](docs/releases/README.md)** · **[Download Linux Installer](docs/releases/README.md)**

[简体中文](README.zh-CN.md) · [Detailed guides ↓](#detailed-guides)

## Quick start: phone capture

Use an Android 12+ / arm64 phone with USB Host / OTG and the matching headband.

<a href="docs/assets/capture-phone-ready-zh.png"><img src="docs/assets/capture-phone-ready-zh.png" width="280" alt="Ego Capture phone screen: stereo preview, task, device ID, frame rate, recording buttons and save location"></a>

*Real phone screen; Chinese labels are explained below. Code20 starts in English and includes a language switch.*

1. **Install and connect.** Get the APK from **Android APK and availability** above. Install it, connect the headband by USB and allow the requested app/USB permissions. Both previews (**左画面 / 右画面**, left / right) should keep updating.
2. **Set up a short test.** Enter **Task name / 任务名称** and **Device ID / 设备编号**. Choose **Target frame rate / 目标保存帧率**; try `30 FPS` first.
3. **Record, then save.** Tap **Start capture / 开始采集**, record 20–30 seconds, then tap **Stop and save / 停止并保存**.
4. **Keep the result.** Wait for **Save location / 保存位置** to show the session path before unplugging. Copy the **whole session folder**, including video, IMU, timestamps and metadata.

[Full phone tutorial: installation, export and troubleshooting →](docs/capture/README.md)

## Quick start: Linux calibration

Use the Linux tool when you need calibration. Ordinary phone capture can start independently.

<a href="docs/assets/calibration-quickstart.png"><img src="docs/assets/calibration-quickstart.png" width="700" alt="Linux calibration tool: stereo preview and start button above module, operation, device and measured target settings"></a>

*Real frame from the project owner's Camera tutorial. Click either image to enlarge. The board dimensions shown belong to this example; measure your own board.*

1. **Install and open.** Follow **Download Linux Installer** above: download and verify `camera.zip`, extract it and run `bash camera.run` as your normal user in the extracted folder. System dependency setup may request sudo and internet access. Connect the headband directly to the Linux computer.
2. **Choose the task.** **Calibration type / 标定类型** selects Camera, IMU or Camera–IMU. **Operation / 操作** selects live recording or calculation from an existing recording. Check **Device ID / 设备编号** and, for Camera / Camera–IMU, the measured target settings under **Before starting / 开始前核对**.
3. **Record or import.** Use the recording button under the previews, or select the existing data. Follow the movement instructions for your module:

| Module | What to do |
|---|---|
| **Camera / 相机** | Keep the headband still; move and tilt the target through both views. Keep `camera-camchain.yaml` after calculation. |
| **IMU / 静止噪声** | Keep the headband completely still. Plan 2–3 hours for noise recording, or import an existing recording. A complete noise YAML requires sufficient data and a successful fit. |
| **Camera–IMU / 联合** | Keep the target still; rotate and translate the whole headband. Calculation also needs the Camera YAML and an applicable IMU-noise YAML. |

4. **Check and save.** Wait for calculation to finish. Open the displayed result folder and retain the YAML files, reports and recording together. Review the report before using the parameters.

[Full calibration tutorial: target setup, two YAML inputs and troubleshooting →](docs/calibration/README.md)

---

## Detailed guides

Continue below for hardware, installation, file formats and validation limits.

## 1 Start here

Prepare hardware → get software and documentation → print a target if calibrating → install and make a short recording → capture or calibrate → inspect and back up results.

Phone capture and Linux calibration are separate entry points. Ordinary phone recording does not require prior calibration or the Linux tool. If your dataset needs device-specific calibration, complete the relevant calibration, copy the applicable parameters to the phone and then record the dataset.

## 2 Hardware preparation

| Item | Requirement |
|---|---|
| Headband | Matching 2UQ2 stereo cameras, mainboard IMU, ribbon cables and rigid frame |
| Cable | Data-capable USB; phone must support USB Host / OTG, not merely a Type-C connector |
| Phone | Android 12+; Huawei STG-AL00 is the tested reference. Current APK does not run on iPhone or HarmonyOS NEXT |
| Calibration computer | Ubuntu 22.04 / 24.04 desktop, x86_64, network and sudo access; 22.04 has new-machine evidence, 24.04 lacks equivalent hardware coverage |
| Target | Flat AprilGrid for Camera and Camera–IMU; not needed for stationary IMU |

Disconnect power before adjusting cables. Secure the mainboard and both cameras so they cannot move relative to each other during joint recording. Re-taping the board may change camera–IMU extrinsics. See [Hardware Setup README](docs/hardware/README.md).

## 3 Get software and files

Phone-only users need `Ego-Capture-code20-debug.apk` from the public code20 pre-release. Public availability and older-version links are maintained in [Release Downloads](docs/releases/README.md). A Source code ZIP is not an APK. Ordinary APK installation needs no Android build tools.

For Linux calibration, download `camera.zip` from the Release described in [Release Downloads](docs/releases/README.md). It contains the calibration application and Kalibr image. Guides and targets are available in this repository; the Android APK has its own release. Ordinary users do not need to clone or compile this repository. Download target files from the calibration-targets directory and use the checksum attached to each application release.

The code19 APK has a public pre-release entry. Linux package availability and verified links are maintained centrally on the download page. Do not substitute a source ZIP or an old installer.

Source checkout and build instructions belong in the [Development Guide](docs/guides/DEVELOPMENT.md). The released code19 APK corresponds to `feat/single-page-code19`, not necessarily main.

## 4 Print the calibration target

Both supplied targets use a 6×6 tag36h11 AprilGrid, IDs 0–35, spacing ratio 0.3.

| Target | PDF page | Black tag edge | White gap |
|---|---|---|---|
| Full-size | 700×700 mm | 88 mm | 26.4 mm |
| A4 | 210×297 mm | 25 mm | 7.5 mm |

Download the [original target ZIP](docs/calibration-targets/april_6x6_4x4.zip) or the individual [PDF/YAML pairs](docs/calibration-targets/README.md). Print at **100% / actual size**, disable fit-to-page, mount flat and measure after printing. Do not use the 88 mm settings for the A4 target. The UI takes millimetres; YAML `tagSize` is metres and `tagSpacing` is gap divided by edge length.

## 5 Install and make a first recording

### Data Capture App

Install the APK on the phone, grant the required permissions and connect the headband. Confirm continuous left/right images, enter task and device names, choose a save-FPS target and record 20–30 seconds. Stop and wait for the final export path before unplugging. Back up the complete session, including timestamps, IMU and metadata. Follow the [Data Capture App README](docs/capture/README.md).

### Camera & IMU Calibration App

Download and verify the complete ZIP, extract to a fresh directory, open a terminal in the directory containing `camera.run` and run:

```bash
# Ubuntu computer; current directory contains camera.run
bash camera.run
```

The image is included; installing/updating system packages still needs network access and sudo. Initially allow at least 30 GiB, plus recording/import space as indicated. Host ROS and Android build tools are not required. Exact download, checksum and extraction commands are in [Release Downloads](docs/releases/README.md).

Reopen “头环标定工具” from the application menu or run:

```bash
gio launch "$HOME/.local/share/applications/ego-camera-calibration.desktop"
```

Keep the launcher terminal open. The local browser port can change between launches. See the [Camera & IMU Calibration App README](docs/calibration/README.md) for installation alternatives and detailed operation.

## 6 Calibration workflow

Camera → IMU → Camera–IMU is the suggested order. Camera and IMU can swap order; joint motion can be recorded before supplying parameter files.

| Module | Recording action | Calculation input | Main outputs |
|---|---|---|---|
| Camera | Keep headband fixed, move target | Camera data/BAG and target dimensions; no IMU parameters | Camera YAML, PDF and TXT |
| IMU | Keep the device stationary | IMU data; CSV + capture JSON for reanalysis; no camera parameters | Allan curves, analysis and report; complete candidate YAML only when fitting conditions are met |
| Camera–IMU | Keep target fixed, move complete headband | Joint data, camera YAML, IMU-noise YAML and target geometry | Joint extrinsics/time-offset YAML, PDF and TXT |

Drag parameter YAML files into the joint calculation inputs, not PDF/TXT reports. IMU recording starts immediately without warm-up; two to three hours is a recommendation for long-term noise observation, with custom durations supported. Experimental weights remain experimental.

Recording controls sit next to live preview. Existing files/folders can be dropped or selected locally; calculation displays live logs and final paths. Independent joint-result checking is optional and collapsed by default.

## 7 Data, evidence and limits

Phone sessions are under `Android/data/com.egouvc.phone/files/data/<task>/<device>_session_<time>/`, containing stereo MKV, timestamp files, IMU CSV, available audio and metadata. Linux results use the displayed output path; the new-machine default root is `~/EgoStereoIMU/calibration_data/`. Retain inputs, applicable parameters, target configuration, reports, versions and logs together. See [Data Formats](docs/guides/DATA_FORMAT.md).

The current existing-data workflows produced Camera YAML/PDF/TXT (78.90 s), an IMU Allan analysis/report, and Camera–IMU YAML/PDF/TXT (185.71 s). The short IMU test did not produce a complete noise YAML; joint calculation reused experimental weights. This demonstrates working software paths, not universal compatibility, sustained 30 FPS, complete IMU intrinsics, hardware synchronization or final accuracy acceptance. Phone IMU uses packet-level host timestamps and zero orientation placeholders; strict IMU analysis may not identify every noise term. See [Validation & Limitations](docs/guides/VALIDATION.md).

## 8 Architecture and development

Android capture source lives here; Linux calibration source lives in [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools). This repository distributes a traceable calibration program snapshot. Phone sessions and Linux calibration recordings have different file/time contracts and are not interchangeable synchronized BAGs.

- [Architecture Review](docs/guides/ARCHITECTURE.md): actual modules, data flow, findings and improvement priorities.
- [Development Guide](docs/guides/DEVELOPMENT.md): source/build versions and PR workflow.
- [Documentation & Setup](docs/README.md): all guides, deployment files and targets.

Pre-release baseline: 2026-11-15; Android code20 / `0.3.9-english-default`, Linux `20261115-PROCESS-WAIT`. Exact source and checksums are in [BUILD_MANIFEST.json](docs/downloads/BUILD_MANIFEST.json). Third-party components retain their licenses; no single top-level license currently covers the full project. This documentation change does not select or replace licenses.

English-default release work is tracked in the [final review](docs/guides/FINAL_REVIEW.md). Both software releases are public pre-releases. Capture PR #2 has been merged; the Linux source and later documentation updates have separate review status.

- [Project Directory Tree](docs/guides/PROJECT_TREE.md)

- [Capture Output Directory Tree](docs/guides/OUTPUT_TREE.md)

[2026-11-15 release audit / 发布检查记录](docs/guides/RELEASE_AUDIT.md)
