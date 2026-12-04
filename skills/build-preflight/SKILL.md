---
name: build-preflight
description: 在执行嵌入式构建前识别工程类型、工具链、配置入口和缺失前置条件，并选择合适的构建 Skill 时使用。
---

# 构建前置检查

## 适用场景
- 用户需要判断工程该用哪套构建工具或配置，或确认构建前条件是否就绪。

## 必要输入
- 工程绝对路径；可选构建目标、板卡或用户指定的工具链。

## 自动探测
- 读取 Project Profile、工程清单和活动配置；显式用户指定优先，其次工程证据，不能只凭目录名推断。
- 识别 CMake、Make、Keil、IAR、ESP-IDF、PlatformIO 等工程入口；只读检查工具版本和路径，不安装或切换环境。
- 先阅读 [`references/usage.md`](references/usage.md)，用 [`scripts/build_preflight.py`](scripts/build_preflight.py) 做只读初筛，再人工核对活动配置。

## 执行步骤
1. 确认工程根目录、构建系统、活动目标、配置/预设及其证据文件。
2. 检查工具链、生成器、工具链文件和必要环境变量是否可用。
3. 分列已满足与缺失的前置条件；存在多个合理目标时先询问，不代选。
4. 前置条件满足后，交给对应 `build-*` Skill 执行。

## 失败分流
- 工具缺失：`environment-missing`；报告缺失项，不擅自安装。
- 配置冲突或目标不明确：`ambiguous-context`；列出证据并等待选择。
- 工程配置损坏：交给对应 `build-*` Skill 诊断。

## 平台说明
- Windows、Linux、macOS 的工具路径和 shell 命令需按宿主机核实；不自动激活厂商环境。

## 输出约定
- 报告工程根、构建系统、目标、配置、工具链证据、就绪状态和缺失条件。本 Skill 不运行构建或报告构建通过。

## 交接关系
- 构建交给 [`build-cmake`](../build-cmake/SKILL.md)、[`build-iar`](../build-iar/SKILL.md)、[`build-idf`](../build-idf/SKILL.md)、[`build-keil`](../build-keil/SKILL.md)、[`build-makefile`](../build-makefile/SKILL.md) 或 [`build-platformio`](../build-platformio/SKILL.md)；失败分析交给 [`build-failure-diagnosis`](../build-failure-diagnosis/SKILL.md)。
