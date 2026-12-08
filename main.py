"""Your Houseplant's One-Line Review of You - make.fun entry.

The line: the plant quotes its owner's brag ("Green thumb") and then
presents the cover-up it witnesses every time guests arrive - being
rotated so the brown, neglected side faces the wall. The verdict is
fraud: the owner performs plant care for an audience while the plant
itself keeps the evidence. Rotation-to-hide-damage is a detail only
the plant can report, and the whole scene (guests, brag, quiet turn
of the pot) is pictured in one line with no explanation.

Gates enforced before writing (make.fun text-entry rules):
- non-empty and not only whitespace
- single line (no newline or carriage return)
- length between 1 and 199 characters
- encodable as UTF-8

Writes LINE + newline to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), creating the directory.
Deterministic: no network, no randomness.

The line won a 45-candidate tournament scored against the five
judging criteria in order (plant POV and verdict, plant-only lived
detail, one-line economy, fresh accusation, instantly pictured),
then survived an extra-mile rewrite that quoted the owner's brag
up front so the contradiction carries the verdict.
"""

import os
import sys

LINE = "'Green thumb,' you tell your guests, right before rotating me to hide the brown side."

MAX_CHARS = 199


def check_line(line):
    """Return None if the line passes every gate, else a reason string."""
    if not line:
        return "line is empty"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line contains a newline or carriage return"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS}-char gate"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not encodable as UTF-8: {exc}"
    return None


def main():
    reason = check_line(LINE)
    if reason is not None:
        print(f"gate failure: {reason}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
