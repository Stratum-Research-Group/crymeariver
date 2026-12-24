#!/usr/bin/env python3
"""
C1017: TLS 1.3 PSK Binder Truncation / Modification Attack
===========================================================
Models RFC 8446 Sec. 4.2.11.2: the ClientHello `binders` list must be
authenticated with `HMAC(binder_key, Transcript-Hash(truncated ClientHello))`.
If a server skips binder HMAC verification, an attacker can tamper with the
ClientHello extensions/cipher suites while keeping the PSK identity; verifying
the binder HMAC rejects 100% of tampered ClientHellos.

Primitive : tls13 psk binder truncation
Technique : C1017: TLS 1.3 PSK Binder Truncation / Modification Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1017_tls13_psk_binder_truncation.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def compute_binder(binder_key: bytes, truncated_ch: bytes) -> bytes:
    th = hashlib.sha256(truncated_ch).digest()
    return hmac.new(binder_key, th, hashlib.sha256).digest()


def server_accepts_vuln(binder_key: bytes, truncated_ch: bytes, binder: bytes) -> bool:
    return len(binder) == 32


def server_accepts_strict(binder_key: bytes, truncated_ch: bytes, binder: bytes) -> bool:
    expected = compute_binder(binder_key, truncated_ch)
    return hmac.compare_digest(expected, binder)


def main() -> dict[str, int]:
    rng = seeded_rng(1017)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        binder_key = rng.randbytes(32)
        ch_orig = b"CH|suites=TLS_AES_256_GCM_SHA384|sni=api.example.com|" + rng.randbytes(16)
        binder = compute_binder(binder_key, ch_orig)
        ch_tampered = ch_orig.replace(b"TLS_AES_256_GCM_SHA384", b"TLS_AES_128_GCM_SHA256")

        if server_accepts_vuln(binder_key, ch_tampered, binder):
            recovered += 1
        if server_accepts_strict(binder_key, ch_tampered, binder):
            ctrl_false_pos += 1
        assert server_accepts_strict(binder_key, ch_orig, binder)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1017 TLS 1.3 PSK Binder Truncation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
