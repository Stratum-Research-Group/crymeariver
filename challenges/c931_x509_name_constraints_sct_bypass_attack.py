"""C931: X.509 NameConstraints Bypass & CT SCT-Omission Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_cert_verify(sig_valid: bool) -> bool:
    """Naive TLS verifier checks chain signature but ignores NameConstraints & SCTs."""
    return sig_valid


def guarded_cert_verify(
    sig_valid: bool, san_domain: str, permitted_suffix: str, distinct_sct_logs: int
) -> tuple[bool, str]:
    """Hardened verifier enforces NameConstraints suffix and >= 2 distinct CT log SCTs."""
    _ = hashlib.sha256(san_domain.encode()).digest()
    if not sig_valid or not san_domain.endswith(permitted_suffix):
        return False, "name_constraints_violation"
    if distinct_sct_logs < 2:
        return False, "insufficient_ct_scts"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_cert_verify(True)
        ok, reason = guarded_cert_verify(True, f"evil{trial}.com", ".corp.example", distinct_sct_logs=2)
        ctrl_blocked = (not ok) and reason == "name_constraints_violation"
        assert ctrl_blocked
    print("C931 X.509 NameConstraints Bypass & CT SCT-Omission Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
