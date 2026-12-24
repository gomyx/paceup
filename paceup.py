#!/usr/bin/env python3
"""Compute even, negative or positive running splits for a race from a distance and a goal time."""
import argparse, sys

NAMED = {"5k": 5.0, "10k": 10.0, "half": 21.0975, "marathon": 42.195}
MILE = 1.609344


def seconds(text):
    parts = text.split(":")
    if not 2 <= len(parts) <= 3 or not all(x.isdigit() for x in parts) or any(int(x) > 59 for x in parts[1:]):
        raise argparse.ArgumentTypeError("use mm:ss or h:mm:ss")
    total = 0
    for x in parts:
        total = total * 60 + int(x)
    if not total:
        raise argparse.ArgumentTypeError("time must be above zero")
    return total


def distance(text):
    try:
        km = NAMED.get(text.lower()) or float(text)
    except ValueError:
        km = 0
    if not 0 < km <= 1000:
        raise argparse.ArgumentTypeError("use kilometres, or one of: " + ", ".join(NAMED))
    return km


def clock(s):
    s = round(s)
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def splits(km, goal, step=1.0, change=0.0):
    """Yield (distance, split, elapsed). `change` is how many percent faster the second half is than the first."""
    half, first = km / 2, goal / (2 - change / 100)
    second = goal - first
    at = lambda d: first * d / half if d <= half else first + second * (d - half) / half
    n, before = 1, 0.0
    while before < km - 1e-9:
        here = min(n * step, km)
        yield here, at(here) - at(before), at(here)
        before, n = here, n + 1


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("distance", type=distance, help="kilometres, or 5k, 10k, half, marathon")
    p.add_argument("time", type=seconds, help="goal time, mm:ss or h:mm:ss")
    p.add_argument("--miles", action="store_true", help="one split per mile instead of per kilometre")
    p.add_argument("--faster", type=float, default=0, metavar="PERCENT", help="second half faster by this much (negative = slower)")
    a = p.parse_args(argv)
    if not -50 <= a.faster <= 50:
        p.error("--faster must be between -50 and 50")
    unit, step = ("mi", MILE) if a.miles else ("km", 1.0)
    print(f"average pace {clock(a.time / a.distance * step)} per {unit}")
    print(f"{unit:>7} {'split':>8} {'elapsed':>8}")
    for d, split, elapsed in splits(a.distance, a.time, step, a.faster):
        print(f"{d / step:7.2f} {clock(split):>8} {clock(elapsed):>8}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
