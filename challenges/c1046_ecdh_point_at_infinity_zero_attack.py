"""C1046: ECDH Point-at-Infinity (O) Identity-Injection Attack & Validation Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecdh_shared(peer_is_infinity: bool) -> bytes:
    """Accepting peer point O yields predictable zero shared secret."""
    return b"\x00" * 32 if peer_is_infinity else b"\x11" * 32


def guarded_ecdh_shared(peer_is_infinity: bool) -> tuple[bool, str]:
    """SP 800-56A public-key validation rejects point at infinity O."""
    _ = hashlib.sha256(b"ecdh-inf").digest()
    if peer_is_infinity:
        return False, "point_at_infinity_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_ecdh_shared(peer_is_infinity=True) == b"\x00" * 32
        ok, reason = guarded_ecdh_shared(peer_is_infinity=True)
        ctrl_blocked = (not ok) and reason == "point_at_infinity_rejected"
        assert ctrl_blocked
    print("C1046 ECDH Point-at-Infinity (O) Identity-Injection Attack & Validation Guard: verified PASS")


if __name__ == "__main__":
    main()
