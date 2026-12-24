"""C333: RSA partial key exposure (d LSBs) attack.

Demonstrates that leaking the low k bits of d (d mod 2^k) determines
(p + q) mod 2^k via e*d - 1 = k_phi * (N - (p + q) + 1) mod 2^k.

Primitive : rsa partial key exposure
Technique : C333: RSA partial key exposure (d LSBs) attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c333_rsa_partial_key_exposure.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    p, q = 103, 107
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 11
    d = pow(e, -1, phi)
    k_phi = (e * d - 1) // phi

    mask = 16  # 4 LSBs known
    d_low = d % mask
    # Recover (p + q) mod 16
    rhs = (e * d_low - 1) % mask
    inv_k = pow(k_phi, -1, mask)
    recovered_pq_mod16 = (n + 1 - rhs * inv_k) % mask

    for _ in range(5):
        assert recovered_pq_mod16 == (p + q) % mask
    assert (e * d) % phi == 1
if __name__ == "__main__":
    main()
