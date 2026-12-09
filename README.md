# Ego Capture

Use the **2UQ2 stereo USB headband** to record video and IMU data on Android or calibrate on Ubuntu.

[简体中文](README.zh-CN.md) · [Hardware and printing](#2-hardware-preparation) · [Android capture](#3-android-capture) · [Linux calibration](#4-linux-calibration) · [Development and troubleshooting](#5-development-and-troubleshooting)

## 1 Start here

1. **Print and assemble one headband design.** [1116 rectangular ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip) · [Rectangular assembly](#1116-rectangular-assembly) | [25° curved ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip) · [Curved assembly](#25-curved-assembly)
2. **Test a phone recording.** Download the [Android APK](https://github.com/baai-ahadata/Ego-Capture/releases/download/v0.3.9-code20-apk/Ego-Capture-code20-debug.apk), connect the headband and [record for 20–30 seconds](#connect-preview-and-record).
3. **Calibrate when needed.** Use the [Ubuntu calibration workflow](#4-linux-calibration). You can do your first phone recording before calibration.

## 2 Hardware preparation

### Bill of materials and sourcing

| Item | Qty | What to check |
|---|---:|---|
| 3D-printed inner and outer shells | 1 each | [Download STEP / STL](#3d-printable-enclosures). Use matching parts from one design. |
| YLX-2UQ2 stereo kit | 1 | Left and right cameras, one mainboard with IMU and two compatible ribbon cables. Confirm 3840 × 1080 MJPEG stereo output and IMU over UVC XU. |
| Fasteners and head strap | 1 set each | Match the screws, mounting posts and strap attachment points to the hardware. |
| USB data cable | 1 | Use a data-capable cable to connect the headband to the phone or computer. |

Ask the supplier to confirm that the board, camera pair, ribbons and firmware are compatible. [YLX website](https://ylxzn.com/) · [YLX-2UQ2 inquiry page](https://chanpin.gongchang.com/show/906649336/) · [Email YLX](mailto:yinglongxin@ylxzn.com)

### 3D-printable enclosures

**Trial-fit revisions. Physical fit still needs verification.** Each ZIP contains matching inner and outer shells in both STEP and STL.

| Design | Download | Assembly |
|---|---|---|
| **1116 rectangular** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip) | [6 illustrated steps](#1116-rectangular-assembly) |
| **25° curved** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip) | [4 illustrated steps](#25-curved-assembly) |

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

### 1116 rectangular assembly

<details>
<summary>Show the 6 rectangular assembly steps</summary>

**Optional mount.** A sports camera head strap with a tilt-adjustable mount can help position the rectangular enclosure. Check the mount dimensions and attachment method against the enclosure before buying. With both live views open in Ego Capture, tilt the **whole enclosure** until both cameras cover the forward view and the area below that you need to record. Lock the mount, look down and turn your head to check for movement, and route the USB cable clear of the lenses and your line of sight.

#### 1. Lay out the parts

Set out the matching front shell and rear cover, stereo hardware, two compatible ribbons, fasteners, strap and USB data cable. Check the round lens openings and mounts and keep power disconnected during assembly.

[![Lay out the parts](docs/assets/assembly/square-1.jpg)](docs/assets/assembly/square-1.jpg)

#### 2. Mount the mainboard to the rear cover

Align and fasten the board to the rear cover. Check the USB-C opening alignment. Insert and latch both ribbons in the matching contact orientation while leaving the cameras free to position.

[![Mount the mainboard to the rear cover](docs/assets/assembly/square-2.jpg)](docs/assets/assembly/square-2.jpg)

#### 3. Fit both cameras in the front shell

Align each camera with its lens opening and fasten it inside the front shell. Confirm the lenses face outward and leave enough ribbon slack to open the cover without pulling on the connectors.

[![Fit both cameras in the front shell](docs/assets/assembly/square-3.jpg)](docs/assets/assembly/square-3.jpg)

#### 4. Check cable routing from the side

Before closing, make sure the ribbons bend naturally and the cover clears the components. Keep the cables away from shell edges and screw posts.

[![Check cable routing from the side](docs/assets/assembly/square-4.jpg)](docs/assets/assembly/square-4.jpg)

#### 5. Test the cover and connector clearance

Lower the cover gently and check that it seats without force. Check USB-C plug clearance. If the cover lifts or binds, reopen it and reroute the cables.

[![Test the cover and connector clearance](docs/assets/assembly/square-5.jpg)](docs/assets/assembly/square-5.jpg)

#### 6. Secure the cover and test capture

Fasten the cover and strap, then connect the phone with the USB data cable. Open Ego Capture, cover each lens in turn and check that the corresponding wearer-left or wearer-right live view responds.

[![Secure the cover and test capture](docs/assets/assembly/square-6.jpg)](docs/assets/assembly/square-6.jpg)

![Assembled 1116 rectangular stereo headband](docs/assets/assembly/2UQ2-square-1116-assembled.webp)

*This image shows the finished 1116 rectangular stereo headband after assembly (reconstructed from photos of the prototype). The two front lenses, top strap loop, and openings on the left side of the image are visible.*

</details>

### 25° curved assembly

<details>
<summary>Show the 4 curved assembly steps</summary>

#### 1. Lay out the curved shells and stereo kit

Use matching inner and outer shells from the 25° curved design. Set out the cameras, board, fasteners, strap and USB data cable and keep power disconnected during assembly.

[![Lay out the curved shells and stereo kit](docs/assets/assembly/ring-1.jpg)](docs/assets/assembly/ring-1.jpg)

#### 2. Locate the mainboard and route the ribbons

Secure the mainboard at its mounting position in the middle of the shell. Guide one ribbon to each camera mount. Check connector latches and USB-C clearance, leaving slack for smooth cable bends.

[![Locate the mainboard and route the ribbons](docs/assets/assembly/ring-2.jpg)](docs/assets/assembly/ring-2.jpg)

#### 3. Fit both cameras in their recessed mounts

Secure each camera in its own mount with the lens facing the corresponding opening. Check that the shell does not obstruct the lenses and the ribbons clear the screw posts.

[![Fit both cameras in their recessed mounts](docs/assets/assembly/ring-3.jpg)](docs/assets/assembly/ring-3.jpg)

#### 4. Close the shell and check both previews

Check for pinched cables, then secure the shell and strap. Connect the phone and cover each lens in turn to verify the two previews. Check the downward view and cable routing while wearing the headband.

[![Close the shell and check both previews](docs/assets/assembly/ring-4.jpg)](docs/assets/assembly/ring-4.jpg)

![Assembled 25° curved stereo headband](docs/assets/assembly/2UQ2-curved-25deg-assembled.webp)

*Assembled 25° curved stereo headband (retouched reference photo), showing the two front cameras, top vents, and rear strap.*

</details>

## 3 Android capture

### Download, verify and install code20

Use an **Android 12 or later**, **arm64-v8a** phone with USB Host / OTG and a data cable. Huawei STG-AL00 is the reference device. Enable OTG in system settings if your phone requires it.

Download the [Ego-Capture-code20-debug.apk](https://github.com/baai-ahadata/Ego-Capture/releases/download/v0.3.9-code20-apk/Ego-Capture-code20-debug.apk) and [SHA256SUMS](https://github.com/baai-ahadata/Ego-Capture/releases/download/v0.3.9-code20-apk/SHA256SUMS) from the [v0.3.9-code20-apk release page](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk).

The APK is a debug-signed pre-release (`com.egouvc.phone`, version code 20, version name `0.3.9-english-default`). Reproducing this APK from the current `main` build remains unverified.

Put the APK and checksum file in the same folder and run on Linux:

```bash
sha256sum -c SHA256SUMS &&
  sha256sum Ego-Capture-code20-debug.apk
```

Continue when the check reports OK and the second command prints `04be1bd2231b9c3efd18e127e481c967d81d8370df42563163f70597d3804ddd`. Copy the APK to the phone, open it from Files, allow installation from that source if prompted, then launch Ego Capture. Back up existing sessions before changing signing identities or uninstalling an older copy.

### Connect, preview and record

<details>
<summary>Show the Android capture screen</summary>

[![Phone controls for left and right previews, task, device ID, FPS, recording and save location](docs/assets/capture-phone-ready-zh.png)](docs/assets/capture-phone-ready-zh.png)

</details>

1. Grant the camera permission and the microphone permission if recording audio. Connect the headband by USB and approve the app's USB access prompt. Close other apps using the device.
2. Confirm that **Left preview / 左画面** and **Right preview / 右画面** both update continuously. Cover each lens in turn to verify wearer-left and wearer-right.
3. Enter **Task name / 任务名称** (for example, `test_first`) and **Device ID / 设备编号** (the actual headband ID). Set **Target frame rate / 目标保存帧率** to `30 FPS` for the first test.
4. Tap **Start capture / 开始采集**, record 20–30 seconds, then tap **Stop and save / 停止并保存**. Keep the app open and wait for **Saved location / 保存位置** to show the final session directory before disconnecting. A target FPS is a recording setting. Check the actual rate in the result.

### Copy and verify the session

The finalized session is under `/sdcard/Android/data/com.egouvc.phone/files/data/<task>/<device>_session_<time>/`. The app also keeps raw recordings in `files/episodes/`. To back up both, disconnect the headband after saving, connect the unlocked phone to the computer, enable **Developer options → USB debugging** and approve this computer. Run on Ubuntu:

```bash
sudo apt-get update && sudo apt-get install -y adb ffmpeg
adb devices -l
```

Continue when the phone state is `device`. For multiple devices, use `adb -s ACTUAL_SERIAL` in the commands below.

```bash
(
  set -eu
  PHONE_ROOT=/sdcard/Android/data/com.egouvc.phone/files
  BACKUP=$(mktemp -d "$HOME/EgoCapture-backup-XXXXXX")
  printf 'Backup directory: %s\n' "$BACKUP"
  for directory in data episodes; do
    if ! adb pull "$PHONE_ROOT/$directory" "$BACKUP/"; then
      printf 'Failed to copy %s. Partial backup kept at %s\n' "$directory" "$BACKUP" >&2
      exit 1
    fi
  done
)
```

Set `SESSION` to the actual copied session path. Run this in Bash:

```bash
(
  set -euo pipefail
  SESSION="/actual/path/to/copied/session"
  for eye in left right; do
    ffmpeg -v error -xerror -i "$SESSION/videos/$eye.mkv" -f null -
    frames=$(ffprobe -v error -count_frames -select_streams v:0 \
      -show_entries stream=nb_read_frames -of csv=p=0 "$SESSION/videos/$eye.mkv")
    timestamps=$(wc -l < "$SESSION/timestamps/${eye}_timestamps.txt")
    printf '%s: %s frames, %s timestamps\n' "$eye" "$frames" "$timestamps"
    test "$frames" -gt 0 && test "$frames" -eq "$timestamps" || exit 1
  done
  cmp "$SESSION/timestamps/left_timestamps.txt" "$SESSION/timestamps/right_timestamps.txt"
)
```

- Both videos should decode. Compare each frame count to its timestamp line count, and check matching frame indices and increasing timestamps. The two eyes originate from the same stereo frame.
- Inspect `meta.json` for export status, actual saved rate, skipped frames, sample counts and time sources. Check `imu/imu0.csv` and `imu/imu_raw_counts.csv`. The IMU timestamps are packet-level host times, and orientation zeros are placeholders. If audio is reported as valid, keep the WAV and `audio/audio_metadata.json`.
- Back up the entire session, raw Episode and any diagnostics. If you see `.partial` or incomplete status, retain the raw Episode and check storage and error details.

The exporter copies all files in the phone app’s `files/calibrations/` directory into each new session. After changing the headband or enclosure, use ADB to back up any existing calibration directory to the computer and verify the backup, then rename the old directory on the phone so it is outside `calibrations`. Prepare a local `calibrations` directory containing only parameters for the current device and assembly. Import it with the commands below, then make a short test recording and check which files the session contains.

```bash
adb shell mkdir -p /sdcard/Android/data/com.egouvc.phone/files/calibrations &&
  adb push calibrations/. /sdcard/Android/data/com.egouvc.phone/files/calibrations/
```

## 4 Linux calibration

### Download, verify, install and launch

Prepare Ubuntu 22.04 or 24.04 desktop on x86_64, internet access, sudo and at least 30 GiB free plus space for recordings and imports. The package includes the application and Kalibr image. Earlier Ubuntu 22.04 runs provide reference evidence. The final package still needs clean-machine acceptance.

Open the [Linux calibration Release](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual), expand **Assets**, and place [camera.zip](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/download/camera-easy-v1.9-bilingual/camera.zip) (about 1.8 GB) and [camera.zip.sha256](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/download/camera-easy-v1.9-bilingual/camera.zip.sha256) in the same fresh directory. Open a terminal there and continue only if each command succeeds:

```bash
sha256sum -c camera.zip.sha256 &&
  sudo apt-get update &&
  sudo apt-get install -y unzip &&
  unzip camera.zip &&
  bash camera.run --check &&
  bash camera.run
```

Run the installer as your normal user. It may ask for sudo when setting up system dependencies and USB access. Keep the launcher terminal open. To start the tool again, open **Headband Calibration Tool / 头环标定工具** in the application menu or run:

```bash
gio launch "$HOME/.local/share/applications/ego-camera-calibration.desktop"
```

Connect the headband directly to Linux with a data cable. Close other programs using it, reconnect after USB permission setup, and log out and back in if group membership changed. Confirm the local browser page shows PROCESS-WAIT and continuously updated left and right previews. Use the launcher-provided local address because the port can change.

<details>
<summary>Show the Linux calibration screen</summary>

[![Linux calibration preview, module and operation selectors, device ID and target fields](docs/assets/calibration-quickstart.png)](docs/assets/calibration-quickstart.png)

</details>

### Prepare the target

Download the [AprilGrid ZIP](docs/calibration-targets/april_6x6_4x4.zip) or choose a PDF and its YAML from these pairs. Both are 6×6 tag36h11, IDs 0–35.

| Target | Files | Nominal black tag edge / white gap |
|---|---|---|
| A4, 210 × 297 mm | [PDF](docs/calibration-targets/april_6x6_25mm_A4.pdf) · [YAML](docs/calibration-targets/april_6x6_25mm_A4.yaml) | 25 / 7.5 mm |
| Full-size, 700 × 700 mm | [PDF](docs/calibration-targets/april_6x6_88mm_full.pdf) · [YAML](docs/calibration-targets/april_6x6_88mm.yaml) | 88 / 26.4 mm |

Print at **100% / actual size**, turn off fit-to-page and mount flat on a rigid board. Measure the black edge and white gap after printing. Enter those measurements in millimetres in the app. In YAML, `tagSize` is in metres and `tagSpacing` is gap divided by tag edge. Camera and Camera–IMU use the target. Stationary IMU needs only the headband.

### Camera

1. Select **Camera** under **Calibration type** and **Record and calculate automatically** under **Operation**. Fill in the device ID, six rows, six columns, measured tag edge and gap. Try 60 seconds for the first run.
2. Keep the headband fixed. Start recording and move the target slowly through the centre, edges and corners, varying distance and tilt. Keep tags visible and sharp in both views. Check that the image-pair count increases.
3. Wait for recording, BAG preparation and the solver. Use **Open result folder**. Retain `camera.bag`, `aprilgrid.yaml`, `camera-camchain.yaml`, `camera-report-cam.pdf` and `camera-results-cam.txt`. Check the report for coverage and reprojection errors. Use the matching camera YAML for Camera–IMU.

### Stationary IMU

1. Select **IMU** with the same device ID. Place the rigid headband on a stable surface with cable slack. Maintain power, disable sleep and leave the device, table and cable still.
2. Start with the 60-second readout check and inspect sample counts, errors, duplicates and gaps. Plan 2–3 hours for longer-term noise analysis and select the duration before recording. Recording starts immediately.
3. Wait for analysis. Keep `imu_samples.csv` with `imu_capture.json`, plus `imu-allan.csv`, `imu-analysis.json`, `imu-report.pdf` and `imu-results.txt`. Review the per-axis fits. Use a matching `imu-candidate.yaml` only if a complete candidate was generated and the report supports it. Experimental weights are for explicitly identified joint tests.

### Camera–IMU

1. Select **Camera–IMU**, enter the same device ID and measured target geometry. Choose the motion recording workflow. For calculation, put `camera-camchain.yaml` in the **Camera** box and the matching IMU-noise YAML in the **IMU** box. Verify both filenames and that the parameters apply to this assembly.
2. Fix the target and move the whole rigid headband. Start briefly at rest, then smoothly yaw, pitch and roll, and add forward/back and sideways translations. Keep the target in both views. Try approximately 90 seconds for a first recording.
3. With both YAMLs, record and calculate. If recording before the YAMLs are ready, save the motion recording and later choose **Calculate from an existing recording**, select it, supply both YAMLs and start calculation.
4. Open the reported result folder after the solver finishes. Keep the joint recording, both input YAMLs, `joint-camchain-imucam.yaml`, `joint-report-imucam.pdf`, `joint-results-imucam.txt` and logs. Review the report and the estimated transform and time offset before using the parameters.

To reprocess, use **Calculate from an existing recording** and select one recording. Camera accepts a camera BAG plus its target YAML if available, IMU takes the paired CSV and capture JSON, and Camera–IMU takes a joint BAG or complete joint folder plus both parameter YAMLs. Retain the source inputs and the actual result path displayed by the tool. A phone export has a separate time and file format from a Linux calibration recording.

## 5 Development and troubleshooting

### Build the Android app

Use JDK 17, Android SDK Platform 35, Build Tools 34.0.0, NDK 27.3.13750724 and Android platform tools. The repository provides Gradle Wrapper 8.7 and the native UVC sources. The build uses AGP 8.6.1 and Kotlin 1.9.24. The first dependency resolution needs network access.

```bash
git clone https://github.com/baai-ahadata/Ego-Capture.git
cd Ego-Capture
git switch main
git rev-parse HEAD
export JAVA_HOME="/path/to/jdk-17"
export ANDROID_HOME="/path/to/Android/Sdk"
./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
```

Replace both toolchain paths with your local paths. A successful debug build produces `app/build/outputs/apk/debug/app-debug.apk`. Record the checkout SHA, build results and signing identity when comparing with a distributed APK. The Linux calibration source is in [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools).

### Common problems

| Symptom | Check or action |
|---|---|
| APK missing or checksum differs | Stop installation. Check the organization Release and use only a complete APK with a matching checksum. |
| No or one-sided preview | Check OTG, the data cable and permissions. Close competing apps, reconnect and check both previews. Power off before reseating a ribbon. |
| Saving is slow or incomplete | Keep the app open, check free space and retain raw Episodes and error reports. |
| ADB reports `unauthorized` or `offline` | Unlock the phone, approve the computer, and reconnect with a data cable. |
| Linux installer or USB fails | Check checksum, free space and the launcher error. Check network/apt mirrors if dependency setup failed. Reconnect USB after permission setup. |
| No valid IMU YAML or joint calculation will not start | Review fits and continuous sample duration. For joint calculation verify the recording, both corresponding YAMLs and the measured target. |
| Gradle fails before compilation | Check JDK, SDK/NDK paths, first-time dependency downloads and whether the environment can open local sockets. |

### Verified scope and remaining acceptance

The source audit verified 46 direct JVM tests, an arm64 NDK build and synthetic stereo/IMU format output. The reference phone record shows 35.43 seconds, 1,048 stereo pairs and 29.58 FPS. Linux has reference existing-recording results for Camera, IMU and Camera–IMU. The short IMU run produced analysis and reports, and the joint run used experimental weights. Full Gradle build/lint from current `main`, fresh installation of the final Linux package, equivalent Ubuntu 24.04 hardware coverage, sustained capture, hardware synchronization, physical fit and calibration accuracy still need acceptance.

Further reference: [Data formats](docs/guides/DATA_FORMAT.md) · [Validation record](docs/guides/VALIDATION.md) · [Build manifest](docs/downloads/BUILD_MANIFEST.json) · [Architecture](docs/guides/ARCHITECTURE.md).

Third-party components retain their respective licenses. The repository currently has no single top-level license covering the full project.
