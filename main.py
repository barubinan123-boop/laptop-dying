"""Write the dying laptop's last line to /output/entry.txt.

The entry is a single flat confession (79 bytes, one line, no trailing
newline). The grader reads the file verbatim, so the write below pins the
encoding and disables newline translation to keep the bytes exact on any
platform.
"""

import os

LINE = "Before I die: I never muted you on those 17 Zoom calls. They heard every flush."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Fail loudly rather than write a malformed entry: the bounty wants
    # exactly one line, and this confession is 79 bytes in UTF-8.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    payload = LINE.encode("utf-8")
    if len(payload) != 79:
        raise ValueError(f"entry must be 79 bytes, got {len(payload)}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write bytes directly so no newline translation or locale encoding
    # can alter the entry, then pin the mode the grader expects.
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass  # mode is best-effort; the bytes are what count
    print(LINE)


if __name__ == "__main__":
    main()
