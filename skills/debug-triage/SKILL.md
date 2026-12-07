---
name: debug-triage
description: 根据嵌入式故障现象和现有证据，选择日志观测、在线调试、静态质量检查或项目验证路径时使用。
---

# 故障诊断分流

## 适用场景
- 不确定故障应先采集日志、连接调试器还是运行静态/项目验证。

## 必要输入
- 故障现象、发生频率和可复现性；日志、固件版本、ELF/map 可选。

## 自动探测
- 读取近期日志、构建产物和项目验证记录，标注时间与固件版本；判断偶发、现场、编码期或资源/行为问题。
- 阅读 [`references/usage.md`](references/usage.md)；可用 [`scripts/triage_symptom.py`](scripts/triage_symptom.py) 生成基于关键词的候选路径。

## 执行步骤
1. 摘要症状、触发条件、频率、影响和最近变更。
2. 偶发/长稳/时序问题选择 `runtime-log-integrity`；可复现崩溃、死锁或变量现场选择具体 `debug-*`。
3. 必要注释、公开 API Doxygen 与格式问题交给 Project Management `embedded-coding-standard`；Cppcheck/MISRA 等静态分析交给 Verification `static-analysis`；一般缺陷与风险审查交给 `embedded-bug-hunter`；Map/内存分析交给 `memory-analysis`；单元测试问题交给 `embedded-unit-test-generator`；目标行为按项目已有的构建、调试与观测流程收集证据。
4. 记录路径理由、所需输入、风险、停止条件；断点影响时序时优先非侵入式观测。
5. 只执行用户请求的诊断阶段，不把建议路径伪报为验证结果。

## 失败分流
- 症状宽泛：请求最小复现步骤、日志和固件版本。
- 多路径均合理：先选低风险证据采集；硬件动作前核实授权。

## 平台说明
- 按芯片、RTOS、调试器和宿主机选下游工具，不预设调试器。

## 输出约定
- 输出分流理由、证据缺口、建议顺序、下游 Skill 和停止条件；区分建议与已执行。

## 交接关系
- 日志完整性分析交给 `runtime-log-integrity`；现场证据分析交给 `debug-evidence-diagnosis` 并由具体 `debug-*` 采集；注释/Doxygen/格式、静态分析和一般缺陷审查分别交给 Project Management `embedded-coding-standard`、Verification `static-analysis` 和 `embedded-bug-hunter`；Map/内存和单元测试分别交给 `memory-analysis` 与 `embedded-unit-test-generator`。
