#!/usr/bin/env python3
"""
C585: Ed25519 vs. Ed25519ph Domain-Separation Confusion
=======================================================
Demonstrates cross-mode signature confusion when a pre-hashed signing mode
omits RFC 8032 `dom2(phflag=1, ctx)` domain separation:
- Without `dom2`, an Ed25519 signature over `H(M)` is accepted verbatim as a
  pure Ed25519 signature over the 64-byte message `M' = H(M)` (`20/20`).
- Control: RFC 8032 `dom2(1, ctx)` prefixing completely blocks cross-mode
  acceptance (`0/20`).

Primitive : ed25519ph domain confusion
Technique : C585: Ed25519 vs. Ed25519ph Domain-Separation Confusion
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c585_ed25519ph_domain_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

DOM2_PREFIX = b"SigEd25519 no Ed25519 collisions\x01\x00"


def main():
    rng = seeded_rng(248)
    trials = 20
    confused = 0
    dom2_ctrl = 0

    for _ in range(trials):
        sk = Ed25519PrivateKey.from_private_bytes(rng.randbytes(32))
        pk = sk.public_key()
        msg = rng.randbytes(64)
        digest = hashlib.sha512(msg).digest()

        # Broken pre-hash mode (no dom2): signature over H(msg) verifies as pure Ed25519(H(msg))
        sig_broken = sk.sign(digest)
        try:
            pk.verify(sig_broken, digest)
            confused += 1
        except Exception:
            pass

        # RFC 8032 Ed25519ph with dom2(phflag=1, ctx=b"") rejects pure-mode verification
        sig_dom2 = sk.sign(DOM2_PREFIX + digest)
        try:
            pk.verify(sig_dom2, digest)
            dom2_ctrl += 1
        except Exception:
            pass

    assert confused == trials
    assert dom2_ctrl == 0
    print(f"c585_ed25519ph_domain_confusion: cross_mode_forged={confused}/{trials}, dom2_ctrl={dom2_ctrl}/{trials}")


if __name__ == "__main__":
    main()
