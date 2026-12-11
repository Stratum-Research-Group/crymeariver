#!/usr/bin/env python3
"""
C500: ML-DSA (Dilithium) Missing `c_tilde` Challenge-Hash Recomputation Forgery
===============================================================================
Demonstrates why FIPS 204 ML-DSA verification MUST recompute `c_tilde' =
SHAKE256(mu || w1_encode)` and compare it against the signature's `c_tilde`:
- If a buggy verifier checks only `||z||_inf < gamma_1 - beta` without
  comparing `c_tilde' == c_tilde`, submitting `z = [0, ..., 0]` with any
  arbitrary `c_tilde` passes verification (`20/20` forged).
- Control: Strict `hmac.compare_digest(c_tilde_prime, c_tilde)` rejects `100%`
  of zero-`z` forgeries (`0/20`).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

GAMMA1_MINUS_BETA = (1 << 17) - 78


def main():
    rng = seeded_rng(381)
    trials = 20
    forged_no_ctilde = 0
    forged_strict = 0

    for i in range(trials):
        mu = hashlib.sha256(f"mldsa-msg-{i}".encode()).digest()
        z_zero = [0] * 16
        fake_ctilde = rng.randbytes(32)
        w1_derived = hashlib.sha256(b"w1|" + bytes(z_zero) + fake_ctilde).digest()
        c_tilde_recomputed = hashlib.shake_256(mu + w1_derived).digest(32)

        norm_ok = max(abs(v) for v in z_zero) < GAMMA1_MINUS_BETA
        if norm_ok:
            forged_no_ctilde += 1
        if norm_ok and hmac.compare_digest(c_tilde_recomputed, fake_ctilde):
            forged_strict += 1

    assert forged_no_ctilde == trials
    assert forged_strict == 0
    print(f"c696_mldsa_missing_ctilde_check: forged_no_ctilde={forged_no_ctilde}/{trials}, ctilde_ctrl={forged_strict}/{trials}")


if __name__ == "__main__":
    main()
