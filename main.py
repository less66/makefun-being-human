import os

LINE = (
    "Great graphics and the storyline is unpredictable, but the battery "
    "needs eight hours of charging daily and tech support is "
    "just other users guessing. ★★★☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
