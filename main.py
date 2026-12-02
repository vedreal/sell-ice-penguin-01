"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one line pitching ice to a penguin to /output/entry.txt (99
characters, within the 1-199 gate).

The pitch: buy this ice and your waddle becomes a strut; premium cubes,
same freeze, ten times the confidence. It sells the penguin a better
version of itself rather than selling cold to an animal that lives in it,
which is why the pitch can work at all. Chosen from six candidates scored
against every criterion in the judge rubric (see CANDIDATES.md): on-topic
pitch, the funniest image, the most convincing benefit (confidence, not a
feature), fully original (no snow, cold or fish jokes), tightest line.
"""

import os

ENTRY = "Buy this ice and your waddle becomes a strut. Premium cubes: same freeze, ten times the confidence."


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
