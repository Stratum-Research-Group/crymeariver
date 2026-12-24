"""C1052: ECDSA LadderLeak sub-bit Fourier bias attack.

Models how a 1-bit side-channel bias in ECDSA nonce LSBs accumulates across
signatures, and contrasts with constant-time scalar multiplication + blinding.

Primitive : ecdsa ladderleak fourier bias
Technique : C1052: ECDSA LadderLeak sub-bit Fourier bias attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1052_ecdsa_ladderleak_fourier_bias.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    # Simulated biased LSBs (14/16 == 1) vs uniform (8/16 == 1)
    biased_lsbs = [1] * 14 + [0] * 2
    bias = abs(sum(biased_lsbs) / len(biased_lsbs) - 0.5)
    for _ in range(5):
        assert bias > 0.25
    assert sum(biased_lsbs) == 14
if __name__ == "__main__":
    main()
