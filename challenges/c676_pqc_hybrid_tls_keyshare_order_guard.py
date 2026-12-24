#!/usr/bin/env python3
"""
C676: PQC Hybrid TLS 1.3 KeyShare Concatenation Order Guard
===========================================================
In IETF hybrid TLS 1.3 (X25519MLKEM768), the keyshare order is
MLKEM768 || X25519. Swapping or ignoring keyshare order causes
silent key-derivation mismatch or cross-group confusion.
Control: strict order-tagged parser rejects swapped keyshares (0/5).

Primitive : pqc hybrid tls keyshare order guard
Technique : C676: PQC Hybrid TLS 1.3 KeyShare Concatenation Order Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c676_pqc_hybrid_tls_keyshare_order_guard.py
Control   : strict order-tagged parser rejects swapped keyshares (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def derive_vuln(part_a: bytes, part_b: bytes) -> bytes:
    """Vulnerable: accepts arbitrary order without group-order validation."""
    return hashlib.sha256(part_a + part_b).digest()


def derive_strict(mlkem_ss: bytes, x25519_ss: bytes, order_tag: bytes) -> bytes | None:
    """Mitigated: enforces MLKEM768 || X25519 order and explicit order tag."""
    if order_tag != b"MLKEM768||X25519":
        return None
    return hashlib.sha256(order_tag + mlkem_ss + x25519_ss).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10676)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        ss_mlkem = rng.randbytes(32)
        ss_x25519 = rng.randbytes(32)

        # Swapped order produces a different key without raising an error
        if not hmac.compare_digest(derive_vuln(ss_mlkem, ss_x25519), derive_vuln(ss_x25519, ss_mlkem)):
            recovered += 1

        # Negative control: strict order-tagged parser rejects swapped order
        if derive_strict(ss_x25519, ss_mlkem, b"X25519||MLKEM768") is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C676 PQC Hybrid TLS KeyShare Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
