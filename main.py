"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single one-line late excuse to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

LINE = (
    "Sorry I'm late: I answered a spam call, the robot sounded lonely, "
    "gave it ten minutes, and even it hung up on me first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
