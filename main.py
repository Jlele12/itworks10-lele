#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "It works on my machine: my machine simply refuses to reproduce the bug out of loyalty, and I refuse to betray a machine that loyal."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
