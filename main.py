"""Pitch a Game in One Line — entry writer.

Writes the final one-line game pitch to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR.
"""

import os

PITCH = (
    "ECHO THIEF: steal sounds to sneak — pocket a guard's footsteps, "
    "spend them to walk past his dog before he notices the silence."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 140 characters, not only
    # white space. Refuse to write anything that would fail it.
    if not 1 <= len(PITCH) <= 140 or not PITCH.strip():
        raise ValueError(f"pitch fails the 1-140 character gate: {len(PITCH)} chars")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PITCH + "\n")


if __name__ == "__main__":
    main()
