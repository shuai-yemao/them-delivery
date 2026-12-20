---
name: flash-preflight
description: 在固件烧录前核对目标芯片、固件格式、探针、接口、供电和写入参数，并判断是否具备安全执行条件时使用。
---

# 烧录前检查

## 适用场景
- 烧录前核对目标、固件、探针连接和擦写范围，或检查配置是否完整。

## 必要输入
- 工程/固件路径；芯片、探针、接口、地址和复位方式可由用户提供或从明确配置读取。

## 自动探测
- 识别 HEX、ELF、BIN 等产物格式、文件大小和哈希；查找探针、芯片、接口速度、地址偏移、擦除和复位配置。
- 自动探测值只作为证据，不等同于用户对硬件参数的确认。
- 按 [`references/usage.md`](references/usage.md) 使用 [`scripts/flash_preflight.py`](scripts/flash_preflight.py) 检查必需参数和固件哈希；脚本不会操作硬件。

## 执行步骤
1. 确认目标芯片/板卡证据、固件路径/格式/哈希及构建来源。
2. 核对探针、物理接口、速度、端口、供电和连接方式。
3. 检查 BIN 地址、分区/bootloader 边界、擦除范围和复位行为。
4. 对 mass erase、option bytes、熔丝及安全配置等高影响操作，要求用户明确提出并核对工程依据。
5. 参数完整且用户已请求执行后交给对应 `flash-*`；否则仅报告缺项，不连接或写入硬件。

## 失败分流
- 关键参数缺失：`ambiguous-context`；产物无效或地址缺失：`artifact-missing`；探针未发现：`connection-failure`。

## 平台说明
- Windows 串口名、厂商工具路径与 Linux/macOS 设备节点需按宿主机核实。

## 输出约定
- 报告目标、产物哈希、探针/接口、地址/擦除/复位配置、缺项及状态。预检通过不代表已烧录或目标运行正常。

## 交接关系
- 具体操作交给 `flash-idf`、`flash-jlink`、`flash-keil`、`flash-openocd` 或 `flash-platformio`；批量任务交给 `flash-batch`，算法任务交给 `flash-algorithm`。
