#!/usr/bin/env python3
"""
C1041: BFT Consensus Double-Sign Equivocation Slashing Proof
===========================================================
In BFT consensus (Tendermint/HotStuff), a validator signing two conflicting
block hashes at the same (height, round) produces an unforgeable cryptographic
equivocation proof triggering deterministic stake slashing.

Primitive : bft consensus equivocation slashing proof
Technique : C1041: BFT Consensus Double-Sign Equivocation Slashing Proof
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1041_bft_consensus_equivocation_slashing_proof.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def sign_vote(sk: bytes, height: int, rnd: int, block_hash: bytes) -> bytes:
    return hmac.new(sk, f"{height}|{rnd}|".encode() + block_hash, hashlib.sha256).digest()


def is_slashable(v1: dict, v2: dict, sk: bytes) -> bool:
    ok1 = hmac.compare_digest(v1["sig"], sign_vote(sk, v1["h"], v1["r"], v1["bh"]))
    ok2 = hmac.compare_digest(v2["sig"], sign_vote(sk, v2["h"], v2["r"], v2["bh"]))
    return ok1 and ok2 and v1["h"] == v2["h"] and v1["r"] == v2["r"] and v1["bh"] != v2["bh"]


def main():
    sk = b"validator-consensus-key-32bytes!"
    v1 = {"h": 100, "r": 1, "bh": b"block_A", "sig": sign_vote(sk, 100, 1, b"block_A")}
    v2 = {"h": 100, "r": 1, "bh": b"block_B", "sig": sign_vote(sk, 100, 1, b"block_B")}
    v3 = {"h": 101, "r": 1, "bh": b"block_C", "sig": sign_vote(sk, 101, 1, b"block_C")}
    assert is_slashable(v1, v2, sk) is True
    assert is_slashable(v1, v3, sk) is False
    print("c1041_bft_consensus_equivocation_slashing_proof: detected conflicting (h=100,r=1) votes; honest height progression clean PASS")
    return {"challenge": "C738", "status": "PASS"}


if __name__ == "__main__":
    main()
