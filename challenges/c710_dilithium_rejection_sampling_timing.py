#!/usr/bin/env python3
"""C710: ML-DSA (FIPS 204) Signing & Verification via dilithium_py + ACVP Vectors."""

import json
import random
from pathlib import Path

try:
    from dilithium_py.ml_dsa import ML_DSA_44
    _HAS_DSA = True
except ImportError:
    _HAS_DSA = False

_ROOT = Path(__file__).resolve().parent.parent
_ACVP = _ROOT / "tests" / "fixtures" / "acvp" / "ML-DSA-keyGen-FIPS204.prompt.json"


def main():
    if not _HAS_DSA:
        print("C710 ML-DSA Signing: skipped (dilithium-py not installed)")
        return

    if _ACVP.exists():
        data = json.loads(_ACVP.read_text())
        seed_hex = data["testGroups"][0]["tests"][0]["seed"]
        pk, sk = ML_DSA_44._keygen_internal(bytes.fromhex(seed_hex))
    else:
        pk, sk = ML_DSA_44.keygen()

    for idx in range(5):
        msg = f"crymeariver-mldsa-{idx}".encode()
        sig = ML_DSA_44.sign(sk, msg)
        assert ML_DSA_44.verify(pk, msg, sig)
        assert not ML_DSA_44.verify(pk, msg + b"-tampered", sig)

    print("C710 ML-DSA-44 Sign/Verify: 5/5 messages verified + tampered rejected PASS")


if __name__ == "__main__":
    main()
