"""C881: Threshold ECDSA MtA Range-Proof & Identifiable-Abort Guard."""

from __future__ import annotations

KIND = "model"


def verify_mta_share(
    *,
    party_id: int,
    share_val: int,
    range_bound: int,
    range_proof_valid: bool,
) -> tuple[bool, str]:
    if not range_proof_valid:
        return False, f"identifiable_abort_party_{party_id}"
    if share_val <= 0 or share_val >= range_bound:
        return False, f"mta_range_exceeded_party_{party_id}"
    return True, "ok"


def main() -> None:
    ok, reason = verify_mta_share(party_id=2, share_val=12345, range_bound=1 << 256, range_proof_valid=True)
    assert ok and reason == "ok"

    ok2, reason2 = verify_mta_share(party_id=2, share_val=12345, range_bound=1 << 256, range_proof_valid=False)
    assert not ok2 and reason2 == "identifiable_abort_party_2"
    print("C881 Threshold ECDSA MtA Range-Proof & Identifiable-Abort Guard: verified PASS")


if __name__ == "__main__":
    main()
