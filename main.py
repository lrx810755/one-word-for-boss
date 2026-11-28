"""make.fun entry: One Word for the Boss.

Writes one word, 13 characters, to entry.txt.
"""

import os
from pathlib import Path

# One word, 13 characters, within the 30 character limit.
# Entry verified locally: entry.txt is exactly 13 bytes, no trailing newline.
# Written with no trailing newline; deterministic, no network.
LINE = "Meetingaholic"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
