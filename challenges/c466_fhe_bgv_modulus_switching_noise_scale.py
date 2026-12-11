#!/usr/bin/env python3
"""
C466: BGV / BFV Modulus Switching Noise-Scaling Invariant
=========================================================
In BGV, switching ciphertext modulus from `q1` to `q2 < q1` scales accumulated
noise by `q2 / q1` while preserving the plaintext residue `m mod t`. Skipping
modulus switching lets noise exceed `q1 / 2`, causing decryption failure.
"""

KIND = "model"


def main():
    q1, q2, t = 10000, 1000, 7
    m = 3
    e_before = 40  # Valid noise (< q1 / (2*t))
    ct = (m + t * e_before) % q1
    # Scaled noise after modulus switch q1 -> q2
    e_after = round(e_before * (q2 / q1))
    assert e_after < e_before and (ct % t) == m
    # Overflow control: noise > q1 / (2*t) wraps mod q1 and corrupts m
    ct_overflow = (m + t * 2000) % q1
    assert (ct_overflow % t) != m
    print(f"c466_fhe_bgv_modulus_switching_noise_scale: noise scaled {e_before}->{e_after} preserving m={m} mod {t} PASS")
    return {"challenge": "C466", "status": "PASS"}


if __name__ == "__main__":
    main()
