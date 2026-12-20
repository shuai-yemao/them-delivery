# 构建失败诊断用法

[`scripts/diagnose_build_log.py`](../scripts/diagnose_build_log.py) 从构建日志里提取第一个常见错误模式和附近行，不改动源码、工程配置或构建缓存。它用于缩小阅读范围，不能代替工程级根因分析。

## 准备日志

尽量保存完整命令输出（stdout 和 stderr），并同时记录工作目录、配置/目标、工具版本和退出码。不要只复制最后一条错误，因为编译器和链接器常在真正原因之后输出多条级联错误。

```powershell
cmake --build build --verbose *> build.log
python skills/build-failure-diagnosis/scripts/diagnose_build_log.py build.log
```

```bash
cmake --build build --verbose >build.log 2>&1
python3 skills/build-failure-diagnosis/scripts/diagnose_build_log.py build.log --context 4
```

对于 IDE 工具链，应使用工程实际构建命令；日志文件可以由用户提供，不需要再次触发完整构建。

## 参数与输出

| 参数 | 用途 |
| --- | --- |
| `log` | 必需，构建日志路径 |
| `--context N` | 候选错误前后各显示 N 行，默认 2，不能小于 0 |
| `--json` | 输出日志路径、候选分类、行号、上下文和总行数 |

常见分类包括 `environment-missing`、`project-config-error`、`link-error`、`compile-error`、`resource-limit`。退出码 0 表示找到候选模式，1 表示未匹配到常见模式，2 表示参数或日志不可读。

## 分析步骤

1. 先核对第一个候选错误之前是否存在 configure、生成器或编译器启动错误。
2. 回到原始日志确认候选错误是否来自当前目标，而非另一个并行编译单元。
3. 打开对应工程配置、编译命令和错误文件位置，确认错误是输入问题还是下游症状。
4. 记录最小复现命令、工具版本、失败阶段和未验证假设。
5. 需要修复后重跑时，交给相应 `build-*` Skill 执行并记录真实结果。

## 限制

匹配规则覆盖常见英文工具链输出及部分 CMake 错误；中文本地化 IDE 输出、被截断日志、并行日志交错或自定义 linker 文案可能无法识别。未匹配时应人工阅读日志，不应据此判断“没有错误”。
