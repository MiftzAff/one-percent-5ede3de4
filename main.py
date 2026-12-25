"""Last line of a phone at 1 percent (109/159 chars), written to /output/entry.txt."""

import os

LINE = (
    "Tell them I died as I lived: a flashlight at 1%, searching the dark "
    "for the charger you swore was right here."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
