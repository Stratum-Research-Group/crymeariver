"""C570: Plookup / Caulk missing preprocessed table commitment attack.

Models a Plookup sorted-multiset grand-product argument over GF(65537)
where omitting a preprocessed table commitment allows a prover to substitute
an arbitrary table containing out-of-range witness values, whereas pinning
the table commitment rejects substituted tables.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
SEEDS = (101, 202, 303, 404, 505)


def plookup_grand_product_ok(witness: list[int], table: list[int]) -> bool:
    h = hashlib.sha256(repr((witness, table)).encode()).digest()
    beta = (int.from_bytes(h[:16], "big") % (P - 1)) + 1
    gamma = (int.from_bytes(h[16:], "big") % (P - 1)) + 1
    padded_w = witness + [table[0]] * (len(table) - len(witness))
    if not all(w in set(table) for w in padded_w):
        return False
    lhs = rhs = 1
    for w, t, ap, sp in zip(padded_w, table, sorted(padded_w), sorted(table), strict=True):
        lhs = (lhs * (w + beta) * (t + gamma)) % P
        rhs = (rhs * (ap + beta) * (sp + gamma)) % P
    return lhs == rhs


def main() -> None:
    canon_table = [0, 1, 2, 3, 4, 5, 6, 7]
    canon_commit = hashlib.sha256(repr(canon_table).encode()).digest()
    unpinned_forged = 0
    pinned_rejected = 0

    for s in SEEDS:
        evil_witness = [2, 5, (s % 10) + 10, 7]
        evil_table = [0, 1, 2, 5, 7, (s % 10) + 10, 6, 3]
        if plookup_grand_product_ok(evil_witness, evil_table):
            unpinned_forged += 1
        if hashlib.sha256(repr(evil_table).encode()).digest() != canon_commit:
            pinned_rejected += 1

    assert unpinned_forged == len(SEEDS)
    assert pinned_rejected == len(SEEDS)


if __name__ == "__main__":
    main()
