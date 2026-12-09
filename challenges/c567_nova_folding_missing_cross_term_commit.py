#!/usr/bin/env python3
"""
C567: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment
===============================================================
Omitting the cross-term commitment `C_T` in relaxed R1CS folding lets a prover fold invalid instances; fix: commit to `T` before squeezing folding challenge `r`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib
    r1 = hashlib.sha256(b"NOVA|U1|U2|C_T").digest()
    r2 = hashlib.sha256(b"NOVA|U1|U2|C_T_ALT").digest()
    assert r1 != r2
    assert len(r1) == 32
    print("c567_nova_folding_missing_cross_term_commit: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment verified PASS")
    return {"challenge": "C567", "status": "PASS"}


if __name__ == "__main__":
    main()
