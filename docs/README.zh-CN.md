[English](README.md)

# 使用教程与部署资料（Documentation & Setup）

首次使用按“硬件准备 → 装配 → Release 直接下载安装包 → 标定板（需要时）→ 安装 → 录制与计算 → 保存结果”阅读。普通用户无需克隆源码。手机采集与 Linux 标定各有独立 README，开发与原理资料放在后面。

| 资料 | 内容 |
|---|---|
| [完整套件（Release Downloads）](releases.zh-CN.md) | 直接下载 APK / Linux 完整包、校验和安装；标定板在仓库中单独提供 |
| [硬件准备 README（Hardware Setup）](hardware.zh-CN.md) | 材料清单、采购、打印、固定、数据线、手机/电脑、连接和场地 |
| [装配（Assembly）](assembly.zh-CN.md) | 两版外壳，逐步实拍 |
| [标定板（Calibration Targets）](calibration-targets.zh-CN.md) | 两套原始 PDF / YAML、100% 打印、尺寸测量与配置 |
| [数据采集 App README（Data Capture App）](capture.zh-CN.md) | 下载 APK、权限、连接、录制、等待保存、拷贝及常见问题 |
| [相机与 IMU 标定 App README（Camera & IMU Calibration App）](calibration.zh-CN.md) | 一次安装、三个模块、已有数据导入、输入参数、日志及输出路径 |
| [数据格式（Data Formats）](data-format.zh-CN.md) | Android Episode / 正式会话与 Linux 数据、字段和时间语义 |
| [验证与边界（Validation & Limitations）](validation.zh-CN.md) | 实际证据、版本覆盖、未证明事项及当前完成标准 |
| [开发说明（Development Guide）](development.zh-CN.md) | 源码版本、构建与提交 |
| [排查（Troubleshooting）](troubleshooting.zh-CN.md) | 常见症状、检查顺序与处理 |
| [架构说明与审查（Architecture Review）](architecture.zh-CN.md) | 实际模块、数据流、审查发现与改进顺序 |
| [统一程序小包](downloads/headband-calibration.zip) | 当前源码快照，不含大型 Docker 镜像 |
| [安装脚本](downloads/install-calibration.sh) | 安装当前程序，必要时下载环境分卷 |
| [构建与文件清单](downloads/BUILD_MANIFEST.json) | 源码提交、版本及 SHA-256 |

code20 APK 与包含 Kalibr 镜像的 Linux 完整包已作为公开预发布上传，版本、附件和安装步骤见[发布下载说明](releases.zh-CN.md)。

英文文件为默认，中文对应文件使用 `.zh-CN.md` 后缀。带日期的状态、交接和旧界面记录已在 2026-12 的整理中移除，仍可在 git 历史中查到。当前使用步骤以 capture、calibration 目录的独立 README 为准；数据格式、验证与开发说明见 guides。

- [项目目录树](project-tree.zh-CN.md)

- [采集数据输出目录树](output-tree.zh-CN.md)
