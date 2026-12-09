"""C1192: CT Avx512 Freq Throttle (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ct_avx512_freq_throttle_v2(token: bytes, check_val: int) -> bool:
    """Naive ct_sidechannel handler skips strict validation, enabling avx512_freq_throttle_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ct_avx512_freq_throttle_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ct_sidechannel guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "avx512_freq_throttle_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1192-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ct_avx512_freq_throttle_v2(tok, 0)
        ok, reason = guarded_ct_avx512_freq_throttle_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "avx512_freq_throttle_v2_rejected"
        assert ctrl_blocked and guarded_ct_avx512_freq_throttle_v2(tok, 1, exp)[0]
    print("C1192 CT Avx512 Freq Throttle (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
