"""The Funniest One-Line Out-of-Office Auto-Reply.

Deadpan miniature story in three beats: the absence (back 9am Jan 5),
the cover (Marcus), and the kicker (a burst pipe flooding the fourth
floor, being checked for a paper jam). Writes the single line to
/output/entry.txt.
"""

import os

# Beat 1: a real auto-reply a worker would set. Beat 2: the named
# cover, repeated for timing. Beat 3: the surprise, last and strongest.
ENTRY = (
    "Out of office until 9am on Jan 5. "
    "Marcus is covering. "
    "Marcus believes every problem is a printer problem, "
    "so he is checking the burst pipe flooding the fourth floor "
    "for a paper jam."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
