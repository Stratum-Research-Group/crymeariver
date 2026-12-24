#!/usr/bin/env python3
"""
C1303: BIP-32 HD Wallet Non-Hardened Child-to-Parent Key Recovery
================================================================
Vulnerable behavior:
  In BIP-32 Hierarchical Deterministic (HD) wallets, non-hardened child
  derivation (`index < 2^31`) computes:
    `I = HMAC-SHA512(chain_code, K_par || index)`
    `k_child = (k_par + IL) mod n`
  Because `K_par` and `chain_code` are public (in the parent `xpub`),
  leaking ANY SINGLE non-hardened child private key `k_child` allows an
  attacker to compute `IL` directly and recover the parent/master private
  key: `k_par = (k_child - IL) mod n`!

Fix:
  Use hardened derivation (`index >= 2^31`, hashing `0x00 || k_par || index`)
  for sensitive account levels so `IL` cannot be computed from `xpub` alone.

Primitive : bip32 nonhardened parent key recovery
Technique : C1303: BIP-32 HD Wallet Non-Hardened Child-to-Parent Key Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1303_bip32_nonhardened_parent_key_recovery.py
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

# secp256k1 group order
N_SECP = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def derive_nonhardened(k_par: int, K_par_bytes: bytes, chain_code: bytes, index: int) -> int:
    assert 0 <= index < (1 << 31)
    I = hmac.new(chain_code, K_par_bytes + index.to_bytes(4, "big"), hashlib.sha512).digest()
    IL = int.from_bytes(I[:32], "big")
    return (k_par + IL) % N_SECP


def derive_hardened(k_par: int, chain_code: bytes, index: int) -> int:
    assert index >= (1 << 31)
    I = hmac.new(chain_code, b"\x00" + k_par.to_bytes(32, "big") + index.to_bytes(4, "big"), hashlib.sha512).digest()
    IL = int.from_bytes(I[:32], "big")
    return (k_par + IL) % N_SECP


def main():
    rng = seeded_rng(457)
    k_par = rng.randrange(1, N_SECP)
    K_par_bytes = hashlib.sha256(k_par.to_bytes(32, "big")).digest()  # Modeled compressed pubkey
    chain_code = rng.randbytes(32)

    # Vulnerable: non-hardened child key leaked alongside parent xpub (K_par_bytes, chain_code)
    idx_nonhard = 5
    k_child = derive_nonhardened(k_par, K_par_bytes, chain_code, idx_nonhard)

    # Attack: attacker computes IL from public (K_par_bytes, chain_code, idx_nonhard)
    I_pub = hmac.new(chain_code, K_par_bytes + idx_nonhard.to_bytes(4, "big"), hashlib.sha512).digest()
    IL_pub = int.from_bytes(I_pub[:32], "big")
    recovered_k_par = (k_child - IL_pub) % N_SECP
    assert recovered_k_par == k_par

    # Fix: hardened derivation (idx >= 2^31) binds secret k_par into HMAC input
    idx_hard = (1 << 31) + 5
    k_child_hard = derive_hardened(k_par, chain_code, idx_hard)
    I_guess = hmac.new(chain_code, K_par_bytes + idx_hard.to_bytes(4, "big"), hashlib.sha512).digest()
    assert (k_child_hard - int.from_bytes(I_guess[:32], "big")) % N_SECP != k_par

    print("c1303_bip32_nonhardened_parent_key_recovery: leaked non-hardened child + xpub recovered exact master k_par, hardened derivation fix blocks PASS")
    return {"recovered_parent": True, "hardened_protected": True}


if __name__ == "__main__":
    main()
