#!/usr/bin/env python3
"""The Fridge at 3 A.M. — a silent disco nobody was supposed to see.

Writes the entry image (1024x1024 PNG) to /output/entry.png.
Standard library only: the artwork ships as fridge.png beside this file
and is copied byte for byte.
"""

import os
import shutil

# Pintu kulkas kebuka sedikit, cahayanya tumpah ke lantai dapur yang sepi.


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "fridge.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
