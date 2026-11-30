"""Fortune in One Breath - make.fun bounty entry.

Deterministic generation of a single fortune-cookie line for 2026.
"""

import os
from pathlib import Path

# Hard gate: must be a single-sentence fortune between 1 and 80 characters.
FORTUNE: str = (
    "Put the phone down, and the day you keep scrolling past will finally begin."
)


def main() -> None:
    if not (1 <= len(FORTUNE) <= 80):
        raise ValueError(
            f"Fortune length must be between 1 and 80 characters, got {len(FORTUNE)}."
        )
    if "\n" in FORTUNE or "\r" in FORTUNE:
        raise ValueError("Fortune must be a single line without newline characters.")
    if not FORTUNE.endswith("."):
        raise ValueError("Fortune must end with a period.")

    output_path_env = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_path = Path(output_path_env)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{FORTUNE}\n", encoding="utf-8")

    print(FORTUNE)


if __name__ == "__main__":
    main()
