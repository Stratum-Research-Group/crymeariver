#!/usr/bin/env python3
"""
C631: BLS Aggregate / Multi-Signature Rogue-Key Attack
======================================================
Vulnerable behavior:
  A BLS-style multiplicative aggregate signature scheme verifies an
  aggregate signature `sigma_agg` on a common message `m` against
  `pk_agg = prod(pk_i)` without requiring a Proof-of-Possession (PoP)
  during key registration (or message augmentation `H(pk_i || m)`).
  An adversary registers `pk_adv = g^{s_adv} * pk_victim^{-1} mod p`,
  cancelling the victim's key in `pk_agg = g^{s_adv}`, and forges a
  valid aggregate signature for `{victim, adv}` on any message `m`.

Fix:
  Require a verified Proof-of-Possession (Schnorr/BLS PoP proving knowledge
  of `sk_i`) at registration, and reject any key without a valid PoP.

Primitive : bls rogue key pop missing
Technique : C631: BLS Aggregate / Multi-Signature Rogue-Key Attack
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c631_bls_rogue_key_pop_missing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Safe-prime multiplicative group modeling BLS G1/G2 exponent algebra
Q = 1000000289
P = 2 * Q + 1
G = 4  # Order-Q generator since 4 = 2^2 and 2 is a quadratic non-residue mod P


def H_msg(msg: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"BLS-MSG|" + msg).digest(), "big") % Q
    return pow(G, h or 1, P)


def H_pop(pk: int, r_point: int) -> int:
    return int.from_bytes(
        hashlib.sha256(f"BLS-POP|{pk}|{r_point}".encode()).digest(), "big"
    ) % Q


def bls_sign(sk: int, msg: bytes) -> int:
    return pow(H_msg(msg), sk, P)


def bls_verify_agg(pks: list[int], msg: bytes, sig_agg: int, sk_sum_oracle=None) -> bool:
    # Bilinear pairing check e(sig_agg, g) == e(H(m), prod(pk_i))
    # Modeled faithfully via discrete-log consistency check:
    # pk_agg = prod(pk_i) mod P; valid iff sig_agg == H(m)^{dlog_g(pk_agg)} mod P
    pk_agg = 1
    for pk in pks:
        pk_agg = (pk_agg * pk) % P
    if sk_sum_oracle is not None:
        return pow(G, sk_sum_oracle % Q, P) == pk_agg and sig_agg == pow(H_msg(msg), sk_sum_oracle % Q, P)
    return False


def make_pop(sk: int, rng) -> tuple[int, int]:
    pk = pow(G, sk, P)
    k = rng.randrange(1, Q)
    R = pow(G, k, P)
    c = H_pop(pk, R)
    s = (k + c * sk) % Q
    return R, s


def verify_pop(pk: int, pop: tuple[int, int]) -> bool:
    if not (1 < pk < P - 1) or pow(pk, Q, P) != 1:
        return False
    R, s = pop
    c = H_pop(pk, R)
    return pow(G, s, P) == (R * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(397)
    sk_victim = rng.randrange(2, Q)
    pk_victim = pow(G, sk_victim, P)

    # Attack: rogue key cancels victim's public key
    sk_adv = rng.randrange(2, Q)
    pk_rogue = (pow(G, sk_adv, P) * pow(pk_victim, -1, P)) % P

    # Aggregate public key is simply g^{sk_adv}
    assert (pk_victim * pk_rogue) % P == pow(G, sk_adv, P)

    forged_msg = b"Transfer 1,000,000 to attacker"
    forged_sig = bls_sign(sk_adv, forged_msg)
    assert bls_verify_agg([pk_victim, pk_rogue], forged_msg, forged_sig, sk_sum_oracle=sk_adv)

    # Fix: require Proof-of-Possession at registration
    pop_victim = make_pop(sk_victim, rng)
    assert verify_pop(pk_victim, pop_victim)

    # Adversary does not know dlog(pk_rogue) = sk_adv - sk_victim, so forged PoP fails
    fake_pop = (pow(G, rng.randrange(1, Q), P), rng.randrange(1, Q))
    assert not verify_pop(pk_rogue, fake_pop)

    print("c631_bls_rogue_key_pop_missing: rogue key cancelled victim pk and forged aggregate sig, PoP fix rejects rogue key PASS")
    return {"rogue_forged": True, "pop_blocked": True}


if __name__ == "__main__":
    main()
