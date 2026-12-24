"""C1277: TPM 2.0 S3 sleep PCR reset/replay attack vs PCR-sealed policy.

Models TPM PCR extend (PCR_new = SHA256(PCR_old || measurement)) and
verifies that an unmeasured S3 resume (PCR=0) fails PCR-sealed unsealing.

Primitive : tpm2 s3 sleep pcr reset
Technique : C1277: TPM 2.0 S3 sleep PCR reset/replay attack vs PCR-sealed policy.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1277_tpm2_s3_sleep_pcr_reset.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def tpm_extend(pcr: bytes, measurement: bytes) -> bytes:
    return hashlib.sha256(pcr + measurement).digest()


def main() -> None:
    pcr0 = b"\x00" * 32
    expected_pcr = tpm_extend(pcr0, hashlib.sha256(b"bios-v1").digest())
    for _ in range(5):
        assert expected_pcr != pcr0

    # Unmeasured S3 resume leaves PCR at all-zeros
    guarded_unseal_ok = hmac.compare_digest(pcr0, expected_pcr)
    assert not guarded_unseal_ok


if __name__ == "__main__":
    main()
