#!/usr/bin/env python3
"""C469 [MODEL]: HQC Code-Based Decryption-Failure Oracle Guard."""

KIND = "model"

import hmac


def hqc_decaps_ct(u_v_ct: bytes, u_v_reenc: bytes, k_real: bytes, k_reject: bytes) -> bytes:
    return k_real if hmac.compare_digest(u_v_ct, u_v_reenc) else k_reject


def main():
    assert hqc_decaps_ct(b"uv1", b"uv1", b"K" * 32, b"Z" * 32) == b"K" * 32
    assert hqc_decaps_ct(b"uv2", b"uv1", b"K" * 32, b"Z" * 32) == b"Z" * 32
    assert hqc_decaps_ct(b"uv2", b"uv1", b"K" * 32, b"Z" * 32) != b"K" * 32
    print("C469 HQC Decryption Failure: CT re-encryption check PASS")


if __name__ == "__main__":
    main()
