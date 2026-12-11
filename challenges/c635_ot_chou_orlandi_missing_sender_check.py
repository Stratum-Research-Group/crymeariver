#!/usr/bin/env python3
"""
C635: Chou-Orlandi Simplest OT Missing Receiver Point Validation
================================================================
Vulnerable behavior:
  In Chou-Orlandi 1-out-of-2 Oblivious Transfer (OT), the sender publishes
  `A = g^a mod P` and the receiver sends `B = g^b` (choice 0) or
  `B = A * g^b` (choice 1). The sender derives `k0 = H(B^a)` and
  `k1 = H((B * A^{-1})^a)` to encrypt `m0, m1`. If the sender fails to
  check that `B != 1` and `B != A` (and `B^Q == 1`), a malicious receiver
  sends `B = 1` (identity) so `k0 = H(1^a) = H(1)` is trivially known,
  or sends `B = A` so `k1 = H(1)` is trivially known while `k0 = H(A^a)`
  can be predicted if `a` is reused—breaking receiver-side 1-of-2 privacy.

Fix:
  Strictly validate `1 < B < P - 1`, `B != A`, and `pow(B, Q, P) == 1`
  before deriving `(k0, k1)`.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def kdf_ot(elem: int) -> bytes:
    return hashlib.sha256(b"OT-KEY|" + str(elem).encode()).digest()


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def sender_ot_vulnerable(a: int, A: int, B: int, m0: bytes, m1: bytes) -> tuple[bytes, bytes]:
    k0 = kdf_ot(pow(B, a, P))
    k1 = kdf_ot(pow((B * pow(A, -1, P)) % P, a, P))
    return xor_bytes(m0, k0), xor_bytes(m1, k1)


def sender_ot_fixed(a: int, A: int, B: int, m0: bytes, m1: bytes) -> tuple[bytes, bytes]:
    if not (1 < B < P - 1) or B == A or pow(B, Q, P) != 1:
        raise ValueError("Invalid OT receiver choice point B")
    return sender_ot_vulnerable(a, A, B, m0, m1)


def main():
    rng = seeded_rng(426)
    a = rng.randrange(2, Q)
    A = pow(G, a, P)
    m0 = b"SECRET_MESSAGE_ZERO_000000000000"
    m1 = b"SECRET_MESSAGE_ONE__111111111111"

    # Attack: malicious receiver sends B = 1 -> k0 = H(1) without knowing b!
    c0, c1 = sender_ot_vulnerable(a, A, 1, m0, m1)
    assert xor_bytes(c0, kdf_ot(1)) == m0

    # And sending B = A -> k1 = H(1)!
    c0_b, c1_b = sender_ot_vulnerable(a, A, A, m0, m1)
    assert xor_bytes(c1_b, kdf_ot(1)) == m1

    # Fix: sender rejects B = 1 and B = A
    for bad_B in (1, A, P - 1):
        rejected = False
        try:
            sender_ot_fixed(a, A, bad_B, m0, m1)
        except ValueError:
            rejected = True
        assert rejected, f"Fixed OT must reject bad B={bad_B}"

    # Honest choice b=0 works
    b = rng.randrange(2, Q)
    B_honest = pow(G, b, P)
    hc0, _ = sender_ot_fixed(a, A, B_honest, m0, m1)
    assert xor_bytes(hc0, kdf_ot(pow(A, b, P))) == m0

    print("c635_ot_chou_orlandi_missing_sender_check: B=1 and B=A collapsed OT keys to H(1), subgroup+exclusion fix rejects PASS")
    return {"vuln_collapsed": True, "fixed_rejected": True}


if __name__ == "__main__":
    main()
