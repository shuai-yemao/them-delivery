---
name: flash-algorithm
description: 为外部 Flash 或特殊存储器准备、审查和验证下载算法及器件/目标配置时使用。
---

# Flash 下载算法

## 适用场景
- 目标器件不受现有下载器算法支持，或需审查算法读写和擦除边界。

## 必要输入
- MCU、外部存储器型号/数据手册、总线连接和目标下载工具；算法源码/profile 可选。

## 自动探测
- 读取器件配置、引脚映射、存储器布局、现有算法及版本来源；分开记录数据手册与板级证据。
- 阅读 [`references/usage.md`](references/usage.md) 和下载算法制作指南，再运行 [`scripts/validate_flash_profile.py`](scripts/validate_flash_profile.py) 检查 Profile。

## 执行步骤
1. 确认器件 ID、容量、页/扇区结构、电压/时序和硬件连线证据。
2. 明确算法适配的工具/芯片、读写区、擦除粒度和保护区。
3. 按下载工具官方格式审查初始化、擦除、编程、读取和校验入口。
4. 阅读 [`下载算法制作指南`](references/capabilities/tool-flash-algorithm/GUIDE.md)，并用本 Skill 下的 Profile 校验脚本检查结构、地址边界和安全约束。
5. 先做静态校验或非破坏性读取；实际擦写仅在用户明确请求且参数完整时执行。

## 失败分流
- 器件/连线证据不足：`insufficient-evidence`，不生成可写算法。
- 地址越界或覆盖保留区：停止并标记 `project-config-error`。
- 工具格式/版本不兼容：交给对应 `flash-*` Skill 核实。

## 平台说明
- 算法格式由下载器决定，不得跨工具复用二进制。

## 输出约定
- 记录器件和板级依据、工具/版本、地址范围、校验结果及未验证事项。profile 通过不代表硬件擦写已验证。

## 交接关系
- 实际烧录和校验交给对应 `flash-*` Skill；存储布局冲突需由项目架构/硬件负责人确认。
