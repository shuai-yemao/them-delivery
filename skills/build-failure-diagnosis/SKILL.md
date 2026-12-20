---
name: build-failure-diagnosis
description: 分析嵌入式工程配置、编译或链接失败，定位首个有效根因并形成可复现诊断记录时使用。
---

# 构建失败诊断

## 适用场景
- 配置、编译或链接失败，或构建退出成功却缺少预期产物。

## 必要输入
- 工程路径、构建命令和失败日志；缺项时先从本地构建记录查找。

## 自动探测
- 识别构建系统、活动配置、工具链版本、退出码和实际产物；定位首个错误及上下文。
- 先阅读 [`references/usage.md`](references/usage.md)，可用 [`scripts/diagnose_build_log.py`](scripts/diagnose_build_log.py) 从日志中提取首个候选错误。

## 执行步骤
1. 只读收集工程配置、最近构建日志、工具版本和相关源文件状态。
2. 将失败归为环境缺失、项目配置、编译、链接、资源不足或产物缺失。
3. 从首个有效错误反查证据，区分直接原因和推测，避免把级联错误当根因。
4. 给出最小复现命令及修复建议；未经请求不改工程文件。
5. 修复后由对应 `build-*` Skill 构建并记录退出状态和产物。

## 失败分流
- 日志不足：`insufficient-evidence`，请求缺失证据。
- 目标不明确：`ambiguous-context`，等待用户选择。
- 产物缺失：检查输出规则、目标和后处理步骤，标记 `artifact-missing`。

## 平台说明
- 保留原始 shell 命令和路径形式，不混用 shell 的引用规则。

## 输出约定
- 给出失败分类、首个根因证据、复现命令、影响范围、修复建议和实际验证结果；未运行验证不得称修复通过。

## 交接关系
- 工具链专属问题交给对应 `build-*` Skill；必要注释、公开 API Doxygen 与格式问题交给 Project Management `embedded-coding-standard`；Cppcheck/MISRA 交给 Verification `static-analysis`；一般缺陷与风险交给 `embedded-bug-hunter`。
