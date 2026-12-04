# 运行日志完整性用法

[`scripts/analyze_log_integrity.py`](../scripts/analyze_log_integrity.py) 扫描文本日志中可识别的 ISO 时间戳、`seq=整数`/`sequence:整数` 序号，以及 overflow、overrun、dropped、lost 等显式丢失标记。脚本不连接采集器，也不修改日志。

## 采集前需要记录

- 输出通道（UART、RTT、SWO/ITM 等）、串口/探针配置和采集工具版本。
- 目标时间戳频率/来源、主机时钟、时区、采样窗口和复位事件。
- 日志级别/过滤条件、目标缓冲容量与满载策略、已知丢包计数器。
- 原始日志文件路径及固件版本或构建哈希。

文本日志至少应保持一条事件一行。时间戳可嵌入行中（如 `2026-12-04T10:15:02.025Z`）；如需检查序号缺口，行中包含 `seq=100` 或 `sequence: 100`。输出中的缺口只按日志顺序比较，不跨重启/序号重置自动分段。

## 命令

```powershell
python skills/runtime-log-integrity/scripts/analyze_log_integrity.py evidence/boot.log
python skills/runtime-log-integrity/scripts/analyze_log_integrity.py evidence/boot.log --json > evidence/log-integrity.json
```

## 输出解释

- `timestamp_regression_lines`：按文件行序出现时间戳倒退的位置。可能是时钟回绕、设备重启、主机/设备时钟混排或日志乱序，需结合复位和时钟来源判断。
- `sequence_gaps`：相邻可解析序号之间的缺号数和行号。若序号跨设备或重启复位，先按设备/会话切分日志再分析。
- `explicit_loss_marker_lines`：含显式丢失/溢出词的行，可能只是文档描述或统计字段，需看原文判断。
- `unknown-or-no-markers`：没有发现脚本能识别的问题；不构成完整性通过证明。

## 采集器对照

检查序号缺口时应同时查看固件侧队列丢弃计数、RTT/串口采集器错误、文件滚动/截断和主机 USB 缓冲。若使用 `serial-monitor`，保留其端口、波特率、持续时间、时间戳和原始日志输出；任务级时序进一步使用 `runtime-task-tracing`。

脚本当前只识别 ISO 风格日期时间，不能识别任意二进制追踪、RTOS 原生 tick 或所有自定义日志格式。自定义格式应先做可审计的转换，并保留原始文件与转换规则。
