"""Write Santa's excuse for the wrong gift to /output/entry.txt."""

import os
from pathlib import Path

LINE = "Ho ho, sorry! Rudolph's nose lit up the wrong chimney, and your dad is now the proud owner of a tutu."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        # Safe fallback for local runs where /output is not writable.
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
