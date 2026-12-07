"""One line of GPS dialogue for a driver who is completely lost.

The line: "You are now driving on a road I invented. Please stay on it."

Why this line won the internal pairwise duels: it stacks three details
into one causal arc -- the GPS has invented a road, the driver is already
on it, and the device calmly asks him to stay on it -- instead of telling
two separate jokes. The premise is flipped: normally the GPS follows the
map, here the map follows the GPS, and the machine stays cheerfully
confident while admitting it made the road up. It is a single spoken
instruction in the calm helpful register of a navigation unit, it lands
on a first reading, and it is not one of the well-worn recalculating gags.

The program writes exactly that one line (no trailing newline) to
<MAKEFUN_OUTPUT_DIR>/entry.txt using only the Python standard library.
"""

import os
import sys

LINE = "You are now driving on a road I invented. Please stay on it."


def problems(text):
    """Return a list of problems with a candidate entry line."""
    found = []
    if not text or not text.strip():
        found.append("empty")
    if len(text) > 200:
        found.append("too long")
    if "\n" in text or "\r" in text:
        found.append("contains newline")
    return found


def main():
    if "--check" in sys.argv[1:]:
        errs = problems(LINE)
        print("chars:", len(LINE))
        print("words:", len(LINE.split()))
        if errs:
            print("CHECK FAILED:", ", ".join(errs))
            return 1
        print("CHECK OK")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
