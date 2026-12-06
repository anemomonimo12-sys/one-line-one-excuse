"""One Line, One Excuse (u-gendhis-one-line-one-excuse-cf344000).

Writes a single funny sentence — an excuse for a game studio that delayed
its biggest game yet again — to /output/entry.txt.

Gate (checked by validate() before writing): UTF-8 text, 1-200 characters,
not only whitespace, exactly one sentence, nothing else.
"""

import os
import sys

LINE = (
    "We must delay the game again: the dragon we motion-captured has hired "
    "a lawyer \u2014 also a dragon \u2014 and is suing us for royalties, "
    "backdated to the first trailer."
)


def validate(text: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200 cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-terminating full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
