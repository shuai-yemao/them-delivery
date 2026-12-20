#!/usr/bin/env python3
"""Static geometry and safety validation for an external flash profile."""
import argparse
import json
from pathlib import Path


def validate(profile):
    errors = []
    flash = profile.get("flash", {})
    keil = profile.get("keil_window", {})
    physical = profile.get("physical_window", {})
    safety = profile.get("safety", {})
    positive = [("flash.physical_size", flash.get("physical_size")),
                ("flash.sector_size", flash.get("sector_size")), ("flash.page_size", flash.get("page_size")),
                ("keil_window.base", keil.get("base")), ("keil_window.size", keil.get("size")),
                ("physical_window.offset", physical.get("offset")), ("physical_window.size", physical.get("size"))]
    for name, value in positive:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            errors.append(f"{name} must be a positive integer")
    if not errors:
        if keil["size"] != physical["size"]:
            errors.append("Keil and physical window sizes must match")
        if physical["offset"] + physical["size"] > flash["physical_size"]:
            errors.append("physical window exceeds flash capacity")
        sector = flash["sector_size"]
        if physical["offset"] % sector or physical["size"] % sector:
            errors.append("physical window must be sector aligned")
    if safety.get("erase_chip") is not False:
        errors.append("erase_chip must be false for a partitioned algorithm")
    if safety.get("reject_outside_window") is not True:
        errors.append("reject_outside_window must be true")
    if not profile.get("id"):
        errors.append("id is required")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    path = args.profile.expanduser().resolve()
    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"无法读取 Profile: {exc}")
    errors = validate(profile)
    result = {"profile": str(path), "id": profile.get("id"), "status": "valid" if not errors else "invalid",
              "errors": errors, "hardware_tested": False}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          (f"Profile valid: {path}" if not errors else "\n".join(f"- {error}" for error in errors)))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
