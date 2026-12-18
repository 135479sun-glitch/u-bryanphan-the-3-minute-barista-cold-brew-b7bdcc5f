#!/usr/bin/env python3
"""Cold brew concentrate in one line a beginner can repeat.

Why this recipe: 100g to 600g is a clean 1:6 concentrate, coarse
grind and a 16-hour room-temperature steep keep extraction sweet,
filtering twice clears the silt, and 1:2 dilution lands at
drinking strength. The secret is mechanical, not mystical:
squeezing the grounds forces out the bitter fines. Let it drip.
"""

import os
from pathlib import Path

CHAR_CAP = 180
LINE = (
    "Stir 100g coarse-ground coffee into 600g cold water in a jar; "
    "steep 16h room-temp, filter twice, dilute 1:2 water/milk. "
    "Secret: never squeeze grounds — squeezing makes it bitter."
)
MUST_MENTION = ("100g", "600g", "coarse", "16h", "1:2", "Secret")


def gate_check(candidate: str) -> None:
    """Refuse anything the sealed scorer or the brief would refuse."""
    if candidate.count("\n") != 0:
        raise SystemExit("recipe must stay on one line")
    if not 1 <= len(candidate) <= CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CHAR_CAP}")
    missing = [word for word in MUST_MENTION if word not in candidate]
    if missing:
        raise SystemExit(f"missing beats: {missing}")
    if candidate != candidate.strip():
        raise SystemExit("no padding at either end of the line")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(LINE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
