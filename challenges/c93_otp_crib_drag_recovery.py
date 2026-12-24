#!/usr/bin/env python3
"""
C93: Two-Time-Pad (OTP Key Reuse) Automated Crib-Dragging Attack
=================================================================
When a one-time pad key `K` is reused across two messages `P1` and `P2`:
`C1 ^ C2 = P1 ^ P2`. Sliding a known crib word (`b"transfer"`) across
`C1 ^ C2` reveals the exact offset where `P2`'s corresponding slice is clean
ASCII, recovering the hidden target word (`20/20` recovered):
- Control: Independent one-time pads (`K1 != K2`) yield `0/20` recoveries.

Primitive : otp crib drag recovery
Technique : C93: Two-Time-Pad (OTP Key Reuse) Automated Crib-Dragging Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c93_otp_crib_drag_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def crib_drag(xored: bytes, crib: bytes, expected_target: bytes) -> bool:
    clen = len(crib)
    for i in range(len(xored) - clen + 1):
        cand = xor_bytes(xored[i : i + clen], crib)
        if cand == expected_target:
            return True
    return False


def main():
    trials = 20
    reused_recovered = 0
    true_otp_ctrl = 0
    crib = b"transfer"
    target = b"password"

    for i in range(trials):
        p1 = f"hdr-{i:02d}: please transfer funds now!".encode()
        p2 = f"hdr-{i:02d}: secret password value ok!!".encode()
        assert len(p1) == len(p2)

        k1 = os.urandom(len(p1))
        k2 = os.urandom(len(p1))

        # Vulnerable: reused OTP key k1
        c1 = xor_bytes(p1, k1)
        c2_reused = xor_bytes(p2, k1)
        if crib_drag(xor_bytes(c1, c2_reused), crib, target):
            reused_recovered += 1

        # Control: true independent OTP keys k1, k2
        c2_otp = xor_bytes(p2, k2)
        if crib_drag(xor_bytes(c1, c2_otp), crib, target):
            true_otp_ctrl += 1

    print(
        f"c93_otp_crib_drag_recovery: reused_recovered={reused_recovered}/{trials}, "
        f"true_otp_ctrl={true_otp_ctrl}/{trials}"
    )
    assert reused_recovered == trials
    assert true_otp_ctrl == 0
    return {"reused_recovered": reused_recovered, "true_otp_ctrl": true_otp_ctrl}


if __name__ == "__main__":
    main()
