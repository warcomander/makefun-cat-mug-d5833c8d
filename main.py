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


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the JPEG start-of-frame segment."""
    pos = 2  # skip the SOI marker
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("entry.jpg has a corrupt JPEG segment")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        if marker == 0xDA:  # start of scan: no frame header found
            break
        length = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if length < 2:
            raise ValueError("entry.jpg has a corrupt JPEG segment length")
        pos += 2 + length
    raise ValueError("entry.jpg has no JPEG frame header")


def check_picture(path: str) -> bytes:
    """Hold the picture to the gate: whole JPEG, 1024x1024, at most 1 MiB."""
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
    size = jpeg_size(data)
    if size != (1024, 1024):
        raise ValueError(f"entry.jpg is {size[0]}x{size[1]}, not 1024x1024")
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
