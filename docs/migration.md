# THEM Delivery 迁移与回退

历史基线 [52ba8e7](https://github.com/shuai-yemao/them-delivery/tree/52ba8e7) 为 `mcu-workbench-devops@them-devops`，正式身份为 `them-delivery@them-delivery`。原有 17 个入口，现有 35 个。下表给出每个旧入口的去向，拆分后的推荐起点只覆盖相应任务。

1. 记录来源 URL、分支、安装版本、启用状态和自定义改动。保留可恢复的旧版本副本或提交。已使用正式来源可直接升级。
2. 核对旧仓库 URL 和市场 `them-devops`，保留它直到新市场安装并验证完成。确认无人依赖后再手动移除旧插件及旧市场。
3. 核对新会话的版本、图标和下表中的常用技能。避免新旧身份同时响应，失败时停用新来源、恢复已保存的旧提交与启用状态。不要删除项目文件。

| 旧 ID | 迁移方式 | 当前入口 |
|---|---|---|
| `build-cmake` | 本插件保留 | `build-cmake` |
| `build-iar` | 本插件保留 | `build-iar` |
| `build-idf` | 本插件保留 | `build-idf` |
| `build-keil` | 本插件保留 | `build-keil` |
| `build-makefile` | 本插件保留 | `build-makefile` |
| `build-platformio` | 本插件保留 | `build-platformio` |
| `embedded-build-flash-debug` | 本插件保留 | `embedded-build-flash-debug` |
| `flash-idf` | 本插件保留 | `flash-idf` |
| `flash-jlink` | 本插件保留 | `flash-jlink` |
| `flash-keil` | 本插件保留 | `flash-keil` |
| `flash-openocd` | 本插件保留 | `flash-openocd` |
| `flash-platformio` | 本插件保留 | `flash-platformio` |
| `tools-build` | 按任务选择新入口 | `build-preflight` |
| `tools-flash` | 按任务选择新入口 | `flash-preflight` |
| `tools-git` | 迁出至 THEM Project Management | `git-repository-audit`（THEM Project Management） |
| `tools-linker` | 按任务选择新入口 | `linker-layout-analysis` |
| `tools-release` | 已删除，不迁出 | 固件内 OTA 使用 THEM Architecture 的 `service_ota` |
| `git-repository-audit` | 迁出至 THEM Project Management | `git-repository-audit`（THEM Project Management） |
| `git-branch-worktree` | 迁出至 THEM Project Management | `git-branch-worktree`（THEM Project Management） |
| `git-change-commit` | 迁出至 THEM Project Management | `git-change-commit`（THEM Project Management） |
| `git-integration` | 迁出至 THEM Project Management | `git-integration`（THEM Project Management） |
| `git-remote-sync` | 迁出至 THEM Project Management | `git-remote-sync`（THEM Project Management） |
| `git-tags` | 迁出至 THEM Project Management | `git-tags`（THEM Project Management） |
| `git-recovery` | 迁出至 THEM Project Management | `git-recovery`（THEM Project Management） |
| `release-ota-package` | 已删除 | 无；固件内 OTA 使用 THEM Architecture 的 `service_ota` |
| `release-version-management` | 已删除 | 无；固件内 OTA 使用 THEM Architecture 的 `service_ota` |
| `release-ota-architecture` | 已删除 | 无；固件内 OTA 使用 THEM Architecture 的 `service_ota` |
| `release-ota-deployment` | 已删除 | 无；固件内 OTA 使用 THEM Architecture 的 `service_ota` |
| `release-ota-recovery` | 已删除 | 无；固件内 OTA 使用 THEM Architecture 的 `service_ota` |

新增入口和分工见[完整清单](skills.md)。

旧 tools-build 和 tools-flash 从预检开始，再按实际工具链选专用入口。旧 tools-git 现由 THEM Project Management 的 Git 七件套承接，先只读审计，提交、推送和创建标签独立授权。旧 tools-release 对应的五个 DevOps OTA/版本 Skill 已删除。
