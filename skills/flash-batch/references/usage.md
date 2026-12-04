# 批量烧录用法

[`scripts/validate_flash_manifest.py`](../scripts/validate_flash_manifest.py) 校验 CSV 设备清单和每个固件文件，计算实际 SHA-256 并生成可审阅的逐台作业计划。此工具不打开串口、不发现探针、不并发操作设备，也不执行写入。

## 清单格式

必需列：

| 列 | 说明 |
| --- | --- |
| `device_id` | 每台设备/工位的唯一标识，重复会阻塞该行 |
| `artifact` | 固件路径；相对路径按 CSV 文件所在目录解析 |
| `chip` | 明确的 MCU 型号，不能用系列名替代具体型号 |
| `probe` | 已确认的下载器或工装通道 |
| `interface` | 该设备使用的物理接口 |

可选列：`base_address`（BIN 写入地址）、`expected_sha256`（期望的 64 位 SHA-256）。示例：

```csv
device_id,artifact,chip,probe,interface,base_address,expected_sha256
FIXTURE-01,images/unit-a.hex,STM32F407VG,ST-LINK-01,SWD,,0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
FIXTURE-02,images/unit-b.bin,STM32F407VG,ST-LINK-02,SWD,0x08000000,
```

## 运行

```powershell
python skills/flash-batch/scripts/validate_flash_manifest.py production.csv
python skills/flash-batch/scripts/validate_flash_manifest.py production.csv --json > flash-plan.json
```

JSON 计划按行给出设备 ID、芯片、探针、接口、绝对固件路径、计算出的 SHA-256、基地址、问题列表，以及 `flash_performed=false`。退出码 0 表示清单行均满足脚本检查；1 表示至少有阻塞行；2 表示命令或 CSV 表头不正确。

## 处理阻塞项

- 路径不存在：确认 CSV 相对路径基准或修正文件位置。
- ID 为空/重复：先恢复工装与设备的唯一映射，不能自动重编号。
- SHA-256 不符：停止该行，确认固件是否更新或清单是否过期，禁止静默覆盖期望值。
- 清单有效但目标信息可疑：仍需按 `flash-preflight` 检查芯片、接口、擦除和复位参数。

## 烧录执行与追溯

清单通过后仍要由操作者确认批次范围、并发策略、超时、重试策略、供电和设备绑定。逐台交给相应 `flash-*` Skill，保存实际命令、开始/结束时间、烧录校验日志和设备序列号。失败设备隔离并单独复测；整批摘要应保留成功、失败、跳过数量，不能仅依据计划有效就报告量产通过。
