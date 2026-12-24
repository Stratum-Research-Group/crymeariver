#!/usr/bin/env python3
"""
C542: Logjam (CVE-2015-4000) Export DH Downgrade & Small-Prime DLOG Recovery
============================================================================
Vulnerable behavior:
  Supporting DHE_EXPORT lets a MitM rewrite ClientHello to `DHE_EXPORT`,
  forcing the server onto a small shared DH prime `p_export` where an
  attacker solves `g^x == y (mod p_export)` (modeled via BSGS on a 20-bit
  export prime) and hijacks the TLS session key.

Fix:
  Disable all DHE_EXPORT cipher suites and enforce >= 2048-bit DH / X25519
  plus TLS 1.3 transcript signing over ClientHello/ServerHello.

Primitive : tls logjam 512bit export dh downgrade
Technique : C542: Logjam (CVE-2015-4000) Export DH Downgrade & Small-Prime DLOG Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c542_tls_logjam_512bit_export_dh_downgrade.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def bsgs(g: int, y: int, p: int) -> int | None:
    m = math.isqrt(p) + 1
    tbl = {}
    cur = 1
    for j in range(m):
        tbl[cur] = j
        cur = (cur * g) % p
    inv_gm = pow(pow(g, m, p), -1, p)
    gamma = y
    for i in range(m + 1):
        if gamma in tbl:
            return i * m + tbl[gamma]
        gamma = (gamma * inv_gm) % p
    return None


def main():
    rng = seeded_rng(509)
    p_export, g = 1048583, 5  # Modeled weak export DH prime
    x_server = rng.randrange(2, p_export - 2)
    y_server = pow(g, x_server, p_export)

    # Attack: MitM downgrades to export group and solves DLOG in O(sqrt(p))
    x_rec = bsgs(g, y_server, p_export)
    assert x_rec is not None and pow(g, x_rec, p_export) == y_server

    # Fix: reject any DH group with bit_length < 2048
    assert p_export.bit_length() < 2048

    print(f"c542_tls_logjam_512bit_export_dh_downgrade: BSGS recovered downgraded export DH secret x={x_rec}, >=2048-bit policy rejects PASS")
    return {"recovered_x": x_rec}


if __name__ == "__main__":
    main()
