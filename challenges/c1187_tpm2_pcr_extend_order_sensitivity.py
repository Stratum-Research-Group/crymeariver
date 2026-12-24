#!/usr/bin/env python3
"""
C1187: TPM 2.0 PCR Extend Non-Commutativity & Boot-Order Binding
===============================================================
TPM 2.0 `PCR_Extend(old, m) = SHA256(old || m)` is strictly non-commutative,
ensuring that reordered boot measurements produce distinct PCR digests and
cannot be replayed out of order.

Primitive : tpm2 pcr extend order sensitivity
Technique : C1187: TPM 2.0 PCR Extend Non-Commutativity & Boot-Order Binding
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1187_tpm2_pcr_extend_order_sensitivity.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def pcr_extend(pcr: bytes, measurement: bytes) -> bytes:
    return hashlib.sha256(pcr + measurement).digest()


def main():
    p0 = b"\x00" * 32
    m_boot = hashlib.sha256(b"uefi-bootloader").digest()
    m_kern = hashlib.sha256(b"linux-kernel-6.12").digest()
    seq_ab = pcr_extend(pcr_extend(p0, m_boot), m_kern)
    seq_ba = pcr_extend(pcr_extend(p0, m_kern), m_boot)
    assert seq_ab != seq_ba
    assert seq_ab != p0
    print("c1187_tpm2_pcr_extend_order_sensitivity: verified TPM 2.0 PCR_Extend non-commutativity (AB != BA) PASS")
    return {"challenge": "C877", "status": "PASS"}


if __name__ == "__main__":
    main()
