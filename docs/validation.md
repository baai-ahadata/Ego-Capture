# Validation & Limitations

[[English]](validation.md) [[中文]](validation.zh-CN.md)

[[Docs index]](README.md) [[Previous: Development]](development.md)

Updated 2026-11-15. The current goal is functional workflow verification. A completed calculation is distinct from final calibration quality acceptance. No additional two-hour IMU recording is required to repeat these software checks.

| Area | Current evidence | Boundary |
|---|---|---|
| Android build | code20, 0.3.9-english-default; 46 JUnit tests passed, no failures/errors/skips; APK signature and arm64 ABI checked | Debug-signed candidate, not a production release |
| Phone run | English interface and stereo preview; metadata records 35.43 s, 1,048 stereo pairs, 29.58 FPS, video export COMPLETE | This session metadata was inspected; its media were not independently decoded in this review; not a sustained-30-FPS guarantee |
| Phone IMU/audio | 26,292 IMU samples written; metadata reports completed 48 kHz stereo PCM16 audio export | Counter-gap estimate remains unresolved; packet host timestamps, nominal scales and zero orientation placeholders remain |
| Camera | Existing BAG import, DS calibration, YAML/PDF/TXT output; real 78.90 s | Successful reprocessing; live automatic calculation was not separately repeated after the process fix |
| Stationary IMU | Existing CSV + capture JSON import; 48,440 samples; Allan CSV, analysis JSON, PDF and TXT generated | Short input: longest usable segment 42.53 s; NEEDS_REVIEW, no complete noise candidate YAML |
| Camera–IMU | Existing BAG plus Camera and experimental IMU YAMLs; joint YAML/PDF/TXT produced; real 185.71 s | Functional optimization path, not independently accepted noise parameters, hardware synchronization or final accuracy |
| Subprocess fix | All three solver launch paths use `setsid --wait`; nine focused regression tests passed | Correctly waits for and propagates the solver exit code; solver algorithms unchanged |
| Linux installation | Updated on the reference workstation using its existing Kalibr container/image | apt mirror TLS errors occurred; dependencies already existed. This is not a clean-machine installation pass |

## Timing, noise and legacy inputs

Camera times are host frame-completion times, not verified exposure times. Android groups 14 IMU samples under a packet-level host timestamp. Linux counter/host mapping is experimental. Nominal 4096 count/g and 16.4 count/(degree/s) are not per-device scale/axis/bias calibration. Orientation zeros are placeholders.

White-noise/random-walk candidate selection is an application heuristic, not an official universal two-hour Kalibr minimum. Two to three hours is a recommendation for observing longer noise timescales; custom duration starts immediately with no warm-up. A complete YAML is conditional on adequate evidence. Experimental mixed-model weights are explicitly labeled and must not be relabeled as accepted sensor parameters.

One older two-hour CSV/JSON input was rejected because its counter discontinuities were unresolved. The shorter previously analyzed input completed successfully. Arbitrary legacy CSV/BAG compatibility is not established; preserve original packets/request logs for diagnosis. Do not suppress the guard or fabricate missing noise terms merely to obtain a YAML.

## Assembly and UI

Re-taping a mainboard changes its pose relative to cameras. Old/new extrinsic differences alone do not prove a software defect; during each joint recording the assembly must remain rigid. Reuse parameters only for the applicable device and assembly.

Both apps default to English when no preference is saved and preserve explicit saved choices. Phone screenshots show English usage, not a fresh-install reset test. Linux browser-origin storage may vary with the local port. UI/catalog checks do not establish that every raw backend diagnostic is translated.

Remaining coverage: clean Ubuntu 22.04 installation of the final package, equivalent Ubuntu 24.04 hardware coverage, fresh-default/language persistence acceptance on both apps, and general disconnect/background/long-duration reliability. These are documented limits, not reasons to repeat two-hour recording for functional verification.

## Release gates

| Gate | State |
|---|---|
| Production signing | The APK is debug-signed; the certificate matches code19. Production signing is a maintainer decision. |
| Clean-machine installation | Not passed: the reference workstation reused its existing Kalibr image; apt mirror TLS errors remain documented. |
| Language persistence | English defaults and saved choices are implemented; a fresh-install persistence check on a clean device remains. |
| Physical fit and sustained capture | Shells are trial fits; sustained capture, hardware synchronisation and calibration accuracy still need acceptance. |
| Licensing | Redistribution rights for third-party code, images and targets must be confirmed before publication; no license is invented here. |

## Installer and publication checks

The public Linux installer was rebuilt after a mismatch was found: the earlier
package lacked `setsid --wait` in three solver paths. The replacement is
1,806,624,824 bytes with SHA-256
`2dac03ce782d2882784e3a9e704ef4c63707fcabb4ac17d54f4439870360046c`. All release
assets and checksums were verified without authentication; the APK checksum
matches. Source pull requests remain the review path, and publication is a
separate action.

## Build provenance

Candidates published on 2026-11-15:

- Android: code20 / 0.3.9-english-default, branch `feat/english-default-code20`, commit `2cfe1d7b8ceac0884c5547eaec9e0044ef9563a5`, tag `v0.3.9-code20`.
- APK: `Ego-Capture-code20-debug.apk`, debug-signed, 46 JUnit tests; SHA-256 `04be1bd2231b9c3efd18e127e481c967d81d8370df42563163f70597d3804ddd`.
- Linux calibration: page `20261115-PROCESS-WAIT`, source commit `e635306745abbe7f25ef06d3822c0608c321358c`, tag `camera-easy-v1.9-bilingual`.
- Small installer: SHA-256 `9f0a17248aa0fb77ccc9ef32e74a13d06eb482d0a01c8a5c9ec5096a67c903d1`; environment parts `c8b384bd84448a46aa8c939a522840afb62c73351ef47ce81628123ecb69c2c1`.
- Full Linux ZIP: 1,806,624,824 bytes, SHA-256 `2dac03ce782d2882784e3a9e704ef4c63707fcabb4ac17d54f4439870360046c` (the earlier package without `setsid --wait` was replaced).

## Reporting an issue

Provide version, device/OS, action, visible error and output path. Send the small review archive/log first; retain large original data privately. Expected files and displayed paths establish workflow completion, not calibration quality acceptance. Independent joint-result review remains optional and collapsed by default.

---

[← Development](development.md) · [Docs index](README.md)
