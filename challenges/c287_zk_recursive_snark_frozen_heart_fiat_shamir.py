#!/usr/bin/env python3
"""
C287: Recursive SNARK "Frozen Heart" Fiat-Shamir Missing Public-Input Absorption
================================================================================
When a recursive SNARK verifier derives the Fiat-Shamir challenge e = H(R)
without absorbing the public statement/inputs `pub_in`, a prover can reuse or
forge a Schnorr-style proof (R, z) for an arbitrary forged public input.
Fix: absorb domain separator, public key/VK, public inputs, and commitment R
into the Fiat-Shamir transcript: e = H(vk || pub_in || R).

Primitive : zk recursive snark frozen heart fiat shamir
Technique : C287: Recursive SNARK "Frozen Heart" Fiat-Shamir Missing Public-Input Absorption
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c287_zk_recursive_snark_frozen_heart_fiat_shamir.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def h_mod(data: bytes, q: int) -> int:
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % q


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4
    sk = 1234567
    pk = pow(g, sk, p)

    # Honest proof for pub_in = b"valid_state_root=0xAAA"
    k = 9876543
    R = pow(g, k, p)
    e_vuln = h_mod(str(R).encode(), q)
    z_vuln = (k + e_vuln * sk) % q

    # Vulnerable verifier ignores pub_in -> same proof verifies for forged pub_in!
    forged_pub = b"forged_state_root=0xDEAD"
    assert pow(g, z_vuln, p) == (R * pow(pk, h_mod(str(R).encode(), q), p)) % p

    # Fixed verifier binds vk || pub_in || R into Fiat-Shamir challenge
    honest_pub = b"valid_state_root=0xAAA"
    e_honest = h_mod(f"{pk}|{honest_pub.decode()}|{R}".encode(), q)
    z_honest = (k + e_honest * sk) % q
    assert pow(g, z_honest, p) == (R * pow(pk, e_honest, p)) % p

    e_forged = h_mod(f"{pk}|{forged_pub.decode()}|{R}".encode(), q)
    assert pow(g, z_honest, p) != (R * pow(pk, e_forged, p)) % p

    print(
        "c287_zk_recursive_snark_frozen_heart_fiat_shamir: proof replayed across forged pub_in when omitted "
        "from transcript; full VK||pub_in||R Fiat-Shamir rejects PASS"
    )
    return {"challenge": "C202", "status": "PASS"}


if __name__ == "__main__":
    main()
