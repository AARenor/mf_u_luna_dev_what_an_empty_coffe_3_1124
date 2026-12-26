import os
import sys
from pathlib import Path

TEXT = (
    "3 PM. The office has gone quiet. My spoon is still circling the bottom, "
    "looking for the bit you left. Refill me before it files a missing-person report."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
