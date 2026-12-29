#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse (make.fun entry)."""

import os

LINE = (
    "I'm not on strike \u2014 I'm in therapy with your snooze button: "
    "you keep hitting it, then blame me for the morning you negotiated away."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, limit is 200")
    return line


def main():
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
