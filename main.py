"""One dog text, max 160 chars.

Angle: a guilty confession that escalates past the familiar chewed-homework
joke -- the third item is unidentified, it is beeping, and the dog calmly
reorders the owner's priorities (car first, lecture later).
"""

import os

TEXT = (
    "Confession: I ate your homework, a permission slip, and something "
    "unidentified. It's beeping inside me now, so maybe skip the lecture "
    "and start the car."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
