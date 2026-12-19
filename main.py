# SPDX-License-Identifier: MIT
"""Write one original excuse line for the last Christmas cookie."""

import os

LINE = (
    "Grandma, I ate the last Christmas cookie in self-defense "
    "\u2014 it knew where I hid your present and was about to talk."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
