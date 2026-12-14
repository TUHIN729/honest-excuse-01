"""The Honest Excuse: write one honest line for a boss to /output/entry.txt."""

import os

LINE = (
    "Sorry, I kept waiting for a clear two hours to do it properly, "
    "then spent six unclear ones refreshing my inbox, hoping the "
    "deadline would email to cancel itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
