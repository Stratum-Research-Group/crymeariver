"""C913: SEV-SNP / TDX Host State-Rollback Attack & Monotonic vTPM Counter Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_vm_resume(snapshot_hash: bytes, expected_hash: bytes) -> bool:
    """Naive resume checks only snapshot integrity, allowing host rollback to stale state."""
    _ = hashlib.sha256(snapshot_hash).digest()
    return snapshot_hash == expected_hash


def guarded_vm_resume(
    snapshot_counter: int, nv_monotonic_counter: int, reportdata: bytes, nonce: bytes
) -> tuple[bool, str]:
    """Hardened resume binds monotonic NV/vTPM counter into attestation REPORTDATA."""
    expected_rd = hashlib.sha256(nonce + nv_monotonic_counter.to_bytes(8, "big")).digest()
    if snapshot_counter < nv_monotonic_counter or reportdata != expected_rd:
        return False, "tee_state_rollback_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        snap = hashlib.sha256(f"snap-{trial}".encode()).digest()
        nonce = f"nonce-{trial}".encode()
        assert vulnerable_vm_resume(snap, snap)
        stale_rd = hashlib.sha256(nonce + (trial).to_bytes(8, "big")).digest()
        ok, reason = guarded_vm_resume(
            snapshot_counter=trial, nv_monotonic_counter=trial + 1, reportdata=stale_rd, nonce=nonce
        )
        ctrl_blocked = (not ok) and reason == "tee_state_rollback_rejected"
        assert ctrl_blocked
    print("C913 SEV-SNP / TDX Host State-Rollback Attack & Monotonic vTPM Counter Guard: verified PASS")


if __name__ == "__main__":
    main()
