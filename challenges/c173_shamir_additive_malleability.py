#!/usr/bin/env python3
"""
C173: Unauthenticated Shamir Secret Sharing Additive Malleability
=================================================================
In plain Shamir 3-of-5 secret sharing over F_p, adding a constant `delta` to
every share `(x_i, y_i) -> (x_i, (y_i + delta) mod p)` shifts the reconstructed
secret from `S` to `(S + delta) mod p` without knowing `S` (`20/20` shifted):
- Control: Feldman VSS commitments `C_k = g^{a_k} mod P` detect modified shares
  (`0/20` accepted).
"""

KIND = "attack"
import secrets

# RFC 3526 768-bit safe prime (P_VSS = 2*Q_VSS + 1, both prime)
P_VSS = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
    "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
    "E485B576625E7EC6F44C42E9A63A3620FFFFFFFFFFFFFFFF",
    16,
)
Q_VSS = (P_VSS - 1) // 2
G_VSS = 4  # quadratic residue -> subgroup of prime order Q_VSS


def eval_poly(coeffs: list[int], x: int, mod: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % mod
    return acc


def lagrange_zero(pts: list[tuple[int, int]], mod: int) -> int:
    total = 0
    for i, (xi, yi) in enumerate(pts):
        num, den = 1, 1
        for j, (xj, _) in enumerate(pts):
            if i != j:
                num = (num * (-xj)) % mod
                den = (den * (xi - xj)) % mod
        total = (total + yi * num * pow(den, -1, mod)) % mod
    return total


def feldman_verify(x: int, y: int, commits: list[int]) -> bool:
    lhs = pow(G_VSS, y, P_VSS)
    rhs = 1
    xp = 1
    for c in commits:
        rhs = (rhs * pow(c, xp, P_VSS)) % P_VSS
        xp = (xp * x) % Q_VSS
    return lhs == rhs


def main():
    trials = 20
    shifted_ok = 0
    vss_bypass = 0

    for _ in range(trials):
        secret = secrets.randbelow(Q_VSS)
        coeffs = [secret, secrets.randbelow(Q_VSS), secrets.randbelow(Q_VSS)]
        shares = [(x, eval_poly(coeffs, x, Q_VSS)) for x in range(1, 6)]
        commits = [pow(G_VSS, c, P_VSS) for c in coeffs]

        delta = secrets.randbelow(Q_VSS - 1) + 1
        malleated = [(x, (y + delta) % Q_VSS) for x, y in shares]
        if lagrange_zero(malleated[:3], Q_VSS) == (secret + delta) % Q_VSS:
            shifted_ok += 1

        if all(feldman_verify(x, y, commits) for x, y in malleated[:3]):
            vss_bypass += 1

    print(
        f"c173_shamir_additive_malleability: shifted={shifted_ok}/{trials}, "
        f"feldman_vss_ctrl={vss_bypass}/{trials}"
    )
    assert shifted_ok == trials
    assert vss_bypass == 0
    return {"shifted_ok": shifted_ok, "vss_bypass": vss_bypass}


if __name__ == "__main__":
    main()
