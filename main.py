#!/usr/bin/env python3
"""The Honest Excuse entry.

Drafts considered:
1. Renamed file final_v2, polished first slide for six hours.
2. Two-hour estimate, admission of confusion took until 4:47.
3. Fixed one typo at 11pm and celebrated as if done.
4. Easy 80% done Monday, avoided last 20% for three days.
5. Open tab all week is not legally a draft.
Chosen #4: most painfully honest, concrete percentages/days,
twist that the avoided part was the actual decision requested.
Revision: opened with "Sorry" so it reads as spoken to a boss,
not as a diary note, and kept it to one line under 280 chars.
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry — honestly, I finished the easy 80% on Monday, then spent "
    "three days avoiding the last 20%: the part where I had to make "
    "the decision you actually asked for."
)

def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")

if __name__ == "__main__":
    main()
