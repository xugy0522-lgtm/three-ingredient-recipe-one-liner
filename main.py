"""One-line entry: 3-ingredient recipe that tastes expensive."""

import os

LINE = (
    "Pan-crisp store gnocchi undisturbed in foaming butter till deep gold; "
    "toss with sage fried in the brown butter — crunchy pillows, nutty gloss, pure bistro."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 160


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(LINE)


if __name__ == "__main__":
    main()
