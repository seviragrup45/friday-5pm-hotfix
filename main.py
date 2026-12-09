#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes one sharp commit line to /output/entry.txt.

Deterministic, no network, no randomness: every run writes the same line.
The line is a genuine one-line git commit subject for a Friday 5 PM
production hotfix: it names what broke and that it is fixed, in as few
hard words as possible, with the wit drawn from the hour itself.
"""
import os

ENTRY = "hotfix: revert the Friday 5pm deploy that broke checkout"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 100, f"entry must be 1-100 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
