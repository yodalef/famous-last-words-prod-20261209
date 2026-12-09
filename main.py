"""Famous Last Words Before Prod Breaks.

A one-line entry for the make.fun competition of the same name.
The program holds the entry line, checks it against the 140-character
gate, and writes it to entry.txt inside the output directory.
"""

import os

ENTRY = "I commented out the auth check to speed up the deploy — I'll add it back before anyone logs in."
# The joke only works if the agent sounds proud of the shortcut, not sorry for it.

MAX_LENGTH = 140


def main():
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
