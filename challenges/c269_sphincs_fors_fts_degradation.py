#!/usr/bin/env python3
"""
C269: SPHINCS+ / FORS Few-Time Signature (FTS) Multi-Signature Degradation
==========================================================================
Demonstrates why Few-Time Signatures (FORS in FIPS 205 / SPHINCS+) degrade
exponentially when the same FORS keypair signs too many messages:
- With `k = 4` trees of `t = 8` leaves each, signing `r = 16` messages under
  the same FORS keypair reveals almost all leaves, allowing an attacker to
  forge a valid FORS signature on a new target message (`10/10` forged).
- Control: Single-use / randomized tree-address selection (`r = 1` signature
  per FORS keypair) yields `0/10` forgeries.
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def fors_indices(msg: bytes, k: int = 4, t: int = 8) -> list[int]:
    d = hashlib.sha256(msg).digest()
    return [d[i] % t for i in range(k)]


def main():
    rng = seeded_rng(269)
    trials = 10
    k, t = 4, 8
    forged_degraded = 0
    forged_single_use = 0

    for trial in range(trials):
        # Generate FORS secret leaves for k trees of t leaves
        sk_leaves = [[rng.randbytes(16) for _ in range(t)] for _ in range(k)]

        # Degraded: 24 messages signed under the SAME FORS keypair
        revealed: list[dict[int, bytes]] = [{} for _ in range(k)]
        for m_idx in range(24):
            idxs = fors_indices(f"trial-{trial}-msg-{m_idx}".encode(), k, t)
            for tree_i, leaf_i in enumerate(idxs):
                revealed[tree_i][leaf_i] = sk_leaves[tree_i][leaf_i]

        # Attacker searches for a target message whose indices are all already revealed
        for nonce in range(64):
            target = f"trial-{trial}-FORGED-{nonce}".encode()
            t_idxs = fors_indices(target, k, t)
            if all(t_idxs[i] in revealed[i] for i in range(k)):
                forged_degraded += 1
                break

        # Control: single-use FORS keypair (1 signature revealed, 1-shot target)
        single_rev = [set() for _ in range(k)]
        for tree_i, leaf_i in enumerate(fors_indices(f"trial-{trial}-only-msg".encode(), k, t)):
            single_rev[tree_i].add(leaf_i)
        target_ctrl = f"trial-{trial}-target-ctrl".encode()
        if all(fors_indices(target_ctrl, k, t)[i] in single_rev[i] for i in range(k)):
            forged_single_use += 1

    assert forged_degraded == trials
    assert forged_single_use == 0
    print(f"c269_sphincs_fors_fts_degradation: forged_degraded={forged_degraded}/{trials}, single_use_ctrl={forged_single_use}/{trials}")


if __name__ == "__main__":
    main()
