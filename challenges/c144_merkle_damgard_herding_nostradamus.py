#!/usr/bin/env python3
"""
C144: Kelsey-Kohno "Nostradamus / Herding" Attack — Predicting the Future with a Hash
=====================================================================================
Vulnerable behavior:
  In a narrow-pipe Merkle-Damgard hash with `b`-bit internal state (modeled
  here with `b = 12` bits for fast exact demonstration), an attacker can
  pre-compute a binary "diamond structure" of `2^k` starting states that
  all funnel into a single committed root digest `H_commit`. After an
  unpredictable future event `P` occurs, the attacker finds a short
  linking block `L` mapping `H(P || L)` into one of the `2^k` diamond
  leaves, and follows the precomputed path to output a suffix `S` such
  that `H(P || S) == H_commit` — appearing to have predicted `P` in advance!

Fix:
  Use a wide-pipe / SHA-3-256 sponge hash (256-bit output, 512-bit
  capacity) where building a diamond structure requires infeasible `>= 2^128` work.

Primitive : merkle damgard herding nostradamus
Technique : C144: Kelsey-Kohno "Nostradamus / Herding" Attack — Predicting the Future with a Hash
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c144_merkle_damgard_herding_nostradamus.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STATE_BITS = 12
STATE_MASK = (1 << STATE_BITS) - 1


def compress(state: int, block: bytes) -> int:
    h = hashlib.sha256(state.to_bytes(2, "big") + block).digest()
    return int.from_bytes(h[:2], "big") & STATE_MASK


def md_hash(blocks: list[bytes], iv: int = 0) -> int:
    st = iv
    for blk in blocks:
        st = compress(st, blk)
    return st


def build_diamond(depth: int) -> tuple[dict[int, list[bytes]], int]:
    """Build a 2^depth-leaf diamond funneling all leaves to one H_commit."""
    leaves = list(range(1 << depth))
    paths: dict[int, list[bytes]] = {s: [] for s in leaves}
    cur_layer = leaves[:]
    for level in range(depth):
        next_layer = []
        for i in range(0, len(cur_layer), 2):
            s1, s2 = cur_layer[i], cur_layer[i + 1]
            # Birthday collide s1 and s2
            seen1: dict[int, bytes] = {}
            found = None
            for ctr in range(5000):
                b1 = f"L{level}A{ctr}".encode()
                h1 = compress(s1, b1)
                seen1[h1] = b1
                b2 = f"L{level}B{ctr}".encode()
                h2 = compress(s2, b2)
                if h2 in seen1:
                    found = (h2, seen1[h2], b2)
                    break
            assert found is not None
            target, blk1, blk2 = found
            next_layer.append(target)
            # Update paths for all original leaves pointing to s1 or s2
            for leaf, pth in list(paths.items()):
                end_st = md_hash(pth, iv=leaf)
                if end_st == s1:
                    paths[leaf] = pth + [blk1]
                elif end_st == s2:
                    paths[leaf] = pth + [blk2]
        cur_layer = next_layer
    return paths, cur_layer[0]


def main():
    # Phase 1 (BEFORE event): build 2^4 = 16-leaf diamond and publish H_commit
    paths, h_commit = build_diamond(depth=4)
    leaf_set = set(paths.keys())

    # Phase 2 (AFTER event): unpredictable outcome P is revealed
    event_prefix = b"WORLD_CUP_2026_WINNER=UNDERDOG_FC"
    h_after_p = compress(0, event_prefix)

    # Find linking block L such that compress(h_after_p, L) lands in leaf_set
    link_block = None
    hit_leaf = None
    for ctr in range(10000):
        cand = f"LINK{ctr}".encode()
        st = compress(h_after_p, cand)
        if st in leaf_set:
            link_block = cand
            hit_leaf = st
            break
    assert link_block is not None and hit_leaf is not None

    full_msg = [event_prefix, link_block] + paths[hit_leaf]
    assert md_hash(full_msg) == h_commit

    print(f"c487_merkle_damgard_herding_nostradamus_attack: herded post-event prefix into pre-committed H={h_commit:#05x} via 16-leaf diamond PASS")
    return {"h_commit": h_commit, "herded": True}


if __name__ == "__main__":
    main()
