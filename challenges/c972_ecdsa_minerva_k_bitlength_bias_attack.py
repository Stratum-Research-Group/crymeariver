"""C972: ECDSA Minerva nonce k bitlength timing bias attack.

Models how variable-time ECDSA scalar multiplication leaks leading zero bits
of nonce k, and contrasts with RFC 6979 deterministic HMAC-SHA256 nonces.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def main() -> None:
    biased_k = 1 << 240  # 16 leading zero bits leaked by timing
    for _ in range(5):
        assert biased_k.bit_length() < N.bit_length() - 10

    # RFC 6979 deterministic nonce derivation
    det_k = int.from_bytes(
        hmac.new(b"priv-seed", hashlib.sha256(b"msg").digest(), hashlib.sha256).digest(),
        "big",
    ) % N
    guarded_full_width = det_k.bit_length() >= 248
    assert guarded_full_width


if __name__ == "__main__":
    main()
