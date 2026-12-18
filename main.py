"""Funniest excuse for missing a meeting: one sentence, at most 20 words.

Revision: counted at exactly 20 words; kept the trial-separation twist
because it blames the reminder without sounding like a system error.
"""

import os

LINE = (
    "Sorry I missed the meeting: my calendar reminder and I are in a "
    "trial separation, and it kept the schedule."
)

assert len(LINE.split()) <= 20, len(LINE.split())
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
