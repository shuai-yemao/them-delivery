# Flash 下载算法用法

先阅读 [`capabilities/tool-flash-algorithm/GUIDE.md`](capabilities/tool-flash-algorithm/GUIDE.md)，该指南记录 Keil `.FLM` 接口、地址窗口、分区保护及固定 STM32F411 + W25Q64 UI Profile。下载算法会直接擦写外部存储器，算法设计必须基于器件数据手册、原理图和应用 linker/scatter 布局。

## 输入证据

- 芯片准确型号、外部 Flash part number、容量、页/扇区结构及数据手册版本。
- 原理图中的 CS/SCK/MISO/MOSI 引脚、电平和总线连接方式。
- 应用 Flash 分区、保留区和 linker/scatter 文件；要验证的测试区及其备份策略。
- 目标调试器/下载器版本、算法格式、SRAM 装载位置和工具版本要求。

缺少器件或引脚证据时，只能做资料审查，不能产出可以直接用于硬件写入的算法配置。

## Profile 检查命令

```powershell
python skills/flash-algorithm/scripts/validate_flash_profile.py `
  --profile skills/flash-algorithm/references/capabilities/tool-flash-algorithm/profiles/w25q64-ui-3m-stm32f411-pb12-15.json
```

```bash
python3 skills/flash-algorithm/scripts/validate_flash_profile.py \
  --profile skills/flash-algorithm/references/capabilities/tool-flash-algorithm/profiles/w25q64-ui-3m-stm32f411-pb12-15.json \
  --json
```

校验脚本要求 `id`、Flash 容量、扇区/页大小、Keil 窗口、物理窗口和 safety 标志有效；检查两个窗口大小一致、物理区间不超容量且按扇区对齐。JSON 会包含 Profile 路径、ID、错误数组和 `hardware_tested=false`。错误退出码为 1，Profile 文件无法读取或 JSON 损坏时 argparse 会报告错误。

## Profile 修改规则

- 新建 profile 时复制后修改，不覆盖仓库固定样例；记录新 profile 的适用板卡、器件和来源。
- 修改窗口、容量或引脚后，重新对照数据手册、原理图、分区表和应用 linker/scatter 区域。
- 固定脚本仅执行通用几何/安全字段检查；它不会确认目标 MCU 是否能映射该地址，也不会自动校验真实板级引脚。
- `erase_chip` 必须保持 `false`（分区算法）；必须拒绝窗口之外的读写请求。

## `.FLM` 制作与实板验收

1. 按指南保留 FlashOS ABI 和 Keil 要求的导出接口，独立实现 GPIO/SPI、延时和器件命令。
2. 构建 `.FLM` 后保存 AC5/链接器日志、文件哈希、设备几何和导出符号。
3. 离线验证窗口首尾、跨页、跨扇区、非法地址拒绝及保护区不被擦写。
4. 实板操作前由 `flash-preflight` 确认探针、芯片、算法和测试地址；先备份明确测试区，经用户明确请求后执行擦除/写入/Verify。
5. 用应用总线读回并在断电重连后复验；如用于 LVGL 资源，再走真实资源加载路径验证。

Profile 通过、`.FLM` 编译成功或 IDE 显示下载完成都不能单独证明外部 Flash 数据正确。
脚本不构建 `.FLM`，不连接目标板，也不证明硬件擦写可靠。
