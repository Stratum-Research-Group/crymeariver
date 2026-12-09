"""C1057: Plookup/Halo2 Duplicate Table-Entry Soundness Attack & Dedup Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_lookup_table(table: list[int], witness: list[int]) -> bool:
    """Duplicate table entries can mask missing witness-compression checks."""
    return all(w in table for w in witness)


def guarded_lookup_table(table: list[int], witness: list[int]) -> tuple[bool, str]:
    """Hardened lookup enforces unique/deduplicated table entries."""
    _ = hashlib.sha256(bytes(table)).digest()
    if len(table) != len(set(table)):
        return False, "duplicate_lookup_table_entries"
    if not all(w in table for w in witness):
        return False, "witness_not_in_table"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        dup_table = [1, 2, 2, 3 + trial]
        assert vulnerable_lookup_table(dup_table, [1, 2])
        ok, reason = guarded_lookup_table(dup_table, [1, 2])
        ctrl_blocked = (not ok) and reason == "duplicate_lookup_table_entries"
        assert ctrl_blocked
    print("C1057 Plookup/Halo2 Duplicate Table-Entry Soundness Attack & Dedup Guard: verified PASS")


if __name__ == "__main__":
    main()
