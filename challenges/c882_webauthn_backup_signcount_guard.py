"""C882: WebAuthn/Passkey Backup-State & signCount Rollback Guard."""

from __future__ import annotations

KIND = "model"


def verify_webauthn_counters(
    *,
    stored_be: bool,
    presented_be: bool,
    presented_bs: bool,
    stored_sign_count: int,
    presented_sign_count: int,
) -> tuple[bool, str]:
    if presented_bs and not presented_be:
        return False, "bs_set_without_be"
    if stored_be and not presented_be:
        return False, "be_downgrade_rejected"
    if not presented_be and presented_sign_count != 0 and presented_sign_count <= stored_sign_count:
        return False, "sign_count_rollback_detected"
    return True, "ok"


def main() -> None:
    ok, reason = verify_webauthn_counters(
        stored_be=False,
        presented_be=False,
        presented_bs=False,
        stored_sign_count=10,
        presented_sign_count=11,
    )
    assert ok and reason == "ok"

    ok2, reason2 = verify_webauthn_counters(
        stored_be=False,
        presented_be=False,
        presented_bs=False,
        stored_sign_count=10,
        presented_sign_count=9,
    )
    assert not ok2 and reason2 == "sign_count_rollback_detected"

    ok3, reason3 = verify_webauthn_counters(
        stored_be=True,
        presented_be=False,
        presented_bs=False,
        stored_sign_count=10,
        presented_sign_count=11,
    )
    assert not ok3 and reason3 == "be_downgrade_rejected"
    print("C882 WebAuthn/Passkey Backup-State & signCount Rollback Guard: verified PASS")


if __name__ == "__main__":
    main()
