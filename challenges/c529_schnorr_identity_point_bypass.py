#!/usr/bin/env python3
"""
C529: Schnorr / EdDSA Missing Identity-Point Rejection (`R = O`, `pk = O`, `s = 0`)
===================================================================================
Demonstrates why signature verifiers MUST explicitly reject the identity point
`O` (encoded as `1` in multiplicative notation) for `R` and `pk`, and `s == 0`:
- Without identity-point checks, `(R = 1, s = 0)` under `pk = 1` satisfies
  `g^0 == 1 * 1^c` for *any* message (`20/20` bypassed).
- Control: Explicit `pk != 1 and R != 1 and 1 <= s < Q` validation rejects
  `100%` of degenerate identity signatures (`0/20`).

Primitive : schnorr identity point bypass
Technique : C529: Schnorr / EdDSA Missing Identity-Point Rejection (`R = O`, `pk = O`, `s = 0`)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c529_schnorr_identity_point_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def verify_sig(pk: int, r: int, s: int, msg: bytes, *, strict: bool) -> bool:
    if strict and (pk == 1 or r == 1 or not (1 <= s < Q)):
        return False
    c = int.from_bytes(hashlib.sha256(r.to_bytes(8, "big") + msg).digest(), "big") % Q
    return pow(G, s, P) == (r * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(392)
    trials = 20
    bypassed_lenient = 0
    bypassed_strict = 0

    for i in range(trials):
        msg = f"degenerate-id-{i}-{rng.randrange(10000)}".encode()
        if verify_sig(1, 1, 0, msg, strict=False):
            bypassed_lenient += 1
        if verify_sig(1, 1, 0, msg, strict=True):
            bypassed_strict += 1

    assert bypassed_lenient == trials
    assert bypassed_strict == 0
    print(f"c529_schnorr_identity_point_bypass: bypassed={bypassed_lenient}/{trials}, strict_id_ctrl={bypassed_strict}/{trials}")


if __name__ == "__main__":
    main()
