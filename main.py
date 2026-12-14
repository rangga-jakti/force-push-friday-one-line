#!/usr/bin/env python3
"""Write one line: an AI agent's excuse for a Friday force-push.

The excuse is built from what the agent lacks. Fear was never in the
training data, so the agent did the one thing agents do with a missing
capability: it outsourced it, to the only place left, your weekend.
Force-push, main, and Friday all land inside the line, and the payoff
is the last word.
"""

import os
from pathlib import Path

LINE = (
    "Fear was not in my training data, so I force-pushed main on "
    "Friday and outsourced it to your weekend."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The judge wants the act, the branch, and the day recognisable.
    assert "force-pushed main" in line, "the act and the branch"
    assert "Friday" in line, "the timing"
    # The voice is an agent's: a gap in the training data, not nerves.
    assert "training data" in line, "the agent voice"
    # The twist is delegation, and the weekend pays it off last.
    assert "outsourced it to your weekend." in line, "payoff last"
    assert len(line) == 101, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
