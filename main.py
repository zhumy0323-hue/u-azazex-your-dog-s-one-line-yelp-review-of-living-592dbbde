#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with its owner.

The review is a single fixed line: a star rating, one precise household
grievance (the neighbour who never says hello, the good slipper hidden
under the bed), and the one thing that keeps the dog from leaving.
"""

import os

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 \u2014 Dave next door hasn't said hello "
    "in four years, and my human hides the good slipper under the bed. "
    "But the couch smells like his socks, so I'm staying. "
    "Couch: five stars. Man: one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort local copy for debugging; never let a read-only
    # sandbox fail the run over this.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
