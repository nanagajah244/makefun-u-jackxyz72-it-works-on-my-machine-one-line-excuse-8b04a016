# It Works on My Machine: One Line Excuse
# Writes exactly one line of text to /output/entry.txt.
# Deterministic: the same line, byte for byte, on every run. No network,
# no randomness, no input files — the program is fully self-contained.

import os

ENTRY = (
    "It works on my machine because my cache still believes the 2019 "
    "version of the site exists, so it worked for me and died in front "
    "of forty investors at 9 a.m."
)


def main() -> None:
    # Gate check, mirroring the scorer: 1-200 chars, exactly one line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
