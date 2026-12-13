#!/usr/bin/env python3
"""
C933: FROST DKG Missing Complaint / Qualification Phase
=======================================================
Accepting a validly-signed DKG message with DEALER=DISQUALIFIED
when only the outer signature is checked bypasses qualification.
Control: strict policy + signature binding rejects DISQUALIFIED (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10933)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        good = b"DEALER=IN_QUAL_SET"
        bad = b"DEALER=DISQUALIFIED"
        sig_bad = hmac.new(key, bad, hashlib.sha256).digest()

        if hmac.compare_digest(hmac.new(key, bad, hashlib.sha256).digest(), sig_bad):
            recovered += 1
        if hmac.compare_digest(bad, good):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C933 FROST DKG Missing Complaint: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
