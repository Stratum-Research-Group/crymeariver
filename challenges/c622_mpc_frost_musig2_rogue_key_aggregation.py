#!/usr/bin/env python3
"""
C622: Naive Schnorr Multi-Sig Rogue-Key Attack vs. MuSig2/FROST KeyAgg
======================================================================
In naive Schnorr multi-signature aggregation X_agg = X_1 * X_2 (multiplicative
group), an attacker seeing victim's public key X_1 chooses secret d and
registers rogue key X_2 = g^d * X_1^{-1}. Then X_agg = X_1 * X_2 = g^d, letting
the attacker forge group signatures alone without X_1's cooperation!
Fix: MuSig2 KeyAgg weighting X_agg = X_1^{a_1} * X_2^{a_2} with a_i = H(L || X_i).
"""

KIND = "model"
import hashlib


def h_mod(data: bytes, q: int) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % q


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4

    # Honest victim key
    x1 = 42424242
    X1 = pow(g, x1, p)

    # Rogue-key attacker chooses d and sets X2 = g^d * X1^{-1} mod p
    d_evil = 13371337
    X2_rogue = (pow(g, d_evil, p) * pow(X1, -1, p)) % p

    # Naive aggregation: X_agg == g^d_evil -> attacker signs alone!
    X_agg_naive = (X1 * X2_rogue) % p
    assert X_agg_naive == pow(g, d_evil, p)

    # MuSig2 KeyAgg: a_i = H(L || X_i) prevents cancellation!
    L = f"{X1}|{X2_rogue}".encode()
    a1 = h_mod(L + f"|{X1}".encode(), q)
    a2 = h_mod(L + f"|{X2_rogue}".encode(), q)
    X_agg_musig2 = (pow(X1, a1, p) * pow(X2_rogue, a2, p)) % p
    assert X_agg_musig2 != pow(g, d_evil, p)
    assert X_agg_musig2 != pow(g, (a2 * d_evil) % q, p)

    print(
        "c622_mpc_frost_musig2_rogue_key_aggregation_attack: rogue key X2=g^d*X1^-1 cancelled victim "
        "in naive multisig; MuSig2 KeyAgg coefficients a_i=H(L||X_i) block PASS"
    )
    return {"challenge": "C622", "status": "PASS"}


if __name__ == "__main__":
    main()
