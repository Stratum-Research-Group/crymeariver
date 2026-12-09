"""C1229: WEB3 Mcp Elicitation Inj (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_web3_mcp_elicitation_inj_v2(token: bytes, check_val: int) -> bool:
    """Naive web3_supply_ai handler skips strict validation, enabling mcp_elicitation_inj_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_web3_mcp_elicitation_inj_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened web3_supply_ai guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "mcp_elicitation_inj_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1229-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_web3_mcp_elicitation_inj_v2(tok, 0)
        ok, reason = guarded_web3_mcp_elicitation_inj_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "mcp_elicitation_inj_v2_rejected"
        assert ctrl_blocked and guarded_web3_mcp_elicitation_inj_v2(tok, 1, exp)[0]
    print("C1229 WEB3 Mcp Elicitation Inj (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
