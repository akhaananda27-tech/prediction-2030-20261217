#!/usr/bin/env python3
"""Print the 2030 prediction and write it for the make.fun judge."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "prediction.txt").read_text(encoding="utf-8").strip()
    if not line or "\n" in line or len(line) > 160:
        raise ValueError("prediction must be one non-empty line of at most 160 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")

    print(line)


if __name__ == "__main__":
    main()
