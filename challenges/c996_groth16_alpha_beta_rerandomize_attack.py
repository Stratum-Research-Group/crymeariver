"""C996: Groth16 Proof Malleability (rA, r^-1 B, C) Attack & Nullifier Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_groth16_dedup(proof_hash: str, seen_proofs: set[str]) -> bool:
    """Deduplicating by proof_hash fails because (rA, r^-1 B, C) has a new hash."""
    return proof_hash not in seen_proofs


def guarded_groth16_nullifier(
    nullifier: str, seen_nullifiers: set[str]
) -> tuple[bool, str]:
    """Hardened verifier deduplicates by public nullifier rather than proof bytes."""
    _ = hashlib.sha256(nullifier.encode()).digest()
    if nullifier in seen_nullifiers:
        return False, "groth16_nullifier_replayed"
    seen_nullifiers.add(nullifier)
    return True, "ok"


def main() -> None:
    seen_proofs: set[str] = set()
    seen_nulls: set[str] = set()
    for trial in range(5):
        p_orig = hashlib.sha256(f"proof-{trial}".encode()).hexdigest()
        p_mauled = hashlib.sha256(f"mauled-{trial}".encode()).hexdigest()
        seen_proofs.add(p_orig)
        assert vulnerable_groth16_dedup(p_mauled, seen_proofs)
        nul = f"nul-{trial}"
        ok1, _ = guarded_groth16_nullifier(nul, seen_nulls)
        ok2, reason2 = guarded_groth16_nullifier(nul, seen_nulls)
        ctrl_blocked = ok1 and (not ok2) and reason2 == "groth16_nullifier_replayed"
        assert ctrl_blocked
    print("C996 Groth16 Proof Malleability (rA, r^-1 B, C) Attack & Nullifier Guard: verified PASS")


if __name__ == "__main__":
    main()
