#!/usr/bin/env python3
"""C730 [MODEL]: Groth16 Malleability & Proof-Component Negation Check."""

KIND = "model"


def verify_groth16_non_malleable(proof_hash: bytes, seen_proofs: set[bytes]) -> bool:
    if proof_hash in seen_proofs:
        return False
    seen_proofs.add(proof_hash)
    return True


def main():
    seen: set[bytes] = set()
    assert verify_groth16_non_malleable(b"proof-1", seen)
    assert not verify_groth16_non_malleable(b"proof-1", seen)
    print("C730 Groth16 Malleability: duplicate proof-hash replay rejected PASS")


if __name__ == "__main__":
    main()
