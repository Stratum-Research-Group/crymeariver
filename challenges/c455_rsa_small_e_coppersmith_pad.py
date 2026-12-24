#!/usr/bin/env python3
"""
C455: RSA e=3 Known-Prefix Short-Suffix Recovery
================================================
When textbook RSA with e=3 encrypts a message with a known fixed prefix and
a small 12-bit unknown suffix (e.g., a 4-digit PIN or short OTP), an attacker
without the private key recovers the suffix directly by testing pow(prefix + s, 3, n):
- Attack: `20/20` 12-bit suffixes recovered from textbook RSA e=3 ciphertexts.
- Control: `0/20` recovered when RSA-OAEP randomized padding is used.

Primitive : rsa small e coppersmith pad
Technique : C455: RSA e=3 Known-Prefix Short-Suffix Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c455_rsa_small_e_coppersmith_pad.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import random
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    oaep_ctrl = 0

    priv = rsa.generate_private_key(public_exponent=3, key_size=1024)
    pub = priv.public_key()
    n = pub.public_numbers().n

    for i in range(trials):
        prefix = f"OTP_SESSION_{i:04d}_PIN=".encode()
        secret_pin = rng.randrange(0, 4096)
        msg = prefix + f"{secret_pin:04d}".encode()
        m = int.from_bytes(msg, "big")
        ct = pow(m, 3, n)

        # Attack: deterministic textbook RSA allows offline exhaustive verification
        found = None
        for cand in range(4096):
            mc = int.from_bytes(prefix + f"{cand:04d}".encode(), "big")
            if pow(mc, 3, n) == ct:
                found = cand
                break
        if found == secret_pin:
            recovered += 1

        # Control: RSA-OAEP is randomized (IND-CPA), offline guessing fails
        oaep_ct = pub.encrypt(
            msg,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None,
            ),
        )
        oaep_int = int.from_bytes(oaep_ct, "big")
        if pow(m, 3, n) == oaep_int:
            oaep_ctrl += 1

    print(f"c455_rsa_small_e_coppersmith_pad: recovered={recovered}/{trials}, oaep_ctrl={oaep_ctrl}/{trials}")
    assert recovered == trials
    assert oaep_ctrl == 0
    return {"recovered": recovered, "oaep_ctrl": oaep_ctrl}


if __name__ == "__main__":
    main()
