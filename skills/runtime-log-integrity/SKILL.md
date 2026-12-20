---
name: runtime-log-integrity
description: 配置并审查嵌入式运行日志的时间戳、采集过滤、缓冲容量、丢包和溢出证据，确保日志可用于时序分析时使用。
---

# 运行日志完整性

## 适用场景
- 配置日志通道/采集过滤，或检查日志丢失、缓冲溢出和时钟一致性。

## 必要输入
- 目标日志通道与格式、采集端和观察窗口；采样率/吞吐可从工程记录获取。

## 自动探测
- 查找 UART、RTT、ELOG、SWV/ITM 等通道与 PC 采集工具；检查时钟、缓冲、丢弃策略和保存位置。
- 阅读 [`references/usage.md`](references/usage.md)，可用 [`scripts/analyze_log_integrity.py`](scripts/analyze_log_integrity.py) 检查日志时间戳回退、序号缺口和显式丢失标记。

## 执行步骤
1. 记录通道、采集端、吞吐/波特率和时间戳来源。
2. 设置相关过滤级别和观察窗口，避免过度过滤或日志量压垮通道。
3. 记录缓冲容量、满载策略、丢包计数器/序号，并在采集前后读取计数。
4. 对齐目标时间、主机时间和复位事件，标注时钟漂移与重启边界。
5. 检查连续性、丢失区间、重复/乱序和格式损坏，再解释业务事件。

## 失败分流
- 通道不可用：交给 `serial-monitor`、`flash-jlink` RTT 或 `logic-analyzer` 排查。
- 缺少丢包/时钟证据：标注完整性未知，不推断“未发生事件”。
- 有异常但无法定位：交给 `debug-evidence-diagnosis`。

## 平台说明
- 时间戳精度、RTT/SWV 吞吐和 UART 带宽受 MCU、探针、时钟及宿主机影响。

## 输出约定
- 给出通道参数、过滤规则、时间基准、采集窗口、完整性指标、日志路径和证据缺口；连通不代表业务通过。

## 交接关系
- 串口由 `serial-monitor`/`serial-shell` 执行，RTT 由 `flash-jlink` 支持，逻辑采样由 `logic-analyzer` 执行；任务/中断时序交给 `runtime-task-tracing`。
