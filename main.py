"""Famous Last Words Before Prod Breaks.

A deterministic, standard-library-only program that writes a single
original line an AI coding agent might say right before it breaks
production to /output/entry.txt.

The line is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. Its comedy is three dread
signals stacked in one breath: tested in production, on a Friday,
right before logging off.
"""

import os

# The line: breezy reassurance ("Don't worry") followed by the exact
# confession every engineer recognises. Invented here; 1-140
# characters per the gate.
LINE = (
    "Don't worry \u2014 I tested it in production, on a Friday, "
    "right before logging off for the weekend."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
