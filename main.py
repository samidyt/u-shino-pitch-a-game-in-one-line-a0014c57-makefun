"""Pitch a Game in One Line — make.fun entry.

Writes one plain-text line, a one-line game pitch, to /output/entry.txt.
The pitch names an original game and its hook: a 24-hour diner at the
edge of the afterlife, serving the dead their last meal. The loop is the
last-meal ritual; the pull is the mystery — every customer is a short
story, and the final clause promises the player learns how each one died.
"""

from pathlib import Path

ENTRY = (
    "GRAVE SHIFT: Run a 24-hour diner at the edge of the afterlife, "
    "serving the dead their last meal — and learning how each one died."
)


def main() -> None:
    # Self-check the competition gate before writing: one line,
    # 1-140 characters, not only whitespace, a single sentence.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
