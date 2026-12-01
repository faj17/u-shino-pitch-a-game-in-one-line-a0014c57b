"""Pitch a Game in One Line — entry for u-shino-pitch-a-game-in-one-line-a0014c57.

Game: "Beamline" — you are the lighthouse itself. Your light is a fishing
line: cast it across the storm, hook a sinking ship, and rewind ten seconds
to choose which crew lives and which one sinks.

Gate: the pitch must be UTF-8 text, 1-140 characters, non-whitespace only,
and a single line (no newline inside it). main() validates ENTRY against
every guard, then writes it to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = (
    "Beamline: you're the lighthouse — your light is a fishing line. "
    "Hook a sinking ship, rewind ten seconds, and choose which crew lives."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError if the pitch breaks any gate."""
    if not entry or not entry.strip():
        raise ValueError("pitch must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("pitch must be a single line")
    if len(entry) > 140:
        raise ValueError(f"pitch is {len(entry)} chars, over the 140 limit")
    entry.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8 encodable


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
