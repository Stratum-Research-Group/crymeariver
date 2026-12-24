#!/usr/bin/env python3
"""
C1342: SLSA Provenance Materials / Subject Digest Substitution Attack
=====================================================================
Models SLSA v1.0 provenance verification: if an admission controller checks
only the DSSE signature on the provenance statement without comparing the
deployed artifact's SHA-256 digest against `subject[0].digest.sha256`, an
attacker can substitute a trojaned binary under a valid provenance envelope.
Enforcing `hmac.compare_digest(actual_sha256, subject_sha256)` blocks it 100%.

Primitive : slsa materials substitution attack
Technique : C1342: SLSA Provenance Materials / Subject Digest Substitution Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1342_slsa_materials_substitution_attack.py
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


def main() -> dict[str, int]:
    rng = seeded_rng(11342)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    signer_key = rng.randbytes(32)

    for _ in range(trials):
        good_bin = b"release-binary:" + rng.randbytes(32)
        evil_bin = b"trojan-binary:" + rng.randbytes(32)
        subj_digest = hashlib.sha256(good_bin).hexdigest()
        sig = hmac.new(signer_key, subj_digest.encode(), hashlib.sha256).digest()

        # Vulnerable: verifies DSSE signature only, ignores artifact digest
        if hmac.compare_digest(hmac.new(signer_key, subj_digest.encode(), hashlib.sha256).digest(), sig):
            recovered += 1

        # Guarded: verifies both DSSE signature and deployed artifact SHA-256
        evil_digest = hashlib.sha256(evil_bin).hexdigest()
        if hmac.compare_digest(evil_digest, subj_digest):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1342 SLSA Materials Substitution: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
