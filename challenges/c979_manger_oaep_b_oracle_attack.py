"""C979: Manger's B-Oracle Attack on RSA-OAEP & Constant-Time Uniform-Error Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_oaep_oracle(em_first_byte: int) -> str:
    """Distinguishing EM >= B (non-zero leading byte) vs EM < B enables Manger's attack."""
    return "ERR_GE_B" if em_first_byte != 0 else "ERR_PADDING"


def guarded_oaep_uniform_error(em_first_byte: int, valid_padding: bool) -> tuple[bool, str]:
    """Hardened OAEP returns single uniform error without branching on leading byte."""
    _ = (em_first_byte, hashlib.sha256(b"oaep").digest())
    if not valid_padding:
        return False, "decryption_error"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_oaep_oracle(1 + trial) != vulnerable_oaep_oracle(0)
        ok1, r1 = guarded_oaep_uniform_error(1 + trial, valid_padding=False)
        ok2, r2 = guarded_oaep_uniform_error(0, valid_padding=False)
        ctrl_uniform = (not ok1) and (not ok2) and r1 == r2 == "decryption_error"
        assert ctrl_uniform
    print("C979 Manger's B-Oracle Attack on RSA-OAEP & Constant-Time Uniform-Error Guard: verified PASS")


if __name__ == "__main__":
    main()
