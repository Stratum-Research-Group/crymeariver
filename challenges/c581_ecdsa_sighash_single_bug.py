#!/usr/bin/env python3
"""
C581: Bitcoin SIGHASH_SINGLE Constant-Hash (0x01...00) Replay Forgery
=====================================================================
Demonstrates the classic Bitcoin SIGHASH_SINGLE bug: when an input index
exceeds the output count, the sighash function returns the constant digest
`0x0000...0001` instead of hashing the transaction, allowing a valid signature
from one transaction to be replayed verbatim on any other transaction:
- Attack: `20/20` signatures replayed across unrelated transactions.
- Control: `0/20` signatures replay when sighash binds the full transaction.

Primitive : ecdsa sighash single bug
Technique : C581: Bitcoin SIGHASH_SINGLE Constant-Hash (0x01...00) Replay Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c581_ecdsa_sighash_single_bug.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils

SIGHASH_BUG_CONST = b"\x01" + b"\x00" * 31


def buggy_sighash(tx: bytes, input_idx: int, n_outputs: int) -> bytes:
    if input_idx >= n_outputs:
        return SIGHASH_BUG_CONST
    return hashlib.sha256(tx).digest()


def main():
    trials = 20
    replayed = 0
    bound_ctrl = 0

    for i in range(trials):
        priv = ec.generate_private_key(ec.SECP256K1())
        pub = priv.public_key()

        tx1 = f"TX_LEGIT_{i}:from=alice,to=bob,amt=1".encode()
        tx2 = f"TX_THEFT_{i}:from=alice,to=mallory,amt=9999".encode()

        # Buggy SIGHASH_SINGLE: input_idx=2 >= n_outputs=1 -> constant hash
        h1_bug = buggy_sighash(tx1, input_idx=2, n_outputs=1)
        sig_bug = priv.sign(h1_bug, ec.ECDSA(utils.Prehashed(hashes.SHA256())))

        # Replay sig_bug onto completely different tx2
        h2_bug = buggy_sighash(tx2, input_idx=2, n_outputs=1)
        try:
            pub.verify(sig_bug, h2_bug, ec.ECDSA(utils.Prehashed(hashes.SHA256())))
            replayed += 1
        except InvalidSignature:
            pass

        # Control: proper transaction-bound sighash rejects replay
        sig_good = priv.sign(tx1, ec.ECDSA(hashes.SHA256()))
        try:
            pub.verify(sig_good, tx2, ec.ECDSA(hashes.SHA256()))
            bound_ctrl += 1
        except InvalidSignature:
            pass

    print(f"c581_ecdsa_sighash_single_bug: replayed={replayed}/{trials}, bound_sighash_ctrl={bound_ctrl}/{trials}")
    assert replayed == trials
    assert bound_ctrl == 0
    return {"replayed": replayed, "bound_ctrl": bound_ctrl}


if __name__ == "__main__":
    main()
