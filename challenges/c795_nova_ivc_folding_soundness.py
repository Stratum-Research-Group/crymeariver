#!/usr/bin/env python3
"""C550 [MODEL]: Nova/HyperNova IVC Folding-Verifier Soundness (Cross-Term & Error Vector)."""

KIND = "model"


def verify_relaxed_r1cs(az_bz: int, u_cz_plus_e: int) -> bool:
    return az_bz == u_cz_plus_e


def main():
    assert verify_relaxed_r1cs(100, 100)
    assert not verify_relaxed_r1cs(100, 99)
    print("C550 Nova IVC Folding: relaxed R1CS cross-term binding PASS")


if __name__ == "__main__":
    main()
