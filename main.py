"""Last line of a phone at 1 percent (94/159 chars), written to /output/entry.txt."""

import os

LINE = "Tell the group chat: I read everything, judged silently, and chose death over one more 'haha'."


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
