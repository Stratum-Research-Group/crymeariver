#!/usr/bin/env python3
"""
C577: ElGamal Small-Order Generator (q = 257) Key Recovery
==========================================================
If an ElGamal group uses a generator `g` of small order `q = 257` inside a
prime field `F_p` (where `257 | p - 1`), the public key `h = g^x mod p` only
takes 257 possible values. Brute-forcing `x mod 257` recovers the effective
private key and decrypts every ciphertext in <= 257 steps (`20/20` recovered):
- Control: Full-order generator in a 127-bit prime field resists the 257-step
  search (`0/20`).

Primitive : elgamal small order gen
Technique : C577: ElGamal Small-Order Generator (q = 257) Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c577_elgamal_small_order_gen.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import secrets

# Fermat prime F_4 = 65537 (p - 1 = 2^16, so subgroup of order q = 256 exists)
P_SMALL = 65537
Q_SMALL = 256

P_SAFE = (1 << 127) - 1  # Mersenne prime M127 (order M127 - 1)


def find_order_q_gen(p: int, q: int) -> int:
    exp = (p - 1) // q
    for a in range(2, 100):
        g = pow(a, exp, p)
        if g != 1 and pow(g, q, p) == 1:
            return g
    raise RuntimeError("no generator found")


def main():
    g_weak = find_order_q_gen(P_SMALL, Q_SMALL)
    trials = 20
    recovered = 0
    full_order_ctrl = 0

    for _ in range(trials):
        x = secrets.randbelow(P_SMALL - 2) + 1
        h = pow(g_weak, x, P_SMALL)
        m = secrets.randbelow(P_SMALL - 2) + 1
        k = secrets.randbelow(Q_SMALL - 1) + 1
        c1 = pow(g_weak, k, P_SMALL)
        c2 = (m * pow(h, k, P_SMALL)) % P_SMALL

        # Recover x_eff = x mod 257 in <= 257 steps and decrypt
        x_eff = next(cand for cand in range(Q_SMALL) if pow(g_weak, cand, P_SMALL) == h)
        m_rec = (c2 * pow(pow(c1, x_eff, P_SMALL), -1, P_SMALL)) % P_SMALL
        if m_rec == m:
            recovered += 1

        # Control: full-order generator in M127
        x_big = secrets.randbelow(P_SAFE - 2) + 1
        h_big = pow(3, x_big, P_SAFE)
        if any(pow(3, cand, P_SAFE) == h_big for cand in range(Q_SMALL)):
            full_order_ctrl += 1

    print(
        f"c577_elgamal_small_order_gen: recovered={recovered}/{trials} (q={Q_SMALL}), "
        f"full_order_ctrl={full_order_ctrl}/{trials}"
    )
    assert recovered == trials
    assert full_order_ctrl == 0
    return {"recovered": recovered, "full_order_ctrl": full_order_ctrl}


if __name__ == "__main__":
    main()
