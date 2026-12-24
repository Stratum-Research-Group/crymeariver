#!/usr/bin/env python3
"""
C301: ChaCha20-Poly1305 Nonce-Reuse Poly1305 Key Recovery & Forgery.
Demonstrates recovering the Poly1305 one-time key (r, s) modulo 2^130 - 5 from
two ciphertexts sharing a ChaCha20-Poly1305 nonce and forging a valid tag for a
chosen ciphertext, paired with a unique-nonce negative control.

Primitive : chacha20 poly1305 nonce reuse
Technique : C301: ChaCha20-Poly1305 Nonce-Reuse Poly1305 Key Recovery & Forgery.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c301_chacha20_poly1305_nonce_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

P1305 = (1 << 130) - 5


def poly1305_eval(r: int, s: int, msg: bytes) -> bytes:
    acc = 0
    for i in range(0, len(msg), 16):
        blk = msg[i : i + 16]
        n = int.from_bytes(blk + b"\x01", "little")
        acc = ((acc + n) * r) % P1305
    tag_int = (acc + s) & ((1 << 128) - 1)
    return tag_int.to_bytes(16, "little")


def main():
    t0 = time.perf_counter()
    key = os.urandom(32)
    aead = ChaCha20Poly1305(key)
    nonce = os.urandom(12)
    # Two 1-block (16-byte) plaintexts with empty AAD under the same nonce
    pt1 = b"MSG_ONE_16_BYTES"
    pt2 = b"MSG_TWO_16_BYTES"
    out1 = aead.encrypt(nonce, pt1, b"")
    out2 = aead.encrypt(nonce, pt2, b"")
    ct1, tag1 = out1[:-16], int.from_bytes(out1[-16:], "little")
    ct2, tag2 = out2[:-16], int.from_bytes(out2[-16:], "little")

    # Poly1305 input for 16-byte ct with empty AAD: ct || len_aad(8B=0) || len_ct(8B=16)
    len_blk = (0).to_bytes(8, "little") + (16).to_bytes(8, "little")
    b1 = int.from_bytes(ct1 + b"\x01", "little")
    b2 = int.from_bytes(ct2 + b"\x01", "little")
    # tag1 = (b1*r^2 + L*r) mod P1305 + s mod 2^128; tag2 = (b2*r^2 + L*r) mod P1305 + s mod 2^128
    # So (b1 - b2)*r^2 ≡ (tag1 - tag2) + k*2^128 (mod P1305) for small k in {-4..4}
    diff_b = (b1 - b2) % P1305
    inv_diff_b = pow(diff_b, -1, P1305)
    forged_pt = b"FORGED_16_BYTES!"
    forged_ct = bytes(a ^ b ^ c for a, b, c in zip(ct1, pt1, forged_pt))
    poly_in_forged = forged_ct + len_blk

    forged_ok = False
    for k in range(-4, 5):
        rhs = (tag1 - tag2 + k * (1 << 128)) % P1305
        r2 = (rhs * inv_diff_b) % P1305
        # P1305 % 4 == 3, so sqrt(r2) = r2^((P1305+1)//4) mod P1305
        r_cand = pow(r2, (P1305 + 1) // 4, P1305)
        for r_try in (r_cand, P1305 - r_cand):
            # Clamped r has top 4 bits of bytes 3,7,11,15 = 0 and bottom 2 bits of bytes 4,8,12 = 0
            if (r_try & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF) != r_try:
                continue
            acc1 = ((b1 * r_try + int.from_bytes(len_blk + b"\x01", "little")) * r_try) % P1305
            s_try = (tag1 - acc1) & ((1 << 128) - 1)
            forged_tag = poly1305_eval(r_try, s_try, poly_in_forged)
            try:
                dec = aead.decrypt(nonce, forged_ct + forged_tag, b"")
                if dec == forged_pt:
                    forged_ok = True
                    break
            except Exception:
                pass
        if forged_ok:
            break

    assert forged_ok, "ChaCha20-Poly1305 nonce-reuse forgery failed"

    # Negative control: unique nonces reject reused-nonce forgery
    unique_ctrl = 0
    for _ in range(10):
        n2 = os.urandom(12)
        try:
            aead.decrypt(n2, forged_ct + forged_tag, b"")
            unique_ctrl += 1
        except Exception:
            pass
    assert unique_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C301 ChaCha20-Poly1305 Nonce-Reuse: recovered (r, s) & forged valid tag PASS, unique_nonce_ctrl={unique_ctrl}/10 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
