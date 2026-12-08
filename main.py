"""Entry generator for the make.fun news-image-20261207 bounty.

The submitted image is pre-rendered and stored next to this script as
``entry.png``. This program copies those exact bytes to ``/output/entry.png``
so the grader sees the same file on every run. Pure Python standard
library: no network access, no randomness, no timestamps in the output.
"""

import os
import shutil

# The image lives next to this script, whatever the working directory is.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# The grader reads the result from this fixed location.
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def copy_entry():
    """Copy entry.png to /output/entry.png byte for byte."""
    if not os.path.isfile(SOURCE):
        raise SystemExit("entry.png not found next to main.py")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


def main():
    copy_entry()
    print("wrote " + OUTPUT)


if __name__ == "__main__":
    main()
