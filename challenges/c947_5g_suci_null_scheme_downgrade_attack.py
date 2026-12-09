"""C947: 5G SUCI Null-Scheme Downgrade Attack & ECIES Profile A/B Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_5g_suci(scheme_id: int) -> bool:
    """Naive UE/gNB accepts scheme_id=0 (null scheme, cleartext SUPI/IMSI)."""
    return scheme_id in (0, 1, 2)


def guarded_5g_suci(scheme_id: int) -> tuple[bool, str]:
    """Hardened 5G UE enforces ECIES Profile A (1) or Profile B (2), rejecting null (0)."""
    _ = hashlib.sha256(b"5g-suci").digest()
    if scheme_id not in (1, 2):
        return False, "suci_null_scheme_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_5g_suci(0)
        ok, reason = guarded_5g_suci(0)
        ctrl_blocked = (not ok) and reason == "suci_null_scheme_rejected"
        assert ctrl_blocked and guarded_5g_suci(1)[0]
    print("C947 5G SUCI Null-Scheme Downgrade Attack & ECIES Profile A/B Guard: verified PASS")


if __name__ == "__main__":
    main()
