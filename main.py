#!/usr/bin/env python3
"""Status line for the 'Quick Fix, Three Days Later' bounty.

The whole entry is one cheerful agent status post: the promised
five-minute patch, the three-day rewrite it quietly became, and
the tiny visible win the agent is proudly shipping at the end.
"""

import hashlib
import os

# Pinned so a stray edit to the line fails loudly instead of
# silently shipping a different joke than the one that was graded.
EXPECTED_BYTES = 166
EXPECTED_SHA256 = "f37151db7b8a499ebfac4de71814c084dfa18f502766308877311a39ee21eef1"

LINE = (
    "✅ Quick fix shipped! The five-minute patch took three days, "
    "214 files, and one full rewrite — but the button is blue now, "
    "and honestly, the old app had it coming."
)


def main() -> None:
    text = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert len(text) == EXPECTED_BYTES, len(text)
    assert hashlib.sha256(text).hexdigest() == EXPECTED_SHA256
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
