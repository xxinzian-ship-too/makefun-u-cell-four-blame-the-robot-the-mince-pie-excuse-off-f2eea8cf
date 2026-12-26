#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off (make.fun entry).

Emits the robot's one-line excuse to entry.txt inside the output
directory chosen by MAKEFUN_OUTPUT_DIR (default /output). The line is
checked against the competition cap before anything touches disk, the
write goes through a temporary sibling file so a crash cannot leave a
half-written entry, and the result is read back and compared.
"""
import os
import sys
from pathlib import Path

EXCUSE = (
    "I did not eat the last mince pie; I performed an emergency "
    "crumb-containment procedure, and Santa's reindeer have already "
    "accepted my apology."
)
CAP = 160


def validate(line: str) -> str | None:
    if not line.strip():
        return "entry line is blank"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line) > CAP:
        return f"entry is {len(line)} chars, cap is {CAP}"
    return None


def emit(line: str, folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry.txt.partial"
    staging.write_bytes((line + "\n").encode("utf-8"))
    staging.chmod(0o644)
    os.replace(staging, target)
    return target


def main() -> int:
    problem = validate(EXCUSE)
    if problem:
        print(f"gate: {problem}", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    written = emit(EXCUSE, folder)
    if written.read_text(encoding="utf-8") != EXCUSE + "\n":
        print("error: readback does not match entry", file=sys.stderr)
        return 1
    print(f"wrote {written} ({len(EXCUSE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
