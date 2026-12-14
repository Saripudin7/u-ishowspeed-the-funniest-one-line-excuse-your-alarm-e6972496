# SPDX-License-Identifier: MIT
"""Write one funny line: an alarm clock's excuse for not waking its owner."""
import os
from pathlib import Path

LINE = (
    "In my defense, at 7 you snoozed me six times, drained my batteries, "
    "then threw me under the bed \u2014 I didn't oversleep, I entered witness protection."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
