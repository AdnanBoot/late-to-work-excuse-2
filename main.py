#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single one-line excuse (at most 160 characters) to
/output/entry.txt, as the competition harness requires.
Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my smart speaker heard 'wake me at seven' "
    "as 'wake me at eleven', then played a speech about seizing "
    "the day while I was still in bed."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {len(EXCUSE)} chars to {target}")


if __name__ == "__main__":
    main()
