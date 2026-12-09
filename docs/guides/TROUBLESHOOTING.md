# Troubleshooting

[简体中文](TROUBLESHOOTING.zh-CN.md) · [Documentation](../README.md) · [Development](DEVELOPMENT.md)

Quick checks for capture, calibration and build failures. Work through the
matching row first: a mismatched APK, USB permissions or missing storage account
for most failures.

| Symptom | Check or action |
|---|---|
| APK missing or checksum differs | Stop installation. Check the organization Release and use only a complete APK with a matching checksum. |
| No or one-sided preview | Check OTG, the data cable and permissions. Close competing apps, reconnect and check both previews. Power off before reseating a ribbon. |
| Saving is slow or incomplete | Keep the app open, check free space and retain raw Episodes and error reports. |
| ADB reports `unauthorized` or `offline` | Unlock the phone, approve the computer, and reconnect with a data cable. |
| Linux installer or USB fails | Check checksum, free space and the launcher error. Check network/apt mirrors if dependency setup failed. Reconnect USB after permission setup. |
| No valid IMU YAML or joint calculation will not start | Review fits and continuous sample duration. For joint calculation verify the recording, both corresponding YAMLs and the measured target. |
| Gradle fails before compilation | Check JDK, SDK/NDK paths, first-time dependency downloads and whether the environment can open local sockets. |

If none of these help, collect the phone model, Android version, APK checksum,
session path and the export status shown by the app, then open an issue with them.

See also: [Capture](../capture/README.md) · [Calibration](../calibration/README.md) · [Development](DEVELOPMENT.md).
