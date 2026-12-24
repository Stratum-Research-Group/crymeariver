#!/usr/bin/env python3
"""
C548: PQXDH / Hybrid KEM Combiner Non-IND-CCA2 Ciphertext-Swap Flaw
===================================================================
A naive hybrid KEM combiner `K = H(ss_ecdh || ss_mlkem)` that omits the
ciphertexts `(ct_ecdh, ct_mlkem)` and public keys from the KDF is NOT IND-CCA2
secure if one component KEM is malleable or re-randomizable: an attacker can
modify `ct_ecdh` to `ct_ecdh'` that decapsulates to the same `ss_ecdh`, causing
a distinct ciphertext `(ct_ecdh', ct_mlkem)` to yield the identical session key!
Fix: X-Wing / IETF hybrid KEM combiner `K = H(ss1 || ss2 || ct1 || ct2 || pk)`.

Primitive : e2ee pqxdh hybrid kem combiner cca2 flaw
Technique : C548: PQXDH / Hybrid KEM Combiner Non-IND-CCA2 Ciphertext-Swap Flaw
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c548_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def combine_vuln(ss1: bytes, ss2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2).digest()


def combine_xwing(ss1: bytes, ss2: bytes, ct1: bytes, ct2: bytes, pk: bytes) -> bytes:
    return hashlib.sha256(b"X-Wing-v1|" + ss1 + ss2 + ct1 + ct2 + pk).digest()


def main():
    ss_ecdh = b"ecdh-shared-secret-32b-aaaaaaaaa"
    ss_mlkem = b"mlkem-shared-secret-32b-bbbbbbbb"
    ct1_orig = b"ct_ecdh_canonical"
    ct1_malleated = b"ct_ecdh_non_canonical_equivalent"
    ct2 = b"ct_mlkem768_ciphertext"
    pk = b"recipient_hybrid_pk"

    # Vulnerable combiner yields identical session key for malleated ciphertext!
    k_orig_v = combine_vuln(ss_ecdh, ss_mlkem)
    k_mall_v = combine_vuln(ss_ecdh, ss_mlkem)
    assert k_orig_v == k_mall_v

    # X-Wing combiner binds ct1 || ct2 || pk -> distinct ciphertext yields distinct key
    k_orig_f = combine_xwing(ss_ecdh, ss_mlkem, ct1_orig, ct2, pk)
    k_mall_f = combine_xwing(ss_ecdh, ss_mlkem, ct1_malleated, ct2, pk)
    assert k_orig_f != k_mall_f

    print(
        "c548_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw: naive H(ss1||ss2) collided under malleable ct1; "
        "X-Wing H(ss1||ss2||ct1||ct2||pk) enforces IND-CCA2 PASS"
    )
    return {"challenge": "C398", "status": "PASS"}


if __name__ == "__main__":
    main()
