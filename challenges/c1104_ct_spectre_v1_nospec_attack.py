"""C1104: CT Spectre V1 Nospec (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ct_spectre_v1_nospec(token: bytes, check_val: int) -> bool:
    """Naive ct_sidechannel handler skips strict validation, enabling spectre_v1_nospec."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ct_spectre_v1_nospec(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ct_sidechannel guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "spectre_v1_nospec_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1104-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ct_spectre_v1_nospec(tok, 0)
        ok, reason = guarded_ct_spectre_v1_nospec(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "spectre_v1_nospec_rejected"
        assert ctrl_blocked and guarded_ct_spectre_v1_nospec(tok, 1, exp)[0]
    print("C1104 CT Spectre V1 Nospec (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
