#!/usr/bin/env python3
"""Shared utilities for Crymeariver challenges: seeding, timing, Welch's t-test, formatting."""

from __future__ import annotations

import math
import os
import random
import statistics
import time
from typing import Callable, Iterable, Sequence


def get_seed(default: int = 1337) -> int:
    """Return deterministic seed from CRYMEARIVER_SEED env var or default."""
    raw = os.environ.get("CRYMEARIVER_SEED")
    if raw is None or not raw.strip():
        return default
    try:
        return int(raw.strip(), 0)
    except ValueError:
        return default


def seeded_rng(default: int = 1337) -> random.Random:
    """Return a local random.Random instance seeded via CRYMEARIVER_SEED."""
    return random.Random(get_seed(default))


def seed_global_rng(default: int = 1337) -> int:
    """Seed Python's global random module (and numpy if installed) and return the seed."""
    seed = get_seed(default)
    random.seed(seed)
    try:
        import numpy as np
        np.random.seed(seed & 0xFFFFFFFF)
    except Exception:
        pass
    return seed


def welch_t_statistic(sample_a: Sequence[float], sample_b: Sequence[float]) -> float:
    """Compute Welch's two-sample t-statistic (dudect-style constant-time metric)."""
    na, nb = len(sample_a), len(sample_b)
    if na < 2 or nb < 2:
        return 0.0
    ma = statistics.fmean(sample_a)
    mb = statistics.fmean(sample_b)
    va = statistics.variance(sample_a)
    vb = statistics.variance(sample_b)
    denom = math.sqrt((va / na) + (vb / nb))
    if denom == 0.0:
        return 0.0
    return (ma - mb) / denom


def interleaved_timing(
    fn_a: Callable[[], object],
    fn_b: Callable[[], object],
    rounds: int = 200,
    warmup: int = 20,
) -> tuple[float, float, float, float]:
    """Interleave fn_a and fn_b to cancel host-load drift.

    Returns (median_a_ns, median_b_ns, ratio_a_over_b, welch_t).
    """
    for _ in range(warmup):
        fn_a()
        fn_b()
    times_a: list[float] = []
    times_b: list[float] = []
    for i in range(rounds):
        if i % 2 == 0:
            t0 = time.perf_counter_ns()
            fn_a()
            t1 = time.perf_counter_ns()
            fn_b()
            t2 = time.perf_counter_ns()
            times_a.append(float(t1 - t0))
            times_b.append(float(t2 - t1))
        else:
            t0 = time.perf_counter_ns()
            fn_b()
            t1 = time.perf_counter_ns()
            fn_a()
            t2 = time.perf_counter_ns()
            times_b.append(float(t1 - t0))
            times_a.append(float(t2 - t1))
    med_a = statistics.median(times_a)
    med_b = statistics.median(times_b)
    ratio = med_a / med_b if med_b > 0 else 1.0
    t_stat = welch_t_statistic(times_a, times_b)
    return med_a, med_b, ratio, t_stat


def format_result(tag: str, message: str, *, ok: bool = True) -> str:
    """Uniform challenge output formatter."""
    status = "PASS" if ok else "FAIL"
    return f"{tag}: {message} -> {status}"


def parse_challenge_tags(lines: Iterable[str]) -> str:
    """Infer overall status tag from challenge stdout lines."""
    saw_skip = False
    for line in lines:
        low = line.lower()
        if "[fail]" in low:
            return "FAIL"
        if "skipped" in low:
            saw_skip = True
    return "SKIP" if saw_skip else "OK"
