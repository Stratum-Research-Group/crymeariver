"""C922: WebAuthn rpIdHash subdomain mismatch attack.

Computes SHA-256(rpId) for WebAuthn authenticatorData and verifies that a
subdomain rpIdHash (evil.example.com) is rejected when expecting example.com.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    expected_rpid_hash = hashlib.sha256(b"example.com").digest()
    evil_rpid_hash = hashlib.sha256(b"evil.example.com").digest()

    for _ in range(5):
        assert hmac.compare_digest(expected_rpid_hash, hashlib.sha256(b"example.com").digest())
    guarded_match = hmac.compare_digest(evil_rpid_hash, expected_rpid_hash)
    assert not guarded_match


if __name__ == "__main__":
    main()
