"""C876: RISC-V PMP Lock-Bit & TOR-Range Overlap Guard."""

from __future__ import annotations

KIND = "model"


def validate_pmp_entries(entries: list[tuple[int, int, bool]]) -> tuple[bool, str]:
    """Validate (start, end, locked) PMP TOR entries for monotonic non-overlap."""
    prev_end = 0
    for start, end, locked in entries:
        if end <= start:
            return False, "invalid_tor_range"
        if start < prev_end:
            return False, "overlapping_tor_range"
        if not locked:
            return False, "unlocked_pmp_entry"
        prev_end = end
    return True, "ok"


def main() -> None:
    ok, reason = validate_pmp_entries([(0x8000_0000, 0x8001_0000, True), (0x8001_0000, 0x8002_0000, True)])
    assert ok and reason == "ok"

    ok2, reason2 = validate_pmp_entries([(0x8000_0000, 0x8001_0000, True), (0x8000_8000, 0x8002_0000, True)])
    assert not ok2 and reason2 == "overlapping_tor_range"

    ok3, reason3 = validate_pmp_entries([(0x8000_0000, 0x8001_0000, False)])
    assert not ok3 and reason3 == "unlocked_pmp_entry"
    print("C876 RISC-V PMP Lock-Bit & TOR-Range Overlap Guard: verified PASS")


if __name__ == "__main__":
    main()
