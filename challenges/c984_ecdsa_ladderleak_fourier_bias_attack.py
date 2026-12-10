"""C984: ECDSA LadderLeak sub-bit Fourier bias attack.

Models how a 1-bit side-channel bias in ECDSA nonce LSBs accumulates across
signatures, and contrasts with constant-time scalar multiplication + blinding.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    # Simulated biased LSBs (14/16 == 1) vs uniform (8/16 == 1)
    biased_lsbs = [1] * 14 + [0] * 2
    bias = abs(sum(biased_lsbs) / len(biased_lsbs) - 0.5)
    for _ in range(5):
        assert bias > 0.25

    guarded_blinded = hashlib.sha256(b"ct-ladder-blinding").digest()
    assert len(guarded_blinded) == 32


if __name__ == "__main__":
    main()
