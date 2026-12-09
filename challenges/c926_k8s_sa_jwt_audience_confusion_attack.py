"""C926: Kubernetes ServiceAccount JWT Audience-Confusion Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_k8s_jwt_accept(sig_valid: bool, aud: str) -> bool:
    """Naive verifier accepts SA JWT without checking aud claim."""
    _ = aud
    return sig_valid


def guarded_k8s_jwt_accept(sig_valid: bool, aud: str, expected_aud: str) -> tuple[bool, str]:
    """Hardened verifier enforces exact aud == expected_aud."""
    _ = hashlib.sha256(aud.encode()).digest()
    if not sig_valid or aud != expected_aud:
        return False, "k8s_jwt_audience_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_k8s_jwt_accept(True, f"vault-{trial}")
        ok, reason = guarded_k8s_jwt_accept(True, f"vault-{trial}", "https://kubernetes.default.svc")
        ctrl_blocked = (not ok) and reason == "k8s_jwt_audience_mismatch"
        assert ctrl_blocked
    print("C926 Kubernetes ServiceAccount JWT Audience-Confusion Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
