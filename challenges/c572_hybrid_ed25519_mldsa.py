#!/usr/bin/env python3
"""
C572: Post-Quantum Hybrid Signature (Ed25519 + ML-DSA-65).
Demonstrates dual-signature verification combining classical Ed25519 and
FIPS 204 ML-DSA-65, verifying that tampering with either signature causes
hybrid verification to fail (0/10 bypasses).

Primitive : hybrid ed25519 mldsa
Technique : C572: Post-Quantum Hybrid Signature (Ed25519 + ML-DSA-65).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c572_hybrid_ed25519_mldsa.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import ed25519

try:
    from dilithium_py.ml_dsa import ML_DSA_65
    _HAS_DILITHIUM = True
except ImportError:
    _HAS_DILITHIUM = False


def verify_hybrid(ed_pub, ml_pk, msg: bytes, sig_ed: bytes, sig_ml: bytes) -> bool:
    try:
        ed_pub.verify(sig_ed, msg)
    except Exception:
        return False
    return bool(ML_DSA_65.verify(ml_pk, msg, sig_ml))


def main():
    if not _HAS_DILITHIUM:
        print("C572 Hybrid Ed25519+ML-DSA-65: skipped (dilithium-py not installed)")
        return {'skipped': True}
    t0 = time.perf_counter()
    ed_priv = ed25519.Ed25519PrivateKey.generate()
    ed_pub = ed_priv.public_key()
    ml_pk, ml_sk = ML_DSA_65.keygen()

    trials = 10
    ok, tamper_ctrl = 0, 0
    for i in range(trials):
        msg = f"hybrid-sig-{i}".encode()
        sig_ed = ed_priv.sign(msg)
        sig_ml = ML_DSA_65.sign(ml_sk, msg)
        if verify_hybrid(ed_pub, ml_pk, msg, sig_ed, sig_ml):
            ok += 1

        # Negative control: tamper with either Ed25519 or ML-DSA-65 signature
        bad_ed = bytes([sig_ed[0] ^ 1]) + sig_ed[1:]
        bad_ml = bytes([sig_ml[0] ^ 1]) + sig_ml[1:]
        if verify_hybrid(ed_pub, ml_pk, msg, bad_ed, sig_ml) or verify_hybrid(ed_pub, ml_pk, msg, sig_ed, bad_ml):
            tamper_ctrl += 1

    assert ok == trials
    assert tamper_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C572 Hybrid Ed25519+ML-DSA-65 Sig: {ok}/{trials} verified PASS, tamper_bypass={tamper_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
