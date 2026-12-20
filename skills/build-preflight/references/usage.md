# 构建前置检查用法

[`scripts/build_preflight.py`](../scripts/build_preflight.py) 用于构建前盘点工程标记和宿主机工具。它只读取目录和 PATH，不生成配置、不激活厂商环境，也不运行构建。

## 输入准备

- 指定包含实际固件工程的目录，而不是默认使用仓库根目录。
- 复合仓库中先从 IDE、README、CI 或现有构建脚本确认活动子目录。
- 显式指定的工具链或目标仍优先于扫描结果；脚本扫描结果只是候选。

## 命令

```powershell
# Windows PowerShell
python skills/build-preflight/scripts/build_preflight.py --project C:/repo/firmware

# 输出结构化结果，便于保存或后续处理
python skills/build-preflight/scripts/build_preflight.py --project C:/repo/firmware --json
```

```bash
# Linux/macOS/Git Bash
python3 skills/build-preflight/scripts/build_preflight.py --project /workspace/firmware --json
```

## 检查内容

| 工程线索 | 标记文件 | 常见工具探测 |
| --- | --- | --- |
| CMake | `CMakeLists.txt` | `cmake`、`ninja`、`arm-none-eabi-gcc` |
| Make | `Makefile`、`makefile`、`GNUmakefile` | `make`、`arm-none-eabi-gcc` |
| Keil MDK | `*.uvprojx`、`*.uvproj` | `UV4` / `UV4.exe` |
| IAR EW | `*.ewp` | `IarBuild` |
| ESP-IDF | `sdkconfig`、`idf_component.yml` | `idf.py` |
| PlatformIO | `platformio.ini` | `pio` |

脚本用构建标记文件发现候选系统；它不会解析所有 IDE workspace、Make include、CMake toolchain chainload 或厂商环境脚本。需结合工程配置确认有效目标、板卡、配置和工具版本。

## 结果判读

- `candidate-found`：只发现一种构建系统候选，可以继续打开活动配置并核对工具链。
- `ambiguous`：发现多个候选，常见于多固件/Bootloader 仓库；不要自动选择。
- `no-build-marker`：目录不对、项目用其他构建入口，或清单未覆盖；检查文档和 CI。
- `toolchain_tools` 中的 `null` 表示 PATH 未找到该工具，不代表 IDE 环境或自定义绝对路径不可用。

文本输出用于快速查看；`--json` 输出包含每个构建系统的命中文件及每个工具的解析路径。工具探测走当前进程的 PATH，因此运行在不同终端/厂商 shell 中结果可能不同。

## 后续流程

确认构建系统后调用对应 `build-cmake`、`build-iar`、`build-idf`、`build-keil`、`build-makefile` 或 `build-platformio`。配置或构建失败后，用 `build-failure-diagnosis` 分析实际日志。
