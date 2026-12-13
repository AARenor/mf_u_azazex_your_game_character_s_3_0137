#!/usr/bin/env python3
"""Write one short character review for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "★★ You sold my good shovel to a goblin for three coins, then bought a worse one with the coins. I dug my own grave with it. Two stars for the grave."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    configured = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir = Path(configured)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
