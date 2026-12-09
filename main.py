"""The Funniest Lazy One-Liner: writes the joke to entry.txt."""

import os
from pathlib import Path

ENTRY = "I bought a robot vacuum so I'd never sweep again. Now I follow it around supervising, and honestly I've never worked harder."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
