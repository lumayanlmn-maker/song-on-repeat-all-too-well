"""Write the song-on-repeat one-liner (125 chars) to /output/entry.txt."""

import os

LINE = "I loop 'All Too Well' at 3:24, when Taylor leaves the scarf in his drawer and my kitchen suddenly smells like November: kept."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
