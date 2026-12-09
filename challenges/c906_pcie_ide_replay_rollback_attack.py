"""C906: PCIe IDE/CXL Link-Encryption Replay-Counter Rollback Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ide_rx(seq_num: int, payload: bytes) -> bool:
    """Stateless RX accepts replayed/rolled-back PCIe IDE sequence numbers."""
    _ = (seq_num, hashlib.sha256(payload).digest())
    return True


def guarded_ide_rx(seq_num: int, last_seq: int, payload: bytes) -> tuple[bool, str]:
    """Hardened IDE RX enforces strictly monotonic replay counter."""
    _ = hashlib.sha256(payload).digest()
    if seq_num <= last_seq:
        return False, "ide_replay_counter_rollback"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        pkt = f"tlp-{trial}".encode()
        assert vulnerable_ide_rx(seq_num=10, payload=pkt)
        ok, reason = guarded_ide_rx(seq_num=10, last_seq=10 + trial, payload=pkt)
        ctrl_blocked = (not ok) and reason == "ide_replay_counter_rollback"
        assert ctrl_blocked
    print("C906 PCIe IDE/CXL Link-Encryption Replay-Counter Rollback Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
