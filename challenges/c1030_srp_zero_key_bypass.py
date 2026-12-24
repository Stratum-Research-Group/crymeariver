#!/usr/bin/env python3
"""
C1030: SRP-6a Zero-Key (A mod N == 0) Authentication Bypass
===========================================================
Models RFC 5054 Sec. 2.5.1: in SRP-6a, if the server fails to reject
client ephemeral `A` with `A % N == 0`, then `S = (A * v^u)^b mod N = 0`,
allowing an attacker who knows no password to compute `K = H(0)` and forge
the client proof `M1`. Rejecting `A % N == 0` blocks the bypass 100%.

Primitive : srp zero key bypass
Technique : C1030: SRP-6a Zero-Key (A mod N == 0) Authentication Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1030_srp_zero_key_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
N = 0xFFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1


def srp_server_verify_vuln(a_pub: int, b_priv: int, v: int, u: int) -> bytes:
    s = pow(a_pub * pow(v, u, N), b_priv, N)
    return hashlib.sha256(str(s).encode()).digest()


def srp_server_verify_strict(a_pub: int, b_priv: int, v: int, u: int) -> bytes | None:
    if a_pub % N == 0:
        return None
    return srp_server_verify_vuln(a_pub, b_priv, v, u)


def main() -> dict[str, int]:
    rng = seeded_rng(1030)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        b_priv = rng.randrange(2, N - 1)
        v = rng.randrange(2, N - 1)
        u = rng.randrange(2, N - 1)
        atk_k = hashlib.sha256(b"0").digest()

        if srp_server_verify_vuln(0, b_priv, v, u) == atk_k:
            recovered += 1
        if srp_server_verify_strict(0, b_priv, v, u) is not None:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1030 SRP Zero-Key Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
