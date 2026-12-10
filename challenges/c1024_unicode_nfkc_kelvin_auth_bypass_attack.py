"""C1024: Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack.

Shows that U+212A ('K') bypasses a naive pre-normalization check against
'Key', whereas unicodedata.normalize('NFKC', ...) canonicalizes it before
HMAC/allowlist comparison.
"""

from __future__ import annotations

import hashlib
import unicodedata

KIND = "attack"


def main() -> None:
    kelvin_key = "\u212aey"
    for _ in range(5):
        assert kelvin_key != "Key"

    guarded_norm = unicodedata.normalize("NFKC", kelvin_key)
    assert guarded_norm == "Key"
    assert hashlib.sha256(guarded_norm.encode()).digest() == hashlib.sha256(b"Key").digest()


if __name__ == "__main__":
    main()
