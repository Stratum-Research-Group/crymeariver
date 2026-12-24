#!/usr/bin/env python3
"""Measure baseline gaps for sections D (stats/seeds), E (timing), and F (complexity/params)."""

from __future__ import annotations

import glob
import pathlib
import re

SEEDED_RE = re.compile(r"\bseeded_rng\s*\(")
MULTI_SEED_RE = re.compile(r"\b(seeds\s*=\s*[\(\[]|for\s+seed\s+in\b)")
TRIALS_RE = re.compile(r"\btrials\s*=\s*\d+")

TIMING_RE = re.compile(r"\b(perf_counter|monotonic_ns|dudect|tvla|welch|t_stat|rdtsc|cycles)\b", re.IGNORECASE)
CALIB_RE = re.compile(r"\b(calibrat\w*|planted_leak|synthetic_leak|effect_size|power)\b", re.IGNORECASE)

HEADER_RE = re.compile(r"^\s*(Primitive|Technique|Target|Verifier|Control)\s*:", re.MULTILINE)
COST_RE = re.compile(r"\b(oracle\s+call|queries|bkz|block\s*size|complexity|wall[- ]clock|O\([^)]+\))\b", re.IGNORECASE)
SCALE_RE = re.compile(r"^\s*SCALE\s*=", re.MULTILINE)


def main() -> int:
    files = sorted(glob.glob("challenges/c*.py"))
    n = len(files)

    uses_seeded = multi_seed = has_trials = 0
    timing_files = timing_calib = 0
    has_header = has_cost = has_scale = 0

    for path in files:
        s = pathlib.Path(path).read_text(encoding="utf-8")
        if SEEDED_RE.search(s):
            uses_seeded += 1
        if MULTI_SEED_RE.search(s):
            multi_seed += 1
        if TRIALS_RE.search(s):
            has_trials += 1
        if TIMING_RE.search(s):
            timing_files += 1
            if CALIB_RE.search(s):
                timing_calib += 1
        if len(HEADER_RE.findall(s)) >= 3:
            has_header += 1
        if COST_RE.search(s):
            has_cost += 1
        if SCALE_RE.search(s):
            has_scale += 1

    print(f"Suite files scanned: {n}")
    print("\n[D] Statistical rigor & seeds")
    print(f"  Uses seeded_rng():           {uses_seeded}/{n} ({100.0 * uses_seeded / n:.1f}%)")
    print(f"  Multi-seed loop/tuple:       {multi_seed}/{n} ({100.0 * multi_seed / n:.1f}%)")
    print(f"  Explicit trials=<N>:         {has_trials}/{n} ({100.0 * has_trials / n:.1f}%)")
    print("\n[E] Timing & side-channel validity")
    print(f"  Touches timing/TVLA/dudect:  {timing_files}/{n} ({100.0 * timing_files / n:.1f}%)")
    print(f"  Of those, mentions calib:    {timing_calib}/{timing_files} ({100.0 * timing_calib / timing_files:.1f}%)" if timing_files else "  Of those, mentions calib:    0/0")
    print("\n[F] Parameter & complexity honesty")
    print(f"  Structured >=3-line header:  {has_header}/{n} ({100.0 * has_header / n:.1f}%)")
    print(f"  Mentions cost/complexity:    {has_cost}/{n} ({100.0 * has_cost / n:.1f}%)")
    print(f"  Has explicit SCALE= tag:     {has_scale}/{n} ({100.0 * has_scale / n:.1f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
