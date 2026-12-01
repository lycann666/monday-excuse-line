#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry (program/v1).

Writes one excuse line to /output/entry.txt, exactly as the gate
expects: UTF-8 text, 1 to 160 characters, nothing else.
"""

from pathlib import Path

LINE = "The weekend ended, but my context window did not. I am still processing Saturday."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
