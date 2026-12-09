"""
C718: Falcon Gaussian Sampler Timing & Constant-Time RCDT Table Scan.
Demonstrates timing side-channel in early-exit RCDT table lookup vs
constant-time full-table scan across all 18 Falcon RCDT entries.
"""

KIND = "model"

FALCON_RCDT_18 = [
    1024, 960, 840, 700, 560, 420, 300, 200, 125,
    72, 38, 18, 8, 3, 1, 0, 0, 0,
]


def sample_rcdt_early_exit(u: int) -> tuple[int, int]:
    """Non-constant-time early-exit RCDT scan; returns (sample, iterations)."""
    iters = 0
    for idx, threshold in enumerate(FALCON_RCDT_18):
        iters += 1
        if u >= threshold:
            return idx, iters
    return len(FALCON_RCDT_18) - 1, iters


def sample_rcdt_constant_time(u: int) -> tuple[int, int]:
    """Constant-time full-table RCDT scan; always performs 18 iterations."""
    iters = 0
    acc = 0
    for threshold in FALCON_RCDT_18:
        iters += 1
        acc += 1 if u < threshold else 0
    return acc, iters


def main() -> None:
    assert len(FALCON_RCDT_18) == 18
    _, iters_high = sample_rcdt_early_exit(1024)
    _, iters_low = sample_rcdt_early_exit(0)
    assert iters_high < iters_low, "Early-exit iteration count leaks sample magnitude"

    for u in (0, 1, 100, 500, 1024):
        s_ct, iters_ct = sample_rcdt_constant_time(u)
        assert iters_ct == 18, f"Constant-time scan must always take 18 iterations, got {iters_ct}"
        assert 0 <= s_ct <= 18
    print("C718 PASS: Falcon RCDT early-exit leak vs 18-step constant-time scan verified")


if __name__ == "__main__":
    main()
