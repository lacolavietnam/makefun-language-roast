"""Entry program for the make.fun bounty "One-Line Language Roast".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (UTF-8, 1 to 160 characters, not only
whitespace) and the house judge reads it.
"""

import os

TEXT = "JavaScript: 0.1 + 0.2 starts an argument, typeof NaN is a number, and every bug is fixed by installing one more package."


def write_entry(path):
    """Write TEXT to path as UTF-8 bytes and verify the gate conditions."""
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry file does not match the intended bytes")
    text = written.decode("utf-8")
    if not 1 <= len(text) <= 160 or not text.strip():
        raise SystemExit("entry text fails the gate: 1 to 160 characters, not only whitespace")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
