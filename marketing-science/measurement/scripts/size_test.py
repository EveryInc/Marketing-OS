#!/usr/bin/env python3
"""Size a two-group conversion test before launch. See references/experiments-and-decision-gates.md.

Usage:
  python3 size_test.py --people 9000 --rate 0.015 [--share 0.5 0.1] [--confidence 0.95] [--power 0.8]

--people      Everyone eligible for the test, both groups together.
--rate        The expected conversion rate in the group without the campaign, over the window.
--share       The share given to the smaller group. Pass several to compare splits.

For each split it prints the smallest lift the test can show at that size, and the
conversions each group should produce. If the lift you can show is bigger than the lift
you expect, the test can't answer the question: change the split, widen the window,
add people, or narrow the claim before you promise a result.
"""

from __future__ import annotations

import argparse
from math import sqrt
from statistics import NormalDist


def smallest_lift(rate: float, n_control: int, n_treated: int, confidence: float, power: float) -> float | None:
    z = NormalDist().inv_cdf
    need = z(1 - (1 - confidence) / 2) + z(power)
    for step in range(1, 2001):
        lift = step / 100
        treated = rate * (1 + lift)
        if treated >= 1:
            return None
        se = sqrt(rate * (1 - rate) / n_control + treated * (1 - treated) / n_treated)
        if (treated - rate) / se >= need:
            return lift
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--people", type=int, required=True)
    ap.add_argument("--rate", type=float, required=True)
    ap.add_argument("--share", type=float, nargs="+", default=[0.5, 0.2, 0.1])
    ap.add_argument("--confidence", type=float, default=0.95)
    ap.add_argument("--power", type=float, default=0.8)
    a = ap.parse_args()

    print(f"{a.people:,} people, {a.rate:.2%} expected rate, "
          f"{a.confidence:.0%} confidence, {a.power:.0%} power\n")
    for share in a.share:
        small = round(a.people * share)
        large = a.people - small
        lift = smallest_lift(a.rate, small, large, a.confidence, a.power)
        shown = f"{lift:.0%}" if lift is not None else "none in range"
        print(f"split {1 - share:.0%}/{share:.0%}: smallest lift the test can show is {shown}; "
              f"expected conversions {large * a.rate:.0f} and {small * a.rate:.0f}")


if __name__ == "__main__":
    main()
