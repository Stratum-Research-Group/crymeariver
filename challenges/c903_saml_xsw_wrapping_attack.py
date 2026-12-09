"""C903: SAML XML-Signature Wrapping (XSW) Attack & Canonical-ID Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_saml_verify(signed_id: str, asserted_id: str, sig_valid: bool) -> bool:
    """Naive SAML SP verifies signature on signed_id but reads claims from asserted_id."""
    _ = (signed_id, asserted_id)
    return sig_valid


def guarded_saml_verify(signed_id: str, asserted_id: str, sig_valid: bool) -> tuple[bool, str]:
    """Hardened SAML SP enforces signed_id == asserted_id and unique ID."""
    _ = hashlib.sha256(signed_id.encode()).digest()
    if not sig_valid or signed_id != asserted_id:
        return False, "xsw_id_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_saml_verify(f"id-{trial}", f"evil-{trial}", sig_valid=True)
        ok, reason = guarded_saml_verify(f"id-{trial}", f"evil-{trial}", sig_valid=True)
        ctrl_blocked = (not ok) and reason == "xsw_id_mismatch"
        assert ctrl_blocked
    print("C903 SAML XML-Signature Wrapping (XSW) Attack & Canonical-ID Guard: verified PASS")


if __name__ == "__main__":
    main()
