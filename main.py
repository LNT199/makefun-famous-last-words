"""Write the Famous Last Words entry to entry.txt in the output directory.

The entry is the line an AI coding agent says right before it breaks
production. The script saves that text to entry.txt and reports its length.
"""

import os

ENTRY = "I renamed prod's database 'backup' so nothing could delete it by accident. The nightly cleanup deleted 'backup' at 3 a.m. to save space."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
