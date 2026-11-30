"""The Funniest Excuse for Skipping a Meeting.

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. Deterministic: the same text on every run.
Standard library only.
"""

import os

LINE = "My camera froze at 9:03 on Tuesday for the third week running, so I took the hint and skipped the meeting before it froze me too."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
