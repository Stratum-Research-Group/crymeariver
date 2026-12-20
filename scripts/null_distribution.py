#!/usr/bin/env python3
"""Measure the dudect statistic's null distribution on the machine running this.

The constant-time tests assert a bound on a Welch t-statistic. That statistic has
no useful meaning unless its null distribution on the machine it runs on is known:
a bound that holds on a quiet desktop can be crossed routinely on a shared CI
runner. This script takes repeats of the same statistic the tests use and prints
the spread, so a bound can be set from measurement rather than chosen.

Each instrument is reported twice: as a GitHub Actions ::notice annotation, which
is readable without a signed-in account (job logs and artifacts are not), and as a
plain line for the local console.

Calibrate against the worst reading across runs, not the maximum of one run. The
run-to-run variation in that maximum is larger than the spread inside a run: on the
same runner, a 20-repeat measurement maxed at 2.91, a 50-repeat measurement maxed
at 1.76, and the live test in the 20-repeat run read 4.61 - so a bound taken from
either measurement alone would have been wrong in one direction or the other. That
is why this runs on every build and why its numbers, not a single sample, are what
a bound is set from.
"""

from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _statistic(fn, samples: int, median_of: int) -> float:
    return sorted(abs(fn(samples)) for _ in range(median_of))[median_of // 2]


def _report(name: str, values: list[float], bound: float) -> None:
    ordered = sorted(values)
    median = statistics.median(ordered)
    p95 = ordered[min(len(ordered) - 1, int(round(0.95 * (len(ordered) - 1))))]
    worst = ordered[-1]
    over = sum(1 for v in values if v > bound)
    spread = " ".join(f"{v:.2f}" for v in values)
    line = (
        f"{name}: repeats={len(values)} median={median:.2f} p95={p95:.2f} max={worst:.2f} "
        f"over_bound_{bound:g}={over}/{len(values)} values=[{spread}]"
    )
    print(f"::notice::null {line}")
    print(f"NULL {line}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeats", type=int, default=20, help="Independent statistics to take (default 20).")
    parser.add_argument("--samples", type=int, default=1000, help="Traces per statistic (default 1000).")
    parser.add_argument("--median-of", type=int, default=3, help="Median order the tests use (default 3).")
    args = parser.parse_args(argv)

    import kernels_ctypes as kc

    # The two bounds the suite currently asserts, so the report says how often the
    # current gates would fire on this machine under no difference at all.
    instruments = [
        ("pow_mod64", kc.dudect_pow_mod64_t, 10.0),
        ("memcmp", kc.dudect_memcmp_t, 4.5),
    ]
    for name, fn, bound in instruments:
        values = [_statistic(fn, args.samples, args.median_of) for _ in range(args.repeats)]
        _report(name, values, bound)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
