#!/usr/bin/env python3
"""
C576: ECDSA Cross-User Nonce Reuse Attack
=========================================
When two different users Alice (`d_A`) and Bob (`d_B`) accidentally sign with
the exact same ECDSA nonce `k` (e.g., identical broken RNG seed or VM snapshot
rollback):
- Alice knows her own private key `d_A`, so she computes
  `k = (z_A + r * d_A) * s_A^(-1) mod n` and immediately extracts Bob's 256-bit
  private key `d_B = (s_B * k - z_B) * r^(-1) mod n` (`20/20` recovered).
- Control: Independent per-user CSPRNG nonces yield `0/20` recovered.

Primitive : ecdsa cross user nonce reuse
Technique : C576: ECDSA Cross-User Nonce Reuse Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c576_ecdsa_cross_user_nonce_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import secrets

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def main():
    trials = 20
    recovered = 0
    csprng_ctrl = 0

    for _ in range(trials):
        d_a = secrets.randbelow(P256_N - 1) + 1
        d_b = secrets.randbelow(P256_N - 1) + 1
        z_a = secrets.randbelow(P256_N)
        z_b = secrets.randbelow(P256_N)
        r = secrets.randbelow(P256_N - 1) + 1

        # Vulnerable: Alice and Bob share nonce k
        k_shared = secrets.randbelow(P256_N - 1) + 1
        s_a = (pow(k_shared, -1, P256_N) * (z_a + r * d_a)) % P256_N
        s_b = (pow(k_shared, -1, P256_N) * (z_b + r * d_b)) % P256_N

        k_rec = ((z_a + r * d_a) * pow(s_a, -1, P256_N)) % P256_N
        d_b_rec = ((s_b * k_rec - z_b) * pow(r, -1, P256_N)) % P256_N
        if d_b_rec == d_b:
            recovered += 1

        # Control: independent per-user CSPRNG nonces
        k_a = secrets.randbelow(P256_N - 1) + 1
        k_b = secrets.randbelow(P256_N - 1) + 1
        sa_c = (pow(k_a, -1, P256_N) * (z_a + r * d_a)) % P256_N
        sb_c = (pow(k_b, -1, P256_N) * (z_b + r * d_b)) % P256_N
        k_rec_c = ((z_a + r * d_a) * pow(sa_c, -1, P256_N)) % P256_N
        d_b_rec_c = ((sb_c * k_rec_c - z_b) * pow(r, -1, P256_N)) % P256_N
        if d_b_rec_c == d_b:
            csprng_ctrl += 1

    print(
        f"c576_ecdsa_cross_user_nonce_reuse: bob_key_recovered={recovered}/{trials}, "
        f"csprng_ctrl={csprng_ctrl}/{trials}"
    )
    assert recovered == trials
    assert csprng_ctrl == 0
    return {"recovered": recovered, "csprng_ctrl": csprng_ctrl}


if __name__ == "__main__":
    main()
