#!/usr/bin/env python3
"""Check text logs for timestamp regressions, sequence gaps and explicit loss markers."""
import argparse
import json
import re
from datetime import datetime
from pathlib import Path

TIMESTAMP = re.compile(r"(?P<ts>\d{4}-\d{2}-\d{2}[T ][0-9:.]+(?:Z|[+-]\d{2}:?\d{2})?)")
SEQUENCE = re.compile(r"\bseq(?:uence)?\s*[=: ]\s*(\d+)\b", re.I)
LOSS = re.compile(r"\b(overflow|overrun|dropped|drop_count|lost messages?)\b", re.I)


def parse_time(raw):
    try:
        return datetime.fromisoformat(raw.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    path = args.log.expanduser().resolve()
    if not path.is_file():
        parser.error(f"日志不存在: {path}")
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    timestamps, sequences, loss_lines = [], [], []
    for number, line in enumerate(lines, 1):
        time_match = TIMESTAMP.search(line)
        if time_match:
            parsed = parse_time(time_match.group("ts"))
            if parsed is not None:
                timestamps.append((number, parsed))
        seq_match = SEQUENCE.search(line)
        if seq_match:
            sequences.append((number, int(seq_match.group(1))))
        if LOSS.search(line):
            loss_lines.append(number)
    regressions = [timestamps[i][0] for i in range(1, len(timestamps))
                   if timestamps[i][1] < timestamps[i - 1][1]]
    gaps = []
    for (_, previous), (line, current) in zip(sequences, sequences[1:]):
        if current > previous + 1:
            gaps.append({"line": line, "missing_count": current - previous - 1,
                         "from": previous, "to": current})
    result = {"log": str(path), "line_count": len(lines), "timestamp_count": len(timestamps),
              "timestamp_regression_lines": regressions, "sequence_count": len(sequences),
              "sequence_gaps": gaps, "explicit_loss_marker_lines": loss_lines,
              "completeness": "issues-detected" if regressions or gaps or loss_lines else "unknown-or-no-markers",
              "note": "没有检测到标记不代表日志完整；需检查采集器计数器和目标缓冲配置。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          f"时间戳 {len(timestamps)} 条，回退 {len(regressions)} 处；序号 {len(sequences)} 条，缺口 {len(gaps)} 处；显式丢失标记 {len(loss_lines)} 处。\n"
          f"完整性状态: {result['completeness']}\n{result['note']}")
    return 1 if regressions or gaps or loss_lines else 0


if __name__ == "__main__":
    raise SystemExit(main())
