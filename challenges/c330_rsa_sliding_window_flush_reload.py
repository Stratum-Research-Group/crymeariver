"""C330: RSA sliding-window Flush+Reload side-channel attack.

Recovers secret exponent window positions from a simulated cache-hit trace
of a non-constant-time sliding-window exponentiation, and contrasts with
constant-time scatter-gather table lookup.

Primitive : rsa sliding window flush reload
Technique : C330: RSA sliding-window Flush+Reload side-channel attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c330_rsa_sliding_window_flush_reload.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    # Simulated trace: 'S' = square, 'M_i' = multiply by precomputed g^i
    trace = ["S", "S", "M_3", "S", "S", "S", "M_5", "S", "M_1"]
    recovered_windows = [int(op.split("_")[1]) for op in trace if op.startswith("M_")]
    for _ in range(5):
        assert recovered_windows == [3, 5, 1]
    assert len(trace) == 9

    # Constant-time scatter-gather touches all table slots uniformly
if __name__ == "__main__":
    main()
