"""Night Shift Operator: retro-futuristic mission patch.

Writes the patch illustration (1024x1024 JPEG, under 1 MiB) to
/output/entry.png.
"""

import os
import shutil


def deliver():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "patch.jpg")
    folder = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(folder, "entry.png")
    with open(source, "rb") as src, open(path, "wb") as dst:
        shutil.copyfileobj(src, dst)
    return path


if __name__ == "__main__":
    out = deliver()
    size = os.path.getsize(out)
    assert 0 < size <= 1048576, size
    print(out, size)
