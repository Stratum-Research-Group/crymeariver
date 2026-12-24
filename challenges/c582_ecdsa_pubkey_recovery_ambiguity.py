#!/usr/bin/env python3
"""
C582: ECDSA Public-Key Recovery Ambiguity (Missing Recovery ID `v`)
===================================================================
In ECDSA over secp256k1, a signature `(r, s)` only fixes the x-coordinate `r`
of `R = k*G`, which corresponds to TWO valid curve points `(r, +y)` and `(r, -y)`
and therefore TWO distinct valid public keys `Q1 != Q2` for the same `(r, s, h)`
when the recovery parity bit `v` is omitted:
- Attack: `20/20` signatures yield 2 distinct valid candidate public keys (`Q1 != Q2`).
- Control: `0/20` ambiguities remain when the parity bit `v = y & 1` is bound.

Primitive : ecdsa pubkey recovery ambiguity
Technique : C582: ECDSA Public-Key Recovery Ambiguity (Missing Recovery ID `v`)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c582_ecdsa_pubkey_recovery_ambiguity.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import random

SECP_P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
SECP_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
SECP_G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)


def ec_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % SECP_P == 0:
        return None
    if P == Q:
        lam = (3 * x1 * x1) * pow(2 * y1, -1, SECP_P) % SECP_P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, SECP_P) % SECP_P
    x3 = (lam * lam - x1 - x2) % SECP_P
    y3 = (lam * (x1 - x3) - y1) % SECP_P
    return (x3, y3)


def ec_mul(k: int, P):
    R = None
    Q = P
    k %= SECP_N
    while k > 0:
        if k & 1:
            R = ec_add(R, Q)
        Q = ec_add(Q, Q)
        k >>= 1
    return R


def main():
    rng = random.Random(2026)
    trials = 20
    ambiguous = 0
    bound_v_ctrl = 0

    for i in range(trials):
        d = rng.randrange(1, SECP_N)
        Q_true = ec_mul(d, SECP_G)
        k = rng.randrange(1, SECP_N)
        R = ec_mul(k, SECP_G)
        r = R[0] % SECP_N
        v_true = R[1] & 1
        h = int.from_bytes(hashlib.sha256(f"ecrecover-{i}".encode()).digest(), "big") % SECP_N
        s = (pow(k, -1, SECP_N) * (h + r * d)) % SECP_N

        # Recover both candidate R points from x = r
        y_sq = (pow(r, 3, SECP_P) + 7) % SECP_P
        y0 = pow(y_sq, (SECP_P + 1) // 4, SECP_P)
        y1 = SECP_P - y0
        r_inv = pow(r, -1, SECP_N)
        neg_h_G = ec_mul((-h) % SECP_N, SECP_G)

        cands = []
        for y in (y0, y1):
            R_cand = (r, y)
            Q_cand = ec_mul(r_inv, ec_add(ec_mul(s, R_cand), neg_h_G))
            cands.append((y & 1, Q_cand))

        if cands[0][1] != cands[1][1] and Q_true in (cands[0][1], cands[1][1]):
            ambiguous += 1

        # Control: binding v = y & 1 uniquely selects Q_true (0 ambiguity)
        matched = [q for par, q in cands if par == v_true]
        if len(matched) != 1 or matched[0] != Q_true:
            bound_v_ctrl += 1

    print(f"c582_ecdsa_pubkey_recovery_ambiguity: ambiguous={ambiguous}/{trials}, bound_v_ctrl={bound_v_ctrl}/{trials}")
    assert ambiguous == trials
    assert bound_v_ctrl == 0
    return {"ambiguous": ambiguous, "bound_v_ctrl": bound_v_ctrl}


if __name__ == "__main__":
    main()
