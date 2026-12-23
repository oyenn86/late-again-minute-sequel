"""Late Again: write one funny excuse for being late.

Draft idea: blame the morning routine, keep it to a single line,
and stay well under the 160-character limit.
"""

import os
from pathlib import Path

# Final line: "won in sudden death" lands the joke in fewer words
# and keeps the whole excuse comfortably under 160 characters.
EXCUSE = "Sorry I'm late - I left on time, but my house keys played hide-and-seek and won in sudden death."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
