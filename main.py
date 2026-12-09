#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — one human sentence.

The program keeps a single sentence that proves its writer is human,
runs it through every rule of the contest gate (1-250 characters, one
line, one sentence, no double spaces, at most 25 words), prints it,
and saves it to /output/entry.txt so the judge reads exactly that
text and nothing else. The sentence check ignores the dots inside
"a.m." / "p.m.", so a time like 2 a.m. still counts as one sentence.
"""

from pathlib import Path
import sys

PROOF = "I burned instant noodles at 2 a.m., cried a little, then ate them anyway standing over the sink like a raccoon."

DEFAULT_OUTPUT = "/output/entry.txt"


def sentence_periods(text):
    """Count sentence-ending periods, ignoring the dots inside a.m./p.m."""
    scrubbed = text.replace("a.m.", "").replace("p.m.", "")
    return scrubbed.count(".")


def problems(text):
    """Return a list of every gate rule the text breaks (empty means valid)."""
    rules = [
        (1 <= len(text) <= 250, "proof is %d characters; the gate allows 1-250" % len(text)),
        ("\n" not in text and "\r" not in text, "proof must fit on one line"),
        (sentence_periods(text) == 1, "proof must be a single sentence with one period"),
        (text.endswith("."), "proof must end with a period"),
        ("  " not in text, "proof must not contain a double space"),
        (text == text.strip(), "proof must not start or end with whitespace"),
        (len(text.split()) <= 25, "proof is %d words; the gate allows at most 25" % len(text.split())),
        (all(ch.isprintable() for ch in text), "proof must contain only printable characters"),
    ]
    return [message for passed, message in rules if not passed]


def main(argv):
    faults = problems(PROOF)
    if faults:
        for fault in faults:
            print("invalid proof: " + fault, file=sys.stderr)
        return 1
    destination = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(PROOF.encode("utf-8"))
    destination.chmod(0o644)
    print(PROOF)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
