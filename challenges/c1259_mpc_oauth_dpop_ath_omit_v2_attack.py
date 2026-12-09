"""C1259: MPC Oauth Dpop Ath Omit (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mpc_oauth_dpop_ath_omit_v2(token: bytes, check_val: int) -> bool:
    """Naive protocols_mpc handler skips strict validation, enabling oauth_dpop_ath_omit_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_mpc_oauth_dpop_ath_omit_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened protocols_mpc guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "oauth_dpop_ath_omit_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1259-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_mpc_oauth_dpop_ath_omit_v2(tok, 0)
        ok, reason = guarded_mpc_oauth_dpop_ath_omit_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "oauth_dpop_ath_omit_v2_rejected"
        assert ctrl_blocked and guarded_mpc_oauth_dpop_ath_omit_v2(tok, 1, exp)[0]
    print("C1259 MPC Oauth Dpop Ath Omit (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
