"""One Bowl, Five Minutes: Best High-Protein Snack (make.fun entry).

Writes the single plain-text recipe to /output/entry.txt
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader).
Gate: UTF-8 text, 1-180 characters. This entry is 165 characters:
a 42g-protein yogurt and cottage cheese bowl, five minutes, no cooking.
"""

import os
from pathlib import Path

ENTRY = (
    "42g Protein Crunch Bowl: stir 200g Greek yogurt with a scoop of whey; "
    "top with 100g cottage cheese, cucumber, chili crisp and crushed peanuts. "
    "5 minutes, no cooking."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
