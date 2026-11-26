"""The Funniest Office Joke, Judged Head to Head.

Writes one office joke, a single line, to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
The entry is one line by construction: no newline may appear in it.
"""

import os

LINE = "The meeting could have been an email. The email could have been a sticky note. The sticky note is now a meeting."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
