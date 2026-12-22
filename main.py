"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "Christmas morning: 63 ornaments, 400 lights, one crooked star "
    "since Dec. 1, and I saw Dad eat Santa's cookies at 2:14"
    "\u2014water me, or the kids hear everything."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
