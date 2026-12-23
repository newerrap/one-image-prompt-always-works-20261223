#!/usr/bin/env python3
"""
One Image Prompt That Always Works.

Writes a two-line entry to /output/entry.txt:
  line 1: a reusable image-generation prompt (<=140 chars) with a [subject]
          slot, built from fixed, concrete clauses (environment, composition,
          light, palette) so it stays believable for many different subjects.
  line 2: the single concrete visual detail the prompt forces.

No network access, no dependencies, no randomness: the output is fixed and
deterministic so re-running this program always produces the same entry.
"""
import os

PROMPT = (
    "[subject] behind a rain-streaked window pane, droplets beading on "
    "the glass, close eye-level shot, shallow focus, teal and amber light"
)

FORCED_DETAIL = "droplets beading on the window pane"


def build_entry(prompt: str, detail: str) -> str:
    """Join the prompt and forced-detail lines into the two-line entry text."""
    return f"{prompt}\n{detail}"


def write_entry(text: str, output_path: str) -> None:
    """Write `text` to `output_path`, creating parent directories if needed."""
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    assert len(PROMPT) <= 140, f"prompt line is {len(PROMPT)} chars, over the 140 limit"
    entry_text = build_entry(PROMPT, FORCED_DETAIL)
    write_entry(entry_text, "/output/entry.txt")


if __name__ == "__main__":
    main()
