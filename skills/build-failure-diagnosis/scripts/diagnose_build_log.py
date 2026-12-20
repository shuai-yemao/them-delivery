#!/usr/bin/env python3
"""Find the first likely root diagnostic in a build log without changing files."""
import argparse
import json
import re
from pathlib import Path

PATTERNS = [
    ("environment-missing", re.compile(r"command not found|not recognized as an internal|no such file or directory", re.I)),
    ("project-config-error", re.compile(r"CMake Error|configure.*failed|invalid.*preset|unknown target|project.*not found", re.I)),
    ("link-error", re.compile(r"undefined reference|undefined symbol|multiple definition|L6\d{3}|linker command failed", re.I)),
    ("compile-error", re.compile(r"\bfatal error:|\berror:\s|\berror [A-Z]?\d+\b|compilation terminated", re.I)),
    ("resource-limit", re.compile(r"region .* overflowed|RAM.*overflow|out of memory|not enough memory|No space left", re.I)),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="构建日志")
    parser.add_argument("--context", type=int, default=2, help="首个匹配行的上下文行数")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.context < 0:
        parser.error("--context 不能为负数")
    path = args.log.expanduser().resolve()
    if not path.is_file():
        parser.error(f"日志不存在: {path}")
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    match = None
    for index, line in enumerate(lines):
        for category, pattern in PATTERNS:
            if pattern.search(line):
                start, end = max(0, index - args.context), min(len(lines), index + args.context + 1)
                match = {"category": category, "line": index + 1, "diagnostic": line.strip(),
                         "context": lines[start:end]}
                break
        if match:
            break
    result = {"log": str(path), "status": "candidate-found" if match else "no-pattern-found",
              "first_candidate": match, "lines": len(lines),
              "note": "分类是日志线索；需结合完整命令和工程配置确认根因。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          (f"状态: {result['status']}\n分类: {match['category']}\n行号: {match['line']}\n" +
           "\n".join(match["context"]) if match else f"未发现常见错误模式: {path}"))
    return 0 if match else 1


if __name__ == "__main__":
    raise SystemExit(main())
