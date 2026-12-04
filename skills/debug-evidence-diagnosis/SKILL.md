---
name: debug-evidence-diagnosis
description: 汇集并分析嵌入式崩溃、HardFault、死锁或栈异常的符号、寄存器、栈和运行日志证据，建立可复现根因结论时使用。
---

# 调试证据诊断

## 适用场景
- 解释崩溃现场、HardFault、死锁、栈溢出或间歇性异常，关联多个工具的现场证据。

## 必要输入
- 症状与触发条件；ELF/AXF、map、寄存器、栈/回溯、日志及目标版本可选。

## 自动探测
- 核对符号文件与运行固件版本、构建配置和地址空间是否匹配；标注证据来源与时间。
- 阅读 [`references/usage.md`](references/usage.md)，可用 [`scripts/check_debug_evidence.py`](scripts/check_debug_evidence.py) 建立证据文件和哈希清单。

## 执行步骤
1. 建立现场清单：固件哈希/版本、芯片、复位原因、寄存器、栈和日志。
2. 选择匹配符号文件，解析 PC/LR/调用栈和异常状态寄存器。
3. 结合 RTOS 任务状态、栈边界、日志时序及最近变更验证假设。
4. 用独立证据或复现步骤支持根因；不足时列竞争假设，不强行定论。
5. 提出最小修复和回归验证方法；硬件操作遵守对应调试 Skill 的确认条件。

## 失败分流
- 符号与固件不匹配：`project-config-error`；现场不完整：`insufficient-evidence`。
- 单次回溯无法判定：回到 `debug-triage` 选择日志或复现路径。

## 平台说明
- 异常寄存器、调用约定和 RTOS 栈布局依 MCU/编译器/内核而异，按目标资料核实。

## 输出约定
- 按“现象→证据→根因/假设→修复→回归验证”报告，标注置信度及证据路径，区分目标观测与主机推断。

## 交接关系
- 现场捕获由 `debug-gdb-openocd`、`debug-jlink`、`debug-platformio` 或 `rtos-debug` 完成；非侵入式时序证据交给 `runtime-log-integrity`。
