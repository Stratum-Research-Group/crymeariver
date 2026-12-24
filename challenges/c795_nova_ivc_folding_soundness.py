#!/usr/bin/env python3
"""
C795: Nova IVC Folding Soundness (Cross-Term T Binding)
=======================================================
In Nova IVC, the folding challenge r must be derived AFTER committing
to cross-term T: r = H(U_1, U_2, T). Omitting T from r lets a malicious
prover choose T = -(err_1 + r^2 * err_2) / r to cancel R1CS errors.
Control: binding T into r = H(U_1, U_2, T) prevents adaptive cancellation (0/5).

Primitive : nova ivc folding soundness
Technique : C795: Nova IVC Folding Soundness (Cross-Term T Binding)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c795_nova_ivc_folding_soundness.py
Control   : binding T into r = H(U_1, U_2, T) prevents adaptive cancellation (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def h_challenge(data: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10795)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        u1 = rng.randbytes(16)
        u2 = rng.randbytes(16)
        err1 = rng.randrange(1, Q)
        err2 = rng.randrange(1, Q)

        # Vulnerable: r derived without T -> prover adapts T to cancel err1 + r^2*err2
        r_vuln = h_challenge(u1 + u2)
        t_adaptive = (-(err1 + (r_vuln * r_vuln % Q) * err2) * pow(r_vuln, -1, Q)) % Q
        if (err1 + r_vuln * t_adaptive + (r_vuln * r_vuln % Q) * err2) % Q == 0:
            recovered += 1

        # Negative control: r_strict depends on T -> adaptive T invalidates r_strict
        r_strict = h_challenge(u1 + u2 + t_adaptive.to_bytes(8, "big"))
        if (err1 + r_strict * t_adaptive + (r_strict * r_strict % Q) * err2) % Q == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C795 Nova IVC Folding Soundness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
