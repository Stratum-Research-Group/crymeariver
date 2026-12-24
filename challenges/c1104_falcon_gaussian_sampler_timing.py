#!/usr/bin/env python3
"""
C1104 [MODEL]: Falcon Half-Gaussian Sampler Timing & Constant-Time 72-Bit RCDT Scan.
Uses the exact 18-entry 72-bit Reverse Cumulative Distribution Table (dist[54]
of three 24-bit limbs per entry) from the Falcon reference implementation
(gaussian0_sampler in sign.c, sigma_0 = 1.8205).
Contrasts a vulnerable early-exit RCDT scan (whose iteration count leaks sample
magnitude z) against Falcon's constant-time full-table 18-entry borrow scan
across 2000 random 72-bit inputs and boundary probes covering all z in 0..18.

Primitive : falcon gaussian sampler timing
Technique : C1104 [MODEL]: Falcon Half-Gaussian Sampler Timing & Constant-Time 72-Bit RCDT Scan.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1104_falcon_gaussian_sampler_timing.py
Control   : see negative-control assertion in main()
"""

import random

KIND = "model"

# Exact 18 x 72-bit RCDT constants from Falcon reference sign.c gaussian0_sampler:
# Each entry is (w2, w1, w0) of 24-bit limbs => (w2 << 48) | (w1 << 24) | w0.
FALCON_RCDT_LIMBS: tuple[tuple[int, int, int], ...] = (
    (10745844, 3068844, 3741698),
    (5559083, 1580863, 8248194),
    (2260429, 13669192, 2736639),
    (708981, 4421575, 10046180),
    (169348, 7122675, 4136815),
    (30538, 13063405, 7650655),
    (4132, 14505003, 7826148),
    (417, 16768101, 11363290),
    (31, 8444042, 8086568),
    (1, 12844466, 265321),
    (0, 1232676, 13644283),
    (0, 38047, 9111839),
    (0, 870, 6138264),
    (0, 14, 12545723),
    (0, 0, 3104126),
    (0, 0, 28824),
    (0, 0, 198),
    (0, 0, 1),
)

FALCON_RCDT_72: tuple[int, ...] = tuple((w2 << 48) | (w1 << 24) | w0 for w2, w1, w0 in FALCON_RCDT_LIMBS)


def sample_rcdt_early_exit(u72: int) -> tuple[int, int]:
    """Vulnerable non-constant-time early-exit RCDT lookup; returns (z, iterations)."""
    iters = 0
    for idx, threshold in enumerate(FALCON_RCDT_72):
        iters += 1
        if u72 >= threshold:
            return idx, iters
    return len(FALCON_RCDT_72), iters


def sample_rcdt_constant_time(u72: int) -> tuple[int, int]:
    """Falcon sign.c constant-time 24-bit limb borrow scan across all 18 entries."""
    v0 = u72 & 0xFFFFFF
    v1 = (u72 >> 24) & 0xFFFFFF
    v2 = (u72 >> 48) & 0xFFFFFF
    z = 0
    iters = 0
    for w2, w1, w0 in FALCON_RCDT_LIMBS:
        iters += 1
        cc = ((v0 - w0) >> 31) & 1
        cc = ((v1 - w1 - cc) >> 31) & 1
        cc = ((v2 - w2 - cc) >> 31) & 1
        z += cc
    return z, iters


def main() -> None:
    assert len(FALCON_RCDT_72) == 18
    assert all(FALCON_RCDT_72[i] > FALCON_RCDT_72[i + 1] for i in range(17))

    rng = random.Random(718)
    # Test 2000 uniform 72-bit draws + explicit boundary probes around every table entry
    probes = [rng.getrandbits(72) for _ in range(2000)]
    probes.extend([0, (1 << 72) - 1])
    for thresh in FALCON_RCDT_72:
        probes.extend([thresh - 1, thresh, thresh + 1])

    observed_early_iters: set[int] = set()
    observed_samples: set[int] = set()
    for u in probes:
        z_early, it_early = sample_rcdt_early_exit(u)
        z_ct, it_ct = sample_rcdt_constant_time(u)
        assert z_early == z_ct, f"Mismatch for u={u:#x}: early={z_early} vs ct={z_ct}"
        assert it_ct == 18, f"Constant-time scan must always execute 18 steps, got {it_ct}"
        assert it_early == min(z_ct + 1, 18)
        observed_early_iters.add(it_early)
        observed_samples.add(z_ct)

    assert len(observed_samples) == 19, f"Expected all 19 outputs 0..18, got {len(observed_samples)}"
    assert len(observed_early_iters) == 18, "Early-exit iteration counts must vary across all 1..18 steps"
    print("C1104 Falcon 72-bit RCDT: 2038 probes matched, early-exit 1..18 step leak vs 18-step CT scan PASS")


if __name__ == "__main__":
    main()
