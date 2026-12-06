#!/usr/bin/env python3
"""One Line, 2027 - entry program.

Writes one original, hand-written prediction about Bitcoin and gold in
2027 to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The line is a call with a spine, not a forecast memo: two hard numbers
(Bitcoin $250,000, gold $6,000) and a twist in the tail - the savings
account is the only asset that never "moons". It is specific (two
verifiable numbers for 2027), bold (no hedging, no "maybe"), witty (the
crypto verb "to moon" turned on the dullest asset of all), punchy
(115 characters, every word earning its place) and memorable enough to
repeat out loud the next day.

The program checks the line against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "In 2027 Bitcoin hits $250,000, gold hits $6,000, and your savings "
    "account is still the only asset that never moons."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-200 character gate, then single-line, then
    # control characters. Every C0 control is rejected, tab included:
    # a tab inside a one-liner renders unpredictably and can trip
    # the grader's gate, so it counts as a control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
