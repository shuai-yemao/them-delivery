# THEM Delivery

**当前版本 1.1.1** · [自动发布与恢复](docs/release.md)

THEM 是 **TNSH's Embedded** 的缩写。THEM Delivery 为嵌入式工程提供构建、烧录、运行观测、调试与发布闭环。

此仓库从 MCU Workbench 的 `them-delivery` 插件拆分，整合 DevOps、Observability 与 `embed-ai-tool`，共 47 个 Skill ID。原构建、烧录、调试和观测总入口及其目录已移除，职责由独立 Skills 承担；Git、链接脚本和 OTA 总入口也已拆成单一职责 Skills。下载算法指南和 Profile 已迁入 `flash-algorithm`。插件携带本地 Skill map、契约校验 helper 和链接校验 helper；校验器只读取本仓，不依赖原仓库 catalog。

## 使用

### Codex

将此仓库作为单插件 marketplace source 加入 Codex：

```sh
codex plugin marketplace add shuai-yemao/them-delivery
```

随后在 Codex 的 Plugins 页面安装并识别显示名为 `THEM` 的插件。内部插件 ID 保持 `them-delivery`，便于沿用现有 Skill 注册与仓库身份。本仓 `.agents/plugins/marketplace.json` 只注册此插件。

### Cursor 本地插件

```sh
git clone https://github.com/shuai-yemao/them-delivery.git ~/.cursor/plugins/local/them-delivery
```

如目录已存在，进入仓库运行 `git pull` 更新，然后在 Cursor 执行 **Developer: Reload Window**。Cursor manifest 按协议保留小写 kebab-case 插件 ID；marketplace 描述和此 README 使用 THEM Delivery 品牌名。

### 本地验证

```sh
npm ci
npm test
npm run validate
npm run validate:manifests
npm run validate:links
```

Node.js 18 或更高版本用于验证；Jest 是开发依赖。

### 将 Skills 复制到工程

如需在项目的 `skills/` 下生成兼容副本，必须明确指定目标工程绝对路径：

```sh
npm run sync:skills -- --project-root /absolute/path/to/firmware-project
```

该命令不推断或扫描全局工作区；已有 marker 的文件被修改或目标位置包含未知文件时会拒绝覆盖。

## 功能

- 47 个构建、烧录、观测、调试、Git、链接脚本和 OTA 发布 Skills，按单一职责提供审计、变更、集成、包、版本、部署、恢复等工作流，并包含 CMake、IAR、ESP-IDF、Keil、Makefile、PlatformIO 和调试器流程。
- Codex 与 Cursor 单插件 manifests、插件 descriptor 与本地 Skill map 校验。
- Markdown 相对链接闭包检查。
- 可选项目 Skill 投影同步器要求显式目标项目路径，写入带源/hash marker，并对用户修改和未知文件拒绝覆盖。

## 更新记录

- 2026-12-03：迁入 Flash Algorithm Profile 安全测试与本地 validator，移除对原仓库脚本/测试路径的依赖。

### 1.0.0 — 2026-12-02

- 从冻结源提交 `98cbc31ce23fafe41393599cd817d0e37d325d19` 提取插件 Git 历史，保留原有两个插件提交。
- 建立独立仓库 `shuai-yemao/them-delivery`，保留插件内部 ID 和 Skill ID。
- 增加本地 README、MIT 许可证、单插件 host manifests、Skill map、validators 和测试入口。
- validator 改读本地 Skill map；不再依赖根 catalog 或全局注册器。
- 增补 Git 职责拆分后的注册、引用闭包和安全/生命周期交接契约回归测试。

## 许可

本仓库采用 [MIT License](LICENSE)。

## 闭环入口与迁移

`embed-ai-tool` 负责安装引导和模糊请求路由，`embedded-build-flash-debug` 负责构建、烧录、调试与观察、发布阶段交接。原总入口已移除，Git 生命周期、链接脚本与 OTA 发布均由单一职责 Skills 承担。合并插件现有 47 个 Skills。阶段证据采用 Workflow 项目文档格式。

## Core Skill commands

Cursor: /use-delivery-embedded-build-flash-debug

Codex: invoke $build-preflight, $build-failure-diagnosis, $flash-preflight, $flash-batch, $flash-algorithm, $debug-triage, $debug-evidence-diagnosis, $runtime-log-integrity, $runtime-task-tracing, $embedded-build-flash-debug, any focused git-*, linker-* or release-* Skill
