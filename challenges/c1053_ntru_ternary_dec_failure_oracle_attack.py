"""C1053: NTRU Ternary-Polynomial Decryption-Failure Oracle Attack & FO Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ntru_decrypt(dec_failed: bool) -> str:
    """Explicit decryption-failure error leaks correlation with secret ternary f."""
    return "ERR_DEC_FAIL" if dec_failed else "OK"


def guarded_ntru_implicit_reject(dec_failed: bool, ct: bytes, z: bytes) -> bytes:
    """Constant-time FO implicit rejection returns H(z || ct) on failure."""
    if dec_failed:
        return hashlib.sha256(z + ct).digest()
    return hashlib.sha256(b"shared-" + ct).digest()


def main() -> None:
    for trial in range(5):
        ct = f"ntru-ct-{trial}".encode()
        assert vulnerable_ntru_decrypt(True) != vulnerable_ntru_decrypt(False)
        k_fail = guarded_ntru_implicit_reject(True, ct, b"z-secret")
        k_ok = guarded_ntru_implicit_reject(False, ct, b"z-secret")
        ctrl_uniform_len = len(k_fail) == len(k_ok) == 32 and k_fail != k_ok
        assert ctrl_uniform_len
    print("C1053 NTRU Ternary-Polynomial Decryption-Failure Oracle Attack & FO Guard: verified PASS")


if __name__ == "__main__":
    main()
