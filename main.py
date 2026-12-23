"""One word for your Wi-Fi speed right now.

Writes the entry line to $OUTPUT_DIR/entry.txt.

Joke construction: "Tectonic" names the slowest familiar motion --
continental drift, a few centimetres a year. The note then claims
even that just lapped (overtook on a track) the download, so the
Wi-Fi is slower than geology. Clean, visual, and self-contained.

Format caps: one word, then a note of at most 8 words and at most
100 characters; the whole entry at most 180 characters, English.
Current line: 1 word + 6-word / 42-char note = 53 chars total.
"""

import os

LINE = "Tectonic — continental drift just lapped my download."


def main() -> None:
    # Guard the entry caps so a future wording tweak fails loudly
    # here instead of silently producing an invalid entry.
    word, _, note = LINE.partition(" — ")
    assert word and " " not in word, "entry must start with one word"
    assert len(note.split()) <= 8, "note must be at most 8 words"
    assert len(note) <= 100, "note must be at most 100 characters"
    assert len(LINE) <= 180, "entry must be at most 180 characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
