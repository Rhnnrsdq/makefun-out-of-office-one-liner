import os
import sys

LINE = "I'm away until Monday with no laptop and a suspicious amount of cheese. Your email is safe with me, just unopened."


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
