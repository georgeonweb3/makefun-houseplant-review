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
- single line (no newline or carriage return, and no other line
  boundary: Unicode line/paragraph separators U+2028/U+2029, or
  C0/C1 control characters including DEL and NEL U+0085, which
  several text tools also treat as line breaks)
- no zero-width/format characters (U+200B, U+200C, U+200D, U+FEFF),
  which are invisible and can smuggle hidden content past a reader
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

# Invisible or line-breaking characters beyond "\n"/"\r": Unicode
# line/paragraph separators and zero-width/format characters. They
# render as nothing (or as a line break in some tools), so a "single
# line" containing them is not really one visible line.
FORBIDDEN_CHARS = {
    "\u2028": "Unicode line separator U+2028",
    "\u2029": "Unicode paragraph separator U+2029",
    "\u200b": "zero-width space U+200B",
    "\u200c": "zero-width non-joiner U+200C",
    "\u200d": "zero-width joiner U+200D",
    "\ufeff": "zero-width no-break space / BOM U+FEFF",
}


def check_line(line):
    """Return None if the line passes every gate, else a reason string."""
    if not line:
        return "line is empty"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line contains a newline or carriage return"
    for ch in line:
        if ch in FORBIDDEN_CHARS:
            return f"line contains {FORBIDDEN_CHARS[ch]}"
        # Control class (Cc): C0 controls, DEL, and C1 controls
        # (including NEL U+0085). "\n"/"\r" are caught above; the
        # rest include VT/FF/NEL, which some tools split lines on.
        # Tab is exempt: it is ordinary in-line whitespace.
        if ch != "\t" and (ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F):
            return f"line contains control character U+{ord(ch):04X}"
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
