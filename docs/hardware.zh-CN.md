# 硬件与场地准备（Hardware Setup）

[← 项目 README](../README.zh-CN.md) · [文档目录](README.zh-CN.md) · [English](hardware.md) · [装配 →](assembly.zh-CN.md)

2UQ2 头环的材料清单、采购与可打印外壳；两版装配实拍在[装配说明](assembly.zh-CN.md)。

## 材料清单与采购

| 材料 | 数量 | 准备说明 |
|---|---:|---|
| 3D 打印内壳和外壳 | 各 1 件 | [下载 STEP / STL](#两种外壳的-3d-打印文件)。两件选同一版。 |
| YLX-2UQ2 双目套件 | 1 套 | 左右相机各 1 颗、带 IMU 的主板 1 块、配套排线 2 条。确认支持 3840 × 1080 MJPEG 双目输出和 UVC XU IMU。 |
| 固定件和头带 | 各 1 套 | 螺丝、支柱和头带固定点以实物为准。 |
| USB 数据线 | 1 条 | 头环接手机或电脑，线材须支持数据传输。 |

采购时请厂商确认主板、两颗相机、两条排线和固件是否配套。[迎龙鑫官网](https://ylxzn.com/) · [YLX-2UQ2 产品询价页](https://chanpin.gongchang.com/show/906649336/) · [邮件询价](mailto:yinglongxin@ylxzn.com)

## 两种外壳的 3D 打印文件

两版均为 **试装版，实物配合待验收**。每个分包都含对应版的内壳和外壳，各有 STEP 和 STL。

| 版本 | 下载 | 装配 |
|---|---|---|
| **1116 方形** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-square-1116.zip) | [6 步装配图](assembly.zh-CN.md#1116-方形头环装配实拍) |
| **25° 环形** | [STEP / STL ZIP](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-curved-25deg.zip) | [4 步装配图](assembly.zh-CN.md#25-环形头环装配实拍) |

[两版整包](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/2UQ2-shells-20261208.zip) · [SHA-256 校验文件](https://github.com/baai-ahadata/Ego-Capture/releases/download/hardware-2uq2-20261208/SHA256SUMS) · [硬件发布页](https://github.com/baai-ahadata/Ego-Capture/releases/tag/hardware-2uq2-20261208)

1. 选同一版内外壳。切片导入 STL，单位用毫米。改设计用 STEP。
2. 断电试装，检查镜头孔、USB-C 插拔空间和排线走向，再装螺丝合壳。
3. 接手机，依次遮挡左右镜头，确认对应画面持续更新。相机位置或角度改变后，重新做双目和相机–IMU 标定。

<details>
<summary>文件校验与硬件规格</summary>

将已下载的硬件 ZIP 和校验文件放在同一目录。确认所选 ZIP 显示校验通过。

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

参考 USB ID 为 `1bcf:0b15`。视频为 3840 × 1080 MJPEG，左右各 1920 × 1080。IMU 来自头环的 UVC 扩展单元（XU）。联合标定录制时，主板和两颗相机应刚性固定。主板移动后可能需要重做相机–IMU 外参。本项目的双目 USB 工作流与 Orange Pi 四相机 / ROS 工作流分别维护。

</details>

## 接到哪里（Connections）

| 任务 | 连接 | 运行程序 |
|---|---|---|
| 日常数据采集 | 头环 → 手机 USB / OTG | 手机 Ego Capture |
| Camera、IMU、Camera–IMU 标定 | 头环 → Linux 电脑 USB | 统一头环标定工具 |
| 已有文件计算 | 文件已在 Linux；不依赖手机采集界面 | 统一工具的已有数据入口；硬件预览取决于本机连接状态 |

同一时间只让一个程序使用设备。充电线、仅提供充电的端口或不支持 Host 的手机，不能替代数据连接。按系统提示允许所需 USB、相机及录音权限；看到连续更新的左右画面后再录制。

## 磁盘、供电与场地（Workspace）

Linux 初次安装建议至少预留 30 GiB，供环境下载、合并和导入使用；这是部署建议，不是由硬件规格推导的固定下限。录制和已有数据导入还需额外空间，按页面提示和实际数据量预留。手机会保留原始 Episode 及导出会话，空间占用不只是两路视频。

长时间 IMU 录制时关闭自动休眠，保持供电，放在稳定台面，线缆留松，不触碰或拖动设备。无需强制水平，也没有软件预热等待。建议记录 2～3 小时以观察长期噪声，自定义时长见标定教程。

## 下一步（Next Steps）

- 手机录制：[数据采集 App README（Data Capture App）](capture.zh-CN.md)。不做标定时无需打印板。
- 准备板：[标定板说明](calibration.zh-CN.md#11-标定板与实际尺寸)。选择 PDF 与 YAML 配对，打印后实测。
- Linux 标定：[相机与 IMU 标定 App README（Camera & IMU Calibration App）](calibration.zh-CN.md)。

[返回项目总览（Project Overview）](../README.zh-CN.md)

---

[文档目录](README.zh-CN.md) · [装配 →](assembly.zh-CN.md)
