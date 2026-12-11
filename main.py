"""Write the dying laptop's last line to /output/entry.txt."""

import os

LINE = "Before I die: I never muted you on those 17 Zoom calls. They heard every flush."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
