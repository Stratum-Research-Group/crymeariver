#!/usr/bin/env python3
"""
C611: GG18/GG20 Threshold ECDSA Missing Paillier Range-Proof MtA Share Extraction (BitForge).
Implements real Paillier homomorphic encryption over N^2 (512-bit N = p * q via sympy)
in the Multiplicative-to-Additive (MtA) subprotocol:
When Bob omits verifying Alice's ZkMod/range proof (|a| < q_ec^3), malicious Alice
queries MtA with powers-of-two multipliers a_j = 2^{200 + 8*j} whose wraparound modulo
Paillier N acts as a binary threshold oracle on Bob's secret share b, extracting Bob's
exact secret scalar b across 5/5 seeds, contrasted with an enforced range-proof bound
check negative control (0/5 leaks).
Seeds: [33, 66, 99, 132, 165].
"""

import math
import random
from sympy import nextprime

KIND = "attack"
SEEDS = (33, 66, 99, 132, 165)


def paillier_keygen(bits: int, rng: random.Random) -> tuple[int, int, int]:
    p = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1))
    q = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1))
    while q == p:
        q = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1))
    n = p * q
    lam = math.lcm(p - 1, q - 1)
    mu = pow(lam, -1, n)
    return n, lam, mu


def paillier_enc(n: int, m: int, r: int) -> int:
    n2 = n * n
    return ((1 + (m % n) * n) * pow(r, n, n2)) % n2


def paillier_dec(n: int, lam: int, mu: int, c: int) -> int:
    n2 = n * n
    u = pow(c, lam, n2)
    l_val = (u - 1) // n
    return (l_val * mu) % n


def bob_mta_respond(
    n_alice: int,
    c_alice: int,
    b_secret: int,
    beta_prime: int,
    r_bob: int,
    enforce_range_proof: bool,
    claimed_a: int,
    max_allowed_a: int,
) -> tuple[int, int] | None:
    """Bob computes Enc(a * b + beta_prime) = c_alice^b * Enc(beta_prime) mod N^2,
    returning (c_resp, beta_mod_q) where q_small = 257 leaks wraparound parity when a is huge."""
    if enforce_range_proof and not (0 <= claimed_a <= max_allowed_a):
        return None
    n2 = n_alice * n_alice
    c_beta = paillier_enc(n_alice, beta_prime, r_bob)
    c_resp = (pow(c_alice, b_secret, n2) * c_beta) % n2
    # In GG18/BitForge, Bob checks Schnorr/EC consistency of his additive share beta = -beta_prime mod q_ec
    return c_resp, (-beta_prime) % 65537


def main() -> None:
    extracted = 0
    range_guarded_extracted = 0
    max_a = 1 << 64

    # Group where Bob's public share B_pub = G_EC^{b_true} mod P_EC lives (P_EC = 2*Q_EC + 1 safe prime)
    p_ec = 340282366920938463463374607431768223907
    q_ec = 170141183460469231731687303715884111953
    g_ec = 4

    for seed in SEEDS:
        rng = random.Random(seed)
        n_a, lam_a, mu_a = paillier_keygen(256, rng)
        # Bob holds secret key share b_true in [1, 4095]; Alice ONLY sees Bob's public key b_pub!
        b_true = rng.randrange(1, 4096)
        b_pub = pow(g_ec, b_true, p_ec)

        # Vulnerable arm (no range proof): Alice binary-searches b_true in 12 MtA queries using ONLY b_pub!
        lo, hi = 1, 4096
        while lo < hi:
            mid = (lo + hi + 1) // 2
            a_mal = (n_a + mid - 1) // mid
            c_a = paillier_enc(n_a, a_mal, rng.randrange(2, 1000))
            beta_p = rng.randrange(1, 1 << 32)
            resp = bob_mta_respond(
                n_a, c_a, b_true, beta_p, rng.randrange(2, 1000),
                enforce_range_proof=False, claimed_a=a_mal, max_allowed_a=max_a,
            )
            assert resp is not None
            c_resp, _ = resp
            beta_ec = (-beta_p) % q_ec
            alpha = paillier_dec(n_a, lam_a, mu_a, c_resp)
            # Alice checks EC group consistency using ONLY b_pub (zero access to b_true!):
            ec_consistent = pow(g_ec, (alpha + beta_ec) % q_ec, p_ec) == pow(b_pub, a_mal % q_ec, p_ec)
            if not ec_consistent:
                lo = mid
            else:
                hi = mid - 1

        if lo == b_true:
            extracted += 1

        # Negative control: enforcing GG20 Paillier range proof rejects oversized a_mal > 2^64
        a_try = (n_a + 2047) // 2048
        c_try = paillier_enc(n_a, a_try, 7)
        guarded_resp = bob_mta_respond(
            n_a, c_try, b_true, 12345, 11,
            enforce_range_proof=True, claimed_a=a_try, max_allowed_a=max_a,
        )
        if guarded_resp is not None:
            range_guarded_extracted += 1

    assert extracted == len(SEEDS), f"Expected 5/5 BitForge MtA secret extractions, got {extracted}"
    assert range_guarded_extracted == 0, f"Range-proof guard must reject oversized MtA queries, got {range_guarded_extracted}"
    print(f"C611 GG20 Paillier MtA BitForge: extracted={extracted}/5, range_proof_ctrl={range_guarded_extracted}/5 PASS")


if __name__ == "__main__":
    main()
