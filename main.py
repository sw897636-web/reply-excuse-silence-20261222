"""Write the one-line excuse entry for the make.fun bounty.

The program writes a single English sentence to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I drafted three replies, deleted every one for sounding "
    "too needy, and went with the neediest option of all: silence."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200 character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
