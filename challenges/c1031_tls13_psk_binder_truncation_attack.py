"""C1031: TLS 1.3 PSK binder truncation/mismatch attack.

Computes the TLS 1.3 PSK binder = HMAC-SHA256(binder_key, H(ClientHello))
and verifies that truncating or tampering ClientHello fails hmac.compare_digest.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    binder_key = hashlib.sha256(b"tls13-res-binder").digest()
    ch_body = b"ClientHello:cipher=TLS_AES_256_GCM_SHA384"
    ch_tampered = b"ClientHello:cipher=TLS_AES_128_GCM_SHA256"

    binder = hmac.new(binder_key, hashlib.sha256(ch_body).digest(), hashlib.sha256).digest()
    for _ in range(5):
        assert hmac.compare_digest(
            hmac.new(binder_key, hashlib.sha256(ch_body).digest(), hashlib.sha256).digest(),
            binder,
        )

    guarded_tampered = hmac.compare_digest(
        hmac.new(binder_key, hashlib.sha256(ch_tampered).digest(), hashlib.sha256).digest(),
        binder,
    )
    assert not guarded_tampered


if __name__ == "__main__":
    main()
