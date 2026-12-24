#!/usr/bin/env python3
"""
C145: Polyglot Hash Collision — Two Opposite Payloads with the EXACT Same Digest
================================================================================
Vulnerable behavior:
  Given a collision `H(C1) == H(C2)` in a weak Merkle-Damgard hash (like
  MD5 / SHA-1), the Merkle-Damgard length-preserving property guarantees
  that `H(C1 || S) == H(C2 || S)` for ANY shared suffix `S`. By putting
  a branch `if block[0] == C1[0]: run_good() else: run_evil()` in `S`,
  two completely opposite programs share the EXACT same hash digest!

Fix:
  Migrate to collision-resistant SHA-256 / SHA-3-256 so no colliding
  prefix pair `(C1, C2)` can be generated.

Primitive : polyglot collision dual execution branch
Technique : C145: Polyglot Hash Collision — Two Opposite Payloads with the EXACT Same Digest
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c145_polyglot_collision_dual_execution_branch.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# 16-bit truncated Merkle-Damgard hash to demonstrate exact collision + polyglot suffix
def weak_md(blocks: list[bytes]) -> bytes:
    st = b"\x00\x00"
    for blk in blocks:
        st = hashlib.sha256(st + blk).digest()[:2]
    return st


def eval_polyglot(blocks: list[bytes], good_marker: int) -> str:
    return "APPROVED_SAFE_ACTION" if blocks[0][0] == good_marker else "MALICIOUS_PAYLOAD_EXEC"


def main():
    # Find colliding first blocks C234 != C2 with C234[0] != C2[0]
    seen: dict[bytes, bytes] = {}
    c1 = c2 = None
    for i in range(10000):
        blk = bytes([i % 256]) + f"BLK{i}".encode()
        h = weak_md([blk])
        if h in seen and seen[h][0] != blk[0]:
            c1, c2 = seen[h], blk
            break
        seen[h] = blk
    assert c1 is not None and c2 is not None

    shared_suffix = b"SHARED_POLYGLOT_DISPATCHER_CODE"
    prog_good = [c1, shared_suffix]
    prog_evil = [c2, shared_suffix]

    # Exact same hash digest, opposite execution results!
    assert weak_md(prog_good) == weak_md(prog_evil)
    assert eval_polyglot(prog_good, c1[0]) == "APPROVED_SAFE_ACTION"
    assert eval_polyglot(prog_evil, c1[0]) == "MALICIOUS_PAYLOAD_EXEC"

    # Fix: full SHA-256 produces completely distinct digests
    assert hashlib.sha256(b"".join(prog_good)).digest() != hashlib.sha256(b"".join(prog_evil)).digest()

    print("c145_polyglot_collision_dual_execution_branch: two opposite payloads shared exact weak-MD digest, SHA-256 fix separates PASS")
    return {"polyglot_collided": True, "sha256_separated": True}


if __name__ == "__main__":
    main()
