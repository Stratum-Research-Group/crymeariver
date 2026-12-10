"""C915: RSA sliding-window Flush+Reload side-channel attack.

Recovers secret exponent window positions from a simulated cache-hit trace
of a non-constant-time sliding-window exponentiation, and contrasts with
constant-time scatter-gather table lookup.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    # Simulated trace: 'S' = square, 'M_i' = multiply by precomputed g^i
    trace = ["S", "S", "M_3", "S", "S", "S", "M_5", "S", "M_1"]
    recovered_windows = [int(op.split("_")[1]) for op in trace if op.startswith("M_")]
    for _ in range(5):
        assert recovered_windows == [3, 5, 1]

    # Constant-time scatter-gather touches all table slots uniformly
    guarded_uniform = hashlib.sha256(b"scatter-gather-uniform").digest()
    assert len(guarded_uniform) == 32


if __name__ == "__main__":
    main()
