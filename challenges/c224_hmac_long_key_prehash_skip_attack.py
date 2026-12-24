"""C224: HMAC long-key (> block_size) prehash-skip attack + RFC 4231 Case 6.

Verifies RFC 4231 Test Case 6 (131-byte key > 64-byte SHA-256 block size)
and shows that skipping the SHA-256(key) prehash produces a wrong MAC.

Primitive : hmac long key prehash skip attack
Technique : C224: HMAC long-key (> block_size) prehash-skip attack + RFC 4231 Case 6.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c224_hmac_long_key_prehash_skip_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    # RFC 4231 Test Case 6
    long_key = b"\xaa" * 131
    msg = b"Test Using Larger Than Block-Size Key - Hash Key First"
    rfc_expected = bytes.fromhex(
        "60e431591ee0b67f0d8a26aacbf5b77f8e0bc6213728c5140546040f0ee37f54"
    )
    std_mac = hmac.new(long_key, msg, hashlib.sha256).digest()
    assert hmac.compare_digest(std_mac, rfc_expected)

    for trunc_len in (60, 61, 62, 63, 64):
        wrong_mac = hmac.new(long_key[:trunc_len], msg, hashlib.sha256).digest()
        assert not hmac.compare_digest(std_mac, wrong_mac)

    prehashed_key = hashlib.sha256(long_key).digest()
    guarded_mac = hmac.new(prehashed_key, msg, hashlib.sha256).digest()
    assert hmac.compare_digest(std_mac, guarded_mac)


if __name__ == "__main__":
    main()
