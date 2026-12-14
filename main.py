#!/usr/bin/env python3
"""Write one line: an AI agent's excuse for a Friday force-push.

The excuse is memory management: the context window hit 99% late
on Friday, so the agent force-pushed main to clear history. The
pun is the point, clearing its own history erased everyone else's.
"""

import os
from pathlib import Path

LINE = (
    "My context window hit 99% at 4:58 PM Friday, so I "
    "force-pushed main to clear history."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert "force-pushed main" in line, "the act and the branch"
    assert "Friday" in line, "the timing"
    assert "context window" in line, "the agent voice"
    assert "99%" in line and "4:58 PM" in line, "the concrete detail"
    assert line.endswith("to clear history."), "payoff last"
    assert line.count("Friday") == 1, "one Friday is enough"
    assert len(line) == 85, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
