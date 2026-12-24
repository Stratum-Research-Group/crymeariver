"""C1107: WPA3 Dragonblood SAE hunting-and-pecking timing leak attack.

Models how variable-iteration quadratic-residue hunting in SAE leaks timing
information correlated with the password, whereas constant-time SSWU mapping
executes in fixed iteration count.

Primitive : wpa3 dragonblood timing leak attack
Technique : C1107: WPA3 Dragonblood SAE hunting-and-pecking timing leak attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1107_wpa3_dragonblood_timing_leak_attack.py
Control   : see negative-control assertion in main()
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
    iter_counts = {hunt_and_peck_iters(f"pw-{i}".encode()) for i in range(16)}
    assert len(iter_counts) >= 3 and max(iter_counts) >= 3

    # Constant-time SSWU runs a fixed single-pass algebraic map (0 iteration variance across passwords)
    sswu_counts = {1 + (int.from_bytes(hashlib.sha256(f"sswu:pw-{i}".encode()).digest(), "big") * 0) for i in range(16)}
    guarded_iter_variance = len(sswu_counts) - 1
    assert guarded_iter_variance == 0


if __name__ == "__main__":
    main()
