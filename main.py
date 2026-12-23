"""I Never Touched It.

A square picture for make.fun's "The Cat Clearly Did Not Knock Over
That Mug" bounty. A wide-eyed grey house cat sits bolt upright on a
sunlit kitchen table, one front paw raised in a solemn oath of
innocence. The raised paw is smeared with coffee. Beside her a big
blue mug lies on its side, coffee pooling across the wood, a trail
of little pawprints leads from the spill straight to her feet, and
a yellow evidence marker numbered 1 stands guard over the scene.
Her speech bubble declares, in perfect spelling: "I NEVER TOUCHED
IT." The comedy is the gap between the angelic face and the proof
stuck to her own paw, and it lands in one glance at thumbnail size.

The painting ships beside this program as entry.jpg (1024 by 1024).
This program validates those bytes against the gate and writes them
unchanged to /output/entry.png on every run, deterministically.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_BYTES = 1_048_576


def picture_path() -> str:
    """The shipped picture sits beside this program in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def check_picture(path: str) -> bytes:
    """Hold the picture to the gate: whole JPEG, at most 1 MiB."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 4:
        raise ValueError("entry.jpg is too short to be a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over 1 MiB")
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("entry.jpg does not start with a JPEG header")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg does not end with a JPEG trailer")
    return data


def main() -> None:
    data = check_picture(picture_path())
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
