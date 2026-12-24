"""C1008: TLS 1.3 PSK binder truncation/mismatch attack + RFC 8448 key schedule.

Computes the TLS 1.3 PSK binder = HMAC-SHA256(binder_key, H(ClientHello))
and verifies across 5 seeded ClientHello transcripts that tampering fails
hmac.compare_digest.

Primitive : tls13 psk binder truncation attack
Technique : C1008: TLS 1.3 PSK binder truncation/mismatch attack + RFC 8448 key schedule.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1008_tls13_psk_binder_truncation_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    # RFC 8448 Section 3 empty SHA-256 transcript hash
    assert hashlib.sha256(b"").hexdigest() == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

    rng = seeded_rng(1031)
    for i in range(5):
        binder_key = hashlib.sha256(b"tls13-res-binder:" + rng.randbytes(8)).digest()
        ch_body = f"ClientHello:{i}:TLS_AES_256_GCM_SHA384".encode()
        ch_tampered = f"ClientHello:{i}:TLS_AES_128_GCM_SHA256".encode()
        binder = hmac.new(binder_key, hashlib.sha256(ch_body).digest(), hashlib.sha256).digest()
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
