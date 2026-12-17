"""WakeTheCatAlarm entry program.

Copies the finished caption-free illustration shipped beside this file to
OUTPUT_DIR/entry.png and verifies it with the standard library only, so it
runs in the grader environment without third-party packages or network.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def verify_png(path: Path) -> tuple[int, int]:
    """Return (width, height) after checking the PNG header and size gate."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # The IHDR chunk follows the signature: length (4), type (4), then
    # width and height as big-endian unsigned 32-bit integers.
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE or width == 0 or height == 0:
        raise ValueError(f"entry.png is {width}x{height}, outside the gate")
    return width, height


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing shipped image: {source}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clear the contents only, since the output directory may be mounted
    # point in the grader, so it must never be removed.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    width, height = verify_png(destination)
    print(f"wrote {destination} ({width}x{height}, {destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
