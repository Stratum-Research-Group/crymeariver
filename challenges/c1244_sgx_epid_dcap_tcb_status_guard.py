#!/usr/bin/env python3
"""
C1244 [MODEL]: Intel SGX DCAP Quote `TCB_STATUS` Up-to-Date Policy Guard.
Verifies that SGX DCAP attestation rejects `OutOfDate` and `Revoked` TCBs.
"""

KIND = "model"
ALLOWED_TCB_STATUS = {"UpToDate", "SWHardeningNeeded"}


def accept_sgx_tcb(tcb_status: str) -> bool:
    return tcb_status in ALLOWED_TCB_STATUS


def main() -> None:
    assert accept_sgx_tcb("UpToDate")
    assert not accept_sgx_tcb("OutOfDate")
    assert not accept_sgx_tcb("Revoked")
    print("C1244 Intel SGX DCAP TCB_STATUS Guard: verified PASS")


if __name__ == "__main__":
    main()
