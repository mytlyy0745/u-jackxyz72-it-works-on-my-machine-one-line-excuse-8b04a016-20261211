#!/usr/bin/env python3
"""Entry for "It Works on My Machine: One Line Excuse".

Judged on humour, specificity and relatability; the brief asks for the
exact thing that differed and the exact person watching. So the excuse
names three differences only this laptop has -- an undocumented env
var, a stale cache, a convenient timezone -- and the CEO who saw the
demo.
"""

import os

EXCUSE = (
    "It works on my machine \u2014 because only my machine has the "
    "undocumented env var from 2019, the cache from Tuesday, and a timezone where "
    "the deadline hasn't happened. The CEO saw the demo and clapped."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(EXCUSE) <= MAX_CHARS - 2, len(EXCUSE)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
