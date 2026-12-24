#!/usr/bin/env python3
"""
C509: secp256k1 ECDSA Sign/Verify & BIP-62 Low-S Canonicalization
=================================================================
Verifies ECDSA over `secp256k1`:
- `20/20` signatures verify cleanly.
- `0/20` 1-bit tampered messages pass verification.
- `20/20` signatures normalize cleanly to canonical low-`s` (`s <= n // 2`)
  and remain valid after canonicalization.

Primitive : ecdsa secp256k1 low s
Technique : C509: secp256k1 ECDSA Sign/Verify & BIP-62 Low-S Canonicalization
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c509_ecdsa_secp256k1_low_s.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import (
    decode_dss_signature,
    encode_dss_signature,
)

SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def main():
    priv = ec.generate_private_key(ec.SECP256K1())
    pub = priv.public_key()
    trials = 20
    valid_ok = 0
    tamper_bypass = 0
    low_s_ok = 0

    for i in range(trials):
        msg = f"secp256k1-tx-{i:02d}".encode()
        sig = priv.sign(msg, ec.ECDSA(hashes.SHA256()))
        pub.verify(sig, msg, ec.ECDSA(hashes.SHA256()))
        valid_ok += 1

        bad_msg = bytes([msg[0] ^ 0x01]) + msg[1:]
        try:
            pub.verify(sig, bad_msg, ec.ECDSA(hashes.SHA256()))
            tamper_bypass += 1
        except Exception:
            pass

        r, s = decode_dss_signature(sig)
        if s > SECP256K1_N // 2:
            s = SECP256K1_N - s
        low_sig = encode_dss_signature(r, s)
        pub.verify(low_sig, msg, ec.ECDSA(hashes.SHA256()))
        if s <= SECP256K1_N // 2:
            low_s_ok += 1

    print(
        f"c509_ecdsa_secp256k1_low_s: valid={valid_ok}/{trials}, "
        f"tamper_bypass={tamper_bypass}/{trials}, low_s_valid={low_s_ok}/{trials}"
    )
    assert valid_ok == trials
    assert tamper_bypass == 0
    assert low_s_ok == trials
    return {"valid_ok": valid_ok, "tamper_bypass": tamper_bypass, "low_s_ok": low_s_ok}


if __name__ == "__main__":
    main()
