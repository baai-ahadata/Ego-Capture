# Ego Capture

[![两版装配完成的双目头环](docs/assets/readme/hero.jpg)](https://baai-ahadata.github.io/hardware/ego-capture.html)

**把相机放到眼睛的位置——一次录下双手、物体与时间。**

Ego Capture 是一台面向第一人称数据的头戴双目惯性采集设备：可打印头环上的两颗同步相机和一颗六轴 IMU，用一根 USB-C 线由 Android 手机录制，在 Ubuntu 上标定。采集 App、两版外壳（STEP + STL）、AprilGrid 标定板和标定工具全部公开。

一套头环只需要三样东西：货架双目套件、一版打印外壳、一台 Android 手机。

**状态：** 硬件试装 · APK 预发布（code20）· 标定候选
[English](README.md) · [使用教程](docs/README.zh-CN.md) · [发布下载](docs/releases/README.zh-CN.md)

## 概览

| | |
|---|---|
| **相机** | 2 × 1920 × 1080，目标 30 fps，UVC 双目 |
| **IMU** | 六轴，200 Hz，经 UVC 扩展单元 |
| **录制端** | Android 12+、arm64-v8a、USB Host / OTG |
| **标定** | AprilGrid 6×6 · Ubuntu 上的 Kalibr |
| **外壳** | 1116 方形 · 25° 环形（均为试装版） |
| **零件** | ≈ US$100–200，不含手机 |
| **参考配置** | ≈ 120 g · 手机 5 V 供电 · 64 GB ≈ 3 小时 |

每个阶段都省事：**买或打印**零件 · **一根线**采集 · **打印标定板**让应用求解 · **点一下**录制。

*重量、供电与录制时长为参考配置的典型值，以你自己的实测为准。*

## 快速开始

需要：2UQ2 双目套件、一版打印外壳、一台支持 USB Host / OTG 的 Android 12+ 手机；标定另需 Ubuntu。

### 1 · 装配头环——约一个下午

[![零件、主板、相机与装配完成的头环](docs/assets/readme/build-2x2.jpg)](docs/hardware/assembly.zh-CN.md)

选 1116 方形或 25° 环形，打印外壳并装配。上面四张图就是完整装配，逐步实拍见[装配说明](docs/hardware/assembly.zh-CN.md)。

### 2 · 录一段测试——约 10 分钟

<a href="docs/capture/README.zh-CN.md"><img src="docs/assets/readme/capture-demo.gif" width="320" alt="Ego Capture App 录制一段数据的录屏"></a>

安装 APK，插一根 USB-C 线，录 20–30 秒。App 会写成一个会话目录：左右视频、IMU 采样、时间戳与元数据。*界面为中文，右上角可切换英文。*

### 3 · 正式采集前标定——约一小时

[![AprilGrid 标定板](docs/assets/readme/target.jpg)](docs/calibration/README.zh-CN.md)

按 A4、100% 打印 AprilGrid，每台装好的头环在 Ubuntu 上跑一次。只想验证硬件的话，可以先录测试片再标定。

## 使用教程

| 文档 | 内容 |
|---|---|
| [硬件准备](docs/hardware/README.zh-CN.md) | 材料清单、采购、打印、连接 |
| [装配](docs/hardware/assembly.zh-CN.md) | 两版外壳，逐步实拍 |
| [采集](docs/capture/README.zh-CN.md) | APK、权限、录制、拷贝与核对 |
| [标定](docs/calibration/README.zh-CN.md) | Ubuntu 应用、相机 / IMU / 联合、标定板 |
| [参考](docs/guides/DATA_FORMAT.zh-CN.md) | 数据格式、时间语义、验证、架构、构建 |
| [排查](docs/guides/TROUBLESHOOTING.zh-CN.md) | 常见症状与检查顺序 |
| [发布下载](docs/releases/README.zh-CN.md) | APK、Linux 包、校验值与可用性 |

完整目录见 [docs/README.zh-CN.md](docs/README.zh-CN.md)。

## 状态与边界

| 部分 | 状态 |
|---|---|
| 硬件 | 试装件——打印外壳仍需实打验证 |
| 采集 APK | 预发布，调试签名（code20） |
| Linux 标定 | 候选；仅有参考结果 |
| 已验证 | 46 个 JUnit 测试、arm64 构建、一次 35 秒真机录制、参考标定流程 |

证据与待办见[验证与边界](docs/guides/VALIDATION.zh-CN.md) · [发布审计](docs/guides/RELEASE_AUDIT.zh-CN.md)。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `app/` | Android 采集 App（Kotlin、UVC） |
| `docs/` | 硬件、采集、标定、发布与开发资料 |
| `third_party/` | 第三方 UVC 源码及其许可 |
| `scripts/` | 发布与清单工具 |

## 发布与许可

- [硬件发布](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208) —— STEP / STL 外壳
- [采集 APK](https://github.com/baai-ahadata/Ego-Capture/releases/tag/v0.3.9-code20-apk) —— 调试签名预发布版
- [标定工具](https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/tag/camera-easy-v1.9-bilingual) —— Ubuntu 安装包

第三方组件保留各自许可。仓库目前没有覆盖整个项目的顶层许可证。
