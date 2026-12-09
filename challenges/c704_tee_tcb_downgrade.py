#!/usr/bin/env python3
"""C704 [MODEL]: Confidential Computing (TDX/SEV-SNP) TCB Downgrade & Quote Binding."""

KIND = "model"

import hashlib


def verify_quote(quote: dict, expected_nonce: bytes, min_tcb_svn: int) -> bool:
    if quote["tcb_svn"] < min_tcb_svn:
        return False
    expected_report_data = hashlib.sha256(expected_nonce).digest()
    return quote["report_data"] == expected_report_data


def main():
    nonce = b"enclave-session-42"
    good_quote = {"tcb_svn": 5, "report_data": hashlib.sha256(nonce).digest()}
    stale_quote = {"tcb_svn": 2, "report_data": hashlib.sha256(nonce).digest()}
    replayed_quote = {"tcb_svn": 5, "report_data": hashlib.sha256(b"old").digest()}

    assert verify_quote(good_quote, nonce, min_tcb_svn=4)
    assert not verify_quote(stale_quote, nonce, min_tcb_svn=4)
    assert not verify_quote(replayed_quote, nonce, min_tcb_svn=4)
    print("C704 TEE Attestation: stale TCB SVN & unbound report_data rejected PASS")


if __name__ == "__main__":
    main()
