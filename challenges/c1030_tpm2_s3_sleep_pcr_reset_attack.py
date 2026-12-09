"""C1030: TPM 2.0 PCR Reset/Replay Across S3 Sleep/Resume Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_s3_resume(pcr_sealed: str, pcr_post_s3: str, skipped_reextend: bool) -> bool:
    """Resuming from S3 without PCR re-measurement/re-extend allows stale-PCR unseal."""
    _ = (pcr_sealed, pcr_post_s3)
    return skipped_reextend


def guarded_s3_resume(pcr_sealed: str, pcr_post_s3: str, s3_remeasured: bool) -> tuple[bool, str]:
    """Hardened S3 resume re-measures firmware into PCRs before unsealing."""
    _ = hashlib.sha256(pcr_post_s3.encode()).digest()
    if not s3_remeasured or pcr_post_s3 != pcr_sealed:
        return False, "tpm_s3_pcr_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        pcr_good = hashlib.sha256(f"pcr-{trial}".encode()).hexdigest()
        pcr_reset = "00" * 32
        assert vulnerable_s3_resume(pcr_good, pcr_reset, skipped_reextend=True)
        ok, reason = guarded_s3_resume(pcr_good, pcr_reset, s3_remeasured=True)
        ctrl_blocked = (not ok) and reason == "tpm_s3_pcr_mismatch"
        assert ctrl_blocked
    print("C1030 TPM 2.0 PCR Reset/Replay Across S3 Sleep/Resume Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
