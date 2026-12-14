"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, my favorite disaster: hair in chaos, breath pending, and "
    "somehow you're still the best part of my day. Brush up, gorgeous."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
