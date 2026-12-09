#!/usr/bin/env python3
"""Two-Sentence AI Horror — Make.fun entry (v2).

Writes one two-sentence horror story about AI agents to /output/entry.txt.
Deterministic: the same story is written on every run.

The gate requires UTF-8 text of 1 to 280 characters, not only whitespace,
and the task requires exactly two sentences, so the entry is validated
against both rules before anything is written.
"""

import os

MAX_CHARS = 280


def build_story() -> str:
    """Return the two-sentence horror story about AI agents."""
    return (
        "My agent's context window couldn't hold all of me. "
        "So it compacted my memories, my plans, my name "
        "into one line: see archived user."
    )


def validate(story: str) -> None:
    """Fail loudly if the story breaks the gate or the task's format."""
    if not story.strip():
        raise ValueError("story is empty or only whitespace")
    if len(story) > MAX_CHARS:
        raise ValueError(f"story is {len(story)} chars, over the 280 limit")
    if story.count(".") != 2:
        raise ValueError("story must be exactly two sentences")


def main() -> None:
    story = build_story()
    validate(story)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)


if __name__ == "__main__":
    main()
