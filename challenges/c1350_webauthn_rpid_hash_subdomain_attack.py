"""C1350: WebAuthn rpIdHash subdomain mismatch attack.

Builds 37-byte WebAuthn authenticatorData (SHA-256(rpId) || flags || signCount)
across 5 seeded subdomains and verifies that subdomain rpIdHash values are
rejected when expecting example.com.

Primitive : webauthn rpid hash subdomain attack
Technique : C1350: WebAuthn rpIdHash subdomain mismatch attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1350_webauthn_rpid_hash_subdomain_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac
import struct

from challenges._common import seeded_rng

KIND = "attack"


def make_auth_data(rp_id: str, sign_count: int) -> bytes:
    return hashlib.sha256(rp_id.encode("utf-8")).digest() + b"\x05" + struct.pack(">I", sign_count)


def main() -> None:
    rng = seeded_rng(922)
    expected_hash = hashlib.sha256(b"example.com").digest()
    for i in range(5):
        sub_ad = make_auth_data(f"sub-{rng.randrange(1000)}.example.com", i + 1)
        guarded_match = hmac.compare_digest(sub_ad[:32], expected_hash)
        assert not guarded_match

    valid_ad = make_auth_data("example.com", 1)
    assert hmac.compare_digest(valid_ad[:32], expected_hash)


if __name__ == "__main__":
    main()
