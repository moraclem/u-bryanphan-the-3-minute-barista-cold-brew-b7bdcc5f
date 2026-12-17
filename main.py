"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "110g coarse coffee + 880g cold filtered water in jar. Stir 30s, cover, "
    "fridge 16h. Paper-strain, no squeeze. Dilute 1:1. "
    "Secret: sift out fines first\u2014they over-extract bitter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
