# 远端同步 用法

本 Skill 的范围：检查远端配置、跟踪分支和本地已知同步差异。脚本用于可重复的初步检查，结论须结合工程约束和原始证据。

## 输入准备

- 指定仓库或工程根，以及本次涉及的分支、文件、日志或发布对象。
- 提供与本职责有关的芯片、工具链、版本策略、分区或批准流程信息。
- 保留原始 diff、map、日志、manifest 和测试报告；缺失证据作为未决项列出。

## 操作步骤

1. 读取本 Skill 及关联参考，确认边界和预期输出。
2. 校验输入路径、格式、适用版本和项目规则。
3. 运行脚本并记录完整命令、退出状态、标准输出和输入版本。
4. 按领域指南解释发现；区分脚本检查、静态分析、正式构建与硬件验证。
5. 报告证据、未覆盖项、风险和下一步建议。

## 脚本用法

python3 skills/git-remote-sync/scripts/git_remote_sync.py --repo /path/to/repository

帮助参数：
python3 skills/git-remote-sync/scripts/git_remote_sync.py --help

脚本默认只读、不联网、不修改工程。

## 输出要求

至少给出目标与输入、命令与退出状态、关键发现及其证据、限制、未执行事项。Git 动作还需说明授权和精确范围；链接脚本结论需注明芯片/工具链依据及重新链接结果；OTA 结论需区分包检查、模拟验证和目标板实测。

## 安全边界

所有暂存、提交、分支/worktree 变更、集成、远端同步、标签变更和恢复操作均遵循 references/git-safety-contract.md；禁止宽泛暂存和强制推送。

## 职责专项流程

1. 检查 remote URL、fetch/push URL、当前 upstream 与本地 tracking refs；隐藏凭证信息。
2. 本地 ahead/behind 仅针对已获取的 tracking ref，说明其可能过期；联网 fetch 前展示目标远端。
3. pull 前识别工作区脏状态和分叉策略；区分 fast-forward、merge 与 rebase 影响。
4. push 前确认 remote、branch、待推送 commit 和保护分支规则；禁止 force push。
5. fetch、pull、push 都是外部状态或仓库状态变化，按契约逐项确认后执行。
6. 同步后再次检查 remote tracking、ahead/behind 和工作区，不推断 CI 或远端部署结果。

## 结果判定

将检查结果分为通过、失败、未执行和证据不足。每项结论关联输入文件或命令输出；不把缺失信息视作默认满足，也不把脚本返回成功扩大为系统验收通过。
