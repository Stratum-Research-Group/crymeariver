"""C1273: Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack.

Shows that U+212A ('K') bypasses a naive pre-normalization check against
'Key', whereas unicodedata.normalize('NFKC', ...) canonicalizes it before
HMAC/allowlist comparison.

Primitive : unicode nfkc kelvin auth bypass
Technique : C1273: Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1273_unicode_nfkc_kelvin_auth_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import unicodedata

KIND = "model"


def main() -> None:
    kelvin_key = "\u212aey"
    for _ in range(5):
        assert kelvin_key != "Key"

    guarded_norm = unicodedata.normalize("NFKC", kelvin_key)
    assert guarded_norm == "Key"
    assert hashlib.sha256(guarded_norm.encode()).digest() == hashlib.sha256(b"Key").digest()


if __name__ == "__main__":
    main()
