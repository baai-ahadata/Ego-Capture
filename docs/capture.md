# Data Capture App README

[← Project README](../README.md) · [Docs index](README.md) · [简体中文](capture.zh-CN.md) · [← Assembly](assembly.md) · [Calibration →](calibration.md)

> **Android phones only:** Android 12 or later, arm64-v8a (64-bit), and USB Host / OTG. The APK does not run on iPhone, iOS or HarmonyOS NEXT.

This guide covers phone installation, connection, recording and backup. Ordinary recording does not require calibration or a Linux computer. The current public pre-release is code20 (`0.3.9-english-default`), package `com.egouvc.phone`. Its build and reference-phone evidence are recorded in Validation. Obtain the APK from the Downloads section in the project README.

## Complete your first capture in this order

Start with a 20–30 second test. Follow “install on the phone → connect the headband → enter two names → start → stop and save → back up on the computer”. Each step below identifies the device to use and the visible checkpoint. Daily phone capture can start at section 1.

| Current position | Next action | Check before continuing |
|---|---|---|
| App not installed | Section 2: download and install the APK | Ego Capture appears on the phone and opens |
| App open | Sections 2–3: connect and authorize USB | Both live views keep updating |
| Live views working | Section 4: record 20–30 seconds, then stop | Saved location shows a session directory |
| Final path displayed | Section 5: connect the phone to the computer and copy data | A complete session directory appears on the computer |
| Copy finished | Section 6: play the videos and inspect files | Both videos play; timestamps and IMU files accompany them |

### Read the screenshot

The supplied real screenshot shows the Chinese interface. Code20 initially opens in English; the table maps the visible Chinese labels to the English controls. Tap an image to view it at full size. Task names, device IDs and paths will differ for your recording.

<img src="examples/capture/capture-phone-ready-zh.png" alt="Supplied Chinese capture screen showing language, stereo views, settings, recording controls and saved location" width="380">

| Chinese label in the image | English control | Action |
|---|---|---|
| 中文 / English | Language button beside the title | Choose the interface language |
| 左画面 / 右画面 | `Left view` / `Right view` | Move your hand or the target in front of each camera and check for updates |
| 任务名称 | `Task name` | For the first test, use `test_first` |
| 设备编号 | `Device ID` | Enter this headband's actual ID and reuse it consistently |
| 目标保存帧率 | `Target frame rate` | Select `30 FPS` for the first test; inspect the actual saved rate later |
| 开始采集 | `Start Capture` | Click once when both previews work |
| 停止并保存 | `Stop and Save` | Click once, then wait for export |
| 保存位置 | `Saved location` | Record or copy the final session path |

Saved location is blank in this reference screenshot. During your test, wait until the same area contains a specific final directory.

## 1. Prepare the hardware

Use the matching 2UQ2 stereo headband, mainboard, ribbon cables and a data-capable OTG cable. Disconnect power before adjusting cables. Secure both cameras and the mainboard to the frame, leaving slack in the cables. Connect the headband to either the phone or the Linux computer, not to competing capture programs. The IMU is on the headband mainboard, not in the phone.

Huawei STG-AL00 is the tested reference phone. Other models require a short compatibility test. A Type-C connector alone does not establish OTG support. See [Hardware Setup](hardware.md).

## 2. Install the APK

### Download on the phone step by step

