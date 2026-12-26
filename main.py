#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Falling Asleep in a Meeting"
($2, https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220), by @piratedyan-02.
At most 160 characters. The text is fixed and deterministic:
same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry — I wasn't asleep, I was buffering the synergy until it made sense, and my eyes closed out of respect for the loading time."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
