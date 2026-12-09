"""C1059: ZK Halo2 Advice Pad (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_zk_halo2_advice_pad(token: bytes, check_val: int) -> bool:
    """Naive zk_verifiable handler skips strict validation, enabling halo2_advice_pad."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_zk_halo2_advice_pad(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened zk_verifiable guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "halo2_advice_pad_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1059-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_zk_halo2_advice_pad(tok, 0)
        ok, reason = guarded_zk_halo2_advice_pad(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "halo2_advice_pad_rejected"
        assert ctrl_blocked and guarded_zk_halo2_advice_pad(tok, 1, exp)[0]
    print("C1059 ZK Halo2 Advice Pad (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
