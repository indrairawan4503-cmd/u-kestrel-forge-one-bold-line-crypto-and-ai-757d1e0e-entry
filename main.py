#!/usr/bin/env python3
"""One bold line: crypto and AI prediction for 2027 (variant B, adoption milestone).

Writes the prediction to /output/entry.txt first (the grader's required
location), then best-effort copies it next to this file. Stdlib only,
no network, fully deterministic.
"""

import os

# v8 (FINAL) — "the first $1 billion" turns a volume figure into a named
# first-time adoption milestone: the checkable claim is now *first*,
# not just *much*. Kept every other word from v7.
LINE = (
    "By December 2027, BlackRock's AI agents will buy, sell and rebalance "
    "the first $1 billion of tokenized Treasuries on-chain, and no human "
    "trader touches a single order."
)


def main() -> int:
    text = LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
