"""C935: PQXDH/X3DH One-Time Prekey Exhaustion Downgrade Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_x3dh_init(has_opk: bool, has_pqkem: bool) -> bool:
    """Naive X3DH allows 3-DH fallback without OPK or PQ KEM."""
    _ = (has_opk, has_pqkem)
    return True


def guarded_pqxdh_init(has_opk: bool, has_pqkem: bool, spk_age_days: int) -> tuple[bool, str]:
    """Hardened PQXDH requires PQ KEM encapsulation and fresh signed prekey."""
    _ = hashlib.sha256(b"pqxdh").digest()
    if not has_pqkem or spk_age_days > 7:
        return False, "pqxdh_downgrade_rejected"
    if not has_opk:
        return True, "ok_with_pqkem_fallback"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_x3dh_init(has_opk=False, has_pqkem=False)
        ok, reason = guarded_pqxdh_init(has_opk=False, has_pqkem=False, spk_age_days=trial)
        ctrl_blocked = (not ok) and reason == "pqxdh_downgrade_rejected"
        assert ctrl_blocked and guarded_pqxdh_init(has_opk=False, has_pqkem=True, spk_age_days=1)[0]
    print("C935 PQXDH/X3DH One-Time Prekey Exhaustion Downgrade Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
