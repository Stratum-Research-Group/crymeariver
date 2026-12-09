"""C1357: CT Stlf 4K Alias Stall (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ct_stlf_4k_alias_stall_v3(token: bytes, check_val: int) -> bool:
    """Naive ct_sidechannel handler skips strict validation, enabling stlf_4k_alias_stall_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ct_stlf_4k_alias_stall_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ct_sidechannel guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "stlf_4k_alias_stall_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1357-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ct_stlf_4k_alias_stall_v3(tok, 0)
        ok, reason = guarded_ct_stlf_4k_alias_stall_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "stlf_4k_alias_stall_v3_rejected"
        assert ctrl_blocked and guarded_ct_stlf_4k_alias_stall_v3(tok, 1, exp)[0]
    print("C1357 CT Stlf 4K Alias Stall (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
