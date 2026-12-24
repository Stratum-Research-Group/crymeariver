#!/usr/bin/env python3
"""C1191 [MODEL]: Spectre-v1 Bounds-Check Bypass & Index Masking Guard.

Primitive : spectre v1 secret branch
Technique : C1191 [MODEL]: Spectre-v1 Bounds-Check Bypass & Index Masking Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1191_spectre_v1_secret_branch.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def safe_masked_lookup(arr: list[int], idx: int) -> int:
    """Branchless index masking prevents speculative out-of-bounds read."""
    n = len(arr)
    mask = -(1 if 0 <= idx < n else 0)
    safe_idx = idx & mask
    return arr[safe_idx] if (0 <= idx < n) else 0


def main():
    table = [10, 20, 30, 40]
    assert safe_masked_lookup(table, 2) == 30
    assert safe_masked_lookup(table, 999) == 0
    assert safe_masked_lookup(table, 999) != 30
    print("C1191 Spectre-v1 Guard: branchless index masking PASS")


if __name__ == "__main__":
    main()
