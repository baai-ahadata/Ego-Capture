# 数据采集 App 使用教程（Data Capture App README）

[← 项目 README](../README.zh-CN.md) · [文档目录](README.zh-CN.md) · [English](capture.md) · [← 装配](assembly.zh-CN.md) · [标定 →](calibration.zh-CN.md)

> **目前仅支持安卓手机：Android 12 及以上、arm64 64 位，并支持 USB Host / OTG。不支持 iPhone / iOS 和 HarmonyOS NEXT。**

本文只介绍手机采集：安装、连接、录制、保存和导出。普通采集无需先完成标定。Linux 标定请看[相机与 IMU 标定 App README（Camera & IMU Calibration App）](calibration.zh-CN.md)。

本教程面向第一次使用 2UQ2 双目头环的用户。完成后应能在手机上看到左右连续画面，保存一次包含视频、头环 IMU 及可用音频的会话，并把完整数据复制到电脑。当前预发布版本：code20 / 0.3.9-english-default，包名 `com.egouvc.phone`。

装配和线缆选择可先看 [硬件准备 README（Hardware Setup）](hardware.zh-CN.md)。本教程按“准备 → 安装 → 认识界面 → 短录制 → 导出 → 检查”执行。

## 先按这条路线完成第一次采集

第一次只做一段 20～30 秒测试。按顺序完成“手机下载安装 → 连接头环 → 填两项名称 → 开始采集 → 停止并保存 → 电脑备份”。下面每一步都写明操作端和检查点。仅做日常手机采集时可直接从第 1 节开始。

| 你现在做到哪里 | 接下来做什么 | 看到什么再继续 |
|---|---|---|
| 还没安装 | 第 2 节，下载 APK 后安装 | 手机上出现 Ego Capture 图标，能打开 |
| App 已打开 | 第 2～3 节，连头环并允许 USB 访问 | 左右两路画面都持续更新 |
| 已看到画面 | 第 4 节，录 20～30 秒后停止 | “保存位置”出现本次会话目录 |
| 已出现保存路径 | 第 5 节，手机改接电脑并复制 | 电脑上出现完整会话文件夹 |
| 已复制 | 第 6 节，打开视频并检查文件 | 两路视频能播放，时间与 IMU 文件在同一会话中 |

### 图片怎样看

下方使用你提供的真实中文界面图。code20 首次默认英文，先点右上角 **中文** 即可按中文步骤操作；已经保存的语言选择会保留。点图片可查看原图并放大。截图属于界面参考，实际任务名、设备号、文件名和路径以你的本次录制为准。

<img src="examples/capture/capture-phone-ready-zh.png" alt="手机采集页面，包含语言、预览、设置、开始停止和保存位置" width="380">

| 从上往下看图 | 英文界面对应文字 | 要做的事 |
|---|---|---|
| 标题右侧语言按钮 | `中文` / `English` | 切换到你要使用的语言 |
| 左画面、右画面 | `Left view` / `Right view` | 分别在镜头前移动手或标定板，确认画面会更新 |
| 任务名称 | `Task name` | 首次可填 `test_first`，便于后面找文件 |
| 设备编号 | `Device ID` | 填这套头环的实际编号；同一套设备保持一致 |
| 目标保存帧率 | `Target frame rate` | 首次选 `30 FPS`；这是目标，实际结果看会话记录 |
| 开始采集 | `Start Capture` | 检查两路预览后点一次 |
| 停止并保存 | `Stop and Save` | 录完点一次，然后等待导出 |
| 保存位置 | `Saved location` | 出现正式会话路径后记下或长按复制 |

图中“保存位置”为空表示该图没有展示一次已完成的导出。你自己的操作应等到这个区域显示具体路径。

## 1 准备设备

准备配套的两个相机、主板、排线和头环框架。先断电安装排线，再将主板与两个相机牢固固定。录制期间各部件不应相对滑动；线缆留松并固定，移动框架时不要提拉主板或 USB 线。

手机需要 Android 12 或以上、arm64 64 位及 USB Host / OTG。当前 APK 仅包含 arm64-v8a 原生库。当前真机参考是华为 STG-AL00；其他手机先做短录制确认。HarmonyOS NEXT 和 iPhone 不运行当前 APK。连接线必须同时支持数据传输与 OTG，充电线可能不能使用。

