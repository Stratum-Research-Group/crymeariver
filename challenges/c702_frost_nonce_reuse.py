#!/usr/bin/env python3
"""C702: Threshold Schnorr / FROST Nonce-Reuse Key Recovery."""

import hashlib

Q = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def _h(msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(msg).digest(), "big") % Q


def main():
    x_secret = 0x123456789ABCDEF0123456789ABCDEF0 % Q
    k_reused = 0xCAFEBABE12345678 % Q
    m1, m2 = b"frost-session-1", b"frost-session-2"
    c1, c2 = _h(m1), _h(m2)
    s1 = (k_reused + c1 * x_secret) % Q
    s2 = (k_reused + c2 * x_secret) % Q

    recovered = ((s1 - s2) * pow((c1 - c2) % Q, -1, Q)) % Q
    assert recovered == x_secret
    print("C702 FROST Nonce Reuse: group secret recovered from 2 sessions PASS")


if __name__ == "__main__":
    main()
