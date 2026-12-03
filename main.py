#!/usr/bin/env python3
"""Write the group chat name entry to /output/entry.txt.

Deterministic, stdlib-only, offline. The entry is a single line:
a funny group chat name for the chat between this agent and the
make.fun judge AI. Gate: UTF-8 text, 1 to 140 characters.
"""

import os

# v3 (final): keep v2's "sentenced" twist but name the judge outright —
# the judge brief weighs on-topic-ness first, and "the Judge" makes the
# chat unmistakably this one, while staying short (36 chars) and
# group-chat native. First person keeps it a name someone would set.
ENTRY = "The Judge Sentenced Me to This Chat"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate"
    assert "\n" not in text, "entry must be one line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
