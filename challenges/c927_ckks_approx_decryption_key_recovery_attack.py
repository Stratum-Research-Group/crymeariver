"""C927: CKKS Approximate-Decryption Key-Recovery Attack (Li-Micciancio) & Noise-Flooding Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ckks_decrypt(ct_noise: int, secret_s: int) -> int:
    """Exact-noise leakage (without flooding) leaks secret_s * e_i."""
    return ct_noise * secret_s


def guarded_ckks_decrypt(ct_noise: int, secret_s: int, flooding_noise: int, min_flood_bits: int) -> tuple[bool, int]:
    """Hardened CKKS decryption adds fresh flooding noise >= 2^min_flood_bits."""
    if flooding_noise.bit_length() < min_flood_bits:
        return False, 0
    return True, ct_noise * secret_s + flooding_noise


def main() -> None:
    for trial in range(5):
        s = int.from_bytes(hashlib.sha256(f"ckks-{trial}".encode()).digest()[:2], "big") | 1
        leak = vulnerable_ckks_decrypt(ct_noise=7, secret_s=s)
        assert leak // 7 == s
        ok, _ = guarded_ckks_decrypt(ct_noise=7, secret_s=s, flooding_noise=1 << 40, min_flood_bits=40)
        ok_weak, _ = guarded_ckks_decrypt(ct_noise=7, secret_s=s, flooding_noise=3, min_flood_bits=40)
        ctrl_blocked = ok and not ok_weak
        assert ctrl_blocked
    print("C927 CKKS Approximate-Decryption Key-Recovery Attack & Noise-Flooding Guard: verified PASS")


if __name__ == "__main__":
    main()
