# THEM Delivery 技能清单

共 47 个注册入口。点击名称可读到输入要求、操作边界和输出格式。优先从 [build-preflight](../skills/build-preflight/SKILL.md) 试用。

| 名称 | ID | 适用场景 |
|---|---|---|
| [仓库状态审计](../skills/git-repository-audit/SKILL.md) | `git-repository-audit` | 识别仓库根、分支、worktree、工作区状态和子模块。 |
| [分支与 worktree 管理](../skills/git-branch-worktree/SKILL.md) | `git-branch-worktree` | 检查和规划分支及 worktree 生命周期。 |
| [变更审阅与提交](../skills/git-change-commit/SKILL.md) | `git-change-commit` | 审阅差异、精确选择暂存范围并准备提交。 |
| [分支集成](../skills/git-integration/SKILL.md) | `git-integration` | 检查分支分叉、合并/变基风险和冲突线索。 |
| [远端同步](../skills/git-remote-sync/SKILL.md) | `git-remote-sync` | 检查远端配置、跟踪分支和本地已知同步差异。 |
| [版本标签管理](../skills/git-tags/SKILL.md) | `git-tags` | 审阅版本标签及其目标提交。 |
| [受控恢复](../skills/git-recovery/SKILL.md) | `git-recovery` | 从 reflog 和仓库状态识别候选恢复点。 |
| [内存布局分析](../skills/linker-layout-analysis/SKILL.md) | `linker-layout-analysis` | 对照芯片内存、链接脚本与 map 分析区域和段布局。 |
| [链接脚本编写](../skills/linker-script-authoring/SKILL.md) | `linker-script-authoring` | 依据明确约束设计或修改 GCC .ld、Keil .sct、IAR .icf。 |
| [链接错误诊断](../skills/linker-error-diagnosis/SKILL.md) | `linker-error-diagnosis` | 分析链接日志及 map 线索，定位溢出、符号及段冲突。 |
| [OTA 包生成](../skills/release-ota-package/SKILL.md) | `release-ota-package` | 从已验证固件生成或检查完整、差分及分片升级包。 |
| [版本兼容管理](../skills/release-version-management/SKILL.md) | `release-version-management` | 检查版本元数据、硬件兼容约束和升级/回退路径。 |
| [OTA 架构设计](../skills/release-ota-architecture/SKILL.md) | `release-ota-architecture` | 设计下载、校验、切换、确认和回滚状态机。 |
| [灰度部署计划](../skills/release-ota-deployment/SKILL.md) | `release-ota-deployment` | 规划分组、灰度比例、健康门槛和暂停条件。 |
| [失败恢复验收](../skills/release-ota-recovery/SKILL.md) | `release-ota-recovery` | 定义回滚路径并检查 OTA 故障恢复测试覆盖。 |
| [构建前置检查](../skills/build-preflight/SKILL.md) | `build-preflight` | 识别工程构建系统并检查构建条件。 |
| [构建失败诊断](../skills/build-failure-diagnosis/SKILL.md) | `build-failure-diagnosis` | 从构建日志定位首个有效错误。 |
| [CMake 构建](../skills/build-cmake/SKILL.md) | `build-cmake` | 配置、编译 CMake 嵌入式工程并定位固件产物。 |
| [IAR 构建](../skills/build-iar/SKILL.md) | `build-iar` | 通过 IAR Embedded Workbench 命令行编译嵌入式工程并定位固件产物。 |
| [ESP-IDF 编译](../skills/build-idf/SKILL.md) | `build-idf` | 配置目标芯片并构建 ESP-IDF 固件工程。 |
| [Keil MDK 构建](../skills/build-keil/SKILL.md) | `build-keil` | 通过 Keil MDK 命令行编译嵌入式工程并定位固件产物。 |
| [Makefile 构建](../skills/build-makefile/SKILL.md) | `build-makefile` | 解析并编译裸 Makefile 嵌入式工程，定位固件产物。 |
| [PlatformIO 构建](../skills/build-platformio/SKILL.md) | `build-platformio` | 通过 PlatformIO CLI 编译嵌入式工程并定位固件产物。 |
| [烧录前检查](../skills/flash-preflight/SKILL.md) | `flash-preflight` | 核对固件、芯片、探针和写入参数。 |
| [批量烧录规划](../skills/flash-batch/SKILL.md) | `flash-batch` | 校验批量烧录清单并生成逐台计划。 |
| [Flash 下载算法](../skills/flash-algorithm/SKILL.md) | `flash-algorithm` | 审查外部 Flash 下载算法与安全窗口。 |
| [ESP-IDF 烧录调试](../skills/flash-idf/SKILL.md) | `flash-idf` | 通过 ESP-IDF 工具链烧录固件并支持 JTAG 调试。 |
| [J-Link 烧录](../skills/flash-jlink/SKILL.md) | `flash-jlink` | 通过 SEGGER J-Link 烧录固件到目标板，支持 RTT 日志捕获。 |
| [Keil MDK 烧录](../skills/flash-keil/SKILL.md) | `flash-keil` | 通过 Keil MDK 内置调试器烧录固件到目标板。 |
| [OpenOCD 烧录](../skills/flash-openocd/SKILL.md) | `flash-openocd` | 通过 OpenOCD 烧录固件到目标板并校验。 |
| [PlatformIO 烧录](../skills/flash-platformio/SKILL.md) | `flash-platformio` | 通过 PlatformIO 烧录固件到目标板。 |
| [构建与调试入口](../skills/embedded-build-flash-debug/SKILL.md) | `embedded-build-flash-debug` | 为已有工程规划构建、烧录与调试入口脚本。 |
| [故障诊断分流](../skills/debug-triage/SKILL.md) | `debug-triage` | 根据症状选择日志、调试或验证路径。 |
| [调试证据诊断](../skills/debug-evidence-diagnosis/SKILL.md) | `debug-evidence-diagnosis` | 整理崩溃现场证据并核对符号文件。 |
| [运行日志完整性](../skills/runtime-log-integrity/SKILL.md) | `runtime-log-integrity` | 检查日志时序、序号缺口和溢出线索。 |
| [任务与中断追踪](../skills/runtime-task-tracing/SKILL.md) | `runtime-task-tracing` | 汇总 RTOS 任务和中断事件时间线。 |
| [GDB 调试](../skills/debug-gdb-openocd/SKILL.md) | `debug-gdb-openocd` | 通过 OpenOCD + GDB 调试嵌入式固件。 |
| [J-Link GDB 调试](../skills/debug-jlink/SKILL.md) | `debug-jlink` | 通过 J-Link GDB Server 进行固件在线调试、崩溃分析。 |
| [PlatformIO 调试](../skills/debug-platformio/SKILL.md) | `debug-platformio` | 通过 PlatformIO 内置调试功能进行 GDB 调试。 |
| [逻辑分析仪采集](../skills/logic-analyzer/SKILL.md) | `logic-analyzer` | 通过 Saleae Logic 2 在线采集数字波形并解码 I2C/SPI/UART（支持多协议同时解码）。 |
| [RTOS 调试](../skills/rtos-debug/SKILL.md) | `rtos-debug` | FreeRTOS/RT-Thread/Zephyr 线程感知调试，支持任务列表、栈水位和死锁检测。 |
| [串口监视](../skills/serial-monitor/SKILL.md) | `serial-monitor` | 识别串口、抓取日志、分析启动行为。 |
| [串口命令交互](../skills/serial-shell/SKILL.md) | `serial-shell` | 核对串口参数、命令边界和预期回显，先不发送命令。 |
| [CAN 总线调试](../skills/can-debug/SKILL.md) | `can-debug` | 通过 USB-CAN 适配器调试 CAN 总线通信。 |
| [Modbus 调试](../skills/modbus-debug/SKILL.md) | `modbus-debug` | 通过 Modbus RTU/TCP 协议调试嵌入式设备通信。 |
| [VISA 仪器调试](../skills/visa-debug/SKILL.md) | `visa-debug` | 通过 PyVISA 调试 GPIB/USB/TCP/Serial VISA 仪器通信。 |
| [嵌入式工具选择](../skills/embed-ai-tool/SKILL.md) | `embed-ai-tool` | 根据当前任务和工程证据选择构建、调试或交付工具。 |

[快速上手](getting-started.md) · [旧入口对照](migration.md)
