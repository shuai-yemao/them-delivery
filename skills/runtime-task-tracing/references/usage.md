# 任务与中断追踪用法

[`scripts/analyze_task_trace.py`](../scripts/analyze_task_trace.py) 汇总 CSV 追踪文件中的事件数、时间戳回退和任务切换区间线索。采集工具应先按目标 RTOS/探针配置；本脚本只分析导出的文本，不启动 SystemView、SWO 或目标端追踪。

## CSV 格式

必需列为 `timestamp,event`，可选列为 `task`。`timestamp` 必须是数值秒，并按采集顺序递增。建议同时保留源文件、固件构建版本、CPU/RTOS tick 频率及导出工具版本。

```csv
timestamp,event,task
0.000000,task_switch,Idle
0.001250,task_switch,SensorTask
0.001600,isr_enter,UART1
0.001710,isr_exit,UART1
0.002050,task_switch,CommsTask
```

任务切换事件名目前按 `switch`、`task_switch`、`taskswitch` 识别。对每条有 task 的切换，脚本用紧邻的下一行时间戳计算一个持续区间线索；这不是完整 CPU 占用率或 WCET 统计。

## 运行

```powershell
python skills/runtime-task-tracing/scripts/analyze_task_trace.py capture.csv
python skills/runtime-task-tracing/scripts/analyze_task_trace.py capture.csv --json > trace-summary.json
```

JSON 包含有效事件数、解析错误、时间戳回退行、事件计数、按任务汇总的切换区间和解释限制。无错误退出码为 0；时间戳无法解析或出现回退时为 1；文件/表头错误会由命令行解析器报告。

## 分析建议

1. 先确认追踪导出的时间单位和事件语义；如源时间戳为 tick，需按明确的 tick 频率转换并记录转换方法。
2. 检查中断进入/退出、任务切换、阻塞/唤醒事件是否都有成对记录。
3. 将追踪时间线和应用日志、外部逻辑分析仪信号对齐；记录同步误差。
4. 查看丢事件或缓冲溢出，缺口先交给 `runtime-log-integrity` 判断。
5. 对优先级反转、饥饿、关中断过久等假设，回到 RTOS 配置、锁持有路径和目标现场验证。

## 限制

不同 RTOS 和追踪器的“切换”“中断”“阻塞”事件语义并不统一。脚本相邻行差值受采样、导出排序和缺失事件影响，不应作为硬实时验收、最大响应延迟或任务 WCET 的单独证据。侵入式追踪如果改变故障发生率，应减少事件集或改用非侵入式观测。
