# 调试证据诊断用法

[`scripts/check_debug_evidence.py`](../scripts/check_debug_evidence.py) 为已有证据生成只读清单，检查文件是否存在、记录大小和 SHA-256。它不解码寄存器、不读取目标板、不解析 ELF 符号，也不判断根因。

## 建议收集的证据

| 参数 | 证据 | 说明 |
| --- | --- | --- |
| `--elf` | ELF/AXF | 应与故障运行的固件版本、构建配置和地址一致 |
| `--map` | map 文件 | 用于核对段地址、符号和 RAM/Flash 分布 |
| `--registers` | 寄存器/异常现场文本 | 记录 PC、LR、SP、状态寄存器和复位原因 |
| `--log` | 串口/RTT/SWV 日志 | 保留原始时间戳和复位前后上下文 |
| `--trace` | SystemView 或其他追踪导出 | 记录任务/中断事件与追踪配置 |

参数均为可选，脚本可先用于盘点已有材料。路径可以是相对或绝对路径；输出会记录解析后的绝对路径。

## 命令

```powershell
python skills/debug-evidence-diagnosis/scripts/check_debug_evidence.py `
  --elf build/app.elf --map build/app.map `
  --registers evidence/fault-registers.txt --log evidence/serial.log

python skills/debug-evidence-diagnosis/scripts/check_debug_evidence.py `
  --elf build/app.elf --map build/app.map --log evidence/serial.log --json > evidence-manifest.json
```

JSON 中每项状态为 `available`、`missing` 或 `not-provided`。存在任一明确缺失文件时退出码为 1；所有提供路径都存在或未提供路径时退出码为 0。哈希用于固定证据身份，不证明文件内容正确。

## 分析流程

1. 先把 ELF/AXF 与运行固件的版本、Git commit、构建配置和哈希对应起来。
2. 在异常报告中保留寄存器、栈指针、Fault 状态寄存器、复位原因和采集时间。
3. 用同一份符号文件解析 PC/LR 和调用栈；map/ELF 不匹配时停止推断源代码行。
4. 将现场与日志/追踪事件对齐，检查是否有重启、时间戳回退、日志丢失或缓冲溢出。
5. 每个根因结论都列出支持证据、反例和待复现/回归步骤。

断点、寄存器和 RTOS 任务现场的实际采集由 `debug-gdb-openocd`、`debug-jlink`、`debug-platformio` 或 `rtos-debug` 执行；本脚本只清点文件。
