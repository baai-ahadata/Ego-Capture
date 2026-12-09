# Ego Capture

![两版装配完成的双目头环](docs/examples/readme/hero.jpg)

**把相机放到眼睛的位置——一次录下双手、物体与时间。**

一套低成本的第一人称数据采集方案，全套流程均可获取：打印外壳、Android 采集 App 与 Ubuntu 标定。

- **低成本** —— 零件约 ¥1,200（不含手机），无需定制加工。
- **开源** —— 采集 App Apache-2.0；外壳 CAD（STEP + STL）CERN-OHL-S-2.0；标定与教程可获取。
- **插手机即用** —— 一根 USB-C 线接手机录制，标定在 Ubuntu 上完成。

<p align="center">
  <a href="docs/README.zh-CN.md">使用教程</a> · <a href="#下载">下载</a> · <a href="https://baai-ahadata.github.io/hardware/ego-capture.html">产品页</a>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">中文</a>
</p>

## 概览

| | |
|---|---|
| **相机** | 2 × 1920 × 1080，由一路 3840 × 1080 MJPEG 拆分 |
| **帧率** | 左右各 29.24–29.65 fps（目标 30 fps，实测） |
| **视场角** | 单目对角 ≈ 100°（模组规格） |
| **IMU** | 六轴，200 Hz |
| **录制端** | Android 12+、arm64-v8a、USB Host / OTG；已测机型华为 STG-AL00 |
| **重量** | 107 g——25° 环形版装配后；含头带约 120 g |
| **存储** | 约 21 GB/录制小时 |
| **输出** | 左右 MKV · 帧时间戳 · IMU CSV · 会话元数据（录音有效时另附 WAV） |
| **标定** | AprilGrid 6×6 · Ubuntu 上的 Kalibr |
| **外壳** | 1116 方形 · 25° 环形（均为试装版） |
| **零件** | ≈ ¥1,200，不含手机 |

每个阶段都省事：**按公开文件打印外壳** · **一根线**采集 · **打印标定板**让应用求解 · **点一下**录制。

*帧率、重量与存储为参考配置实测；视场角与 IMU 频率为模组规格。打印件与相机批次不同会有差异。*

## 快速开始

需要：2UQ2 双目套件、一版打印外壳、一台支持 USB Host / OTG 的 Android 12+ 手机；标定另需 Ubuntu。

### 1 · 装配头环——约一个下午

<table>
  <tr>
    <td><img src="docs/examples/readme/steps/1-board.jpg" alt="主板与排线固定在后盖"><br><strong>主板。</strong>把双目模块固定在后盖，压好两条排线。</td>
    <td><img src="docs/examples/readme/steps/2-cameras.jpg" alt="相机装进前壳"><br><strong>相机。</strong>各自对准镜头开孔，排线留出弯折余量。</td>
  </tr>
  <tr>
    <td><img src="docs/examples/readme/steps/3-cover.jpg" alt="放下前盖"><br><strong>合壳。</strong>放下前盖，确认 USB-C 插头不顶到开孔。</td>
    <td><img src="docs/examples/readme/steps/4-closed.jpg" alt="装配完成"><br><strong>完成。</strong>盖好前盖，插上线，确认两路画面。</td>
  </tr>
</table>

选 1116 方形或 25° 环形，打印外壳并装配。上面四张图就是完整装配，逐步实拍见[装配说明](docs/assembly.zh-CN.md)。

### 2 · 录一段测试——约 10 分钟

<p align="center">
  <img src="docs/examples/readme/capture-demo.gif" width="320" alt="Ego Capture App 录制一段数据的录屏">
</p>

安装 APK，插一根 USB-C 线，录 20–30 秒。App 会写成一个会话目录：左右视频、IMU 采样、时间戳与元数据。见[采集说明](docs/capture.zh-CN.md)。*界面为中文，右上角可切换英文。*

### 3 · 正式采集前标定——约一小时

按 A4、100% 打印 AprilGrid，每台装好的头环在 Ubuntu 上跑一次。见[标定说明](docs/calibration.zh-CN.md)。只想验证硬件的话，可以先录测试片再标定。

## 使用教程

| 文档 | 内容 |
|---|---|
| [硬件准备](docs/hardware.zh-CN.md) | 材料清单、采购、打印、连接 |
| [装配](docs/assembly.zh-CN.md) | 两版外壳，逐步实拍 |
| [采集](docs/capture.zh-CN.md) | APK、权限、录制、拷贝与核对 |
| [标定](docs/calibration.zh-CN.md) | Ubuntu 应用、相机 / IMU / 联合、标定板 |

完整目录见 [docs/README.zh-CN.md](docs/README.zh-CN.md)。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `app/` | Android 采集 App（Kotlin、UVC） |
| `docs/` | 扁平化文档，`examples/` 素材、`downloads/` 文件 |
| `third_party/` | 第三方 UVC 源码及其许可 |
| `scripts/` | 发布与下载工具 |

## 下载

当前为公开预发布。大文件放在 Release 页面，不进仓库。

- **安卓采集 App** —— [APK v0.3.9-code20](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk)，调试签名，SHA-256 见发布页。安装步骤：[采集说明](docs/capture.zh-CN.md#2-下载和安装-apk)。
- **Linux 标定包** —— [camera-easy-v1.9-bilingual](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual)，`camera.zip`（约 1.8 GB），校验文件同页提供。安装步骤：[标定说明](docs/calibration.zh-CN.md#2-下载安装与更新download-install)。
- **可打印外壳** —— [hardware-2uq2-20261208](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)，STEP 与 STL。材料与打印：[硬件准备](docs/hardware.zh-CN.md)。
- **标定板** —— [A4 与大版 PDF/YAML](docs/calibration.zh-CN.md#11-标定板与实际尺寸)。

维护者发布前需确认再分发权限。正式签名、全新系统安装和标定精度分别验收；原始录制与测试构建留在工作站。

## 许可

- Android 采集 App 与脚本 —— [Apache-2.0](LICENSE)。
- 外壳 CAD（STEP 与 STL）—— [CERN-OHL-S-2.0](LICENSE-hardware)。
- 仓库内第三方源码保留各自许可；YLX-2UQ2 双目套件不在上述许可范围内。

教程与照片随项目发布，转载或复用请注明来源。
