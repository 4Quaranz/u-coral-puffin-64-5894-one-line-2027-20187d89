#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes one line to /output/entry.txt: a single committed sentence that
predicts something about Bitcoin, gold or AI in 2027.

The call, built 6 Dec 2026:

* The prediction: by 2027 the first pension fund run by an AI will be
  trading the two oldest stores of value — Bitcoin and gold — and it
  will get the timing exactly wrong on both of them.
* Why it has a spine: it names a concrete actor (an AI-run pension
  fund), a concrete year, and a concrete, checkable outcome (buys the
  top, sells the bottom), instead of hedging with a price range.
* Why it is funny: the fund's excuse is the same one every model
  gives when it fails — the training data made it do it. The joke
  lands because the machine blames its homework, like everyone else.
* Why it is repeatable: in December 2027 anyone can look at what the
  first AI-run funds actually did with Bitcoin and gold and say
  whether the line was right.

Gate rules (from the bounty brief): one sentence, at most 200
characters. This program validates the line before writing it and
refuses to write one that fails the gate. The program is
deterministic: no network, no clock, no randomness — the same line
on every run.
"""

import os
import sys

# The one line. 129 characters, plain ASCII, single sentence, one line.
ENTRY = (
    "In 2027, the first AI-run pension fund will buy Bitcoin at the "
    "top, sell gold at the bottom, and blame both on its training data."
)

MAX_CHARS = 200

# The entry is one fixed sentence; a dropped or added word would change
# the call, so the word count is part of the gate, not just the length.
EXPECTED_WORDS = 25


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append(
            "over %d characters (%d)" % (MAX_CHARS, len(text))
        )
    if len(text.split()) != EXPECTED_WORDS:
        failures.append(
            "word count %d does not match expected %d"
            % (len(text.split()), EXPECTED_WORDS)
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    if "2027" not in text:
        failures.append("the call must name the year 2027")
    if not any(word in text for word in ("Bitcoin", "gold", "AI")):
        failures.append("the call must predict Bitcoin, gold or AI")
    return failures


def main():
    failures = validate(ENTRY)
    if failures:
        for failure in failures:
            print("invalid entry: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    print(ENTRY)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(ENTRY.split()), len(ENTRY))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
