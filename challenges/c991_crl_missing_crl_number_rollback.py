#!/usr/bin/env python3
"""
C991: X.509 CRL Missing crlNumber Monotonicity Rollback Attack
================================================================
Models RFC 5280 Sec. 5.2.3 (`crlNumber`): if a relying party verifies only
the CA signature on a CRL without tracking the highest seen `crlNumber`,
an attacker can replay an older signed CRL that predates a certificate's
revocation, making a revoked certificate appear valid. Enforcing
`crl_number > last_seen` blocks CRL rollback 100%.

Primitive : crl missing crl number rollback
Technique : C991: X.509 CRL Missing crlNumber Monotonicity Rollback Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c991_crl_missing_crl_number_rollback.py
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


def sign_crl(ca_key: bytes, crl_num: int, revoked: tuple[int, ...]) -> bytes:
    body = f"crl={crl_num};revoked={','.join(map(str, revoked))}".encode()
    return hmac.new(ca_key, body, hashlib.sha256).digest()


def is_revoked_vuln(ca_key: bytes, crl_num: int, revoked: tuple[int, ...], sig: bytes, cert_id: int) -> bool:
    if not hmac.compare_digest(sign_crl(ca_key, crl_num, revoked), sig):
        return True
    return cert_id in revoked


def is_revoked_strict(
    ca_key: bytes, crl_num: int, last_seen: int, revoked: tuple[int, ...], sig: bytes, cert_id: int
) -> bool | None:
    if crl_num <= last_seen:
        return None  # Reject stale/rolled-back CRL
    if not hmac.compare_digest(sign_crl(ca_key, crl_num, revoked), sig):
        return None
    return cert_id in revoked


def main() -> dict[str, int]:
    rng = seeded_rng(10991)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    ca_key = rng.randbytes(32)

    for _ in range(trials):
        cert_id = rng.randrange(1000, 9999)
        old_num = rng.randint(10, 50)
        new_num = old_num + rng.randint(1, 10)
        old_sig = sign_crl(ca_key, old_num, ())
        _ = sign_crl(ca_key, new_num, (cert_id,))

        # Vulnerable: accepts rolled-back CRL #old_num and reports revoked cert_id as valid (False)
        if not is_revoked_vuln(ca_key, old_num, (), old_sig, cert_id):
            recovered += 1
        # Strict: rejects rolled-back CRL (returns None instead of False)
        if is_revoked_strict(ca_key, old_num, new_num, (), old_sig, cert_id) is False:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C991 CRL Number Rollback: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
