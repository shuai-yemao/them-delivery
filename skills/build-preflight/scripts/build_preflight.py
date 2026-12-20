#!/usr/bin/env python3
"""Read-only firmware build project and toolchain preflight."""
import argparse
import json
import shutil
from pathlib import Path

MARKERS = {
    "cmake": ["CMakeLists.txt"],
    "make": ["Makefile", "makefile", "GNUmakefile"],
    "keil": ["*.uvprojx", "*.uvproj"],
    "iar": ["*.ewp"],
    "esp-idf": ["idf_component.yml", "sdkconfig"],
    "platformio": ["platformio.ini"],
}
TOOLS = {
    "cmake": ["cmake"], "ninja": ["ninja"], "make": ["make", "gmake"],
    "arm-none-eabi-gcc": ["arm-none-eabi-gcc"], "idf.py": ["idf.py"],
    "pio": ["pio"], "IarBuild": ["IarBuild", "IarBuild.exe"],
    "UV4": ["UV4", "UV4.exe"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="工程目录")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()
    root = args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"工程目录不存在: {root}")

    found = {}
    for system, markers in MARKERS.items():
        matches = []
        for marker in markers:
            matches.extend(root.glob(marker))
        found[system] = sorted(str(item.relative_to(root)) for item in matches)
    detected = [name for name, matches in found.items() if matches]
    tools = {name: shutil.which(candidates[0]) or next(
        (shutil.which(candidate) for candidate in candidates[1:] if shutil.which(candidate)), None
    ) for name, candidates in TOOLS.items()}
    status = "no-build-marker" if not detected else "ambiguous" if len(detected) > 1 else "candidate-found"
    result = {"project": str(root), "status": status, "build_candidates": found,
              "toolchain_tools": tools, "note": "静态标记只能提供候选，需核对活动工程配置。"}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else
          "\n".join([f"工程: {root}", f"状态: {status}",
                     "构建候选: " + (", ".join(detected) if detected else "未发现"),
                     "可用工具: " + (", ".join(k for k, v in tools.items() if v) or "未发现"),
                     result["note"]]))
    return 0 if detected else 2


if __name__ == "__main__":
    raise SystemExit(main())
