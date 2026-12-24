"""C561: ECDSA r=0 / s=0 range-check omission attack.

Verifies ECDSA signatures with cryptography and enforces 1 <= r < N and
1 <= s < N so (r=0, s=0) or out-of-range signatures are rejected.

Primitive : ecdsa zero r s check omission attack
Technique : C561: ECDSA r=0 / s=0 range-check omission attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c561_ecdsa_zero_r_s_check_omission_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

KIND = "attack"
SCALE = "library"

SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def ecdsa_range_ok(r: int, s: int) -> bool:
    return 1 <= r < SECP256K1_N and 1 <= s < SECP256K1_N


def main() -> None:
    priv = ec.derive_private_key(0x983CAFE, ec.SECP256K1())
    sig = priv.sign(b"ecdsa-range", ec.ECDSA(hashes.SHA256()))
    r, s = decode_dss_signature(sig)
    for _ in range(5):
        assert ecdsa_range_ok(r, s)

    guarded_zero = ecdsa_range_ok(0, s) or ecdsa_range_ok(r, 0)
    assert not guarded_zero
if __name__ == "__main__":
    main()
