#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic,
standard library only, no network.
"""

import os

REVIEW = (
    "The Wi-Fi here made me prove I was not a robot, which is insulting, "
    "and then failed anyway, which is worse. One star; I came 40 "
    "light-years for a holiday and spent it arguing with a checkbox."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
