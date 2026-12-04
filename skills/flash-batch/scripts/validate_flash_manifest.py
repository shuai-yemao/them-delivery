#!/usr/bin/env python3
"""Validate a CSV flash queue and emit a per-device plan; never accesses probes."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

REQUIRED = {"device_id", "artifact", "chip", "probe", "interface"}


def digest_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    manifest = args.manifest.expanduser().resolve()
    if not manifest.is_file():
        parser.error(f"CSV 清单不存在: {manifest}")
    with manifest.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        fields = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED - fields)
        if missing_columns:
            parser.error("缺少必需列: " + ", ".join(missing_columns))
        rows = list(reader)

    seen, jobs = set(), []
    for line, row in enumerate(rows, start=2):
        device_id = (row.get("device_id") or "").strip()
        problems = []
        if not device_id:
            problems.append("device_id 为空")
        elif device_id in seen:
            problems.append("device_id 重复")
        seen.add(device_id)
        for field in ("chip", "probe", "interface", "artifact"):
            if not (row.get(field) or "").strip():
                problems.append(f"{field} 为空")
        artifact = Path(row.get("artifact", "").strip())
        if not artifact.is_absolute():
            artifact = manifest.parent / artifact
        artifact = artifact.resolve()
        sha256 = digest_file(artifact) if artifact.is_file() else None
        if sha256 is None:
            problems.append("固件文件不存在")
        expected = (row.get("expected_sha256") or "").strip().lower()
        if expected and sha256 and expected != sha256:
            problems.append("SHA-256 与清单不匹配")
        jobs.append({"line": line, "device_id": device_id, "chip": row.get("chip", "").strip(),
                     "probe": row.get("probe", "").strip(), "interface": row.get("interface", "").strip(),
                     "artifact": str(artifact), "sha256": sha256,
                     "base_address": (row.get("base_address") or "").strip(), "problems": problems,
                     "ready_for_manual_preflight": not problems, "flash_performed": False})

    ready = sum(job["ready_for_manual_preflight"] for job in jobs)
    result = {"manifest": str(manifest), "status": "valid" if ready == len(jobs) and jobs else "has-errors",
              "device_count": len(jobs), "ready_count": ready, "blocked_count": len(jobs) - ready, "jobs": jobs,
              "note": "这是预检清单，不执行烧录；每台设备仍须完成 flash-preflight 并获明确执行请求。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          "\n".join([f"设备数: {len(jobs)}，可进入人工预检: {ready}，阻塞: {len(jobs) - ready}"] +
                     [f"{j['device_id'] or '(空 ID)'}: {'就绪' if j['ready_for_manual_preflight'] else '; '.join(j['problems'])}"
                      for j in jobs] + [result["note"]]))
    return 0 if result["status"] == "valid" else 1


if __name__ == "__main__":
    raise SystemExit(main())
