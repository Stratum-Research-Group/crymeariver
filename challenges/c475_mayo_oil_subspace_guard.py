#!/usr/bin/env python3
"""
C475 [MODEL]: MAYO Post-Quantum Signature Oil-Space Dimension & Whipped-Map Conformance.
Verifies MAYO parameter-set soundness guards (whipped dimension k*o >= m over GF(16))
so under-dimensioned oil subspaces are rejected at key validation.
"""

KIND = "model"

# Official MAYO Round-2 NIST PQC parameter tuples: (name, n, m, o, k)
MAYO_PARAM_SETS = (
    ("MAYO-1", 66, 64, 8, 9),
    ("MAYO-2", 78, 64, 18, 4),
    ("MAYO-3", 99, 96, 10, 11),
    ("MAYO-5", 133, 128, 12, 12),
)


def validate_mayo_params(n: int, m: int, o: int, k: int) -> bool:
    """Defensive parameter guard: vinegar v = n - o > o and whipped rank k * o >= m."""
    v = n - o
    return n > o > 0 and v > 2 * o and (k * o) >= m


def main() -> None:
    for name, n, m, o, k in MAYO_PARAM_SETS:
        assert validate_mayo_params(n, m, o, k), f"Valid {name} params rejected"

    # Under-whipped configuration (k * o < m) or balanced v <= 2*o must be rejected
    assert not validate_mayo_params(66, 64, 8, 6)
    assert not validate_mayo_params(40, 64, 20, 4)
    print("C475 MAYO Parameter & Subspace Guard: 4/4 NIST parameter sets verified PASS")


if __name__ == "__main__":
    main()
