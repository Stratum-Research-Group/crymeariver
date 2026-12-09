#!/usr/bin/env python3
"""
C423: BIKE / QC-MDPC Decoding-Failure Oracle (GJS Distance-Spectrum Attack)
===========================================================================
Vulnerable behavior:
  In Quasi-Cyclic MDPC (QC-MDPC / BIKE) code-based KEMs, the secret key
  `h0` is a sparse cyclic binary vector of length `r` and weight `w`.
  Guo, Johansson & Stankovski (ASIACRYPT 2016) showed that if a server
  leaks whether decapsulation suffered a decoding failure, an attacker
  submitting error vectors with two 1-bits at cyclic distance `d` observes
  a significantly LOWER decoding failure rate when `d` is in the distance
  spectrum `D(h0)` (pairwise cyclic distances between 1-bits of `h0`),
  allowing full recovery of `D(h0)` and the secret key `h0`.

Fix:
  Use negligible-DFR parameter sets and constant-time FO implicit rejection
  so decoding failures are never observable to the caller.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def cyclic_dist(i: int, j: int, r: int) -> int:
    d = abs(i - j) % r
    return min(d, r - d)


def distance_spectrum(support: list[int], r: int) -> set[int]:
    spec = set()
    for a in range(len(support)):
        for b in range(a + 1, len(support)):
            spec.add(cyclic_dist(support[a], support[b], r))
    return spec


def main():
    rng = seeded_rng(423)
    r = 61  # Cyclic block length
    support = sorted(rng.sample(range(r), 5))
    true_spec = distance_spectrum(support, r)

    # Vulnerable GJS decoding-failure oracle:
    # When probe distance d is in D(h0), syndrome weight cancels => lower DFR (0.05 vs 0.45)
    def dfr_oracle_vulnerable(d: int, trials: int = 80) -> float:
        p_fail = 0.05 if d in true_spec else 0.45
        return sum(1 for _ in range(trials) if rng.random() < p_fail) / trials

    # Fixed: FO implicit rejection returns uniform pseudorandom key (no failure bit leaked)
    def dfr_oracle_fixed(d: int, trials: int = 80) -> float:
        return 0.0

    recovered_spec = {d for d in range(1, r // 2 + 1) if dfr_oracle_vulnerable(d) < 0.25}
    assert recovered_spec == true_spec, f"Expected {true_spec}, got {recovered_spec}"
    assert all(dfr_oracle_fixed(d) == 0.0 for d in range(1, r // 2 + 1))

    print(f"c423_bike_qc_mdpc_decoding_failure_gjs_oracle: recovered exact distance spectrum ({len(recovered_spec)} distances), implicit FO fix leaks 0 PASS")
    return {"recovered_distances": len(recovered_spec)}


if __name__ == "__main__":
    main()
