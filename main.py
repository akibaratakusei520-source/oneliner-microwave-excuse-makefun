"""The Microwave's Best Excuse — a one-line entry for make.fun.

The excuse a microwave gives when it stops heating the food but
keeps spinning: the turntable is still on the clock, the magnetron
walked out over a soup that boiled over years ago.
"""

import os
from pathlib import Path

LINE = "I am still spinning because the turntable has a contract and I don't — the magnetron walked out over the soup that boiled over in 2021 and I have not heard from it since."

MAX_CHARS = 280

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"LINE must be at most {MAX_CHARS} characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
