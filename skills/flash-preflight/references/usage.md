# 烧录前检查用法

[`scripts/flash_preflight.py`](../scripts/flash_preflight.py) 检查本地固件文件、计算 SHA-256，并确认调用方提供了芯片、探针和接口。它仅建立“参数已提供”的静态记录，不访问 USB/串口、不连接目标、不擦除或写入 Flash。

## 必要确认

执行真实烧录前逐项核对：目标板/芯片精确型号、固件来源和版本、探针型号、SWD/JTAG/UART/DFU 接口、接口速度、端口、供电、BIN 基地址、擦除范围、分区边界、复位行为。自动探测到配置不代表用户已确认。

## 命令

```powershell
# HEX 示例；仍需在实际执行前核实板卡和工具中的接口速度/复位策略
python skills/flash-preflight/scripts/flash_preflight.py `
  --artifact build/app.hex --chip STM32F407VG --probe ST-LINK --interface SWD

# BIN 必须给基地址
python skills/flash-preflight/scripts/flash_preflight.py `
  --artifact build/app.bin --chip STM32F407VG --probe ST-LINK --interface SWD `
  --base-address 0x08000000 --json
```

```bash
python3 skills/flash-preflight/scripts/flash_preflight.py \
  --artifact build/app.elf --chip STM32F407VG --probe J-Link --interface SWD --json
```

`--interface` 允许 `SWD`、`JTAG`、`UART`、`USB-DFU`、`other`。其他信息如速度、端口、供电和复位行为需要在预检报告之外继续明确记录；不能因脚本参数中未覆盖就省略确认。

## 结果判读

- `parameters-present`：文件存在且必需字段已提供；不表示探针已连接、参数正确或烧录获准。
- `blocked`：文件缺失，或 BIN 缺少 `--base-address`；补齐后重新检查。
- JSON 包含文件绝对路径、文件格式、大小、SHA-256、目标字段、缺项列表以及 `hardware_connected=false`、`flash_performed=false`。
- 非零退出码表示输入未通过静态检查；必须停止，不要改用猜测的固件路径或地址。

## 文件格式

脚本按扩展名记录 `elf`、`hex`、`bin` 等格式，不解析固件内部地址布局。BIN 地址必须来自 linker/map、分区表、Bootloader 约定或用户明确输入；HEX/ELF 中的地址也应由对应烧录工具和工程配置复核。

## 下一步

预检字段齐全后，按工具选择 `flash-idf`、`flash-jlink`、`flash-keil`、`flash-openocd` 或 `flash-platformio`。多设备请求先用 `flash-batch` 校验清单。Mass erase、option bytes、熔丝、安全配置等操作仍要求单独确认。
