#!/usr/bin/env python3
"""
C781 [MODEL]: XMSS^MT Multi-Tree Hypertree State-Sync & OTS-Index Guard.
Verifies monotonic (tree_idx, leaf_idx) advancement across hypertree layers.
"""

KIND = "model"


def verify_xmss_mt_advance(prev_state: tuple[int, int], next_state: tuple[int, int], leaves_per_tree: int) -> bool:
    pt, pl = prev_state
    nt, nl = next_state
    if nt < 0 or nl < 0 or nl >= leaves_per_tree:
        return False
    return (nt * leaves_per_tree + nl) > (pt * leaves_per_tree + pl)


def main() -> None:
    assert verify_xmss_mt_advance((0, 15), (1, 0), leaves_per_tree=16)
    assert not verify_xmss_mt_advance((0, 15), (0, 15), leaves_per_tree=16)
    assert not verify_xmss_mt_advance((0, 15), (0, 16), leaves_per_tree=16)
    print("C781 XMSS^MT Hypertree State-Sync Guard: verified PASS")


if __name__ == "__main__":
    main()