1. On the Android phone, follow the [Downloads](../README.md#downloads) for the current APK and its checksum.
2. Tap **Ego-Capture-code20-debug.apk**. Choose this APK to install the app. The Source code archives are developer downloads.
3. Wait for the download to finish. Open the browser download notification or the phone's file manager and Downloads folder, then tap the APK. Menu names vary between phones.
4. If installation from this source is blocked, follow the phone's prompt to allow the browser or file manager you used, then return to installation. Debug-build notices vary by phone; check the release page, filename and version.
5. Tap Open after installation. Code20 initially uses English; the title-area button switches to Chinese when needed.
6. **Connect the headband to the phone**. Allow the required camera, USB and microphone permissions. If neither USB authorization nor live previews appear, check the data/OTG cable and reconnect.

**Checkpoint**: the app opens and both camera views update continuously. If either condition fails, use section 8 before recording.

[Current download status and checksums](../README.md#downloads)

<details><summary>Optional: install using ADB on Linux</summary>

Enable Developer options and USB debugging on the phone. Connect it to the computer and approve the computer's debugging request on the phone.

```bash
sudo apt-get update && sudo apt-get install -y adb
adb devices -l
adb install -r "$(xdg-user-dir DOWNLOAD)/Ego-Capture-code20-debug.apk"
```

Proceed only when the device state is `device`. With multiple phones, use `adb -s ACTUAL_SERIAL ...`. Back up before troubleshooting; do not uninstall or clear app data as a routine fix.

</details>

## 3. Understand the capture screen


The single-page interface contains the title/language switch, stereo preview, task and device fields, target save rate, recording controls and final path.

| Setting | What to enter |
|---|---|
| Task | A recognizable name such as `task001` or `indoor_walk`; avoid path separators |
| Device | The actual headband ID, kept consistent across recordings |
| Target save rate | 30, 15 or 10 FPS; a target, not a guarantee of sustained frame rate |
| Language | English or Chinese; saved preferences are respected |

## 4. Make a short recording

### Record a session named test_first

| Order | What to enter or tap | Expected visible state |
|---|---|---|
| 1 | Enter `test_first` in Task name | The field retains the name |
| 2 | Enter the actual Device ID | No slash, line break or `..` path component |
| 3 | Choose `30 FPS` and dismiss the phone keyboard | Both views and the start control are visible |
| 4 | Tap Start Capture and gently move the complete headband | Recording starts; names and rate settings are locked |
| 5 | After about 20–30 seconds, tap Stop and Save | Saving or export begins; wait for completion |
| 6 | Check Saved location at the bottom | A final path contains `test_first` and the new session name |

Saving/export prepares files locally on the phone. Duration varies with data volume, device performance and storage. If the app reports a failure, retain the original Episode and the exact message for troubleshooting. A saving state or .partial directory does not establish a completed export.

**Checkpoint**: wait for the final path before disconnecting the headband. For backup, move the phone's cable connection from the headband to the computer.

1. Confirm that both previews keep updating. Check battery and free space.
2. Enter task/device names and choose the target save rate.
3. Start recording. Names and frame-rate settings are locked during capture.
4. Record 20–30 seconds first. Keep the app in the foreground; do not lock the phone or open another USB/camera app.
5. Stop and save. Wait through saving/export; do not unplug, force-close or repeatedly press buttons.
6. Wait for the final session path, then long-press to copy it. A raw Episode directory or an enabled button alone is not proof that export succeeded.
7. Back up and inspect the complete session before starting a long task.

Audio availability depends on permissions and the actual input route. Missing audio does not by itself mean the video session was lost. No universal phone compatibility, background-recording or unlimited-duration guarantee is claimed.

## 5. Copy data to a computer

Final sessions:

```text
/storage/emulated/0/Android/data/com.egouvc.phone/files/data/<task>/<device>_session_<date-time>/
```

Raw Episodes:

```text
/storage/emulated/0/Android/data/com.egouvc.phone/files/episodes/episode_<date-time>/
```

Android file managers may restrict `Android/data`. ADB is the recommended backup method; it copies without deleting phone files.

1. Stop recording and wait for export to finish. Disconnect the headband, then connect the phone to the computer with a data cable.
2. Enable Developer options and USB debugging. Unlock the phone and approve this computer.
3. Install ADB and inspect the connection:

```bash
sudo apt-get update && sudo apt-get install -y adb
adb devices -l
```

The state must be `device`. For `unauthorized`, approve the prompt on the phone. For `offline`, check the cable and reconnect. For multiple devices, add `-s ACTUAL_SERIAL` after every `adb`. Resolve host USB permissions if reported.

### Find the task before copying

Record the task name, for example `test_first`, and the final session name shown under Saved location. Backup reads that session **from the phone**. The APK's download folder is a different location.

Run the following ADB commands in an **Ubuntu computer terminal**. Stop and save first, connect the unlocked phone to the computer and approve USB debugging. `adb devices -l` should report the state `device`.

```bash
# Ubuntu computer: list saved task names on the phone.
adb shell ls /sdcard/Android/data/com.egouvc.phone/files/data
# CHANGE test_first to the task name you actually entered in the app.
adb shell ls /sdcard/Android/data/com.egouvc.phone/files/data/test_first
```

If the directory is missing, check the task spelling, the displayed final path and export status. If the phone is unauthorized, approve the computer on the phone and retry. The complete backup commands below copy both exports and raw Episodes to reduce omissions on the first run.

### Copy the complete recording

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

## 6. Inspect the export

- `videos/left.mkv` and `videos/right.mkv` exist and decode.
- Timestamp files match the exported frame mapping.
- `imu/imu0.csv` and `imu/imu_raw_counts.csv` exist; inspect samples/gaps against metadata.
- If metadata reports valid audio, a complete WAV is present. Otherwise inspect `audio/audio_metadata.json`.
- The selected directory is final, not `.partial`, an export in progress or a failure-diagnostics directory.

Optional decoding check on Linux, after installing FFmpeg with `sudo apt-get install -y ffmpeg`:

```bash
# CHANGE THIS: use the actual session directory on the computer.
SESSION="/actual/path/to/session"
ffmpeg -v error -i "$SESSION/videos/left.mkv" -f null -
ffmpeg -v error -i "$SESSION/videos/right.mkv" -f null -
```

A successful decoding check does not establish frame rate, synchronization or calibration accuracy. See [Data formats](#9-data-formats-and-timestamps).

## 7. Include calibration files when needed

The exporter copies all files in the phone app’s `files/calibrations/` directory into each new session. After changing the headband or enclosure, use ADB to back up any existing calibration directory to the computer and verify the backup, then rename the old directory on the phone so it is outside `calibrations`. Prepare a local `calibrations` directory containing only parameters for the current device and assembly. Import it with the commands below, then make a short test recording and check which files the session contains.

```bash
adb shell mkdir -p /sdcard/Android/data/com.egouvc.phone/files/calibrations &&
  adb push calibrations/. /sdcard/Android/data/com.egouvc.phone/files/calibrations/
```

## 8. Troubleshooting

| Symptom | Next action |
|---|---|
| No preview / USB permission | Check the OTG data cable and permissions; close competing apps, reconnect and tap the preview |
| One camera abnormal | Retain diagnostics and inspect ribbon connections; do not infer export corruption from preview alone |
| Saving takes time | Allow local splitting and disk writes to finish; check free space and retain raw Episodes |
| Unplugged after stopping | Local export is designed to continue without USB; inspect its actual completion before restarting |
| No audio | Inspect permission, input route and audio metadata; do not create a dummy WAV |
| `INCOMPLETE` or unsynchronized status | Read timing and export metadata; these flags do not mean all media files are missing |
| APK missing or checksum differs | Stop installation; use only a complete APK from the release with a matching checksum |
| ADB reports `unauthorized` or `offline` | Unlock the phone, approve the computer and reconnect with a data cable |

## 9. Data formats and timestamps

This contract describes Android code20 and Linux PROCESS-WAIT. Language changes do not change recorded fields. The two applications use different capture/time contracts; renaming files does not make them interchangeable.

### 1. Android raw Episode

Root: `files/episodes/episode_<date-time>/` in the app's external-files directory.

| Relative path | Content |
|---|---|
| `video.mjpg` | Concatenated original stereo MJPEG bytes |
| `video_index.csv` | Frame offsets, lengths, saved indices and host/native callback timing |
| `imu_packets.bin` | Raw UVC XU packets, 252 bytes per read |
| `imu_samples.csv` | Raw axes with packet/request associations |
| `imu_attempts.csv` and diagnostics | Read failures and scheduling evidence; exact files depend on version |
| `metadata.json`, `quality.json` | Version, settings, counts and timing semantics |
| `audio.wav`, `audio_metadata.json`, `audio_index.csv` | Audio and routing/timing records; validity comes from metadata |

Each XU packet contains 14 samples of 18 bytes: `DE C8` magic, a big-endian counter and six signed 16-bit axes. The raw counter is not directly a Unix or confirmed hardware sampling timestamp.

### 2. Android exported session

Root: `files/data/<task>/<device>_session_<local-date-time>/`. Export starts in a `.partial` directory and becomes final after completion. Existing final directories are not silently overwritten.

| Relative path | Format / meaning |
|---|---|
| `videos/left.mkv`, `videos/right.mkv` | MJPEG in Matroska, 1920×1080 per eye; not resized/re-encoded preview |
| `timestamps/left_timestamps.txt`, `right_timestamps.txt` | Exported frame index and Unix seconds with nine decimal digits; both eyes originate from one stereo image |
| `imu/imu0.csv` | Nominal SI data, columns below |
| `imu/imu_raw_counts.csv` | Raw counts and packet-level associations |
| `audio/audio.wav` | Exported only for a checked route, nonempty PCM and complete container |
| Audio metadata/index | Actual route, availability and timing |
| `meta.json` | Session, source, frame/sample counts, export/data status and time sources |
| `export_video_index.csv`, `export_skipped_frames.csv` | Export mapping and damaged-frame skips |
| `calibrations/` | Copy of a pre-existing parameter directory; no automatic matching/acceptance |

Timestamp syntax example:

```text
0 1790000000.123456789
1 1790000000.156790122
```

MKV timecode precision is currently 1 ms. Nine decimal digits in text do not establish nanosecond sensor accuracy.

IMU CSV header:

```text
timestamp,orientation_x,orientation_y,orientation_z,orientation_w,angular_velocity_x,angular_velocity_y,angular_velocity_z,linear_acceleration_x,linear_acceleration_y,linear_acceleration_z
```

| Field | Units / rule |
|---|---|
| `timestamp` | Host USB-request midpoint mapped to Unix seconds; 14 samples share one packet time |
| `orientation_*` | Four zeros indicate unavailable attitude; not a valid estimated quaternion |
| `angular_velocity_*` | rad/s: raw / 16.4 × π / 180 |
| `linear_acceleration_*` | m/s²: raw / 4096 × 9.80665; stationary gravity response retained |
| Axes | Original XYZ, without automatic camera-frame conversion or per-device scale/bias correction |

Video uses native `CLOCK_BOOTTIME` callback time anchored to Unix at recording start, not exposure time. IMU time is host request timing, not individual hardware sample timing. Audio timing likewise does not establish exposure/ADC synchronization.

Flags such as `data_status=INCOMPLETE` and `ready_for_kalibr_camera_imu=false` describe semantic limits. Distinguish completed file export from readiness for synchronized calibration using `export_status`, actual files, counts and diagnostics.

### 3. Linux Camera

Typical root: `<data-root>/camera_easy/<device>/<recording>/`.

| File | Purpose |
|---|---|
| `images/cam0/`, `images/cam1/` | Full-resolution grayscale images, separate from color preview |
| `camera_manifest.json` | Selected images, times and checks |
| `camera.bag` | `/cam0/image_raw`, `/cam1/image_raw`; no IMU |
| `aprilgrid.yaml` | Rows/columns, edge in metres and spacing ratio |
| `camera-camchain.yaml` | DS parameters and stereo extrinsics |
| PDF/TXT, calculation JSON and logs | Reports/status/timing, not automatic accuracy acceptance |

Locally generated BAGs can be read back against original images. External BAG structure/timing checks do not establish pixel identity with unavailable original images.

### 4. Linux stationary IMU

Typical root: `<data-root>/imu/<device>/<recording>/`. CSV header:

```text
segment,tick_index,counter_raw,packet,host_before_ns,host_after_ns,ax_raw,ay_raw,az_raw,gx_raw,gy_raw,gz_raw,ax_m_s2,ay_m_s2,az_m_s2,gx_rad_s,gy_rad_s,gz_rad_s
```

| Field | Meaning |
|---|---|
| `segment` | Continuous-segment ID; gaps/jumps are not disguised as continuity |
| `tick_index` | Parsed relative sample position retaining identifiable gaps; not direct hardware time |
| `counter_raw`, `packet` | Original counter and read-packet association |
| `host_before_ns`, `host_after_ns` | Monotonic host request start/end in nanoseconds |
| `*_raw` | Original axis counts |
| `*_m_s2`, `*_rad_s` | Nominal SI axes |

`imu_capture.json` retains status, duration, samples, errors, duplicates, gaps, unidentified jumps and scale assumptions. Reanalysis needs it alongside the CSV. Allan analysis does not interpolate across gaps. Candidate YAML generation is conditional; experimental weights are labeled separately. Linux counter-wrap handling does not imply identical Android parsing.

### 5. Linux joint data

Typical root: `<data-root>/camera_imu/<device>/camera_imu_<time-id>/`.

| File | Purpose |
|---|---|
| Camera manifest and `images/` | Images and host frame-completion timing |
| `imu_samples.csv`, `imu_capture.json` | IMU from the same motion recording |
| `joint_clock.json` | Host-clock anchors/time sources |
| `joint_dependencies.json` | Present and missing parameters |
| `input-camera.yaml`, `input-imu.yaml` | Supplied calculation-input copies |
| Joint BAG | Images and `/imu0` for optimization |
| `joint-camchain-imucam.yaml` and reports | Joint result; older prefixes can differ |

Recording can precede parameter import. Calculation requires camera parameters, IMU noise parameters and target geometry. Estimated time offsets do not prove hardware synchronization.

Imported files are copied into `<root>/imports/<module>/<random-directory>/`; originals are retained and recomputation creates a new result directory. Never repair a contract by renaming data, removing elapsed gaps, zero-filling or borrowing another device's parameters.

### 6. Handoff

Retain device ID, assembly state, software versions, measured geometry and input provenance. If large media/BAG/images are stored separately, record their paths and SHA-256 hashes. A small review archive does not replace original-data backup.

## 10. Output directory tree

The tree shows the main files. After export completes, back up the entire session directory. Audio availability depends on the recording.

```text
Android/data/com.egouvc.phone/files/
├── episodes/episode_<time>/
│   ├── video.mjpg
│   ├── video_index.csv
│   ├── imu_packets.bin
│   ├── imu_samples.csv
│   └── metadata.json
└── data/<task>/<device>_session_<time>/
    ├── videos/{left,right}.mkv
    ├── timestamps/{left,right}_timestamps.txt
    ├── imu/imu0.csv
    ├── imu/imu_raw_counts.csv
    ├── audio/audio.wav
    └── meta.json
```



### Linux calibration outputs

Paths start at the data root displayed by the app. A reused workstation can have a different root. Imported calculations use imports/<module>/<job>/.

```text
<data-root>/
├── camera_easy/<device>/<recording>/
│   ├── camera.bag
│   ├── aprilgrid.yaml
│   ├── camera-camchain.yaml
│   ├── camera-report-cam.pdf
│   └── camera-results-cam.txt
├── imu/<device>/<recording>/
│   ├── imu_samples.csv
│   ├── imu_capture.json
│   ├── imu-allan.csv
│   ├── imu-analysis.json
│   ├── imu-report.pdf
│   └── imu-results.txt
└── imports/camera_imu/<job>/
    ├── camera.yaml
    ├── imu.yaml
    ├── joint-camchain-imucam.yaml
    ├── joint-report-imucam.pdf
    ├── joint-results-imucam.txt
    ├── job.log
    └── job_status.json
```

IMU candidate noise YAML is conditional on adequate fitting evidence. Failed jobs can retain only status/log files. Joint recordings before processing live under camera_imu/<device>/<recording>/. Exact report prefixes may vary for older data; use the displayed result links.

---

[← Assembly](assembly.md) · [Docs index](README.md) · [Calibration →](calibration.md)
