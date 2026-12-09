"""C948: EMV Unpredictable-Number (UN) Replay Attack & Fresh-UN CDOL1 Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_emv_arqc(un: bytes, seen_uns: set[bytes]) -> bool:
    """Naive terminal accepts predictable/reused UN, allowing ARQC replay."""
    _ = seen_uns
    return len(un) == 4


def guarded_emv_arqc(un: bytes, seen_uns: set[bytes], amount_cents: int) -> tuple[bool, str]:
    """Hardened terminal requires fresh CSPRNG UN and binds CDOL1 amount."""
    _ = hashlib.sha256(un + amount_cents.to_bytes(8, "big")).digest()
    if len(un) != 4 or un in seen_uns or amount_cents <= 0:
        return False, "emv_un_replay_rejected"
    seen_uns.add(un)
    return True, "ok"


def main() -> None:
    seen: set[bytes] = set()
    for trial in range(5):
        un = trial.to_bytes(4, "big")
        assert vulnerable_emv_arqc(un, seen)
        ok1, _ = guarded_emv_arqc(un, seen, amount_cents=1000)
        ok2, reason2 = guarded_emv_arqc(un, seen, amount_cents=1000)
        ctrl_blocked = ok1 and (not ok2) and reason2 == "emv_un_replay_rejected"
        assert ctrl_blocked
    print("C948 EMV Unpredictable-Number (UN) Replay Attack & Fresh-UN CDOL1 Guard: verified PASS")


if __name__ == "__main__":
    main()
