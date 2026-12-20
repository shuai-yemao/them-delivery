#!/usr/bin/env python3
"""Inventory debug evidence files and compute hashes; performs no target decoding."""
import argparse
import hashlib
import json
from pathlib import Path


def inspect(label, value):
    if not value:
        return {"kind": label, "status": "not-provided"}
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        return {"kind": label, "path": str(path), "status": "missing"}
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return {"kind": label, "path": str(path), "status": "available", "size_bytes": path.stat().st_size,
            "sha256": digest.hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("elf", "map", "registers", "log", "trace"):
        parser.add_argument(f"--{name}", help=f"{name} 证据文件")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    evidence = [inspect(name, getattr(args, name)) for name in ("elf", "map", "registers", "log", "trace")]
    result = {"evidence": evidence,
              "available_count": sum(item["status"] == "available" for item in evidence),
              "missing_count": sum(item["status"] == "missing" for item in evidence),
              "note": "文件存在和哈希不证明 ELF 与运行固件匹配；需根据构建来源/版本核对。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          "\n".join(f"{item['kind']}: {item['status']}" +
                     (f" | {item.get('path')} | sha256={item.get('sha256')}" if item.get("path") else "")
                     for item in evidence) + "\n" + result["note"])
    return 1 if result["missing_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
