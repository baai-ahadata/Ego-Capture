[English](TROUBLESHOOTING.md)

# 排查（Troubleshooting）

[使用教程](../README.zh-CN.md) · [开发说明](DEVELOPMENT.zh-CN.md)

采集、标定和构建的快速检查。先对照下表中匹配的一行：APK 版本不匹配、USB
权限和存储空间是大多数故障的原因。

| 现象 | 检查或处理 |
|---|---|
| 找不到 APK 或摘要不匹配 | 暂停安装，检查组织仓库 Release，只使用下载完整且校验匹配的 APK。 |
| 无预览或只有单目 | 核对 OTG、数据线、授权。关闭占用设备的应用，重连后核对两路预览。重新插排线前断电。 |
| 保存慢或状态不完整 | 保持 App 打开，查看可用空间，保留原始 Episode 和错误记录。 |
| ADB 显示 `unauthorized` 或 `offline` | 解锁手机，授权电脑，使用数据线重新连接。 |
| Linux 安装或 USB 失败 | 检查摘要、磁盘和启动终端报错。依赖安装失败时检查网络和 apt 镜像。USB 权限配置后重连。 |
| 没有可用的 IMU YAML 或不能开始联合计算 | 查看拟合结果和连续样本时长。核对联合录制、两个匹配的 YAML 和实测板尺寸。 |
| Gradle 在编译前失败 | 检查 JDK、SDK/NDK 路径、首次依赖下载和环境是否允许创建本地套接字。 |

如果表中没有对应项，请记录手机型号、Android 版本、APK 校验值、会话路径和
App 显示的导出状态，再带着这些信息提交 issue。

另见：[采集](../capture/README.zh-CN.md) · [标定](../calibration/README.zh-CN.md) · [开发说明](DEVELOPMENT.zh-CN.md)。
