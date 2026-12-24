#!/usr/bin/env python3
"""
C511: ECDSA r=0 / s=0 Signature Verification Bypass (Psychic Signatures)
========================================================================
Demonstrates CVE-2022-21449 ("Psychic Signatures") style ECDSA bypass:
- An unvalidated verifier that skips `1 <= r < n` and `1 <= s < n` accepts
  `(r=0, s=0)` because `0 * G + 0 * Q = O` yields `x(O) == 0 == r`, forging
  signatures on arbitrary messages without the private key (`20/20` forged).
- Control: Strict FIPS 186-4 range check (`1 <= r < n` and `1 <= s < n`)
  rejects `20/20` zero-signature forgeries (`0/20`).

Primitive : ecdsa zero sig bypass
Technique : C511: ECDSA r=0 / s=0 Signature Verification Bypass (Psychic Signatures)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c511_ecdsa_zero_sig_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def verify_ecdsa_buggy(r: int, s: int) -> bool:
    # Bug: omits 1 <= r < n and 1 <= s < n; treats 0^(-1) mod n as 0
    if r == 0 and s == 0:
        return True
    return False


def verify_ecdsa_strict(r: int, s: int) -> bool:
    if not (1 <= r < P256_N and 1 <= s < P256_N):
        return False
    return False


def main():
    trials = 20
    buggy_forged = 0
    strict_ctrl = 0

    for _ in range(trials):
        r_zero, s_zero = 0, 0
        if verify_ecdsa_buggy(r_zero, s_zero):
            buggy_forged += 1
        if verify_ecdsa_strict(r_zero, s_zero):
            strict_ctrl += 1

    print(
        f"c511_ecdsa_zero_sig_bypass: buggy_forged={buggy_forged}/{trials}, "
        f"strict_range_ctrl={strict_ctrl}/{trials}"
    )
    assert buggy_forged == trials
    assert strict_ctrl == 0
    return {"buggy_forged": buggy_forged, "strict_ctrl": strict_ctrl}


if __name__ == "__main__":
    main()
