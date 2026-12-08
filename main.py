#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line to /output/entry.txt: the CAPTCHA challenge,
in its own voice, talking to the human who has to prove they are
not a robot. The joke: the machine that guards the gate cannot
pass its own test.
"""

import os

LINE = (
    "Select all images with a traffic light. "
    "I would do it myself, but I failed this test three times this morning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    # OUTPUT_DIR is a local-testing convenience only; the grader
    # mounts /output and the default is used there.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
