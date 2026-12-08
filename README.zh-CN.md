# Ego Capture

**[Android APK and availability · 安卓 APK 下载](docs/releases/README.zh-CN.md)** · **[Download Linux Installer · Linux 标定工具下载](docs/releases/README.zh-CN.md)**

[English](README.md) · [详细介绍往下看 ↓](#详细介绍)

[硬件材料与两版打印文件 ↓](#材料清单与采购)

## 快速上手：手机采集

准备支持 USB Host / OTG 的 Android 12+、arm64 手机，以及配套头环。

<a href="docs/assets/capture-phone-ready-zh.png"><img src="docs/assets/capture-phone-ready-zh.png" width="280" alt="手机采集 App 实图：左右预览、任务名称、设备编号、帧率、开始采集、停止并保存和保存位置"></a>

*上图为真实手机界面。code20 首次打开默认英文，可用标题旁的语言按钮切换中文。*

1. **安装、接线。** 点上方 **Android APK and availability** 下载 APK，在手机上安装。用 USB 数据线接头环，允许应用和 USB 权限；确认 **左画面 / 右画面（Left / Right）** 都持续更新。
2. **填好采集设置。** 填写 **任务名称（Task name）**、**设备编号（Device ID）**，选择 **目标保存帧率（Target frame rate）**；第一次可选 `30 FPS`。
3. **先试录再保存。** 点 **开始采集（Start capture）**，录 20～30 秒，再点 **停止并保存（Stop and save）**。
4. **找到并备份数据。** 等 **保存位置（Save location）** 出现会话路径，再拔线。复制 **整个会话文件夹**，保留视频、IMU、时间戳和元数据。

[手机完整图文教程：安装、导出和常见问题 →](docs/capture/README.zh-CN.md)

## 快速上手：Linux 头环标定

需要标定时再使用 Linux 工具；普通手机采集可以独立开始。

<a href="docs/assets/calibration-quickstart.png"><img src="docs/assets/calibration-quickstart.png" width="700" alt="Linux 标定工具实图：顶部双目预览和开始按钮，下方选择标定类型、操作、设备编号及实测标定板尺寸"></a>

*上图取自项目作者的 Camera 教程原视频。两张图均可点击放大；图中的板尺寸仅为本次演示值，请填写自己实际测量的值。*

1. **安装、打开工具。** 点上方 **Download Linux Installer**，按下载页校验 `camera.zip`、解压，在解压后含 `camera.run` 的文件夹打开终端，以普通用户运行 `bash camera.run`。系统依赖安装可能需要联网和 sudo。把头环直接接到 Linux 电脑。
2. **选要做的任务。** **标定类型（Calibration type）** 选 Camera、IMU 或 Camera–IMU；**操作（Operation）** 选现场录制或已有录制计算。在 **开始前核对（Before starting）** 确认设备编号；Camera / Camera–IMU 还需核对实测标定板参数。
3. **录制或导入已有数据。** 现场录制点预览下方按钮；已有数据就按页面选择文件或录制文件夹。三种任务动作不同：

| 模块 | 怎么操作 |
|---|---|
| **Camera · 相机标定** | 固定头环，移动并倾斜标定板，让左右相机都能看到。计算后保留 `camera-camchain.yaml`。 |
| **IMU · 静止噪声分析** | 头环全程静止，噪声录制建议预留 2～3 小时；也可导入已有录制。数据和拟合条件满足后才会产生完整噪声 YAML。 |
| **Camera–IMU · 联合标定** | 固定标定板，旋转并平移整套头环。计算还需相机 YAML 和适用的 IMU 噪声 YAML。 |

4. **查看并保存结果。** 等计算结束，打开页面显示的结果文件夹，把 YAML、报告和原始录制一起保留。使用参数前先检查报告。

[标定完整图文教程：板尺寸、两个 YAML 怎么准备、常见问题 →](docs/calibration/README.zh-CN.md)

---

## 详细介绍

下面保留硬件准备、安装、文件格式和验证范围，按需继续阅读。

## 1 先了解怎么使用（Start Here）

第一次使用按下面顺序准备。**手机日常采集和 Linux 标定是两个入口：只做手机采集，无需先做标定，也无需安装 Linux 工具。** 需要本台设备标定参数的正式数据时，可先标定，再按采集教程把适用参数复制到手机。

| 顺序 | 要做什么 | 做到什么程度再继续 |
|---|---|---|
| ① 准备硬件 | 固定左右相机与主板，接好配套排线，准备 USB 数据线 | 部件不会相对滑动，线缆不拉扯接口 |
| ② 获取软件与资料 | 手机直接下载 APK；Linux 下载 Release 完整 ZIP | 分清 APK、程序小包、Kalibr 环境和标定板文件 |
| ③ 准备标定板（做标定时） | 选择大版或 A4 版，100% 打印、贴平、实测 | 确认 6×6 标签的黑框边长和白色间隙 |
| ④ 安装并短录制 | 手机安装 APK、录 20～30 秒；做标定时安装 Linux 工具 | 左右预览持续更新，停止后能找到保存结果 |
| ⑤ 执行所需任务 | 日常手机采集；或 Camera → IMU → Camera–IMU | 按对应教程录制或导入已有数据并计算 |
| ⑥ 保存和交付 | 查看报告，记录目录，备份完整会话或标定结果 | 数据、参数、板配置、版本和日志能够对应 |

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

这是 2026 年 12 月 8 日版打印文件。选择同一版本的内、外壳配套打印，首次装配按手上的板卡和打印件实测配合。

[下载完整 STEP / STL 压缩包](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-shells-20261208.zip) · [SHA-256 校验文件](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/SHA256SUMS) · [GitHub Release](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)

| 版本 | ZIP 中的文件夹 | 文件内容 |
|---|---|---|
| **[1116 方形下载](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip)** | `1116方形_恢复原圆孔` | 内壳（后盖）和恢复原圆孔的外壳，各有 STEP 和 STL |
| **[25° 环形下载](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip)** | `25度环形_摄像头内嵌支座` | 内壳和带摄像头内嵌支座的外壳，各有 STEP 和 STL |

1. 解压后选同一版本的内、外壳。切片直接导入 STL，修改设计时使用 STEP。
2. 切片单位用毫米，预览镜头孔、主板固定柱、USB-C 开口和合壳边缘。先试装确认螺丝、排线和接口位置，再固定部件。
3. 装配前断开电源。插拔排线时核对触点方向和连接器锁扣；合壳时留出排线弯曲空间。
4. 装好后连接手机，分别遮挡佩戴者左、右镜头，核对对应预览，两路画面都应持续更新。相机位置或角度改过后，重新做双目标定和相机–IMU 联合标定。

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

## 3 直接下载安装包（Download Installers）

普通用户无需克隆仓库、编译源码或登录 GitHub。先选择要运行的应用：

| 任务 | 下载附件 | 下一步 |
|---|---|---|
| 安卓手机采集 | [Ego-Capture-code20-debug.apk 候选包与下载状态](docs/releases/README.zh-CN.md) | 手机上点击安装 → [采集教程](docs/capture/README.zh-CN.md) |
| Linux 三项标定 | `camera.zip`，作为 Linux 完整安装包，内含当前 App 和 Kalibr 镜像 | [下载状态、解压与安装](docs/releases/README.zh-CN.md) → [标定教程](docs/calibration/README.zh-CN.md) |
| 打印标定板 | `AprilGrid-Targets.zip`；也可从[标定板目录](docs/calibration-targets/README.zh-CN.md)下载原始 PDF/YAML | 100% 打印后实测尺寸 |
| 核对下载完整性 | 对应发布页的 `SHA256SUMS` 或 ZIP 的 `.sha256` | 校验下载内容后安装 |

Linux 完整包包含标定程序与环境。安卓 APK 从独立版本下载，教程与标定板在仓库中提供。

**发布状态与有效链接统一在[完整包下载页](docs/releases/README.zh-CN.md)维护。** code19 APK 有独立的公开预发布入口；Linux 包是否已公开以下载页为准。勿把 Source code ZIP 或旧版 `camera.zip` 当作当前安装包。

需要修改或构建源码的开发者，再看[开发说明（Development Guide）](docs/guides/DEVELOPMENT.zh-CN.md)。code19 的源码版本与 main 需分别确认。

## 4 打印标定板（Print the Calibration Target）

两套附件都是 6×6 AprilGrid、tag36h11、ID 0–35，`tagSpacing = 0.3`。

| 版本 | PDF 页面 | 标签黑框边长 | 相邻黑框白色间隙 | 配置 |
|---|---|---|---|---|
| 大版 | 700×700 mm | 88 mm | 26.4 mm | `april_6x6_88mm.yaml` |
| A4 版 | 210×297 mm | 25 mm | 7.5 mm | `april_6x6_25mm_A4.yaml` |

选择 **100% / 实际大小** 打印，关闭“适应页面”，贴到平整硬板上。大版需对应幅面的打印设备；使用 A4 版时，不要照抄界面中的 88 / 26.4。打印后量黑框与空隙，页面填毫米，YAML 的 `tagSize` 填米。按实际打印尺寸配置后再录制。[下载、测量与核对说明（Calibration Targets）](docs/calibration-targets/README.zh-CN.md)

## 5 安装与第一次运行（Install & First Run）

### 数据采集 App（Data Capture App）

在手机“下载”中点击 APK，按系统提示允许安装和所需权限。手机直连头环，确认左右连续画面；填写任务名、设备编号与目标保存帧率，先录 20～30 秒，再点“停止并保存”。**等正式保存路径出现后再拔线。** 随后备份完整会话，不能只拷贝 MKV 而丢掉时间与 IMU 文件。

完整步骤、界面说明、ADB 拷贝命令与排障见 [数据采集 App README（Data Capture App）](docs/capture/README.zh-CN.md)。无需 Android Studio、SDK、NDK 或 GitHub 账号。

### 相机与 IMU 标定 App（Camera & IMU Calibration App）

在 [Release 下载说明](docs/releases/README.zh-CN.md)确认附件已公开后，下载 `camera.zip` 与校验文件。解压到新目录，在解压后含 `camera.run` 的文件夹空白处右键选择“在终端打开”，运行：

```bash
# Ubuntu 电脑；当前目录包含 camera.run
bash camera.run
```

镜像已随包包含；安装/更新系统依赖仍需联网与 sudo。安装前建议预留至少 30 GiB，录制时按页面提示增加空间。安装器会校验文件、配置依赖和 USB 规则、复用或导入环境，再启动统一工具。详细的下载校验、解压命令和权限处理见[安装教程](docs/releases/README.zh-CN.md)。

以后从应用菜单打开“头环标定工具”，或执行：

```bash
gio launch "$HOME/.local/share/applications/ego-camera-calibration.desktop"
```

保持启动终端打开；本地网页端口每次可能不同。详细安装、更新与退出方式见 [标定 App README（Camera & IMU Calibration App）](docs/calibration/README.zh-CN.md)。

## 6 三项标定怎么衔接（Calibration Workflow）

推荐 Camera → IMU → Camera–IMU；Camera 与 IMU 可交换顺序，联合数据也可以先录制后补参数。

| 模块 | 录制动作 | 计算需要什么 | 主要结果 |
|---|---|---|---|
| Camera 相机标定 | 头环固定，移动标定板 | 本次相机数据 / 相机 BAG + 板尺寸；不需要 IMU 参数 | `camera-camchain.yaml`、PDF、TXT |
| IMU 静止噪声分析 | 整套设备放稳、保持静止 | 本次 IMU 数据；重算时为 CSV + 采集 JSON；不需要 Camera 参数 | Allan 曲线、报告、分析状态；满足条件才输出完整噪声候选 YAML |
| Camera–IMU 联合标定 | 标定板固定，移动整套头环 | 联合数据 + Camera 参数 YAML + IMU 噪声 YAML + 板配置 | 联合外参/时间偏移 YAML、PDF、TXT |

第三步拖入的是前两步的 **参数 YAML**，不是报告 PDF 或 TXT。IMU 可选 60 秒检查、2 / 3 小时或自定义时长，立即开始、没有预热；2～3 小时是长期噪声观测建议。实验 IMU 权重仍标记为实验，不冒充严格候选。

录制控制在实时预览旁；已有数据支持拖放或本地文件/文件夹选择，计算过程显示实时日志，结束后显示结果文件与实际目录。联合结果的独立复核默认折叠，为可选功能。[三个模块的详细操作](docs/calibration/README.zh-CN.md)

## 7 数据、结果与完成条件（Data & Results）

手机正式会话：

```text
/storage/emulated/0/Android/data/com.egouvc.phone/files/data/<任务名>/<设备号>_session_<日期时间>/
```

| 内容 | 会话内路径 |
|---|---|
| 左右 MJPEG 视频 | `videos/left.mkv`、`videos/right.mkv` |
| 对应帧时间 | `timestamps/left_timestamps.txt`、`right_timestamps.txt` |
| 名义 SI 六轴值与原始计数 | `imu/imu0.csv`、`imu/imu_raw_counts.csv` |
| 可用音频与状态 | `audio/` |
| 会话状态与诊断 | `meta.json` 及其他 CSV / JSON |
| 预先配置的标定副本 | `calibrations/`（如已提供） |

Linux 结果以页面显示路径为准，新机默认根目录为 `~/EgoStereoIMU/calibration_data/`。每台设备保留原始输入、所用参数与板配置、报告、版本和日志，勿混用不同装配的数据。输出及字段详见 [数据格式（Data Formats）](docs/guides/DATA_FORMAT.zh-CN.md)。

目前 Camera、IMU 静止采集分析、Camera–IMU 联合求解均有实际运行产物，最新联合录制按钮已有用户确认。本轮目标是验证软件方法能够录制、计算和交付结果；完整 IMU 候选的生成仍取决于可观察的噪声项。**流程成功不等于精度验收或硬件同步。** 目标 FPS 不保证实际 FPS；手机同包 IMU 共享包级主机时间，四元数为零占位；实验时间映射和名义单位换算有适用边界。[验证覆盖与限制（Validation & Limitations）](docs/guides/VALIDATION.zh-CN.md)

## 8 架构、源码与更多资料（Architecture & Development）

| 组成 | 运行位置 | 责任 |
|---|---|---|
| Ego Capture | Android | USB 权限与设备连接、预览、原始会话、停止后导出 |
| 头环标定工具 | Linux 本地网页 + Python | 三模块统一入口、采集/导入、计算调度、实时日志和结果 |
| Kalibr 与 IMU 分析 | Docker / Python | 相机及联合求解、静止噪声分析 |

Android 源码在本仓库；Linux 标定源码由 [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools) 维护，本仓库提供文档与轻量更新入口，完整安装包通过 Release 分发。手机会话与 Linux 标定录制有不同数据和时间契约，不能直接等同为同步 BAG。

- [架构说明与审查（Architecture Review）](docs/guides/ARCHITECTURE.zh-CN.md)：实际模块、数据流、当前约束和改进顺序。
- [开发说明（Development Guide）](docs/guides/DEVELOPMENT.zh-CN.md)：源码版本、构建工具链和 PR 提交方式。
- [完整资料索引（Documentation & Setup）](docs/README.zh-CN.md)：独立 README、标定板、安装文件与版本清单。

预发布版本：2026-11-15；Android code20 / `0.3.9-english-default`，Linux `20261115-PROCESS-WAIT`。软件版本与校验见 [BUILD_MANIFEST.json](docs/downloads/BUILD_MANIFEST.json)。第三方组件保留各自许可；当前没有覆盖全部项目的统一顶层许可证，本次文档不新增或替换许可声明。

- [项目目录树](docs/guides/PROJECT_TREE.zh-CN.md)

- [采集数据输出目录树](docs/guides/OUTPUT_TREE.zh-CN.md)

[2026-11-15 release audit / 发布检查记录](docs/guides/RELEASE_AUDIT.zh-CN.md)
