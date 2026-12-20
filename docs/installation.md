# 安装 THEM Delivery

1. 用 `codex --version` 确认 CLI 可用。用 `codex plugin marketplace list` 核对已有来源。同名市场已存在时先看[迁移说明](migration.md)。
2. 在终端添加 Git 市场。默认分支和正式来源都是 main。

```sh
codex plugin marketplace add shuai-yemao/them-delivery --ref main
```

3. 在 Codex 插件目录搜索 THEM Delivery，确认开发者 TNSH、插件 ID `them-delivery` 和 [main 清单](https://github.com/shuai-yemao/them-delivery/blob/main/.codex-plugin/plugin.json) 的版本，选择安装。
4. 新建会话，打开[示例](getting-started.md)。应能选择 `build-preflight`。选择插件后发送示例，检查输入和输出是否对应。

## 更新

进入插件管理的「市场」页，在 THEM Delivery 所在行点击「升级」。回到已安装插件，核对版本、中文简介与 47 个注册入口。新会话仍为旧版时按[排障步骤](troubleshooting.md)检查。

实际构建需要对应工具链。连接设备还需要匹配的探针、驱动和明确授权。缺少这些条件时可以分析已有日志。
