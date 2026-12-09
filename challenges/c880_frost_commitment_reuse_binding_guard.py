"""C880: FROST Threshold Schnorr Commitment-Reuse & Binding Guard."""

from __future__ import annotations

KIND = "model"


def validate_frost_commitments(
    *,
    signer_id: int,
    d_i: int,
    e_i: int,
    used_commitments: set[tuple[int, int, int]],
) -> tuple[bool, str]:
    if d_i == 0 or e_i == 0:
        return False, "zero_commitment_rejected"
    key = (signer_id, d_i, e_i)
    if key in used_commitments:
        return False, "frost_commitment_reused"
    used_commitments.add(key)
    return True, "ok"


def main() -> None:
    used: set[tuple[int, int, int]] = set()
    ok, reason = validate_frost_commitments(signer_id=1, d_i=11, e_i=22, used_commitments=used)
    assert ok and reason == "ok"

    ok2, reason2 = validate_frost_commitments(signer_id=1, d_i=11, e_i=22, used_commitments=used)
    assert not ok2 and reason2 == "frost_commitment_reused"

    ok3, reason3 = validate_frost_commitments(signer_id=2, d_i=0, e_i=22, used_commitments=used)
    assert not ok3 and reason3 == "zero_commitment_rejected"
    print("C880 FROST Threshold Schnorr Commitment-Reuse & Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
