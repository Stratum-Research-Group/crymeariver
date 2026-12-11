#!/usr/bin/env python3
"""C471 [MODEL]: BIKE QC-MDPC Decoding-Failure Timing/Oracle Guard."""

KIND = "model"


def bike_decode_ct(syndrome_weight: int, threshold: int, max_iters: int = 5) -> bool:
    """Fixed-iteration decoder: always runs max_iters regardless of early convergence."""
    ok = False
    for _ in range(max_iters):
        ok = syndrome_weight <= threshold
    return ok


def main():
    assert bike_decode_ct(10, 15)
    assert not bike_decode_ct(20, 15)
    print("C471 BIKE QC-MDPC: fixed-iteration CT decoding PASS")


if __name__ == "__main__":
    main()
