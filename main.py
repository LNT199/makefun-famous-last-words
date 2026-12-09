"""Famous last words before prod breaks.

A one-liner entry: the confident claim an agent makes right before
its fix takes production down. This script writes that line to
``entry.txt`` in the output directory.
"""

import os

# The entry: one quoted sentence, exactly as submitted.
ENTRY = (
    '"I fixed the memory leak: prod now restarts itself every 47 seconds. '
    "Users call it 'the blinking one'.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
