#!/usr/bin/env python3
"""
C947: DTLS Stateless Cookie-Exchange DoS Guard
=============================================
Skipping DTLS HelloVerifyRequest stateless HMAC cookie validation lets
spoofed-IP ClientHello packets allocate server handshake state.
Control: enforcing HMAC(secret, ip || client_random) rejects spoofed hellos (0/5).

Primitive : dtls cookie exchange stateless dos
Technique : C947: DTLS Stateless Cookie-Exchange DoS Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c947_dtls_cookie_exchange_stateless_dos.py
Control   : enforcing HMAC(secret, ip || client_random) rejects spoofed hellos (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _accepts_dtls(cookie: bytes, expected: bytes, strict: bool) -> bool:
    return True if not strict else hmac.compare_digest(cookie, expected)


def main() -> dict[str, int]:
    rng = seeded_rng(10947)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        server_secret = rng.randbytes(32)
        client_ip = rng.randbytes(4)
        client_rand = rng.randbytes(32)
        expected_cookie = hmac.new(server_secret, client_ip + client_rand, hashlib.sha256).digest()
        spoofed_cookie = b""

        if _accepts_dtls(spoofed_cookie, expected_cookie, strict=False):
            recovered += 1
        if _accepts_dtls(spoofed_cookie, expected_cookie, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C947 DTLS Cookie Exchange DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
