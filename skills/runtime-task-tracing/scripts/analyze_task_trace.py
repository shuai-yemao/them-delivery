#!/usr/bin/env python3
"""Summarize a CSV event trace with timestamp,event[,task] columns."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    path = args.trace.expanduser().resolve()
    if not path.is_file():
        parser.error(f"追踪文件不存在: {path}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not {"timestamp", "event"}.issubset(set(reader.fieldnames or [])):
            parser.error("CSV 必须包含 timestamp,event 列，可选 task 列")
        rows, errors = [], []
        for line, row in enumerate(reader, start=2):
            try:
                timestamp = float(row["timestamp"])
            except (TypeError, ValueError):
                errors.append({"line": line, "error": "timestamp is not numeric"})
                continue
            rows.append({"line": line, "timestamp": timestamp,
                         "event": (row.get("event") or "").strip(),
                         "task": (row.get("task") or "").strip()})
    regressions = [rows[i]["line"] for i in range(1, len(rows))
                   if rows[i]["timestamp"] < rows[i - 1]["timestamp"]]
    event_counts = Counter(row["event"] for row in rows)
    run_durations = defaultdict(float)
    for current, following in zip(rows, rows[1:]):
        if current["event"].lower() in {"switch", "task_switch", "taskswitch"} and current["task"]:
            run_durations[current["task"]] += max(0.0, following["timestamp"] - current["timestamp"])
    result = {"trace": str(path), "event_count": len(rows), "parse_errors": errors,
              "timestamp_regression_lines": regressions, "event_counts": dict(event_counts),
              "task_switch_intervals_seconds": dict(run_durations),
              "note": "切换后的下一事件时间仅是区间上界线索；需确认源格式中的事件语义和时间基准。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          f"事件数: {len(rows)}；解析错误: {len(errors)}；时间戳回退: {len(regressions)}\n" +
          "事件统计: " + (", ".join(f"{k}={v}" for k, v in event_counts.items()) or "无") + "\n" + result["note"])
    return 1 if errors or regressions else 0


if __name__ == "__main__":
    raise SystemExit(main())
