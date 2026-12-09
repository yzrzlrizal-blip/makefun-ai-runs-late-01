#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt for make.fun's
judged-artifact competition. Pure standard library and deterministic:
the same line on every run, no network, no clock, no randomness.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck in a loop apologizing to a chatbot that was apologizing to me."


def output_dir() -> str:
    """Directory the grader mounts for the entry artifact."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    line = EXCUSE.strip()
    if not line or len(line) > 140:
        raise SystemExit("excuse line must be 1-140 characters")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
