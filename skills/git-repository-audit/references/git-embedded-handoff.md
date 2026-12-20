# 嵌入式验证交接

## 变更范围到工具链的交接

Git 只记录和组织变更；它不替代构建、静态检查、主机测试、目标板运行、RTT/串口观测或硬件验收。根据已确认的变更范围，在证据报告中建议以下交接：

| 变更范围 | 建议交接 | 需要说明 |
| --- | --- | --- |
| 必要注释、公开 API Doxygen、格式 | Project Management `embedded-coding-standard` | 本地规范、检查命令、工具版本与报告 |
| Cppcheck、clang-tidy、MISRA | Verification `static-analysis` | 静态分析配置、告警和复检证据 |
| 一般缺陷与设计风险 | Verification `embedded-bug-hunter` | 审查范围、缺陷证据与风险 |
| CMake、Keil、IAR、ESP-IDF、PlatformIO、工具链或构建产物 | `build-preflight` 与对应 `build-*` | 配置、实际命令、产物路径和构建结果 |
| 版本、标签、固件包、OTA、发布记录 | `release-version-management`、`release-ota-package`、`release-ota-recovery` | 版本兼容、签名/包、回滚与发布验证 |

## 证据边界

Git 各单一职责 Skill 只能报告其负责的 Git 证据与用户提供的验证结果。它们不替代 `embedded-coding-standard`、`static-analysis`、`embedded-bug-hunter`、`build-*` 或 OTA 发布 Skills，也不能把“已暂存”“已提交”或“Git 命令成功”描述成质量、构建、烧录或板级验证通过。

报告中按事实区分：未运行、已运行但失败、已运行且通过、验证待补。若代码涉及硬件行为，目标板、RTT、串口、逻辑分析仪或 DWT 的结论必须由相应工具链和实测证据支持。
