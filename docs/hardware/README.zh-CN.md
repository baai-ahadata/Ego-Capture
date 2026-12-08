[English](README.md)

# 硬件与场地准备（Hardware Setup README）

请跟随项目首页的[材料清单](../../README.zh-CN.md#材料清单与采购)、[3D 打印文件](../../README.zh-CN.md#两种外壳的-3d-打印文件)、[1116 方形头环装配](../../README.zh-CN.md#1116-方形头环装配实拍)和[25° 环形头环装配](../../README.zh-CN.md#25-环形头环装配实拍)。

2UQ2 设备识别参考为 `1bcf:0b15`。排线方向、针脚和额定供电以套件和厂商说明为准。外观或设备识别码相同的其他套件，仍需单独确认兼容性。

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

- 手机录制：[数据采集 App README（Data Capture App）](../capture/README.zh-CN.md)。不做标定时无需打印板。
- 准备板：[标定板 README（Calibration Targets）](../calibration-targets/README.zh-CN.md)。选择 PDF 与 YAML 配对，打印后实测。
- Linux 标定：[相机与 IMU 标定 App README（Camera & IMU Calibration App）](../calibration/README.zh-CN.md)。

[返回项目总览（Project Overview）](../../README.zh-CN.md)
