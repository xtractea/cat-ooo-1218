#!/usr/bin/env python3
"""A cat's out-of-office auto-reply, assembled from paw-approved parts."""
import os
from pathlib import Path

# SPDX-License-Identifier: MIT

OPENING = "Out of office:"
ABSENCE = "my human is on vacation,"
POLICY = "so all urgent emails will be sat on"
PERCH = "from the warm spot on the keyboard"
CLOSING = "until further notice."


def compose() -> str:
    parts = [OPENING, ABSENCE, POLICY, PERCH, CLOSING]
    sentence = " ".join(parts)
    assert 1 <= len(sentence) <= 200, len(sentence)
    return sentence


def main() -> None:
    text = compose()
    default = Path("/output/entry.txt")
    fallback_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if default.parent.exists():
        target = default
    elif fallback_dir:
        target = Path(fallback_dir) / "entry.txt"
    else:
        target = Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
