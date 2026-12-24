#!/usr/bin/env python3
"""
C1021: QUIC Version Negotiation Downgrade Attack
================================================
Models RFC 9368 (Compatible Version Negotiation): if a QUIC client/server
fails to bind `chosen_version` and `available_versions` into the TLS
`quic_transport_parameters` (or omits version-downgrade detection), an active
MITM can spoof a Version Negotiation packet to force an older QUIC version.
Verifying `version_information` in authenticated transport parameters rejects
downgrades 100%.

Primitive : quic version negotiation downgrade
Technique : C1021: QUIC Version Negotiation Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1021_quic_version_negotiation_downgrade.py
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


def sign_transport_params(key: bytes, chosen_ver: int, offered_vers: tuple[int, ...]) -> bytes:
    msg = f"{chosen_ver}:{','.join(map(str, offered_vers))}".encode()
    return hmac.new(key, msg, hashlib.sha256).digest()


def accept_vn_vuln(chosen_ver: int, supported_vers: tuple[int, ...]) -> bool:
    return chosen_ver in supported_vers


def accept_vn_strict(
    key: bytes,
    chosen_ver: int,
    preferred_ver: int,
    offered_vers: tuple[int, ...],
    auth_tag: bytes,
) -> bool:
    expected = sign_transport_params(key, preferred_ver, offered_vers)
    if not hmac.compare_digest(expected, auth_tag):
        return False
    return chosen_ver == preferred_ver


def main() -> dict[str, int]:
    rng = seeded_rng(1021)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    key = rng.randbytes(32)
    supported = (1, 2)  # v1 and v2

    for _ in range(trials):
        _ = rng.randbytes(4)
        preferred = 2
        downgraded = 1
        tag = sign_transport_params(key, preferred, supported)

        if accept_vn_vuln(downgraded, supported):
            recovered += 1
        if accept_vn_strict(key, downgraded, preferred, supported, tag):
            ctrl_false_pos += 1
        assert accept_vn_strict(key, preferred, preferred, supported, tag)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1021 QUIC Version Negotiation Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
