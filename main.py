#!/usr/bin/env python3
"""Write the plan to /output/entry.txt."""
# The plan stays on a single line by design.

from pathlib import Path


def main() -> None:
    text = (
        "Buy a $17 extension pole and $8 clips; post in neighborhood groups "
        "and knock 60 single-story homes today offering $60 Christmas-light "
        "installs using their lights, book 10 to clear $575, or pivot to "
        "$40 gutter-leaf pulls."
    )
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
