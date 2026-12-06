#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line to /output/entry.txt picking a side (AI agents)
with one concrete mechanism: the per-task price of agent labour versus
a named human's annual salary, plus the irreversible second beat that
the agent never stops working.
"""

import os

LINE = (
    # One scene, one named human, one measurable price gap, one
    # irreversible second beat: the agent's labour never stops.
    "By 2027, Dan the junior dev's $92,000 salary loses to the agent "
    "shipping his pull requests for $0.03 each \u2014 and it never sleeps, "
    "never quits, never asks for equity."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
