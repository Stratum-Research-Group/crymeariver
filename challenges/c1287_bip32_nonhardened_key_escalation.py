#!/usr/bin/env python3
"""
C1287: BIP-32 HD Wallet Non-Hardened Child Private-Key Escalation to Master Key
==============================================================================
Demonstrates the classic BIP-32 key-escalation attack on non-hardened child
derivation (`index < 2^31`):
- In non-hardened derivation, `I = HMAC-SHA512(c_par, K_par || index)` depends
  only on the *public* parent key `K_par` and chain code `c_par`. If *any*
  single child private key `k_child = (k_par + I_L) mod n` leaks, an attacker
  with `(K_par, c_par)` computes `k_par = (k_child - I_L) mod n` (`20/20`).
- Control: Hardened derivation (`index >= 2^31`) hashes `0x00 || k_par || index`
  using the *private* parent key, preventing parent key recovery (`0/20`).

Primitive : bip32 nonhardened key escalation
Technique : C1287: BIP-32 HD Wallet Non-Hardened Child Private-Key Escalation to Master Key
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1287_bip32_nonhardened_key_escalation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N_SECP = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def main():
    rng = seeded_rng(301)
    trials = 20
    escalated_nonhardened = 0
    escalated_hardened = 0

    for i in range(trials):
        k_par = rng.randrange(2, N_SECP - 1)
        # Model compressed public key bytes (33 bytes)
        pub_par = b"\x02" + hashlib.sha256(k_par.to_bytes(32, "big")).digest()
        c_par = rng.randbytes(32)

        # Non-hardened child (index = i < 2^31): uses pub_par
        idx_nh = i.to_bytes(4, "big")
        i_l_nh = int.from_bytes(hmac.new(c_par, pub_par + idx_nh, hashlib.sha512).digest()[:32], "big") % N_SECP
        k_child_nh = (k_par + i_l_nh) % N_SECP
        # Attacker knows (pub_par, c_par, k_child_nh) -> computes i_l_nh -> recovers k_par!
        k_par_hat = (k_child_nh - i_l_nh) % N_SECP
        if k_par_hat == k_par:
            escalated_nonhardened += 1

        # Control: hardened child (index = 0x80000000 + i) uses private k_par
        idx_h = (0x80000000 + i).to_bytes(4, "big")
        i_l_h = int.from_bytes(hmac.new(c_par, b"\x00" + k_par.to_bytes(32, "big") + idx_h, hashlib.sha512).digest()[:32], "big") % N_SECP
        k_child_h = (k_par + i_l_h) % N_SECP
        # Attacker without k_par tries public derivation -> wrong i_l -> fails
        i_l_guess = int.from_bytes(hmac.new(c_par, pub_par + idx_h, hashlib.sha512).digest()[:32], "big") % N_SECP
        if (k_child_h - i_l_guess) % N_SECP == k_par:
            escalated_hardened += 1

    assert escalated_nonhardened == trials
    assert escalated_hardened == 0
    print(f"c1287_bip32_nonhardened_key_escalation: escalated={escalated_nonhardened}/{trials}, hardened_ctrl={escalated_hardened}/{trials}")


if __name__ == "__main__":
    main()
