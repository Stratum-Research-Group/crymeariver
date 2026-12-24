#!/usr/bin/env python3
"""
C704: Cosmos IBC Light Client Untrusted Header Forgery
======================================================
If an IBC Tendermint/CometBFT light client skips checking
ValidatorsHash == trusted.NextValidatorsHash and the 2/3+1 voting-power
threshold, an attacker can submit a forged untrusted header with an
arbitrary AppHash.
Control: strict validator-set hash + 2/3+1 power check rejects it (0/5).

Primitive : cosmos ibc light client untrusted header
Technique : C704: Cosmos IBC Light Client Untrusted Header Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c704_cosmos_ibc_light_client_untrusted_header.py
Control   : strict validator-set hash + 2/3+1 power check rejects it (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_header_vuln(signed_power: int, total_power: int) -> bool:
    return signed_power > 0 and total_power > 0


def verify_header_strict(
    val_hash: bytes,
    trusted_next_val_hash: bytes,
    signed_power: int,
    total_power: int,
) -> bool:
    if not hmac.compare_digest(val_hash, trusted_next_val_hash):
        return False
    return signed_power * 3 > total_power * 2


def main() -> dict[str, int]:
    rng = seeded_rng(10704)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        trusted_next = hashlib.sha256(rng.randbytes(32)).digest()
        forged_val = hashlib.sha256(rng.randbytes(32)).digest()
        while forged_val == trusted_next:
            forged_val = hashlib.sha256(rng.randbytes(32)).digest()
        total_power = 100
        insufficient_power = 10

        if verify_header_vuln(insufficient_power, total_power):
            recovered += 1
        if verify_header_strict(forged_val, trusted_next, insufficient_power, total_power):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C704 Cosmos IBC Untrusted Header: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
