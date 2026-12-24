#!/usr/bin/env python3
"""
C505: Ed25519 RFC 8032 Canonical S < L Malleability Rejection
=============================================================
Demonstrates Ed25519 signature malleability (`S' = S + L`, where `L` is the
Ed25519 base-point order) and verifies RFC 8032 canonical rejection:
- `20/20` original Ed25519 signatures verify cleanly.
- `0/20` malleated signatures (`S + L < 2^256`) are accepted by `cryptography`.

Primitive : ed25519 canonical s check
Technique : C505: Ed25519 RFC 8032 Canonical S < L Malleability Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c505_ed25519_canonical_s_check.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.asymmetric import ed25519

ED25519_L = (1 << 252) + 27742317777372353535851937790883648493


def main():
    priv = ed25519.Ed25519PrivateKey.generate()
    pub = priv.public_key()

    trials = 20
    valid_ok = 0
    malleated_ok = 0

    for i in range(trials):
        msg = f"ed25519-canonical-s-{i}".encode()
        sig = priv.sign(msg)
        pub.verify(sig, msg)
        valid_ok += 1

        r_bytes, s_bytes = sig[:32], sig[32:]
        s_int = int.from_bytes(s_bytes, "little")
        s_mal = s_int + ED25519_L
        assert s_mal < (1 << 256)
        mal_sig = r_bytes + s_mal.to_bytes(32, "little")

        try:
            pub.verify(mal_sig, msg)
            malleated_ok += 1
        except Exception:
            pass

    print(
        f"c505_ed25519_canonical_s_check: valid={valid_ok}/{trials}, "
        f"malleated_s_plus_L_accepted={malleated_ok}/{trials}"
    )
    assert valid_ok == trials
    assert malleated_ok == 0


if __name__ == "__main__":
    main()
