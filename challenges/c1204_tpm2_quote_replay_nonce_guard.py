#!/usr/bin/env python3
"""
C1204 [MODEL]: TPM 2.0 Quote Replay & PCR Digest Binding Guard.
Verifies that TPM2_Quote qualifyingData matches the verifier's fresh nonce
and PCR composite digest matches the expected measured-boot baseline.

Primitive : tpm2 quote replay nonce guard
Technique : C1204 [MODEL]: TPM 2.0 Quote Replay & PCR Digest Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1204_tpm2_quote_replay_nonce_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib
import hmac

KIND = "model"


def verify_tpm_quote(
    qualifying_data: bytes,
    expected_nonce: bytes,
    pcr_digest: bytes,
    expected_pcr: bytes,
) -> bool:
    return hmac.compare_digest(qualifying_data, expected_nonce) and hmac.compare_digest(pcr_digest, expected_pcr)


def main() -> None:
    nonce = hashlib.sha256(b"tpm-chal-1").digest()
    pcr = hashlib.sha256(b"pcr0..7-baseline").digest()
    assert verify_tpm_quote(nonce, nonce, pcr, pcr)
    assert not verify_tpm_quote(b"\x00" * 32, nonce, pcr, pcr)
    assert not verify_tpm_quote(nonce, nonce, b"\xff" * 32, pcr)
    print("C1204 TPM 2.0 Quote Nonce & PCR Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
