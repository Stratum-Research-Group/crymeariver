"""C914: Arm CCA Realm Token-Substitution Attack & Dual-Measurement Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_cca_verify(realm_sig_ok: bool, platform_sig_ok: bool) -> bool:
    """Naive verifier checks realm & platform signatures separately without binding."""
    return realm_sig_ok and platform_sig_ok


def guarded_cca_verify(
    realm_meas: bytes, platform_meas: bytes, challenge: bytes
) -> tuple[bool, str]:
    """Hardened CCA verifier binds challenge == H(realm_meas || platform_meas)."""
    expected = hashlib.sha256(realm_meas + platform_meas).digest()
    if challenge != expected:
        return False, "cca_token_substitution_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        rm = hashlib.sha256(f"realm-{trial}".encode()).digest()
        pm = hashlib.sha256(f"plat-{trial}".encode()).digest()
        evil_pm = hashlib.sha256(f"evil-plat-{trial}".encode()).digest()
        assert vulnerable_cca_verify(True, True)
        ch = hashlib.sha256(rm + pm).digest()
        ok, reason = guarded_cca_verify(rm, evil_pm, ch)
        ctrl_blocked = (not ok) and reason == "cca_token_substitution_rejected"
        assert ctrl_blocked
    print("C914 Arm CCA Realm Token-Substitution Attack & Dual-Measurement Guard: verified PASS")


if __name__ == "__main__":
    main()
