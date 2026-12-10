#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — entry for make.fun.

Writes one horror story for developers in a single sentence: a deploy that
passes every test, a dashboard that stays green all weekend, and the Monday
discovery that the monitoring died on Friday and production had been dead
since Saturday. The green dashboard — the symbol of safety — is the proof of
blindness: it stayed green because the monitoring was dead, not because
production was healthy. One sentence, 173 characters, no abbreviations with
periods, so the text reads as exactly one sentence. No trailing newline.
Deterministic, stdlib-only, no network. Verified by two runs to byte-identical
output (sha256 a4d55dd0f53b87012c1469ab233c89bde5efea3786d6569a71ee5e9071573f7f).
"""

import os

LINE = "The deploy passed every test, the dashboard stayed green all weekend, and on Monday we learned the monitoring had died on Friday and production had been dead since Saturday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
