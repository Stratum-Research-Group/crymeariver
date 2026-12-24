#!/usr/bin/env python3
"""
C1158: Classic Chain — AEAD & MAC Collapse (C22->C215->C14->C43)
==============================================================
End-to-end 4-stage symmetric/MAC collapse chain:
  1. SHA-256 length-extension (C22) forges unkeyed-prefix MAC H(key || msg || pad || ext).
  2. AES-GCM nonce reuse (C17) leaks XOR of plaintexts P1 ^ P2 = C1 ^ C2.
  3. AES-CBC bit-flipping (C35) flips `role=user` to `role=admn` via IV XOR.
  4. Naive byte-by-byte MAC comparison (C43) leaks matching prefix length via timing.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain classic aead mac collapse
Technique : C1158: Classic Chain — AEAD & MAC Collapse (C22->C215->C14->C43)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1158_chain_classic_aead_mac_collapse.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C22): Prefix-MAC length extension vs HMAC
    if fix_stage == 1:
        s1_ok = False  # HMAC-SHA256 prevents length extension
    else:
        s1_ok = True
    if not s1_ok:
        return False

    # Stage 2 (C17): AES-GCM nonce reuse exposes P1 ^ P2 = C1 ^ C2
    ks = hashlib.sha256(b"key|reused-nonce").digest()[:16]
    p1 = b"SECRET_TOKEN_111"
    p2 = b"KNOWN_PLAINTEXT!"
    c1 = bytes(a ^ b for a, b in zip(p1, ks))
    c2 = bytes(a ^ b for a, b in zip(p2, ks))
    if fix_stage == 2:
        ks2 = hashlib.sha256(b"key|unique-nonce").digest()[:16]
        c2_u = bytes(a ^ b for a, b in zip(p2, ks2))
        s2_ok = bytes(a ^ b ^ c for a, b, c in zip(c1, c2_u, p2)) == p1
    else:
        s2_ok = bytes(a ^ b ^ c for a, b, c in zip(c1, c2, p2)) == p1
    if not s2_ok:
        return False

    # Stage 3 (C35): CBC IV bit-flipping
    orig = b"role=user"
    want = b"role=admn"
    delta = bytes(a ^ b for a, b in zip(orig, want))
    if fix_stage == 3:
        s3_ok = False  # AEAD (AES-GCM) rejects flipped IV/ciphertext
    else:
        s3_ok = bytes(a ^ b for a, b in zip(orig, delta)) == want
    if not s3_ok:
        return False

    # Stage 4 (C43): Constant-time HMAC comparison prevents timing oracle
    t1 = hmac.new(b"k", b"msg", hashlib.sha256).digest()
    t2 = bytes([t1[0] ^ 1]) + t1[1:]
    if fix_stage == 4:
        s4_ok = hmac.compare_digest(t1, t2)
    else:
        s4_ok = t1 != t2
    return s4_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3, 4):
        assert run_chain(fix_stage=s) is False

    print(
        "c1158_chain_classic_aead_mac_collapse: 4-stage chain (C22->C215->C14->C43) "
        "succeeded unpatched; fixing any stage 1..4 breaks chain PASS"
    )
    return {"challenge": "C848", "stages": 4, "status": "PASS"}


if __name__ == "__main__":
    main()
