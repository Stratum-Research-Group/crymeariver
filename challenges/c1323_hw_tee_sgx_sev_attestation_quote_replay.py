#!/usr/bin/env python3
"""
C1323: TEE (SGX/TDX/SEV-SNP) Attestation Quote Replay Without Fresh Nonce
========================================================================
When a Relying Party verifies a TEE attestation quote's signature and
`MRENCLAVE` measurement but omits a fresh per-session challenge `nonce` inside
`report_data`, an attacker can replay a captured genuine quote from an older
or compromised session.
Fix: bind `report_data == SHA256(fresh_nonce || ephemeral_pubkey)` and verify
`MRENCLAVE`, `TCB_status`, and quote signature.

Primitive : hw tee sgx sev attestation quote replay
Technique : C1323: TEE (SGX/TDX/SEV-SNP) Attestation Quote Replay Without Fresh Nonce
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1323_hw_tee_sgx_sev_attestation_quote_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def verify_quote_vuln(quote: dict, expected_mr: bytes, hw_key: bytes) -> bool:
    sig_ok = hmac.compare_digest(
        quote["sig"],
        hmac.new(hw_key, quote["mrenclave"] + quote["report_data"], hashlib.sha256).digest(),
    )
    return sig_ok and quote["mrenclave"] == expected_mr


def verify_quote_strict(quote: dict, expected_mr: bytes, expected_nonce: bytes, hw_key: bytes) -> bool:
    if not verify_quote_vuln(quote, expected_mr, hw_key):
        return False
    expected_rd = hashlib.sha256(expected_nonce).digest()
    return hmac.compare_digest(quote["report_data"], expected_rd)


def main():
    hw_key = b"intel-sgx-pck-root-key-32bytes!!"
    mr = hashlib.sha256(b"enclave-binary-v1").digest()
    old_nonce = b"session-nonce-001"
    new_nonce = b"session-nonce-002"

    rd_old = hashlib.sha256(old_nonce).digest()
    captured_quote = {
        "mrenclave": mr,
        "report_data": rd_old,
        "sig": hmac.new(hw_key, mr + rd_old, hashlib.sha256).digest(),
    }

    assert verify_quote_vuln(captured_quote, mr, hw_key)  # Replayed quote accepted!
    assert not verify_quote_strict(captured_quote, mr, new_nonce, hw_key)  # Strict nonce rejects!
    assert verify_quote_strict(captured_quote, mr, old_nonce, hw_key)

    print(
        "c1323_hw_tee_sgx_sev_attestation_quote_replay: captured TEE quote replayed across sessions "
        "without nonce check; report_data==SHA256(nonce) rejects PASS"
    )
    return {"challenge": "C1013", "status": "PASS"}


if __name__ == "__main__":
    main()
