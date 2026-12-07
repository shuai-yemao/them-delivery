#!/usr/bin/env python3
"""Suggest a diagnostic path from symptom keywords; does not operate hardware."""
import argparse
import json
import re

RULES = [
    ("runtime-log-integrity", re.compile(r"偶发|间歇|长稳|丢包|溢出|时序|断点.*不复现|intermittent|timing|overflow", re.I)),
    ("debug-evidence-diagnosis", re.compile(r"HardFault|fault|崩溃|死锁|栈溢出|调用栈|backtrace|core dump", re.I)),
    ("them-project-management:embedded-coding-standard", re.compile(r"必要注释|注释规范|Doxygen|公开 API 文档|格式检查|clang-format|editorconfig", re.I)),
    ("them-verification:static-analysis", re.compile(r"静态分析|cppcheck|clang-tidy|MISRA|GCC analyzer", re.I)),
    ("them-verification:embedded-bug-hunter", re.compile(r"代码审查|缺陷审查|设计风险|隐藏缺陷|bug hunt", re.I)),
    ("them-verification:memory-analysis", re.compile(r"RAM|ROM|Flash.*占用|map 文件|内存分析", re.I)),
    ("them-verification:embedded-unit-test-generator", re.compile(r"单元测试|fake|mock|主机测试|模块测试", re.I)),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symptom", required=True)
    parser.add_argument("--frequency", choices=["unknown", "intermittent", "continuous"], default="unknown")
    parser.add_argument("--reproducible", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    routes = [name for name, pattern in RULES if pattern.search(args.symptom)]
    if args.frequency == "intermittent" and "runtime-log-integrity" not in routes:
        routes.insert(0, "runtime-log-integrity")
    if args.reproducible and not routes:
        routes = ["对应 debug-* Skill（先确认芯片、探针和符号文件）"]
    if not routes:
        routes = ["需补充症状、复现频率和日志；可从 debug-triage 的低风险证据采集开始"]
    result = {"symptom": args.symptom, "frequency": args.frequency, "reproducible": args.reproducible,
              "candidate_routes": routes, "hardware_action": False,
              "note": "关键词仅给出候选路径，需结合工程证据确认。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          "候选路径:\n- " + "\n- ".join(routes) + "\n" + result["note"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
