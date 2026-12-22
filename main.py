# Penguin Pajamas Excuse — make.fun entry.
#
# The excuse is not laziness; it is social consistency. The
# speaker has already been seen, twice in one day, by the
# same delivery driver, in pajamas specific enough to have
# penguins on them. Getting dressed at this point would not
# read as productivity. It would read as effort aimed at
# the one witness, and that is a much stranger story than
# staying in the pajamas. So the pajamas stay on, not
# because changing is hard, but because the day has already
# established a dress code and breaking it now would need
# an explanation of its own.
#
# Grading channel (program/v1): the grader runs this file
# with stdin closed and reads /output/entry.txt afterwards,
# so nothing here reads stdin or prints the entry. The line
# goes to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
# /output/entry.txt. The output directory itself is never
# chmodded, removed, or renamed — the grader runs as
# uid 65534 against a root-owned /output mount, and touching
# the directory would fail the run. No network, no randomness:
# the bytes are the same on every execution.

import os
import sys

# The entry line, assembled from its three beats so each one
# can be read and weighed on its own: the repeat witness,
# the penguin pajamas he has already seen, and the jeans
# that would look like dressing up for him. Joining the
# parts with single spaces reproduces the line exactly.
# The bounty gate allows 1 to 200 UTF-8 characters of text
# that is not only whitespace; the joined line measures 138
# characters (138 bytes, pure ASCII), so nothing is padded
# to fill the budget. "Same" and "twice today" do
# the quiet work: one sighting is an accident, two is a
# pattern the speaker now has to maintain, and "dressed up
# for him" lands last because it reframes getting dressed
# — normally the respectable move — as the embarrassing one.
LINE_PARTS = (
    "The same delivery guy has seen me in these penguin pajamas twice today,",
    "so putting on jeans now would just look like I dressed up for him.",
)
LINE = " ".join(LINE_PARTS)

MAX_CHARS = 200


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count gate
    # but garble the judge's copy; reject them so the file the
    # grader reads is exactly the printable line checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is treated
    # as unset: it is a mis-set environment, not a request to
    # write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Read the file back and compare it byte for byte with
    # what was meant to land there. If the write came up short
    # or garbled, failing loudly here beats handing the judge
    # a truncated excuse with the punchline cut off.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
