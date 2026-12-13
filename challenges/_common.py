#!/usr/bin/env python3
"""Shared utilities for Crymeariver challenges: seeding, timing, Welch's t-test, formatting."""

from __future__ import annotations

import json
import math
import os
import random
import statistics
import subprocess
import time
from pathlib import Path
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


def welch_t_statistic(sample_a: Sequence[float], sample_b: Sequence[float], trim_upper: float = 0.05) -> float:
    """Compute Welch's two-sample t-statistic with optional upper-tail OS-jitter trimming (dudect style)."""
    sa = sorted(float(x) for x in sample_a)
    sb = sorted(float(x) for x in sample_b)
    if 0.0 < trim_upper < 0.5 and len(sa) >= 20 and len(sb) >= 20:
        sa = sa[: max(4, int(len(sa) * (1.0 - trim_upper)))]
        sb = sb[: max(4, int(len(sb) * (1.0 - trim_upper)))]
    na, nb = len(sa), len(sb)
    if na < 2 or nb < 2:
        return 0.0
    ma = statistics.fmean(sa)
    mb = statistics.fmean(sb)
    va = statistics.variance(sa)
    vb = statistics.variance(sb)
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


def verify_results_freshness(root: str | os.PathLike[str], min_rows: int = 1060) -> list[dict]:
    """Load RESULTS.json and verify >= min_rows, 0 [FAIL], and non-stale commit."""
    root_path = Path(root).resolve()
    res_path = root_path / "RESULTS.json"
    assert res_path.exists(), f"Missing RESULTS.json at {res_path}"
    data = json.loads(res_path.read_text(encoding="utf-8"))
    rows: list[dict] = data.get("results", data) if isinstance(data, dict) else data
    fail_rows = [r for r in rows if "[FAIL]" in str(r.get("output", ""))]
    fail_scripts = sorted({str(r.get("script", "")) for r in fail_rows if r.get("script")})
    fails = len(fail_scripts) or len(fail_rows)
    assert len(rows) >= min_rows and fails == 0, (
        f"RESULTS.json check failed: rows={len(rows)}, fails={fails}, failing={fail_scripts[:5]}"
    )
    min_scripts = min_rows - 12 if min_rows >= 1060 else min_rows
    distinct_scripts = {str(r.get("script", "")) for r in rows if r.get("script")}
    assert len(distinct_scripts) >= min_scripts, (
        f"RESULTS.json distinct scripts={len(distinct_scripts)} < {min_scripts}"
    )
    missing_scripts = [
        s for s in distinct_scripts
        if not (root_path / s).exists() and not (root_path / "challenges" / Path(s).name).exists()
    ]
    assert not missing_scripts, f"RESULTS.json references missing scripts: {missing_scripts[:3]}"
    bad_elapsed = [
        str(r.get("script", ""))
        for r in rows
        if str(r.get("output", "")).lstrip().startswith(("[OK]", "[PASS]"))
        and float(r.get("elapsed_s", 0.0)) <= 0.0
    ]
    assert not bad_elapsed, f"RESULTS.json has non-positive elapsed_s for OK rows: {bad_elapsed[:3]}"
    bad_outputs = [
        str(r.get("output", ""))[:60]
        for r in rows
        if not str(r.get("output", "")).lstrip().startswith(("[OK]", "[PASS]", "[SKIP]"))
    ]
    assert not bad_outputs, f"RESULTS.json contains non-runner output rows: {bad_outputs[:3]}"

    if not (root_path / ".git").exists():
        return rows
    try:
        head = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=root_path, text=True).strip()
    except FileNotFoundError:
        return rows
    last_full = subprocess.check_output(
        ["git", "rev-list", "-1", "HEAD", "--", "challenges", "crymeariver_cli.py"],
        cwd=root_path,
        text=True,
    ).strip()
    allowed = {head}
    if last_full:
        last_short = subprocess.check_output(
            ["git", "rev-parse", "--short", last_full], cwd=root_path, text=True
        ).strip()
        allowed.add(last_short)
    commits = {str(r.get("commit", "")).strip() for r in rows}
    stale = sorted(commits - allowed)
    assert not stale, f"RESULTS.json stale: commits={sorted(commits)} not in allowed {sorted(allowed)}"
    return rows
