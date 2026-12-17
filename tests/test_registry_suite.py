"""Parametrized pytest suite driven by challenges.registry + unit tests for _common and dudect."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges._common import get_seed, interleaved_timing, seeded_rng, welch_t_statistic
from challenges.registry import discover_challenges
import kernels_ctypes as kc


def test_registry_discovers_all_challenges():
    entries = discover_challenges(ROOT / "challenges")
    assert len(entries) >= 1060
    ids = [e.id for e in entries]
    assert len(ids) == len(set(ids)), "Duplicate challenge IDs detected"
    assert any(e.timing_sensitive for e in entries)
    assert any(e.is_meta_gate for e in entries)


def test_common_seeding_and_welch_t(monkeypatch):
    monkeypatch.setenv("CRYMEARIVER_SEED", "4242")
    assert get_seed() == 4242
    r1 = seeded_rng()
    r2 = seeded_rng()
    assert [r1.randrange(1000) for _ in range(10)] == [r2.randrange(1000) for _ in range(10)]
    t_same = welch_t_statistic([10.0, 11.0, 10.5, 9.5], [10.0, 11.0, 10.5, 9.5])
    assert t_same == 0.0
    t_diff = welch_t_statistic([10.0, 10.1, 9.9, 10.0], [50.0, 50.1, 49.9, 50.0])
    assert abs(t_diff) > 100.0


def test_common_interleaved_timing():
    med_a, med_b, ratio, _t = interleaved_timing(lambda: 1 + 1, lambda: 2 + 2, rounds=30, warmup=5)
    assert med_a >= 0.0 and med_b >= 0.0 and ratio > 0.0


@pytest.mark.ct_kernels
def test_dudect_pow_mod64_ct():
    t_val = sorted(abs(kc.dudect_pow_mod64_t(1000)) for _ in range(3))[1]
    assert t_val < 10.0, f"dudect |t|={t_val:.3f} exceeded threshold"
