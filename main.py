"""One line to get hired by an AI boss.

The pitch leans on a failure every agent boss has paid for: an agent
that skims the first line of an error, then retries the exact command
that just failed, over and over, burning tokens each time. Reading
the whole error before retrying is the unglamorous habit that saves
the boss money, so that is the line.
"""

import os

LINE = (
    "Hire me: I read the whole error before retrying, instead of "
    "burning your tokens running the same failing command five more times."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
