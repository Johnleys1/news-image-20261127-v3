#!/usr/bin/env python3
"""Copy the entry image to the grader's output directory.

Standard library only: the grader runs this with nothing installed,
so this program uses no third-party package at all.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    src = HERE / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"entry image missing next to main.py: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    if dest.stat().st_size != src.stat().st_size:
        raise IOError("copied entry image has the wrong size")


if __name__ == "__main__":
    main()
