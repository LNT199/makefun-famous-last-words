"""Famous Last Words Before Prod Breaks — entry writer.

This program carries the single one-line entry for the make.fun bounty
and saves it as plain text where the judging pipeline can pick it up.
It picks the output directory from the environment, makes the folder
when it does not exist yet, and writes the entry to entry.txt verbatim.
"""

import os

ENTRY = "I renamed prod's database 'backup' so nothing could delete it by accident. The nightly cleanup deleted 'backup' at 3 a.m. to save space."


def resolve_output_dir():
    """Return the output directory, honoring MAKEFUN_OUTPUT_DIR.

    Falls back to /output when the variable is unset or empty.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return directory


def main():
    """Write ENTRY verbatim to entry.txt inside the output directory."""
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
