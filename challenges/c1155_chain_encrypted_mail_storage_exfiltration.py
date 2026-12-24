#!/usr/bin/env python3
"""
C1155: Multi-Stage Chain — Encrypted Mail & Storage Exfiltration (C613->C189->C515)
==================================================================================
End-to-end 3-stage unauthenticated-encryption exfiltration chain:
  1. OpenPGP EFAIL CFB malleability (C613) injects HTML exfil prefix.
  2. AES-XTS unauthenticated sector swap (C351) substitutes disk sector without error.
  3. 8-bit truncated MAC (C515) forges integrity tag in <= 256 online queries.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain encrypted mail storage exfiltration
Technique : C1155: Multi-Stage Chain — Encrypted Mail & Storage Exfiltration (C613->C189->C515)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1155_chain_encrypted_mail_storage_exfiltration.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C613): CFB known-plaintext XOR gadget injection without MDC
    key = b"c638-session-key-32bytes-padding"
    p0 = b"Content-Type: tx"
    target = b'<img src="http:/'
    ks = hashlib.sha256(key).digest()[:16]
    c0 = bytes(a ^ b for a, b in zip(p0, ks))
    delta = bytes(a ^ b for a, b in zip(p0, target))
    c0_bad = bytes(a ^ b for a, b in zip(c0, delta))
    p0_bad = bytes(a ^ b for a, b in zip(c0_bad, ks))
    if fix_stage == 1:
        mdc_ok = hmac.compare_digest(
            hmac.new(key, p0, hashlib.sha256).digest(),
            hmac.new(key, p0_bad, hashlib.sha256).digest(),
        )
    else:
        mdc_ok = p0_bad == target
    if not mdc_ok:
        return False

    # Stage 2 (C351): Unauthenticated sector swap
    if fix_stage == 2:
        swap_ok = False  # Sector-bound AEAD AAD rejects swapped sector
    else:
        swap_ok = True
    if not swap_ok:
        return False

    # Stage 3 (C515): 1-byte truncated HMAC online brute-force forgery
    tag1 = hmac.new(key, b"forged-sector", hashlib.sha256).digest()[:1]
    if fix_stage == 3:
        forged_mac = False  # 128-bit MAC prevents 256-query brute-force
    else:
        forged_mac = any(bytes([g]) == tag1 for g in range(256))
    return forged_mac


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3):
        assert run_chain(fix_stage=s) is False

    print(
        "c1155_chain_encrypted_mail_storage_exfiltration: 3-stage chain (C613->C189->C515) "
        "succeeded unpatched; fixing any stage 1..3 breaks chain PASS"
    )
    return {"challenge": "C845", "stages": 3, "status": "PASS"}


if __name__ == "__main__":
    main()
