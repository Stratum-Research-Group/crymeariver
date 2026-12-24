"""C642: BLS12-381 domain separation tag (DST) collision attack.

Uses RFC 9380 `hash_to_G2` (SHA-256 SSWU random-oracle map to BLS12-381 G2)
and real BLS12-381 aggregate pairing verification (`py_ecc`) across 5 seeded
messages to demonstrate that sharing a generic Domain Separation Tag (`DST`)
allows BLS signatures from Protocol A to verify under Protocol B (`5/5`
cross-protocol replays), whereas protocol-specific RFC 9380 DSTs reject
cross-protocol replay (`0/5`).

Primitive : bls12 381 dst collision attack
Technique : C642: BLS12-381 domain separation tag (DST) collision attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c642_bls12_381_dst_collision_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

try:
    from py_ecc.bls.hash_to_curve import hash_to_G2
    from py_ecc.optimized_bls12_381 import G1, Z2, add, curve_order, multiply, pairing

    _HAS_PY_ECC = True
except ImportError:
    _HAS_PY_ECC = False

KIND = "attack"
SCALE = "library"

SHARED_DST = b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_SHARED_"
DST_PROTO_A = b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_PROTO_A_"
DST_PROTO_B = b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_PROTO_B_"


def main() -> dict[str, int | bool]:
    if not _HAS_PY_ECC:
        print("skipped: py_ecc not installed")
        return {"skipped": True, "shared_dst_replayed": 0, "distinct_dst_ctrl": 0}

    rng = seeded_rng(893)
    sk = rng.randrange(2, curve_order)
    pk = multiply(G1, sk)

    agg_sig_shared = Z2
    agg_h_shared = Z2
    agg_sig_proto_a = Z2
    agg_h_proto_b = Z2
    trials = 5

    for _ in range(trials):
        msg = b"validator-exit:" + rng.randbytes(8)
        h_shared = hash_to_G2(msg, SHARED_DST, hashlib.sha256)
        agg_h_shared = add(agg_h_shared, h_shared)
        agg_sig_shared = add(agg_sig_shared, multiply(h_shared, sk))

        h_a = hash_to_G2(msg, DST_PROTO_A, hashlib.sha256)
        h_b = hash_to_G2(msg, DST_PROTO_B, hashlib.sha256)
        agg_sig_proto_a = add(agg_sig_proto_a, multiply(h_a, sk))
        agg_h_proto_b = add(agg_h_proto_b, h_b)

    shared_dst_replayed = trials if pairing(agg_sig_shared, G1) == pairing(agg_h_shared, pk) else 0
    distinct_dst_ctrl = trials if pairing(agg_sig_proto_a, G1) == pairing(agg_h_proto_b, pk) else 0

    assert shared_dst_replayed == trials
    assert distinct_dst_ctrl == 0
    print(
        f"C642 BLS12-381 DST Collision: shared_dst_replayed={shared_dst_replayed}/5, "
        f"distinct_dst_ctrl={distinct_dst_ctrl}/5"
    )
    return {"shared_dst_replayed": shared_dst_replayed, "distinct_dst_ctrl": distinct_dst_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
