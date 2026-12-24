# THEM Delivery

**当前版本 1.1.1** · [自动发布与恢复](docs/release.md)

从构建日志定位失败原因，核对烧录和调试条件。

[安装](docs/installation.md) · [快速上手](docs/getting-started.md) · [技能清单](docs/skills.md) · [迁移](docs/migration.md) · [排障](docs/troubleshooting.md) · [开发](docs/development.md) · [更新记录](CHANGELOG.md) · [MIT 许可](LICENSE)

![功能示意 · 定位固件构建失败](assets/previews/delivery.png)

识别工程的构建工具、目标芯片和产物路径，从首条错误追到编译或链接环节。需要上板时，先核对探针、地址和镜像，再规划烧录、日志采集及故障恢复。Git 仓库操作由 THEM Project Management 承担；固件内 OTA 由 THEM Architecture 的 `service_ota` 承担。

## 在 Codex 中安装

首次添加正式市场，只需运行一次。已有旧版请先看[迁移表](docs/migration.md)。

```sh
codex plugin marketplace add shuai-yemao/them-delivery --ref main
```

在「插件 → 浏览目录」搜索 **THEM Delivery**，确认开发者 TNSH，选择「安装插件」。新建会话，选择该插件并试试下面的请求。

> 只读检查当前工程，列出构建入口、工具链和缺少的环境配置。

第一条有效错误、支持结论的日志行和一条复验命令。缺少工具链时只给检查计划。

[查看 35 个技能及适用场景](docs/skills.md) · [更多示例](docs/getting-started.md)

## 依赖与协作

以下组合由你按任务选择，不会自动安装其他插件。

| 任务 | 插件 | 能力依据 | 使用条件或缺少时的处理 |
|---|---|---|---|
| 定位固件构建失败 | 本插件可独立使用 | [build-preflight](skills/build-preflight/SKILL.md) | 实际构建需要对应工具链。连接设备还需要匹配的探针、驱动和明确授权。缺少这些条件时可以分析已有日志。 |
| 解释测试失败 | [THEM Verification](https://github.com/shuai-yemao/them-verification#readme)（可选） | [embedded-unit-test-generator](https://github.com/shuai-yemao/them-verification/blob/main/skills/embedded-unit-test-generator/SKILL.md) | 提供测试命令与原始报告，编译成功不代表测试通过 |
| 核实器件接线 | [THEM Hardware](https://github.com/shuai-yemao/them-hardware#readme)（可选） | [schematic-pinmap-analyzer](https://github.com/shuai-yemao/them-hardware/blob/main/skills/schematic-pinmap-analyzer/SKILL.md) | 提供目标板原理图，地址或接线未知时停止写入 |

## 更新与常见问题

**如何更新？** 在「插件 → 市场」找到 THEM Delivery，点击「升级」，新建会话核对版本和技能。

**为何仍看到旧版？** 先核对市场是否固定在 develop，再检查是否选中了旧插件。参考[安装排障](docs/troubleshooting.md)。

THEM 是 **TNSH's Embedded** 的缩写。THEM Delivery 为嵌入式工程提供构建、烧录、运行观测与调试。

此仓库从 MCU Workbench 的 `them-delivery` 插件拆分，整合 DevOps、Observability 与 `embed-ai-tool`，共 35 个 Skill ID。原构建、烧录、调试和观测总入口及其目录已移除，职责由独立 Skills 承担；链接脚本总入口也已拆成单一职责 Skills。Git 七件套已迁至 THEM Project Management；五个 DevOps OTA/版本 Skill 已删除，固件内 OTA 仍由 THEM Architecture 的 `service_ota` 负责。下载算法指南和 Profile 已迁入 `flash-algorithm`。插件携带本地 Skill map、契约校验 helper 和链接校验 helper；校验器只读取本仓，不依赖原仓库 catalog。

## Cursor 本地插件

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

- 35 个构建、烧录、观测、调试和链接脚本 Skills，按单一职责提供构建、烧录、诊断等工作流，并包含 CMake、IAR、ESP-IDF、Keil、Makefile、PlatformIO 和调试器流程。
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

`embed-ai-tool` 负责安装引导和模糊请求路由，`embedded-build-flash-debug` 负责构建、烧录、调试与观察、发布阶段交接。原总入口已移除，链接脚本由单一职责 Skills 承担。Git 生命周期改由 THEM Project Management 承担；DevOps OTA 入口已删除。合并插件现有 35 个 Skills。阶段证据采用 Workflow 项目文档格式。

## 常用命令

Cursor 命令 /use-delivery-embedded-build-flash-debug

Codex 可直接调用 $build-preflight, $build-failure-diagnosis, $flash-preflight, $flash-batch, $flash-algorithm, $debug-triage, $debug-evidence-diagnosis, $runtime-log-integrity, $runtime-task-tracing, $embedded-build-flash-debug, any focused linker-* Skill
