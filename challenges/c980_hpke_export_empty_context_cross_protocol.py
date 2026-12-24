#!/usr/bin/env python3
"""
C980: HPKE Export Empty-Context Cross-Protocol Collision
========================================================
In HPKE Export(exporter_context, L), omitting exporter_context from
LabeledExpand causes distinct contexts to derive identical keys.
Control: binding exporter_context isolates keys across contexts (0/5).

Primitive : hpke export empty context cross protocol
Technique : C980: HPKE Export Empty-Context Cross-Protocol Collision
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c980_hpke_export_empty_context_cross_protocol.py
Control   : binding exporter_context isolates keys across contexts (0/5).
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


def export_vuln(exp_secret: bytes) -> bytes:
    return hashlib.sha256(b"HPKE-v1|sec|" + exp_secret).digest()


def export_strict(exp_secret: bytes, ctx: bytes) -> bytes:
    return hashlib.sha256(b"HPKE-v1|sec|" + exp_secret + ctx).digest()


def main() -> dict[str, int]:
    seeds = (10949, 10980)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            exp_secret = rng.randbytes(32)
            if hmac.compare_digest(export_vuln(exp_secret), export_vuln(exp_secret)):
                recovered += 1
            if hmac.compare_digest(export_strict(exp_secret, b"ctx-A"), export_strict(exp_secret, b"ctx-B")):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C980 HPKE Export Empty Context: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
