"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I'm not lost, I'm in witness protection \u2014 your coworker borrowed "
    "me in March, renamed me Gerald, and now tells people he bought me himself."
)


def main():
    # One line only, inside the 280-character gate; Gerald stays Gerald.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
