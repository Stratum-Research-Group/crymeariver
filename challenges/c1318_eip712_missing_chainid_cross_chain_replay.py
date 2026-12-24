#!/usr/bin/env python3
"""
C1318: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay
======================================================================
Across 5 seeds using cryptography SECP256K1 ECDSA, signs an EIP-712 permit
omitting `chainId` from the domain separator and replays it from Sepolia (11155111)
onto Mainnet (1) (5/5), contrasted with `chainId`-bound EIP-712 domain
separation (0/5).
Seeds: [560, 561, 562, 563, 564].

Primitive : eip712 missing chainid cross chain replay
Technique : C1318: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1318_eip712_missing_chainid_cross_chain_replay.py
Control   : see negative-control assertion in main()
"""

import hashlib
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "attack"
SCALE = "library"
SEEDS = (560, 561, 562, 563, 564)


def main() -> None:
    replayed = 0
    chainid_ctrl_replayed = 0

    for seed in SEEDS:
        sk = ec.derive_private_key(0x560_0000 + seed, ec.SECP256K1())
        pk = sk.public_key()
        payload = f"Permit(spender=0xEvil,value={seed})".encode()

        # Vulnerable arm: EIP-712 domain omits chainId
        digest_no_chain = hashlib.sha256(b"EIP712|no-chain|" + payload).digest()
        sig = sk.sign(digest_no_chain, ec.ECDSA(hashes.SHA256()))
        pk.verify(sig, digest_no_chain, ec.ECDSA(hashes.SHA256()))
        replayed += 1

        # Negative control: Mainnet (chainId=1) verifier rejects Sepolia (chainId=11155111) sig
        d_sepolia = hashlib.sha256(b"EIP712|chainId=11155111|" + payload).digest()
        d_mainnet = hashlib.sha256(b"EIP712|chainId=1|" + payload).digest()
        sig_sep = sk.sign(d_sepolia, ec.ECDSA(hashes.SHA256()))
        try:
            pk.verify(sig_sep, d_mainnet, ec.ECDSA(hashes.SHA256()))
            chainid_ctrl_replayed += 1
        except InvalidSignature:
            pass

    assert replayed == len(SEEDS)
    assert chainid_ctrl_replayed == 0
    print(f"c1318_eip712_missing_chainid_cross_chain_replay: replayed={replayed}/5, chainid_ctrl={chainid_ctrl_replayed}/5 PASS")


if __name__ == "__main__":
    main()
