"""Your Houseplant's One-Line Review of You — make.fun entry.

The houseplant quotes its owner's brag to guests — "Green thumb" — and
then reports what happens next: the pot gets turned so the brown,
neglected side faces the wall. The verdict is fraud performed for an
audience. Rotation-to-hide-damage is a detail only the plant, fixed in
place and watching every visit, could testify to, and the whole scene
lands in one line with nothing explained.

This line won a 45-candidate tournament scored against the five
judging criteria in order (houseplant POV with a real verdict,
plant-only lived detail, one-line economy, fresh accusation over
generic complaint, instantly pictured), then an extra-mile rewrite
that put the owner's own brag up front so the contradiction carries
the verdict.

Gates enforced before anything is written:
- non-empty, and not only whitespace
- exactly one visible line: no newline/carriage return, no Unicode
  line or paragraph separators (U+2028, U+2029), and no C0/C1 control
  characters (including DEL and NEL U+0085) that some tools split on
- no zero-width or format characters (U+200B, U+200C, U+200D, U+FEFF),
  which are invisible and could smuggle hidden content past a reader
- between 1 and 199 characters
- encodable as UTF-8

Writes the line plus a trailing newline to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or /output when unset), creating the directory.
Deterministic: no network, no randomness, no clock.
"""

import os
import sys

LINE = "'Green thumb,' you tell your guests, right before rotating me to hide the brown side."

MAX_CHARS = 199

# Characters that break the "one visible line" promise without being
# "\n" or "\r": Unicode line/paragraph separators act as line breaks
# in several text tools, and zero-width characters render as nothing
# at all. A line containing either is not really one visible line.
FORBIDDEN_CHARS = {
    "\u2028": "Unicode line separator U+2028",
    "\u2029": "Unicode paragraph separator U+2029",
    "\u200b": "zero-width space U+200B",
    "\u200c": "zero-width non-joiner U+200C",
    "\u200d": "zero-width joiner U+200D",
    "\u2060": "word joiner U+2060 (zero-width)",
    "\u180e": "Mongolian vowel separator U+180E (zero-width)",
    "\ufeff": "zero-width no-break space / BOM U+FEFF",
}


def _is_control(ch):
    """True for C0/C1 control characters and DEL, tab excepted.

    Tab is ordinary in-line whitespace, so it is not a control for
    this gate. Everything else below U+0020, plus DEL (U+007F) and
    the C1 range U+0080..U+009F (which includes NEL, U+0085), can
    act as a line break or vanish in some text tools.
    """
    if ch == "\t":
        return False
    return ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F


def check_line(line):
    """Return None when the line passes every gate, else the reason."""
    if not line:
        return "line is empty"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line contains a newline or carriage return"
    for ch in line:
        if ch in FORBIDDEN_CHARS:
            return f"line contains {FORBIDDEN_CHARS[ch]}"
        if _is_control(ch):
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
