#!/usr/bin/env python3
"""Write the one-line oversleeping excuse entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I dreamed I got up, showered and commuted, "
    "so my brain clocked it as a full shift."
)
MAX_CHARS = 120


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 0 < len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, max {MAX_CHARS}"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE
    assert len(written) <= MAX_CHARS
    print(f"Wrote {len(LINE)}-char entry to {target}: {LINE}")


if __name__ == "__main__":
    main()
