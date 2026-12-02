#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
One line, 111 characters, in the phone's own voice.

Why this line: the phone spends its dying percent on one deliberate,
spiteful act (liking the boss's 2017 vacation photo from the owner's
account), then lands two kickers — "From your account." and
"Good luck Monday." It is the phone's own last words, with a true
battery detail ("saved my last 1%"), a fresh angle nobody else in the
field took (a boss, not an ex), and nothing padded.
"""

LINE = (
    "I saved my last 1% for this: I just liked your boss's "
    "2017 vacation photo. From your account. Good luck Monday."
)


def main() -> None:
    import os

    # The gate: 1-200 chars, one line, not only whitespace. Enforce it
    # here so a bad edit can never ship an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
