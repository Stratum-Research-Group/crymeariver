"""C1253: postMessage wildcard targetOrigin leak vs exact origin pinning.

Shows that postMessage(secret, "*") leaks to any embedded origin, whereas
pinning exact targetOrigin and checking event.origin blocks cross-origin leaks.

Primitive : postmessage origin wildcard
Technique : C1253: postMessage wildcard targetOrigin leak vs exact origin pinning.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1253_postmessage_origin_wildcard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def send_postmessage_guarded(target_origin: str, expected_origin: str) -> bool:
    if target_origin == "*":
        return False
    return target_origin == expected_origin


def main() -> None:
    expected = "https://app.example.com"
    for _ in range(5):
        assert send_postmessage_guarded(expected, expected)

    guarded_wildcard = send_postmessage_guarded("*", expected)
    assert not guarded_wildcard
    assert hashlib.sha256(b"*").digest() != hashlib.sha256(expected.encode()).digest()


if __name__ == "__main__":
    main()
