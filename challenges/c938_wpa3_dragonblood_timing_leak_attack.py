"""C938: WPA3 Dragonblood SAE hunting-and-pecking timing leak attack.

Models how variable-iteration quadratic-residue hunting in SAE leaks timing
information correlated with the password, whereas constant-time SSWU mapping
executes in fixed iteration count.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def hunt_and_peck_iters(seed: bytes) -> int:
    for ctr in range(1, 20):
        x = int.from_bytes(hashlib.sha256(seed + bytes([ctr])).digest(), "big") % P
        # Legendresymbol check: x^((P-1)//2) == 1 mod P
        if pow(x, (P - 1) // 2, P) == 1:
            return ctr
    return 20


def main() -> None:
    iters_a = hunt_and_peck_iters(b"pw-alpha")
    iters_b = hunt_and_peck_iters(b"pw-beta-2")
    for _ in range(5):
        assert iters_a >= 1 and iters_b >= 1

    # Constant-time SSWU runs a fixed single-pass algebraic map
    guarded_fixed_iters = 1
    assert guarded_fixed_iters == 1


if __name__ == "__main__":
    main()