头环同一时间接手机或 Linux 电脑中的一端；不能让两个采集程序争用设备。普通手机采集无需标定板，也不要求先完成三项标定。

## 2 下载和安装 APK

### 用手机浏览器一步一步下载

1. 在安卓手机上按[下载章节](../README.zh-CN.md#下载)获取当前 APK 和校验文件。
2. 点文件名 **Ego-Capture-code20-debug.apk**。如果只下载这个 App，就选这个 APK。`Source code (zip)` 用于开发，无法点击安装成手机 App。
3. 等浏览器下载完成。进入手机的“文件管理 → 下载”，或者点浏览器下载通知，再点击这个 APK。不同手机菜单名称可能略有差异。
4. 若提示不允许此来源安装，按提示进入设置，允许刚才使用的浏览器或文件管理器安装，再返回安装页面。调试签名版本的系统提示可能因手机品牌而不同，先核对下载页、文件名和版本。
5. 安装完成点“打开”。首次英文页面的右上角点 **中文**，即可使用图示中文界面。
6. **把头环连接手机**。出现相机、USB 或录音权限时按需要允许。如果没有 USB 弹窗且两路无画面，先检查数据线是否支持数据和 OTG，再重新连接。

**本步检查点**：App 能打开，左右两路都能看到持续变化的画面。未满足时先看第 8 节排障，再录制。

[当前下载与校验说明](../README.zh-CN.md#下载)

使用 Linux 和 ADB 安装是可选方式。先在手机启用开发者选项和 USB 调试，再连接电脑并允许调试授权：

```bash
# Linux 电脑；APK 已放在系统下载目录
sudo apt-get update && sudo apt-get install -y adb
adb devices
adb install -r "$(xdg-user-dir DOWNLOAD)/Ego-Capture-code20-debug.apk"
```

若列出多台设备，在后续 `adb` 命令后加 `-s 实际序列号`。升级安装通常保留应用数据；不要为排障直接卸载或清除应用数据，先完成备份。

## 3 认识采集界面


上方手机图从上到下是标题和语言切换、左右并排预览、任务名与设备号、目标保存帧率、开始与停止、保存位置。界面保持竖屏单页；输入名称时预览会随软键盘缩小，收起键盘后恢复。

| 设置 | 填写方式 |
|---|---|
| 任务名称 | 填能识别用途的名字，例如 `task001` 或 `indoor_walk`；避免路径分隔符 |
| 设备编号 | 填本台头环实际编号，例如 `2UQ2`；同一设备保持一致 |
| 目标保存帧率 | 30 / 15 / 10 FPS；表示抽样保存目标，不代表实际稳定帧率 |
| 语言 | 右上角切换中文 / English，不修改用户输入和磁盘数据 |

自动连接和空闲 IMU 读取只说明设备已接入；开始录制必须由用户点击。预览看起来流畅不等于每路视频都稳定保存 30 FPS。

## 4 第一次录制

### 按图完成一段 `test_first`

| 顺序 | 你要点或填写什么 | 正常时你应看到什么 |
|---|---|---|
| 1 | 在“任务名称”填 `test_first` | 输入框保留该名字 |
| 2 | 在“设备编号”填实际编号 | 编号无斜杠、换行或 `..` |
| 3 | 选择 `30 FPS`，收起手机键盘 | 左右预览和开始按钮可见 |
| 4 | 点“开始采集”，轻微移动整套头环 | 进入录制状态，名称和帧率设置锁定 |
| 5 | 约 20～30 秒后点“停止并保存” | 进入保存或导出状态，等待完成 |
| 6 | 看页面底部“保存位置” | 出现包含 `test_first` 和本次会话名的完整路径 |

“保存中…”阶段在手机本地整理和导出数据，所需时间随数据量、手机性能和空间变化。先等待；若明确显示失败，记录提示并保留原始 Episode，按排障处理。不要把仍在保存或 `.partial` 目录当作成功结果。

**本步检查点**：看到正式路径后再断开头环。下一步连接电脑时，手机从“接头环”改为“接电脑”。

1. 确认左右画面都在持续更新，没有黑屏或明显异常。不要只看到一张旧画面就开始。
2. 填任务名和设备编号，选择目标保存帧率。确认手机有足够空间与电量。
3. 点击“开始采集”。录制时名称和帧率锁定，正式录制线程接管 IMU 读取。
4. 第一次先录 20～30 秒。保持 App 在前台，不锁屏、不切换到其他占用 USB / 相机的程序。
5. 点击“停止并保存”。出现“保存中…”后继续等待；不要重复点击、拔线或强制关闭 App。
6. 下方出现本次正式保存路径后，长按复制路径。只有原始目录存在或按钮恢复，不应直接当作正式导出成功。
7. 把会话复制到电脑，检查左右视频、时间文件、IMU CSV，以及音频元数据。短记录正确后再进行正式任务。

尽量在平稳供电和散热条件下采集。音频不可用时按元数据排查，不把缺少 WAV 直接解释成整个视频会话丢失。当前没有全机型、后台录制或任意时长稳定性的保证。

## 5 找到并导出数据

正式输出目录：

```text
/storage/emulated/0/Android/data/com.egouvc.phone/files/data/<任务名>/<设备号>_session_<日期时间>/
```

原始 Episode 位于：

```text
/storage/emulated/0/Android/data/com.egouvc.phone/files/episodes/episode_<日期时间>/
```

Android 对 `Android/data` 的文件管理器访问可能受限。推荐使用电脑 ADB 复制；复制不会删除手机文件。若前面直接在手机安装了 APK，也请先完成这里的电脑准备：

1. 在 App 点击停止并等待导出完成，再把头环与手机断开，用数据线把手机接到电脑。
2. 手机启用开发者选项和 USB 调试；按手机系统说明或设置搜索找到开关。在手机上确认当前电脑的调试授权。
3. Linux 电脑安装 ADB 并检查连接：

```bash
sudo apt-get update && sudo apt-get install -y adb
adb devices -l
```

列表应显示一台状态为 `device` 的手机。`unauthorized` 时解锁手机并确认授权；`offline` 时检查数据线和连接，直到设备状态正常。列出多台时在后续每条命令中使用 `adb -s 实际序列号 ...`。如系统提示 USB 访问权限不足，先按系统的 ADB/USB 权限说明处理，不使用反复卸载 App 的办法。

### 不会找路径时按这个顺序做

先在 App 记下任务名，例如 `test_first`，以及“保存位置”最后的会话名。备份时看的是**手机中这次会话**，不是安装 APK 所在的下载文件夹。

下方所有 `adb` 命令在 **Ubuntu 电脑终端**执行。手机已停止并保存后，用数据线接电脑，解锁手机并允许 USB 调试。执行 `adb devices -l` 后应看到设备状态 `device`。

```bash
# Ubuntu 电脑；查看已保存的任务名
adb shell ls /sdcard/Android/data/com.egouvc.phone/files/data
# 【每次修改】test_first 改成 App 中实际填写的任务名
adb shell ls /sdcard/Android/data/com.egouvc.phone/files/data/test_first
```

若显示 `No such file or directory`，先核对任务名、App 的保存路径和导出状态。手机处于 `unauthorized` 时先在手机允许电脑调试，随后重试。下方完整备份命令会同时复制正式数据和原始 Episode，适合第一次使用时减少遗漏。

### 复制完整录制

正式会话在 `/sdcard/Android/data/com.egouvc.phone/files/data/<任务>/<设备>_session_<时间>/`，原始录制保留在 `files/episodes/`。保存完成后断开头环，将已解锁的手机连到电脑，开启**开发者选项 → USB 调试**并授权本电脑。在 Ubuntu 执行：

```bash
sudo apt-get update && sudo apt-get install -y adb ffmpeg
adb devices -l
```

手机状态显示 `device` 后继续。连接多台设备时，将下方的 `adb` 改为 `adb -s ACTUAL_SERIAL`。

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

将 `SESSION` 改成拷贝后的实际会话目录，在 Bash 执行：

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

- 两路视频应能解码。逐路核对视频帧数和时间戳行数，并检查帧索引对应、时间戳递增。左右目来自同一张原始双目图像。
- 在 `meta.json` 核对导出状态、实际保存帧率、跳过的帧、样本数和时间来源。检查 `imu/imu0.csv`、`imu/imu_raw_counts.csv`。IMU 使用包级主机时间，姿态字段的零值为占位。若报告音频有效，保留 WAV 和 `audio/audio_metadata.json`。
- 备份完整会话、原始 Episode 和诊断文件。若看到 `.partial` 或状态不完整，先保留原始 Episode，再查可用空间和错误详情。

## 6 怎么确认这次保存完成

- `videos/left.mkv`、`videos/right.mkv` 存在且可解码。
- 两份 `timestamps/*_timestamps.txt` 与对应导出视频帧数能对应。
- `imu/imu0.csv` 和 `imu_raw_counts.csv` 存在，结合元数据检查样本及缺口。
- 若 `meta.json` 表示音频可用，应存在完整 WAV；否则查看 `audio/audio_metadata.json` 的具体状态。
- 没有把 `.partial`、导出中目录或失败诊断目录当作最终会话。

开发者可在电脑用 FFmpeg 检查视频完整解码：

```bash
# 【每次修改】填入电脑上的实际会话目录
SESSION="$HOME/EgoCapture-backup/data/task001/实际会话目录"
ffmpeg -v error -i "$SESSION/videos/left.mkv" -f null -
ffmpeg -v error -i "$SESSION/videos/right.mkv" -f null -
```

没有错误输出表示该次解码没有报告错误，不等于已经验证帧率、时间同步或标定质量。

## 7 标定文件如何随采集保存

导出器会把手机应用 `files/calibrations/` 中的全部文件复制进新会话。更换头环或外壳后，如果目录中有旧参数，先用 ADB 把该目录备份到电脑并核对，再将手机上的旧目录改名移出 `calibrations`。准备一个仅含当前设备和装配对应参数的本地 `calibrations` 目录，再执行下面的命令。录一小段，确认正式会话只包含这次导入的参数。

```bash
adb shell mkdir -p /sdcard/Android/data/com.egouvc.phone/files/calibrations &&
  adb push calibrations/. /sdcard/Android/data/com.egouvc.phone/files/calibrations/
```

## 8 常见问题

| 现象 | 处理方法 |
|---|---|
| 没有预览或 USB 授权 | 检查 OTG 数据线和权限，关闭其他占用程序，重新连接后轻触预览重试 |
| 只有一路异常 | 保留现场和诊断，检查排线与镜头连接；不要仅凭预览猜测导出文件已损坏 |
| “保存中…”持续较久 | 等待本地拆分和写盘，确认剩余空间；先保留原始 Episode 和日志 |
| 停止后意外拔线 | 本地导出设计为不依赖 USB 继续，但仍需看实际保存结果；不要立即重启应用 |
| 没有音频 | 查看路由权限、录音设备和音频元数据；没有经过实际路由核对时不导出伪 WAV |
| `meta.json` 有 INCOMPLETE / 未同步状态 | 查看数据与时间语义，不把它直接解释成所有数据文件不存在；详见[数据格式](#9-数据格式与时间语义) |
| 找不到 APK 或摘要不匹配 | 暂停安装，只用发布页中下载完整且校验匹配的 APK |
| ADB 显示 `unauthorized` 或 `offline` | 解锁手机，授权电脑，用数据线重新连接 |

[返回项目总览](../README.zh-CN.md) · [相机与 IMU 标定 App README（Camera & IMU Calibration App）](calibration.zh-CN.md)

## 9 数据格式与时间语义

本文说明 Android code20 和 Linux 标定工具 20261115-PROCESS-WAIT 的数据契约。两者服务同一套头环，但采集格式和时间依据不同，不能仅改扩展名互相替代。

### 1 Android 原始 Episode

根目录为应用外部文件目录下的 `episodes/episode_<日期时间>/`。原始数据是停止后导出的来源，也用于保存故障证据。

| 相对路径 | 主要内容 |
|---|---|
| `video.mjpg` | 设备原始双目 MJPEG 字节拼接 |
| `video_index.csv` | 帧偏移、长度、保存序号及主机/原生回调时间等索引 |
| `imu_packets.bin` | UVC XU 原始包，每次读取 252 字节 |
| `imu_samples.csv` | 原始轴计数与包/请求关联字段 |
| `imu_attempts.csv`、其他诊断 CSV | 读取、失败及调度诊断；具体文件以版本输出为准 |
| `metadata.json`、`quality.json` | 版本、采集参数、计数与时间语义 |
| `audio.wav`、`audio_metadata.json`、`audio_index.csv` | 录音和路由/时间说明，是否有效以元数据判断 |

每个 XU 包包含 14 个样本，每样本 18 字节：`DE C8` 头、原始大端计数字段及六轴有符号 16 位计数。计数值不直接等同 Unix 时间或已确认的硬件采样时刻。

### 2 Android 正式导出

目录：`files/data/<任务名>/<设备号>_session_<本地日期时间>/`。创建时先用 `.partial` 目录，完成后才成为正式目录；已有同名目录不会直接覆盖。

| 相对路径 | 格式和语义 |
|---|---|
| `videos/left.mkv`、`right.mkv` | MJPEG in Matroska，左右各 1920×1080；不调整分辨率，不把预览重新编码成正式视频 |
| `timestamps/left_timestamps.txt`、`right_timestamps.txt` | 每行 `导出帧序号 Unix秒`，小数 9 位；左右来自同一幅原始双目图像 |
| `imu/imu0.csv` | 下述 11 列名义 SI 数据 |
| `imu/imu_raw_counts.csv` | 原计数与包级关联，便于核对换算 |
| `audio/audio.wav` | 音频路由已核对、PCM 数据非空并封装完整时导出 |
| `audio/audio_metadata.json`、`audio_index.csv` | 音频状态、实际路由和时间依据 |
| `meta.json` | 会话、源目录、帧/样本、导出与数据状态、时间来源 |
| `export_video_index.csv`、`export_skipped_frames.csv` | 导出映射及损坏帧跳过记录；不要假设保存帧全部一定导出 |
| `calibrations/` | 预先存在时复制的参数目录；不表示内容已自动匹配或验收 |

示例时间行只展示语法：

```text
0 1790000000.123456789
1 1790000000.156790122
```

视频容器时间码精度与文本纳秒书写精度不同；当前 MKV timecode 精度为 1 ms。小数写到纳秒不代表传感器真实采样精度达到纳秒。

### IMU 正式 CSV

```text
timestamp,orientation_x,orientation_y,orientation_z,orientation_w,angular_velocity_x,angular_velocity_y,angular_velocity_z,linear_acceleration_x,linear_acceleration_y,linear_acceleration_z
```

| 字段 | 单位 / 规则 |
|---|---|
| `timestamp` | 主机 USB 请求区间中点映射到 Unix 秒，同包 14 个样本共用包级时间 |
| `orientation_*` | 四个零表示姿态不可用；不是合法估计四元数，不能当作已测姿态 |
| `angular_velocity_*` | rad/s，名义换算 `原计数 / 16.4 × π / 180` |
| `linear_acceleration_*` | m/s²，名义换算 `原计数 / 4096 × 9.80665`；保留静止重力响应 |
| 轴序 | 保留原始 XYZ；未自动应用相机坐标转换、单台比例因子或偏置校正 |

视频时间来自 native 回调 `CLOCK_BOOTTIME`，录制开始时锚定映射到 Unix；不是曝光时间。IMU 时间来自主机 USB 读取区间，不是逐样本硬件时间。音频时间也不能直接视为 ADC 采样与相机曝光同步。

`meta.json` 中的 `data_status=INCOMPLETE`、`ready_for_kalibr_camera_imu=false` 等标记体现时间或标定语义边界，不应只凭标记判定所有媒体文件丢失。应结合 `export_status`、实际文件、帧数及错误诊断区分“文件已导出”和“数据已具备完整同步标定条件”。

### 3 Linux Camera 数据

常见位置：`<数据根>/camera_easy/<设备号>/<录制>/`。图像原尺寸保存；彩色连续预览与标定灰度图分工不同。

| 文件 | 作用 |
|---|---|
| `images/cam0/`、`images/cam1/` | 原尺寸灰度图 |
| `camera_manifest.json` | 选中图像、时间与校验记录 |
| `camera.bag` | `/cam0/image_raw`、`/cam1/image_raw`，不含 IMU |
| `aprilgrid.yaml` | 板行列、米制边长、相对间距 |
| `camera-camchain.yaml` | DS 模型参数和双目外参 |
| PDF、TXT、`calculation.json`、日志 | 报告、状态和耗时；生成文件不自动等同精度验收 |

现场生成 BAG 可与原图逐帧读回；导入外部 BAG 的结构/时间检查不等于已经拿到最初原图做像素一致性验证。

### 4 Linux 静止 IMU 数据

常见位置：`<数据根>/imu/<设备号>/<录制>/`。

`imu_samples.csv` 列顺序：

```text
segment,tick_index,counter_raw,packet,host_before_ns,host_after_ns,ax_raw,ay_raw,az_raw,gx_raw,gy_raw,gz_raw,ax_m_s2,ay_m_s2,az_m_s2,gx_rad_s,gy_rad_s,gz_rad_s
```

| 字段 | 含义 |
|---|---|
| `segment` | 连续片段编号，缺口/跳变后不伪装为连续 |
| `tick_index` | 解析后的相对样本位置，保留可辨识缺口；不是直接硬件时间 |
| `counter_raw` | 原始计数值 |
| `packet` | 读取包关联编号 |
| `host_before_ns`、`host_after_ns` | 主机读取请求开始、结束的单调时钟纳秒 |
| `*_raw` | 原始轴计数 |
| `*_m_s2`、`*_rad_s` | 名义 SI 六轴值 |

`imu_capture.json` 保存状态、实际时长、样本、错误、重复、缺口、未识别跳变和名义换算系数。重算必须保留 CSV 与这个元数据文件。Allan 分析使用连续片段，不跨缺口补零或插值。候选 YAML 只有符合当前拟合条件时生成；实验混合模型权重单独标识。

Linux 的已观察计数回绕处理不能推导为 Android APK 已同步同样解析规则；两端版本需分别确认。

### 5 Linux 联合录制与计算

原始联合录制常见位置：`<根>/camera_imu/<设备号>/camera_imu_<时间和随机标识>/`。

| 输入或输出 | 内容 |
|---|---|
| 相机清单和 `images/` | 与 Camera 结构相近的图像和主机帧完成时间 |
| `imu_samples.csv`、`imu_capture.json` | 同段运动 IMU 记录 |
| `joint_clock.json` | 本次主机时钟锚点及时间来源 |
| `joint_dependencies.json` | 保存了哪些参数、还缺什么 |
| `input-camera.yaml`、`input-imu.yaml` | 提供时保存的计算输入副本 |
| 联合 BAG | 图像和 `/imu0` 的联合求解输入 |
| `joint-camchain-imucam.yaml` 等 | 联合参数与报告；旧版本前缀可能不同 |

录制不要求两份参数先齐全；求解必须有 Camera 参数、IMU 噪声参数和板配置。原始主机时间/计数可构建实验映射，但不把估计时间偏移当作硬件同步证明。

导入文件复制到 `<根>/imports/<模块>/<随机目录>/`，原文件保留；重算创建新结果目录。大 BAG 不应通过改名、删除时间间隔、补零或借其他设备参数来“凑齐”格式。

### 6 交接约定

每台头环保留设备号、装配状态、APK/工具版本、板实测尺寸与输入参数来源。视频、BAG、图像单独存储时，交接清单要指出对应路径和 SHA-256。小检查包适合反馈问题，但不替代大原始记录的备份。

[数据采集 App README（Data Capture App）](capture.md) · [相机与 IMU 标定 App README（Camera & IMU Calibration App）](calibration.md)

## 10 输出目录树

下方列出主要文件。停止并保存后，备份整个会话目录。音频取决于实际录音状态。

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


### Linux 标定输出目录树

根目录以页面显示为准，复用工作站可能沿用旧路径。导入计算使用 imports/<module>/<job>/。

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

IMU 噪声候选 YAML 在拟合依据充分时生成。失败任务可能只有状态和日志。联合原始录制位于 camera_imu/<device>/<recording>/。旧数据的报告前缀可能不同，以页面链接为准。

---

[← 装配](assembly.zh-CN.md) · [文档目录](README.zh-CN.md) · [标定 →](calibration.zh-CN.md)
