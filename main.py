"""One word for your Wi-Fi speed right now.

Writes the entry line to $OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Tectonic — continental drift just lapped my download."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
