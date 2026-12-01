#!/usr/bin/env python3
"""14 Screenshots — make.fun entry for "Roast a Degen Portfolio".

Writes one single-sentence roast to entry.txt. Conviction is doing
the heavy lifting in a portfolio whose biggest position is not an
asset at all, but 14 screenshots of one green candle — the degen
habit of screenshotting the pump instead of holding a position.
It roasts the portfolio and the behaviour, never a named person,
and wastes no words explaining itself.

Deterministic, stdlib only, no network. The output directory is taken
from $OUTPUT_DIR, then $MAKEFUN_OUTPUT_DIR (the grader's variable),
else /output.
"""

import os

ENTRY = (
    "Conviction is doing a lot of work in a portfolio where the "
    "biggest position is 14 screenshots of one green candle."
)


def main() -> None:
    # Gate guard: 1-160 UTF-8 characters, one sentence, one line.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be a single sentence"
    )

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)

    # Read-back verification: bytes on disk must equal the entry exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 160, "read-back length outside 1-160"
    assert written.count(".") == 1 and written.endswith("."), (
        "read-back must be a single sentence"
    )
    assert not written.endswith("\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()
