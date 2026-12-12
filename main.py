"""Entry program for the Phone Dies at 1% one-line joke contest.

The whole job is deliberately tiny: place one prepared joke line where the
grader expects to find it, at /output/entry.txt, and do nothing else.
No network, no inputs, no randomness -- the same bytes on every run.
"""

from pathlib import Path

# The single line this entry submits. It stays well inside the gate
# (UTF-8 text, 1 to 140 characters, not only white space).
JOKE = (
    "At 1% I typed my goodbye text one letter per second, like I was "
    "defusing a bomb while autocorrect held the wire cutters."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the joke line to the output file, creating its folder first."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
