"""Entry for "Restart Required to Update: The Honest One-Line Popup".

Writes one brutally honest popup line (<= 199 characters, a single line of
plain text) to /output/entry.txt -- or to $MAKEFUN_OUTPUT_DIR/entry.txt when
the grader sets it, since the sandbox is read-only next to the repo.

The line: the update popup arrives at the worst possible moment, mid-work,
with 40 unsaved tabs open, and pretends the update matters more than all of
it. That is the joke, and the sting.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the report "
    "due in an hour, and the genius idea you never wrote down will all be "
    "gone \u2014 but this update simply cannot wait."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
