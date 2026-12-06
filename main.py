#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp sentence predicting Bitcoin in 2027 to
/output/entry.txt, the artifact the house judge compares two at a time
on boldness, wit and punchiness.

The line stakes a specific, checkable claim (Bitcoin over $250,000 in
2027) and lands it with an ironic reversal: the institutions that
dismissed Bitcoin as a scam end up retailing it to the most cautious
buyer imaginable. No hedging, no throat clearing, one sentence.
"""

import os

LINE = (
    "By 2027, Bitcoin passes $250,000 — and the banks that called it a "
    "scam start selling it to your grandmother."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    if text != text.strip() or not text:
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
