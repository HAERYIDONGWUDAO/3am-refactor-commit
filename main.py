#!/usr/bin/env python3
"""3 A.M. refactor commit entry: one line, written to /output/entry.txt."""
import os

ENTRY = "refactor: renamed 214 files for clarity at 3 a.m., tests pass, nobody knows what anything is called anymore, you're welcome."
LIMIT = 280  # a commit message, not a changelog


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > LIMIT:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {LIMIT}")
    if "\n" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
