#!/usr/bin/env python3
"""
C508: RFC 8032 Ed448 (114-Byte Signature) Sign/Verify & Tamper Rejection
========================================================================
Verifies Ed448 digital signatures:
- `20/20` valid 114-byte signatures verify cleanly.
- `0/20` 1-bit tampered messages pass verification.
- `0/20` 1-bit tampered signatures pass verification.

Primitive : ed448 sign verify
Technique : C508: RFC 8032 Ed448 (114-Byte Signature) Sign/Verify & Tamper Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c508_ed448_sign_verify.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.asymmetric import ed448


def main():
    priv = ed448.Ed448PrivateKey.generate()
    pub = priv.public_key()
    trials = 20
    valid_ok = 0
    msg_tamper_ok = 0
    sig_tamper_ok = 0

    for i in range(trials):
        msg = f"ed448-payload-{i:02d}".encode()
        sig = priv.sign(msg)
        assert len(sig) == 114
        pub.verify(sig, msg)
        valid_ok += 1

        bad_msg = bytes([msg[0] ^ 0x01]) + msg[1:]
        try:
            pub.verify(sig, bad_msg)
            msg_tamper_ok += 1
        except Exception:
            pass

        bad_sig = bytes([sig[0] ^ 0x01]) + sig[1:]
        try:
            pub.verify(bad_sig, msg)
            sig_tamper_ok += 1
        except Exception:
            pass

    print(
        f"c508_ed448_sign_verify: valid={valid_ok}/{trials} (114B), "
        f"msg_tamper_bypass={msg_tamper_ok}/{trials}, sig_tamper_bypass={sig_tamper_ok}/{trials}"
    )
    assert valid_ok == trials
    assert msg_tamper_ok == 0
    assert sig_tamper_ok == 0


if __name__ == "__main__":
    main()
