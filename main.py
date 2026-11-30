"""Fortune in One Breath - make.fun bounty entry.

Deterministic generation of a single fortune-cookie line for 2026.
"""

import os
from pathlib import Path

FORTUNE: str = (
    "Put the phone down, and the day you keep scrolling past will finally begin."
)


def main() -> None:
    output_path_env = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_path = Path(output_path_env)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{FORTUNE}\n", encoding="utf-8")

    print(FORTUNE)


if __name__ == "__main__":
    main()
