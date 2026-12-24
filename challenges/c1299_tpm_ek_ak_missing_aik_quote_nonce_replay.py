#!/usr/bin/env python3
"""
C1299: TPM 2.0 Remote Attestation Quote Missing Nonce Replay
===========================================================
Vulnerable behavior:
  In TPM 2.0 Remote Attestation (`TPM2_Quote`), the TPM signs a
  `TPMS_ATTEST` structure containing `(extraData = challenge_nonce, pcrDigest)`.
  If a remote verifier validates the Attestation Key (AK) signature and
  checks `pcrDigest == expected_pcr` but forgets to verify
  `extraData == fresh_challenge_nonce`, a compromised host can replay a
  stale quote captured before boot-time tampering and pass attestation.

Fix:
  Strictly verify `hmac.compare_digest(extraData, expected_nonce)` AND
  `hmac.compare_digest(pcrDigest, expected_pcr)` alongside the AK signature.

Primitive : tpm ek ak missing aik quote nonce replay
Technique : C1299: TPM 2.0 Remote Attestation Quote Missing Nonce Replay
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1299_tpm_ek_ak_missing_aik_quote_nonce_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def tpm2_quote(ak_key: bytes, nonce: bytes, pcr_digest: bytes) -> tuple[bytes, bytes]:
    tpms_attest = b"TPM2_ATTEST|" + nonce + b"|" + pcr_digest
    sig = hmac.new(ak_key, tpms_attest, hashlib.sha256).digest()
    return tpms_attest, sig


def verify_quote_vulnerable(ak_key: bytes, expected_pcr: bytes, attest: bytes, sig: bytes) -> bool:
    if not hmac.compare_digest(hmac.new(ak_key, attest, hashlib.sha256).digest(), sig):
        return False
    parts = attest.split(b"|")
    # Bug: checks pcrDigest only, ignores extraData nonce!
    return len(parts) == 3 and hmac.compare_digest(parts[2], expected_pcr)


def verify_quote_fixed(ak_key: bytes, expected_nonce: bytes, expected_pcr: bytes, attest: bytes, sig: bytes) -> bool:
    if not hmac.compare_digest(hmac.new(ak_key, attest, hashlib.sha256).digest(), sig):
        return False
    parts = attest.split(b"|")
    if len(parts) != 3:
        return False
    return hmac.compare_digest(parts[1], expected_nonce) and hmac.compare_digest(parts[2], expected_pcr)


def main():
    rng = seeded_rng(428)
    ak_key = rng.randbytes(32)
    clean_pcr = hashlib.sha256(b"clean-measured-boot-pcr0-7").digest()

    # Stale quote captured at t=0 under old_nonce before host compromise
    old_nonce = rng.randbytes(16)
    stale_attest, stale_sig = tpm2_quote(ak_key, old_nonce, clean_pcr)

    # New attestation challenge at t=1 with fresh_nonce
    fresh_nonce = rng.randbytes(16)
    assert verify_quote_vulnerable(ak_key, clean_pcr, stale_attest, stale_sig)
    assert not verify_quote_fixed(ak_key, fresh_nonce, clean_pcr, stale_attest, stale_sig)

    # Fresh quote passes fixed verifier
    fresh_attest, fresh_sig = tpm2_quote(ak_key, fresh_nonce, clean_pcr)
    assert verify_quote_fixed(ak_key, fresh_nonce, clean_pcr, fresh_attest, fresh_sig)

    print("c1299_tpm_ek_ak_missing_aik_quote_nonce_replay: stale TPM2_Quote replayed without nonce check, strict extraData+PCR fix rejects PASS")
    return {"stale_accepted_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
