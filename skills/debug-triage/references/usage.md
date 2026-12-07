# 故障诊断分流用法

[`scripts/triage_symptom.py`](../scripts/triage_symptom.py) 根据用户症状文本与复现信息生成候选路线。它是关键词辅助器，不连接调试器，不读取工程，也不自动执行后续 Skill。

## 先整理症状

尽量包含：

- 具体表现和用户影响；发生频率、持续时间及是否可稳定复现。
- 触发条件、复位原因、最近一次已知正常版本和最近变更。
- 断点/日志/探针是否会改变故障时序；当前有哪些 ELF、日志、寄存器和 map。
- 已完成的排查步骤及其真实结果。

## 命令

```powershell
# 偶发故障且断点影响复现，优先考虑非侵入式日志
python skills/debug-triage/scripts/triage_symptom.py `
  --symptom "偶发 HardFault，断点时不复现" --frequency intermittent

# 稳定复现的启动崩溃
python skills/debug-triage/scripts/triage_symptom.py `
  --symptom "上电后立即崩溃，已有寄存器和 ELF" --reproducible --json
```

`--frequency` 支持 `unknown`（默认）、`intermittent`、`continuous`；`--reproducible` 表示调用方已确认可复现，不会由脚本验证。

## 路径判断

| 现象 | 首选路线 | 目标证据 |
| --- | --- | --- |
| 偶发、长稳失败、时序、断点后消失 | `runtime-log-integrity`，必要时 `runtime-task-tracing` | 时间戳、序号、丢包计数、事件追踪 |
| 可复现崩溃、HardFault、死锁、栈异常 | `debug-evidence-diagnosis` + 对应 `debug-*`/`rtos-debug` | 匹配的 ELF/map、寄存器、调用栈、任务状态 |
| 必要注释、公开 API Doxygen、格式 | Project Management `embedded-coding-standard` | 本地规范、变更范围、配置与检查证据 |
| Cppcheck、clang-tidy、MISRA | Verification `static-analysis` | 工具配置、告警、受影响代码 |
| 一般缺陷与设计风险 | Verification `embedded-bug-hunter` | 代码范围、调用链、缺陷证据 |
| RAM/ROM/栈占用或 Map 解析 | Verification 的 `memory-analysis` | 同一构建生成的 map/ELF、内存占用报告 |
| 单元测试、Fake/Mock 或主机测试 | Verification 的 `embedded-unit-test-generator` | 测试用例、运行结果和未覆盖项 |

## 结果判读和交接

脚本会输出 `candidate_routes`。多条路线同时出现时，按最低风险、最高信息增益的顺序开展，并在每一步更新证据；不应仅由关键词跳到硬件擦写、下载或断点附着。若没有候选，先补充频率、复现条件和日志信息，再决定下游 Skill。

诊断报告采用“症状→证据→假设→下一步→停止条件”，标明尚未执行的检查。需要完整项目级验证时再交给 Verification 插件。
