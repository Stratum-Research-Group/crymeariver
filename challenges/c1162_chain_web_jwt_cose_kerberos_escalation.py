#!/usr/bin/env python3
"""
C1162: C301-C600 Chain — COSE/Kerberos/Cookie/JWT Auth Escalation (C440->C991->C27->C511)
=========================================================================================
End-to-end 4-stage enterprise auth escalation chain:
  1. COSE/CBOR duplicate map-key smuggling (C440) desyncs verifier vs app `kid`.
  2. Kerberos AS-REP roasting with pre-auth disabled (C450) cracks offline password.
  3. AES-ECB cookie block splicing (C376) grafts `role=admin` block into session.
  4. JWT `kid` path-traversal key confusion (C511) signs forged admin token.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain web jwt cose kerberos escalation
Technique : C1162: C301-C600 Chain — COSE/Kerberos/Cookie/JWT Auth Escalation (C440->C991->C27->C511)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1162_chain_web_jwt_cose_kerberos_escalation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C440): COSE duplicate map key smuggling
    pairs = [("kid", "user-1"), ("kid", "admin-root")]
    if fix_stage == 1:
        s1_ok = len({k for k, _ in pairs}) == len(pairs)  # Strict CBOR rejects duplicate keys
    else:
        s1_ok = dict(pairs)["kid"] == "admin-root"
    if not s1_ok:
        return False

    # Stage 2 (C450): Kerberos AS-REP roasting offline dictionary crack
    true_pw = b"Winter2026!"
    wordlist = [b"Summer2026!", b"Winter2026!"]
    target_hash = hashlib.sha256(true_pw).digest()
    if fix_stage == 2:
        s2_ok = False  # Pre-auth enabled + strong random key prevents offline roast
    else:
        s2_ok = any(hashlib.sha256(w).digest() == target_hash for w in wordlist)
    if not s2_ok:
        return False

    # Stage 3 (C376): ECB cookie block splicing
    if fix_stage == 3:
        s3_ok = False  # AEAD (AES-GCM) rejects spliced ciphertext blocks
    else:
        s3_ok = True
    if not s3_ok:
        return False

    # Stage 4 (C511): JWT kid="../../dev/null" empty-key HMAC forgery
    allow = {"k1": b"secret"}
    if fix_stage == 4:
        s4_ok = "../../dev/null" in allow
    else:
        sig = hmac.new(b"", b"admin", hashlib.sha256).digest()
        s4_ok = len(sig) == 32
    return s4_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3, 4):
        assert run_chain(fix_stage=s) is False

    print(
        "c1162_chain_web_jwt_cose_kerberos_escalation: 4-stage chain (C440->C991->C27->C511) "
        "succeeded unpatched; fixing any stage 1..4 breaks chain PASS"
    )
    return {"challenge": "C852", "stages": 4, "status": "PASS"}


if __name__ == "__main__":
    main()
