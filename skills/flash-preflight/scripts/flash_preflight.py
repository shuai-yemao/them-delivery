#!/usr/bin/env python3
"""Validate the presence of firmware and explicit flash target parameters; never programs hardware."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifact", required=True, type=Path)
    parser.add_argument("--chip", required=True)
    parser.add_argument("--probe", required=True)
    parser.add_argument("--interface", required=True, choices=["SWD", "JTAG", "UART", "USB-DFU", "other"])
    parser.add_argument("--base-address", help="BIN 必填，例如 0x08000000")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    artifact = args.artifact.expanduser().resolve()
    errors = []
    if not artifact.is_file():
        errors.append("固件文件不存在")
        digest, size, kind = None, None, artifact.suffix.lower().lstrip(".")
    else:
        data = artifact.read_bytes()
        digest, size, kind = hashlib.sha256(data).hexdigest(), len(data), artifact.suffix.lower().lstrip(".")
    if kind == "bin" and not args.base_address:
        errors.append("BIN 格式必须明确提供 --base-address")
    result = {"status": "blocked" if errors else "parameters-present", "artifact": str(artifact),
              "artifact_kind": kind, "size_bytes": size, "sha256": digest, "chip": args.chip,
              "probe": args.probe, "interface": args.interface, "base_address": args.base_address,
              "errors": errors, "hardware_connected": False, "flash_performed": False}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          "\n".join([f"状态: {result['status']}", f"固件: {artifact}", f"SHA-256: {digest or '不可用'}",
                     f"目标: {args.chip} / {args.probe} / {args.interface}",
                     *(f"缺项: {error}" for error in errors), "未连接硬件，未执行烧录。"]))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
