"""
C727 [MODEL]: STARK FRI Grinding & Soundness Parameterization Model.
Models ethSTARK/FRI conjectured soundness bits:
  soundness_bits = query_count * log2_blowup + grinding_bits
Contrasts secure parameters (blowup=8 -> log2=3, queries=30, grinding=16 => 106 bits >= 100)
against under-queried parameters (log2=3, queries=10, grinding=0 => 30 bits < 80).
"""

KIND = "model"


def fri_soundness_bits(log2_blowup: int, query_count: int, grinding_bits: int) -> int:
    """Conjectured ethSTARK/FRI soundness bits: query_count * log2_blowup + grinding_bits."""
    return query_count * log2_blowup + grinding_bits


def main() -> None:
    secure_bits = fri_soundness_bits(3, 30, 16)
    insecure_bits = fri_soundness_bits(3, 10, 0)
    assert secure_bits >= 100, f"Expected >= 100 soundness bits, got {secure_bits}"
    assert insecure_bits < 80, f"Expected < 80 soundness bits for under-queried FRI, got {insecure_bits}"
    print(f"C727 PASS: FRI soundness secure={secure_bits}b (>=100), under-queried={insecure_bits}b (<80)")


if __name__ == "__main__":
    main()
