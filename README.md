# Ego Capture

Manual for the 2UQ2 stereo USB headband. Use an Android phone to capture and export sessions, or connect the headband directly to Ubuntu for calibration. You can make a first phone recording before calibrating.

[简体中文](README.zh-CN.md) · [Hardware and printing](#2-hardware-preparation) · [Android capture](#3-android-capture) · [Linux calibration](#4-linux-calibration) · [Development and troubleshooting](#5-development-and-troubleshooting)

## 1 Start here

1. Prepare the stereo kit, print one matching pair of shells and assemble the headband.
2. Install the Android APK, make a 20–30 second recording, copy it to a computer and check the output.
3. For device-specific calibration, print and measure the AprilGrid, install the Linux tool, run the required modules, and review and retain their results.

## 2 Hardware preparation

| Item | Requirement |
|---|---|
| Headband | Matching 2UQ2 stereo cameras, mainboard IMU, ribbon cables and rigid frame |
| Cable | Data-capable USB; phone must support USB Host / OTG, not merely a Type-C connector |
| Phone | Android 12+; Huawei STG-AL00 is the tested reference. Current APK does not run on iPhone or HarmonyOS NEXT |
| Calibration computer | Ubuntu 22.04 / 24.04 desktop, x86_64, network and sudo access; 22.04 has new-machine evidence, 24.04 lacks equivalent hardware coverage |
| Target | Flat AprilGrid for Camera and Camera–IMU; not needed for stationary IMU |

Disconnect power before adjusting cables. Secure the mainboard and both cameras so they cannot move relative to each other during joint recording. Re-taping the board may change camera–IMU extrinsics.

### Bill of materials and sourcing

| Item | Qty | What to check |
|---|---:|---|
| YLX-2UQ2 camera modules | 2 | Confirm that the left and right cameras match the board |
| 2UQ2 mainboard with IMU | 1 | Confirm stereo USB UVC video and IMU data over a UVC extension unit |
| Compatible camera ribbon cables | 2 | Confirm cable length, connector and contact orientation |
| Printed inner and outer shells | 1 each | Use matching parts from either the 1116 rectangular or the 25° curved design |
| Camera, board and shell fasteners | 1 set | Match the hardware and printed mounting points |
| Head strap and USB data cable | 1 each | Match the strap to the shell and use a data-capable cable with a USB Host / OTG phone |

Ask the supplier to confirm the board, camera pair, cables and applicable firmware, including 3840 × 1080 MJPEG stereo output and IMU over UVC XU. [YLX website](https://ylxzn.com/) · [YLX-2UQ2 inquiry page](https://chanpin.gongchang.com/show/906649336/) · [Email YLX](mailto:yinglongxin@ylxzn.com)

### 3D-printable enclosures

**Trial-fit revision. Physical fit still needs verification.** These files are the December 8, 2026 revision. Print matching inner and outer parts and test their fit with your own boards.

[Download all STEP and STL files](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-shells-20261208.zip) · [SHA-256 checksum](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/SHA256SUMS) · [GitHub release](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)

| Design | Folder inside the ZIP | Contents |
|---|---|---|
| **[1116 rectangular download](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip)** | `1116方形_恢复原圆孔` | Inner shell (rear cover) and outer shell with the restored round openings, both in STEP and STL |
| **[25° curved download](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip)** | `25度环形_摄像头内嵌支座` | Inner shell and outer shell with recessed camera mounts, both in STEP and STL |

1. Choose matching inner and outer parts. Import STL files directly into the slicer, or edit the STEP files in CAD.
2. Use millimetres. Inspect the lens openings, board mounts, USB-C cutout and mating surfaces in the slicer. Test the fastener fit and connector clearance before final assembly.
3. Disconnect power before attaching ribbon cables. Confirm the contacts and latches and leave room for the cables to bend when the cover closes.
4. Connect the assembled unit to an Android phone. Cover each lens in turn and check that the corresponding wearer-left or wearer-right preview responds and both previews resume updating. Recalibrate stereo and camera–IMU after changing camera geometry.

Keep the hardware ZIPs and the release checksum file in the same directory. With a single split ZIP, the command skips absent files. Check that the selected ZIP reports OK.

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

The reference USB ID is `1bcf:0b15`. Confirm that board firmware, both camera modules, ribbon orientation and pinout match the kit. Confirm scale in the slicer, then test-fit the parts and check both lens openings, USB access and shell alignment before securing the cameras and mainboard.

### 1116 rectangular assembly

**Optional mount.** A sports camera head strap with a tilt-adjustable mount can help position the rectangular enclosure. Check the mount dimensions and attachment method against the enclosure before buying. With both live views open in Ego Capture, tilt the **whole enclosure** until both cameras cover the forward view and the area below that you need to record. Lock the mount, look down and turn your head to check for movement, and route the USB cable clear of the lenses and your line of sight.

#### 1. Lay out the parts

Set out the matching front shell and rear cover, stereo hardware, two compatible ribbons, fasteners, strap and USB data cable. Check the round lens openings and mounts and keep power disconnected during assembly.

<a href="docs/assets/assembly/square-1.jpg"><img src="docs/assets/assembly/square-1.jpg" width="360" alt="Lay out the parts"></a>

#### 2. Mount the mainboard to the rear cover

Align and fasten the board to the rear cover. Check the USB-C opening alignment. Insert and latch both ribbons in the matching contact orientation while leaving the cameras free to position.

<a href="docs/assets/assembly/square-2.jpg"><img src="docs/assets/assembly/square-2.jpg" width="360" alt="Mount the mainboard to the rear cover"></a>

#### 3. Fit both cameras in the front shell

Align each camera with its lens opening and fasten it inside the front shell. Confirm the lenses face outward and leave enough ribbon slack to open the cover without pulling on the connectors.

<a href="docs/assets/assembly/square-3.jpg"><img src="docs/assets/assembly/square-3.jpg" width="360" alt="Fit both cameras in the front shell"></a>

#### 4. Check cable routing from the side

Before closing, make sure the ribbons bend naturally and the cover clears the components. Keep the cables away from shell edges and screw posts.

<a href="docs/assets/assembly/square-4.jpg"><img src="docs/assets/assembly/square-4.jpg" width="360" alt="Check cable routing from the side"></a>

#### 5. Test the cover and connector clearance

Lower the cover gently and check that it seats without force. Check USB-C plug clearance. If the cover lifts or binds, reopen it and reroute the cables.

<a href="docs/assets/assembly/square-5.jpg"><img src="docs/assets/assembly/square-5.jpg" width="360" alt="Test the cover and connector clearance"></a>

#### 6. Secure the cover and test capture

Fasten the cover and strap, then connect the phone with the USB data cable. Open Ego Capture, cover each lens in turn and check that the corresponding wearer-left or wearer-right live view responds.

<a href="docs/assets/assembly/square-6.jpg"><img src="docs/assets/assembly/square-6.jpg" width="360" alt="Secure the cover and test capture"></a>

### 25° curved assembly

#### 1. Lay out the curved shells and stereo kit

Use matching inner and outer shells from the 25° curved design. Set out the cameras, board, fasteners, strap and USB data cable and keep power disconnected during assembly.

<a href="docs/assets/assembly/ring-1.jpg"><img src="docs/assets/assembly/ring-1.jpg" width="360" alt="Lay out the curved shells and stereo kit"></a>

#### 2. Locate the mainboard and route the ribbons

Secure the mainboard at its mounting position in the middle of the shell. Guide one ribbon to each camera mount. Check connector latches and USB-C clearance, leaving slack for smooth cable bends.

<a href="docs/assets/assembly/ring-2.jpg"><img src="docs/assets/assembly/ring-2.jpg" width="360" alt="Locate the mainboard and route the ribbons"></a>

#### 3. Fit both cameras in their recessed mounts

Secure each camera in its own mount with the lens facing the corresponding opening. Check that the shell does not obstruct the lenses and the ribbons clear the screw posts.

<a href="docs/assets/assembly/ring-3.jpg"><img src="docs/assets/assembly/ring-3.jpg" width="360" alt="Fit both cameras in their recessed mounts"></a>

#### 4. Close the shell and check both previews

Check for pinched cables, then secure the shell and strap. Connect the phone and cover each lens in turn to verify the two previews. Check the downward view and cable routing while wearing the headband.

<a href="docs/assets/assembly/ring-4.jpg"><img src="docs/assets/assembly/ring-4.jpg" width="360" alt="Close the shell and check both previews"></a>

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

<a href="docs/assets/capture-phone-ready-zh.png"><img src="docs/assets/capture-phone-ready-zh.png" width="280" alt="Phone controls for left and right previews, task, device ID, FPS, recording and save location"></a>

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

<a href="docs/assets/calibration-quickstart.png"><img src="docs/assets/calibration-quickstart.png" width="700" alt="Linux calibration preview, module and operation selectors, device ID and target fields"></a>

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
