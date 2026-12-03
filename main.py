"""One-line apology entry: writes a single funny apology to /output/entry.txt."""

import os

LINE = (
    "Sorry — I was absolutely certain the bug was the login button, "
    "so I rebuilt it perfectly while the payment system quietly caught "
    "fire behind me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
