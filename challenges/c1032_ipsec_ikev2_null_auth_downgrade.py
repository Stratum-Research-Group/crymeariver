#!/usr/bin/env python3
"""
C1032: IPsec IKEv2 AUTH_NULL Downgrade Attack
=============================================
Models RFC 7619 (`AUTH_NULL`): if an IKEv2 responder configured for
certificate/PSK authentication also accepts `AUTH_METHOD_NULL`, an active
MITM can downgrade `IKE_AUTH` to `AUTH_NULL` and impersonate any peer
identity. Enforcing an explicit `ALLOWED_AUTH = {"RSA_SIG", "ECDSA_SIG"}`
policy rejects `AUTH_NULL` 100%.

Primitive : ipsec ikev2 null auth downgrade
Technique : C1032: IPsec IKEv2 AUTH_NULL Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1032_ipsec_ikev2_null_auth_downgrade.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
ALLOWED_AUTH = frozenset({"RSA_SIG", "ECDSA_SIG"})


def ike_auth_vuln(auth_method: str, has_valid_sig: bool) -> bool:
    if auth_method == "AUTH_NULL":
        return True
    return auth_method in ALLOWED_AUTH and has_valid_sig


def ike_auth_strict(auth_method: str, has_valid_sig: bool) -> bool:
    return auth_method in ALLOWED_AUTH and has_valid_sig


def main() -> dict[str, int]:
    rng = seeded_rng(1032)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(8)
        if ike_auth_vuln("AUTH_NULL", has_valid_sig=False):
            recovered += 1
        if ike_auth_strict("AUTH_NULL", has_valid_sig=False):
            ctrl_false_pos += 1
        assert ike_auth_strict("ECDSA_SIG", has_valid_sig=True)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1032 IPsec IKEv2 AUTH_NULL Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
