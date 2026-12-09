# 使用教程与部署资料（Documentation & Setup）

[← 项目 README](../README.zh-CN.md) · [English](README.md) · [硬件准备 →](hardware.zh-CN.md)

首次使用按“硬件准备 → 装配 → 在[项目 README](../README.zh-CN.md#下载)下载安装包 → 标定板（需要时）→ 安装 → 录制与计算 → 保存结果”阅读。普通用户无需克隆源码。手机采集与 Linux 标定各有独立 README，开发与原理资料放在后面。

| 资料 | 内容 |
|---|---|
| [硬件准备 README（Hardware Setup）](hardware.zh-CN.md) | 材料清单、采购、打印、固定、数据线、手机/电脑、连接和场地 |
| [装配（Assembly）](assembly.zh-CN.md) | 两版外壳，逐步实拍 |
| [采集与数据（Capture & data）](capture.zh-CN.md) | 安装、录制、备份、数据格式、输出目录与常见问题 |
| [相机与 IMU 标定（Calibration）](calibration.zh-CN.md) | 一次安装、三个模块、标定板、已有数据导入、输入参数、日志及输出路径 |
| [验证与边界（Validation & Limitations）](validation.zh-CN.md) | 实际证据、版本覆盖、未证明事项及当前完成标准 |
| [开发说明（Development Guide）](development.zh-CN.md) | 架构、目录结构、构建问题与提交 |

仓库内的[安装包快照](downloads/headband-calibration.zip)与[构建来源](validation.zh-CN.md#构建来源)描述当前双语 PROCESS-WAIT 源码；code20 与完整镜像包已作为公开预发布上传，链接与校验值见[项目 README 的下载章节](../README.zh-CN.md#下载)。

英文文件为默认，中文对应文件使用 `.zh-CN.md` 后缀。带日期的状态、交接和旧界面记录已在 2026-12 的整理中移除，仍可在 git 历史中查到。当前使用步骤以采集、标定两篇为准；数据格式、验证与开发说明并入对应章节。
