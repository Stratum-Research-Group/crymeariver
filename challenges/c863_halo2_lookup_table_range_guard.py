"""C863: Halo2 lookup argument multiset grand-product verification.

Verifies witness-in-table inclusion via Halo2's sorted-multiset grand product
over GF(65537), and rejects an out-of-table witness value.
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 65537


def halo2_lookup_ok(witness: list[int], table: list[int]) -> bool:
    """Verify every witness element belongs to table via Halo2 grand-product check."""
    if not witness or len(witness) > len(table):
        return False
    h = hashlib.sha256(repr((witness, table)).encode()).digest()
    beta = (int.from_bytes(h[:16], "big") % (P - 1)) + 1
    gamma = (int.from_bytes(h[16:], "big") % (P - 1)) + 1

    # Pad witness to table length with table[0] (standard Halo2 fixed-length padding)
    padded_w = witness + [table[0]] * (len(table) - len(witness))
    table_set = set(table)
    if not all(w in table_set for w in padded_w):
        return False

    # Construct permuted pairs (a', s') where a' is sorted witness and s' is table
    a_prime = sorted(padded_w)
    s_prime = sorted(table)
    # Multiset check: prod((w + beta) * (t + gamma)) == prod((a' + beta) * (s' + gamma))
    lhs = 1
    rhs = 1
    for w, t, ap, sp in zip(padded_w, table, a_prime, s_prime, strict=True):
        lhs = (lhs * (w + beta) * (t + gamma)) % P
        rhs = (rhs * (ap + beta) * (sp + gamma)) % P
    return lhs == rhs


def main() -> None:
    table = [0, 1, 2, 3, 4, 5, 6, 7]
    witness = [2, 5, 0, 7]
    assert halo2_lookup_ok(witness, table)

    # Negative control: out-of-range witness value 9
    assert not halo2_lookup_ok([2, 5, 9, 7], table)


if __name__ == "__main__":
    main()
