#!/usr/bin/env python3
"""
C321: Symmetric Challenge-Response Reflection Attack vs. Role-Separated MAC
===========================================================================
Demonstrates a classic protocol reflection attack when initiator and responder
use identical unlabelled MAC formulas `HMAC(K, nonce)`:
- When Alice sends challenge `N_A` to Bob, a MitM opens a second session to
  Alice using `N_A` as the challenge; Alice replies with `HMAC(K, N_A)`, which
  the MitM reflects back to Alice in session 1 to authenticate without knowing
  `K` (`20/20` reflected).
- Control: Role-separated MAC labels (`"C2S|" + N` vs `"S2C|" + N`) block
  `100%` of reflection attacks (`0/20`).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(321)
    trials = 20
    reflected_unlabelled = 0
    reflected_role_sep = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        nonce_a = rng.randbytes(16)

        # Unlabelled: Alice's responder oracle computes HMAC(K, nonce_a) == expected initiator tag!
        alice_expected_unlabelled = hmac.new(key, nonce_a, hashlib.sha256).digest()
        mitm_reflected = hmac.new(key, nonce_a, hashlib.sha256).digest()
        if hmac.compare_digest(mitm_reflected, alice_expected_unlabelled):
            reflected_unlabelled += 1

        # Control: role-separated labels ("S2C|" expected by Alice, "C2S|" produced by oracle)
        alice_expected_s2c = hmac.new(key, b"S2C|" + nonce_a, hashlib.sha256).digest()
        oracle_c2s = hmac.new(key, b"C2S|" + nonce_a, hashlib.sha256).digest()
        if hmac.compare_digest(oracle_c2s, alice_expected_s2c):
            reflected_role_sep += 1

    assert reflected_unlabelled == trials
    assert reflected_role_sep == 0
    print(f"c321_reflection_attack_role_sep: reflected={reflected_unlabelled}/{trials}, role_sep_ctrl={reflected_role_sep}/{trials}")


if __name__ == "__main__":
    main()
