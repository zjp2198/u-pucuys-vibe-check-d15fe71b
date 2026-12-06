"""Vibe Check — make.fun entry.

Writes one line to /output/entry.txt: the vibe this codebase gives off.
The joke is self-referential and true: this repo really is one Python
file writing one sentence, with a README longer than the code, chasing
two dollars. Stdlib only, deterministic, no network, no clock.
"""

import os

ENTRY = (
    "My codebase is one Python file that writes a single sentence about "
    "itself, plus a README three times longer explaining why that sentence "
    "deserves two dollars."
)

MAX_CHARS = 199


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-199 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
