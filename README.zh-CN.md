# Ego Capture

本手册适用于 2UQ2 双目 USB 头环。用 Android 手机采集并导出会话，或将头环直接接到 Ubuntu 做标定。首次手机试录可以在标定前完成。

[English](README.md) · [硬件与打印](#2-准备硬件hardware-preparation) · [Android 采集](#3-android-采集) · [Linux 标定](#4-linux-标定) · [开发与排查](#5-开发与排查)

## 1 使用顺序

1. 准备双目套件，选同一版内外壳打印并装配头环。
2. 安装 Android APK，试录 20～30 秒，拷到电脑核对输出。
3. 如需本机标定参数，打印并实测 AprilGrid，安装 Linux 工具，完成所需模块，检查并备份结果。

## 2 准备硬件（Hardware Preparation）

| 物品 | 要求 | 用在哪一步 |
|---|---|---|
| 配套 2UQ2 头环 | 两个相机、主板 IMU、配套排线与框架；先断电装配 | 手机采集和三项标定 |
| USB 数据线 | 支持数据；手机还需支持 USB Host / OTG，Type-C 外形本身不保证兼容 | 头环接手机或电脑，一次只接一端 |
| Android 手机 | Android 12+、arm64 64 位、USB Host / OTG；实测参考为华为 STG-AL00 | 手机采集；iPhone、HarmonyOS NEXT 不运行当前 APK |
| Linux 电脑 | Ubuntu 22.04 / 24.04 桌面版、x86_64，联网并可使用 sudo | 标定；22.04 有新机实测，24.04 尚未完成同等实机覆盖 |
| AprilGrid 标定板 | 图案正确、平整、清晰；打印后测量尺寸 | Camera 和 Camera–IMU；静止 IMU 不用板 |

头环视频输入为 3840×1080 MJPEG，左右各 1920×1080；IMU 来自头环 UVC 扩展单元（XU），不是手机内置 IMU。主板移动后，相机–IMU 外参可能改变；单次联合录制中必须保持刚性连接。

本项目的双目 USB 工作流与 Orange Pi 四相机 / ROS 采集工作流分别维护。

### 材料清单与采购

| 材料 | 数量 | 准备说明 |
|---|---:|---|
| YLX-2UQ2 左右相机模组 | 2 | 采购时确认左、右相机与主板配套 |
| 带 IMU 的 2UQ2 主板 | 1 | 确认固件支持 USB UVC 双目视频和 UVC XU 的 IMU 数据 |
| 配套相机排线 | 2 | 确认长度、触点方向和连接器规格 |
| 3D 打印内外壳 | 各 1 | 选 1116 方形或 25° 环形，两件使用同一版 |
| 相机和主板固定件、合壳固定件 | 1 套 | 按实物螺丝孔和支柱配齐，尺寸以打印件和实际主板为准 |
| 头带与 USB 数据线 | 各 1 | 头带需与外壳固定点匹配；手机端支持 USB Host / OTG，线材需支持数据传输 |

询价时请厂商确认主板、两颗相机、两条排线是否包含在报价里，并确认 3840 × 1080 MJPEG 双目输出、UVC XU IMU 和适用固件。[迎龙鑫官网](https://ylxzn.com/) · [YLX-2UQ2 产品询价页](https://chanpin.gongchang.com/show/906649336/) · [邮件询价](mailto:yinglongxin@ylxzn.com)

### 两种外壳的 3D 打印文件

**试装版，实物配合待验收。** 这是 2026 年 12 月 8 日版打印文件。请选择同一版本的内外壳，首次装配用实际板卡和打印件试合。

[下载完整 STEP / STL 压缩包](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-shells-20261208.zip) · [SHA-256 校验文件](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/SHA256SUMS) · [GitHub Release](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)

| 版本 | ZIP 中的文件夹 | 文件内容 |
|---|---|---|
| **[1116 方形下载](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip)** | `1116方形_恢复原圆孔` | 内壳（后盖）和恢复原圆孔的外壳，各有 STEP 和 STL |
| **[25° 环形下载](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip)** | `25度环形_摄像头内嵌支座` | 内壳和带摄像头内嵌支座的外壳，各有 STEP 和 STL |

1. 解压后选同一版本的内、外壳。切片直接导入 STL，修改设计时使用 STEP。
2. 切片单位用毫米，预览镜头孔、主板固定柱、USB-C 开口和合壳边缘。先试装确认螺丝、排线和接口位置，再固定部件。
3. 装配前断开电源。插拔排线时核对触点方向和连接器锁扣；合壳时留出排线弯曲空间。
4. 装好后连接手机，分别遮挡佩戴者左、右镜头，核对对应预览，两路画面都应持续更新。相机位置或角度改过后，重新做双目标定和相机–IMU 联合标定。

将硬件压缩包和该版本的校验文件放在同一目录，执行以下命令。若只下载一个分包，命令会跳过未下载的文件，确认所选分包显示校验通过。

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

参考 USB ID 为 `1bcf:0b15`。确认主板固件、两颗相机、排线方向和针脚与同一套件匹配。切片预览确认比例后先试装，确认两目开孔、USB 口和合壳位置，再固定相机和主板。

### 1116 方形头环装配实拍

**选配建议。** 方形版可搭配带俯仰调节座的运动相机头戴或头带。选购前核对调节座与外壳固定点的尺寸和固定方式。试戴后打开 Ego Capture 的双目预览，轻调**整个方形外壳**的朝向，直到两路画面都能看清正前方和需要采集的下方区域。锁紧后低头、转头检查是否松动，并让 USB 线避开镜头和佩戴者视线。

#### 1. 备齐材料

将本版前壳和后盖、双目模组、两条配套排线、固定件、头带和 USB 数据线摆齐。核对镜头圆孔和固定柱，装配期间保持断电。

<a href="docs/assets/assembly/square-1.jpg"><img src="docs/assets/assembly/square-1.jpg" width="360" alt="备齐材料"></a>

#### 2. 把主板固定到后盖

将主板对齐后盖内侧的固定点并锁紧，预先比对 USB-C 接口与壳体开口。两条排线先按配套触点方向插好、扣紧，先保留两颗相机的活动空间。

<a href="docs/assets/assembly/square-2.jpg"><img src="docs/assets/assembly/square-2.jpg" width="360" alt="把主板固定到后盖"></a>

#### 3. 把左右相机装入前壳

从前壳内侧将左右相机对准各自圆孔，按安装孔固定。确认镜头朝外，板件不会晃动；给后盖预留一段打开时不会拉紧的排线。

<a href="docs/assets/assembly/square-3.jpg"><img src="docs/assets/assembly/square-3.jpg" width="360" alt="把左右相机装入前壳"></a>

#### 4. 从侧面检查走线

合壳前从侧面看排线是否自然弯曲，并检查后盖与壳内零件之间有无干涉。把线从壳边和螺丝柱旁让开，避免夹线。

<a href="docs/assets/assembly/square-4.jpg"><img src="docs/assets/assembly/square-4.jpg" width="360" alt="从侧面检查走线"></a>

#### 5. 试合后盖并核对接口

慢慢将后盖放到外壳上，确认能自然贴合；用 USB-C 插头试对开口，确认有插拔空间。若后盖顶起，打开重新整理走线。

<a href="docs/assets/assembly/square-5.jpg"><img src="docs/assets/assembly/square-5.jpg" width="360" alt="试合后盖并核对接口"></a>

#### 6. 固定后盖并试拍

固定合壳件、装好头带，再用 USB 数据线连接手机。打开 Ego Capture，分别遮挡佩戴者左、右镜头，确认对应预览发生变化，两路都能持续更新。

<a href="docs/assets/assembly/square-6.jpg"><img src="docs/assets/assembly/square-6.jpg" width="360" alt="固定后盖并试拍"></a>

### 25° 环形头环装配实拍

#### 1. 准备环形内外壳和双目套件

确认内外壳都来自 25° 环形版。摆好双目模组、主板、固定件、头带和 USB 数据线，装配期间保持断电。

<a href="docs/assets/assembly/ring-1.jpg"><img src="docs/assets/assembly/ring-1.jpg" width="360" alt="准备环形内外壳和双目套件"></a>

#### 2. 定位主板并布置排线

把主板固定在环形壳体中部对应位置，将两条排线分别引向两侧摄像头支座。核对触点、锁扣与 USB-C 接口空间，排线保留自然弯曲余量。

<a href="docs/assets/assembly/ring-2.jpg"><img src="docs/assets/assembly/ring-2.jpg" width="360" alt="定位主板并布置排线"></a>

#### 3. 把两颗相机固定在内嵌支座

将两颗相机分别装入两侧支座，确认镜头朝向对应开口、固定后不会移动。合盖前确认排线绕过螺丝柱，镜头视野没有被壳边挡住。

<a href="docs/assets/assembly/ring-3.jpg"><img src="docs/assets/assembly/ring-3.jpg" width="360" alt="把两颗相机固定在内嵌支座"></a>

#### 4. 合壳并检查双目画面

确认合盖不夹排线，再固定外壳和头带。连接手机，依次遮挡左右镜头，核对预览通道；试戴时一并检查向下视野和走线。

<a href="docs/assets/assembly/ring-4.jpg"><img src="docs/assets/assembly/ring-4.jpg" width="360" alt="合壳并检查双目画面"></a>

## 3 Android 采集

### 下载、校验和安装 code20

使用 **Android 12 或更新版本**、**arm64-v8a**、支持 USB Host / OTG 的手机及 USB 数据线。实测参考设备是华为 STG-AL00。若手机有单独的 OTG 开关，先在系统设置中打开。

从 [v0.3.9-code20-apk 发布页](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk)下载 [Ego-Capture-code20-debug.apk](https://github.com/baai-ahadata/Ego-Capture/releases/download/v0.3.9-code20-apk/Ego-Capture-code20-debug.apk) 和 [SHA256SUMS](https://github.com/baai-ahadata/Ego-Capture/releases/download/v0.3.9-code20-apk/SHA256SUMS)。

该 APK 为调试签名预发布版，包名为 `com.egouvc.phone`，版本号为 20，版本名称为 `0.3.9-english-default`。当前 `main` 尚未验证能复现该附件。

把 APK 和校验文件放在同一目录，在 Linux 执行：

```bash
sha256sum -c SHA256SUMS &&
  sha256sum Ego-Capture-code20-debug.apk
```

校验通过且第二条输出 `04be1bd2231b9c3efd18e127e481c967d81d8370df42563163f70597d3804ddd` 后再继续。将 APK 复制到手机，在文件管理器打开，按提示允许此来源安装，然后启动 Ego Capture。更换签名或卸载旧版之前，先备份已有会话。

### 连接、预览与试录

<a href="docs/assets/capture-phone-ready-zh.png"><img src="docs/assets/capture-phone-ready-zh.png" width="280" alt="手机界面上的左右预览、任务名、设备号、帧率、录制操作和保存位置"></a>

1. 允许相机权限，需要录音时允许麦克风权限。用 USB 连接头环并允许 App 访问 USB 设备。关闭其他占用设备的应用。
2. 确认**左画面**和**右画面**持续更新。依次遮住两颗镜头，确认左右对应佩戴者的方向。
3. 输入**任务名称**（如 `test_first`）和**设备编号**（实际头环编号）。第一次试录可将**目标保存帧率**设置为 `30 FPS`。
4. 点**开始采集**，录 20～30 秒，再点**停止并保存**。保持 App 打开，等**保存位置**显示正式会话目录后再拔线。目标帧率是录制设置，实际帧率以结果为准。

### 拷贝并核对会话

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

导出器会把手机应用 `files/calibrations/` 中的全部文件复制进新会话。更换头环或外壳后，如果目录中有旧参数，先用 ADB 把该目录备份到电脑并核对，再将手机上的旧目录改名移出 `calibrations`。准备一个仅含当前设备和装配对应参数的本地 `calibrations` 目录，再执行下面的命令。录一小段，确认正式会话只包含这次导入的参数。

```bash
adb shell mkdir -p /sdcard/Android/data/com.egouvc.phone/files/calibrations &&
  adb push calibrations/. /sdcard/Android/data/com.egouvc.phone/files/calibrations/
```

## 4 Linux 标定

### 下载、校验、安装与启动

准备 Ubuntu 22.04 或 24.04 桌面版、x86_64、网络和 sudo，至少预留 30 GiB，再加录制和导入所需空间。完整包包含应用和 Kalibr 镜像。已有 Ubuntu 22.04 运行记录可供参考，最终包仍需干净系统安装验收。

打开 [Linux 标定发布页](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual)，展开 **Assets**。将 [camera.zip](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/download/camera-easy-v1.9-bilingual/camera.zip)（约 1.8 GB）和 [camera.zip.sha256](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/download/camera-easy-v1.9-bilingual/camera.zip.sha256) 放在同一个新目录，在该目录打开终端。每条命令成功后才继续：

```bash
sha256sum -c camera.zip.sha256 &&
  sudo apt-get update &&
  sudo apt-get install -y unzip &&
  unzip camera.zip &&
  bash camera.run --check &&
  bash camera.run
```

以普通用户运行安装器。配置系统依赖和 USB 访问时可能会请求 sudo。保留启动终端。下次从应用菜单打开**头环标定工具 / Headband Calibration Tool**，或执行：

```bash
gio launch "$HOME/.local/share/applications/ego-camera-calibration.desktop"
```

用数据线将头环直接连接 Linux。关闭其他占用设备的程序。配置完 USB 权限后重新插拔，若用户组变更则注销并重新登录。确认本地页面显示 PROCESS-WAIT，左右预览持续更新。浏览器端口可能变化，以启动器给出的本机地址为准。

<a href="docs/assets/calibration-quickstart.png"><img src="docs/assets/calibration-quickstart.png" width="700" alt="Linux 标定预览、标定类型、操作、设备号和标定板尺寸输入"></a>

### 准备标定板

下载 [AprilGrid 压缩包](docs/calibration-targets/april_6x6_4x4.zip)，或选用下表的一对 PDF 和 YAML。两版均为 6×6 的 tag36h11，编号 0–35。

| 标定板 | 文件 | 标称黑框边长 / 白色间隙 |
|---|---|---|
| A4，210 × 297 mm | [PDF](docs/calibration-targets/april_6x6_25mm_A4.pdf) · [YAML](docs/calibration-targets/april_6x6_25mm_A4.yaml) | 25 / 7.5 mm |
| 大版，700 × 700 mm | [PDF](docs/calibration-targets/april_6x6_88mm_full.pdf) · [YAML](docs/calibration-targets/april_6x6_88mm.yaml) | 88 / 26.4 mm |

以 **100% / 实际大小** 打印，关闭“适应页面”，贴在平整硬板上。打印后实测黑框边长和白色间隙，界面填毫米。YAML 中 `tagSize` 用米，`tagSpacing` 是间隙除以边长。Camera 和 Camera–IMU 需要标定板，静止 IMU 只需要头环。

### Camera 相机标定

1. **标定类型**选 **Camera**，**操作**选录制并自动计算。填设备编号、6 行、6 列和实测的黑框边长及间隙，第一次可选 60 秒。
2. 固定头环。开始录制后慢慢移动标定板，覆盖画面的中间、边缘和角落，改变距离和倾斜角度。保持两目标签清晰可见，确认图像对数在增加。
3. 等录制、BAG 准备和求解结束，点**打开结果文件夹**。保留 `camera.bag`、`aprilgrid.yaml`、`camera-camchain.yaml`、`camera-report-cam.pdf`、`camera-results-cam.txt`。在报告中核对覆盖和重投影误差。联合标定使用对应的相机 YAML。

### IMU 静止噪声分析

1. 选择 **IMU**，使用同一设备编号。将刚性头环放在稳定台面上，线缆留松、保持供电并关闭休眠。录制期间保持设备、台面和线缆静止。
2. 先做 60 秒读数检查，查看样本数、错误、重复和缺样。长期噪声观察建议安排 2～3 小时，在录制前选好时长。录制开始后立即采样。
3. 分析结束后成对保留 `imu_samples.csv` 与 `imu_capture.json`，以及 `imu-allan.csv`、`imu-analysis.json`、`imu-report.pdf`、`imu-results.txt`。逐轴核对拟合。报告支持且生成完整候选参数后，才使用适用的 `imu-candidate.yaml`。实验权重仅用于明确标记的联合测试。

### Camera–IMU 联合标定

1. 选择 **Camera–IMU**，填写同一设备编号和实测板尺寸，选择联合录制。计算时将 `camera-camchain.yaml` 放入 **Camera** 参数框，适用的 IMU 噪声 YAML 放入 **IMU** 参数框。检查两份文件名和装配对应关系。
2. 固定标定板，移动整个刚性头环。短暂停稳后平滑做偏航、俯仰和滚转，再加前后和左右平移。让两目持续看到标定板。第一次可录约 90 秒。
3. 两份 YAML 齐备时可录制并自动计算。若先录制后准备 YAML，保留联合录制，之后选择**已有录制，直接计算**，选中该记录并填入两个 YAML 后开始计算。
4. 求解完成后打开所显示的结果目录。保留联合录制、两个输入 YAML、`joint-camchain-imucam.yaml`、`joint-report-imucam.pdf`、`joint-results-imucam.txt` 和日志。应用参数前核对报告、估计外参和时间偏移。

重算时选择**已有录制，直接计算**，一次选中一份录制。Camera 可选相机 BAG 和随附的板 YAML，IMU 需同时选择 CSV 和 capture JSON，Camera–IMU 需联合 BAG 或完整联合录制目录，以及两个参数 YAML。保留原始输入和工具显示的实际结果路径。手机导出会话与 Linux 标定录制采用各自的时间和文件格式。

## 5 开发与排查

### 构建 Android 应用

准备 JDK 17、Android SDK Platform 35、Build Tools 34.0.0、NDK 27.3.13750724 和 Android Platform Tools。仓库含 Gradle Wrapper 8.7 及 UVC 原生源码，构建使用 AGP 8.6.1 和 Kotlin 1.9.24。首次解析依赖需要网络。

```bash
git clone https://github.com/baai-ahadata/Ego-Capture.git
cd Ego-Capture
git switch main
git rev-parse HEAD
export JAVA_HOME="/path/to/jdk-17"
export ANDROID_HOME="/path/to/Android/Sdk"
./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
```

将两个工具链路径换成本机实际路径。debug 构建成功后生成 `app/build/outputs/apk/debug/app-debug.apk`。对照发布 APK 时，记录检出 SHA、构建结果与签名。Linux 标定源码见 [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools)。

### 常见问题

| 现象 | 检查或处理 |
|---|---|
| 找不到 APK 或摘要不匹配 | 暂停安装，检查组织仓库 Release，只使用下载完整且校验匹配的 APK。 |
| 无预览或只有单目 | 核对 OTG、数据线、授权。关闭占用设备的应用，重连后核对两路预览。重新插排线前断电。 |
| 保存慢或状态不完整 | 保持 App 打开，查看可用空间，保留原始 Episode 和错误记录。 |
| ADB 显示 `unauthorized` 或 `offline` | 解锁手机，授权电脑，使用数据线重新连接。 |
| Linux 安装或 USB 失败 | 检查摘要、磁盘和启动终端报错。依赖安装失败时检查网络和 apt 镜像。USB 权限配置后重连。 |
| 没有可用的 IMU YAML 或不能开始联合计算 | 查看拟合结果和连续样本时长。核对联合录制、两个匹配的 YAML 和实测板尺寸。 |
| Gradle 在编译前失败 | 检查 JDK、SDK/NDK 路径、首次依赖下载和环境是否允许创建本地套接字。 |

### 已验证范围与待验收项

源码审计通过 46 项直接 JVM 测试、arm64 NDK 构建及合成双目/IMU 格式验证。参考手机记录为 35.43 秒、1,048 对图像、29.58 FPS。Linux 已有 Camera、IMU、Camera–IMU 的已有录制处理记录。短 IMU 记录产出分析和报告，联合流程使用了实验权重。当前 `main` 的完整 Gradle 构建和 lint、最终 Linux 包的干净系统安装、Ubuntu 24.04 的同等硬件覆盖、长时间采集、硬件同步、装配实物配合和标定精度仍待验收。

进阶参考：[数据格式](docs/guides/DATA_FORMAT.zh-CN.md) · [验证记录](docs/guides/VALIDATION.zh-CN.md) · [构建清单](docs/downloads/BUILD_MANIFEST.json) · [架构](docs/guides/ARCHITECTURE.zh-CN.md)。

第三方组件保留各自的许可证。目前仓库没有覆盖整个项目的统一顶层许可证。
