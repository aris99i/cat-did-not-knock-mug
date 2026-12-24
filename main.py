"""Entry program: write the square cat picture to the output folder.

The picture (1024x1024 JPEG, under the 1 MiB gate) ships in this repository base64-encoded in
image_data.py, so the repo stays text-only. Running this program decodes
those exact bytes to entry.png inside the output directory the grader
provides, so every run produces the identical image.
"""

import base64
import os
from pathlib import Path

from image_data import DATA


def output_dir() -> Path:
    """Return the grader's output directory, creating it if needed."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def main() -> None:
    destination = output_dir() / "entry.png"
    destination.write_bytes(base64.b64decode(DATA))
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
