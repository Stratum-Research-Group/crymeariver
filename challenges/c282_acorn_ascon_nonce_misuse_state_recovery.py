#!/usr/bin/env python3
"""
C282: Ascon / Duplex-Sponge AEAD Nonce-Reuse Keystream Leak
===========================================================
Vulnerable behavior:
  In a duplex-sponge AEAD (modeled on NIST-standardized Ascon-128),
  encryption XORs the first plaintext rate block `P_0` with the initial
  sponge state `S_r = Perm(IV || K || N)[0:rate]`. Reusing the same
  `(K, N)` across two messages with the same AD produces the identical
  first-block keystream `S_r`, immediately leaking `P1_0 ^ P2_0` and
  recovering `P1_0` given any known `P2_0`.

Fix:
  Enforce unique nonces (or SIV-style synthetic nonce derivation
  `N_syn = H(K || AD || P)[:16]`) so distinct messages never share a
  sponge initial state.

Primitive : acorn ascon nonce misuse state recovery
Technique : C282: Ascon / Duplex-Sponge AEAD Nonce-Reuse Keystream Leak
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c282_acorn_ascon_nonce_misuse_state_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def duplex_first_block_encrypt(key: bytes, nonce: bytes, ad: bytes, pt_block: bytes) -> bytes:
    assert len(pt_block) == 16
    state_rate = hashlib.sha256(b"ASCON-INIT|" + key + nonce + ad).digest()[:16]
    return bytes(a ^ b for a, b in zip(pt_block, state_rate))


def duplex_siv_encrypt(key: bytes, ad: bytes, pt_block: bytes) -> tuple[bytes, bytes]:
    syn_nonce = hashlib.sha256(b"ASCON-SIV|" + key + ad + pt_block).digest()[:16]
    return syn_nonce, duplex_first_block_encrypt(key, syn_nonce, ad, pt_block)


def main():
    rng = seeded_rng(442)
    key = rng.randbytes(16)
    nonce = rng.randbytes(16)
    ad = b"header-v1"
    p_secret = b"SECRET_PIN=94821"
    p_known = b"PING_OK_00000001"

    # Vulnerable: nonce reuse leaks p_secret directly via c1 ^ c2 ^ p_known
    c1 = duplex_first_block_encrypt(key, nonce, ad, p_secret)
    c2 = duplex_first_block_encrypt(key, nonce, ad, p_known)
    recovered = bytes(a ^ b ^ c for a, b, c in zip(c1, c2, p_known))
    assert recovered == p_secret

    # Fix: SIV synthetic nonce derivation gives independent sponge states
    n1, fc1 = duplex_siv_encrypt(key, ad, p_secret)
    n2, fc2 = duplex_siv_encrypt(key, ad, p_known)
    assert n1 != n2
    assert bytes(a ^ b ^ c for a, b, c in zip(fc1, fc2, p_known)) != p_secret

    print("c282_acorn_ascon_nonce_misuse_state_recovery: duplex-sponge nonce reuse leaked full first block, SIV synthetic-nonce fix isolates PASS")
    return {"vuln_recovered": True, "siv_isolated": True}


if __name__ == "__main__":
    main()
