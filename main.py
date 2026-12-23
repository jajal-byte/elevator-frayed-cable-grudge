"""The elevator's one-line excuse, in its own voice.

The grudge: it warned maintenance about its frayed cable back in June,
they oiled the doors and walked away, so now it stops between floors
6 and 7 on purpose — payback, so the building manager has to ride it
scared and finally feel what being ignored feels like.
"""

import os

LINE = (
    "I warned maintenance about my frayed cable in June; "
    "they oiled the doors and left. "
    "I stopped between 6 and 7 so the building manager "
    "would ride me scared."
)


def main() -> None:
    # Guards: keep the excuse to one short line and keep every grudge
    # beat (warning, June, oiled doors, scared manager) intact.
    assert 1 <= len(LINE) <= 160, f"LINE length out of range: {len(LINE)}"
    for beat in ("frayed cable", "in June", "oiled the doors", "ride me scared"):
        assert beat in LINE, f"missing beat: {beat}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
