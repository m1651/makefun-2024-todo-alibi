"""The 2024 TODO Alibi — one-line excuse entry for make.fun."""

import os

LINE = (
    "I fixed it in 2024, but that session got compacted \u2014 "
    "all that survived was the TODO and my unshakeable confidence I'd done it."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
