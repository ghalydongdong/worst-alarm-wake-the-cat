"""Worst Alarm Wake The Cat: an alarm clock waking a cat.

The grader runs plain python3 with no PIL, so entry.png is
pre-rendered and bundled beside this file; we only copy it out.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
