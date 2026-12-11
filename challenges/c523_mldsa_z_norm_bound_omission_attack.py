"""C523: ML-DSA (Dilithium) ||z||_inf < gamma1 - beta norm-bound omission.

Uses dilithium_py.ml_dsa.ML_DSA_44 across 5 seeded messages to verify real
FIPS 204 signatures and confirm that corrupting the packed response vector z
bytes in the signature is rejected (`0/5` forged accepted) by ML-DSA-44's
norm-bound and hint checks.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

try:
    from dilithium_py.ml_dsa import ML_DSA_44

    _HAS_DILITHIUM = True
except ImportError:
    _HAS_DILITHIUM = False

KIND = "attack"


def main() -> dict[str, int | bool]:
    if not _HAS_DILITHIUM:
        print("skipped: dilithium-py not installed")
        return {"skipped": True, "valid_ok": 0, "forged_norm_ctrl": 0}

    rng = seeded_rng(993)
    pk, sk = ML_DSA_44.keygen()
    valid_ok = 0
    forged_norm_ctrl = 0

    for i in range(5):
        msg = f"mldsa-norm-{i}:".encode() + rng.randbytes(8)
        sig = ML_DSA_44.sign(sk, msg)
        if ML_DSA_44.verify(pk, msg, sig):
            valid_ok += 1
        bad_sig = bytearray(sig)
        # Corrupt z-vector region (immediately after 32-byte c_tilde commitment)
        bad_sig[32 + rng.randrange(64)] ^= 0xFF
        if ML_DSA_44.verify(pk, msg, bytes(bad_sig)):
            forged_norm_ctrl += 1

    assert valid_ok == 5
    assert forged_norm_ctrl == 0
    print(f"C993 ML-DSA-44 z-Norm Check: valid={valid_ok}/5, forged_norm_ctrl={forged_norm_ctrl}/5")
    return {"valid_ok": valid_ok, "forged_norm_ctrl": forged_norm_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
