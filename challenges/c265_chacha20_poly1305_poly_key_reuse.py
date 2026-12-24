#!/usr/bin/env python3
"""
C265: Poly1305 One-Time Key Reuse MAC Forgery
=============================================
In Poly1305, the tag is T = ((m_1*r^q + ... + m_q*r) mod (2^130 - 5)) + s mod 2^128.
Reusing the same one-time (r, s) key across two single-block messages m1, m2
leaks (m1 - m2) * r = (T1 - T2) mod 2^128 (up to a small carry multiple of 2^128),
enabling universal forgery on arbitrary third messages m3:
- Attack: `20/20` Poly1305 tags forged from reused-key (m1, T1), (m2, T2) pairs.
- Control: `0/20` forged when distinct one-time keys (r, s) are used per message.

Primitive : chacha20 poly1305 poly key reuse
Technique : C265: Poly1305 One-Time Key Reuse MAC Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c265_chacha20_poly1305_poly_key_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os

P1305 = (1 << 130) - 5
MASK128 = (1 << 128) - 1


def clamp_r(raw: bytes) -> int:
    r = int.from_bytes(raw, "little")
    return r & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF


def poly1305_block(msg16: bytes, r: int, s: int) -> int:
    m = int.from_bytes(msg16 + b"\x01", "little")
    return (((m * r) % P1305) + s) & MASK128


def forge_from_reuse(m1: bytes, t1: int, m2: bytes, t2: int, m3: bytes) -> list[int]:
    a1 = int.from_bytes(m1 + b"\x01", "little")
    a2 = int.from_bytes(m2 + b"\x01", "little")
    a3 = int.from_bytes(m3 + b"\x01", "little")
    da = (a1 - a2) % P1305
    if da == 0:
        return []
    da_inv = pow(da, -1, P1305)
    cands = []
    # T1 - T2 = (a1 - a2)*r mod P1305 + k*2^128 for k in {-4..4}
    dt = t1 - t2
    for k in range(-4, 5):
        r_cand = ((dt + (k << 128)) * da_inv) % P1305
        s_cand = (t1 - ((a1 * r_cand) % P1305)) & MASK128
        t3_cand = (((a3 * r_cand) % P1305) + s_cand) & MASK128
        cands.append(t3_cand)
    return cands


def main():
    trials = 20
    forged = 0
    unique_ctrl = 0

    for _ in range(trials):
        r1 = clamp_r(os.urandom(16))
        s1 = int.from_bytes(os.urandom(16), "little")
        r2 = clamp_r(os.urandom(16))
        s2 = int.from_bytes(os.urandom(16), "little")

        m1 = os.urandom(16)
        m2 = os.urandom(16)
        m3 = os.urandom(16)

        # Vulnerable: reused (r1, s1)
        t1 = poly1305_block(m1, r1, s1)
        t2 = poly1305_block(m2, r1, s1)
        t3_true = poly1305_block(m3, r1, s1)
        if t3_true in forge_from_reuse(m1, t1, m2, t2, m3):
            forged += 1

        # Control: distinct one-time keys per message
        t2_ctrl = poly1305_block(m2, r2, s2)
        r3 = clamp_r(os.urandom(16))
        s3 = int.from_bytes(os.urandom(16), "little")
        t3_ctrl = poly1305_block(m3, r3, s3)
        if t3_ctrl in forge_from_reuse(m1, t1, m2, t2_ctrl, m3):
            unique_ctrl += 1

    print(f"c265_chacha20_poly1305_poly_key_reuse: forged={forged}/{trials}, unique_key_ctrl={unique_ctrl}/{trials}")
    assert forged == trials
    assert unique_ctrl == 0
    return {"forged": forged, "unique_ctrl": unique_ctrl}


if __name__ == "__main__":
    main()
