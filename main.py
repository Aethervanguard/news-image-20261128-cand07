# Entry program for news-image-20261128, text edition (Python 3.13, stdlib only).
# The front page is pre-rendered and shipped as entry.png; this program copies
# it into the directory the grader names via MAKEFUN_OUTPUT_DIR. No network
# access, no randomness: repeated runs write the same bytes every time.
import os
import shutil
import sys


def resolve_output():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "output"


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    origin = os.path.join(base, "entry.png")
    dest_dir = resolve_output()
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(origin, os.path.join(dest_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
