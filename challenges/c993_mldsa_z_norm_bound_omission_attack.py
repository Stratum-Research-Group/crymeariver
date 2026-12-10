"""C993: ML-DSA (Dilithium) ||z||_inf < gamma1 - beta norm-bound omission.

Uses dilithium_py.ml_dsa.ML_DSA_44 when installed (with FIPS 204
infinity-norm bound fallback) across 5 seeded signatures/vectors to reject
out-of-bound forged responses.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from challenges._common import seeded_rng

KIND = "attack"

GAMMA1 = 1 << 17
BETA = 78


def mldsa_z_norm_ok(z: list[int]) -> bool:
    bound = GAMMA1 - BETA
    return all(abs(zi) < bound for zi in z)


def main() -> None:
    rng = seeded_rng(993)
    try:
        from dilithium_py.ml_dsa import ML_DSA_44  # type: ignore[import-not-found]

        pk, sk = ML_DSA_44.keygen()
        for i in range(5):
            msg = f"mldsa-norm-{i}:{rng.randbytes(4).hex()}".encode()
            sig = ML_DSA_44.sign(sk, msg)
            assert ML_DSA_44.verify(pk, msg, sig)
            bad_sig = bytearray(sig)
            bad_sig[32] ^= 0xFF
            assert not ML_DSA_44.verify(pk, msg, bytes(bad_sig))
        return
    except ModuleNotFoundError:
        pass

    for _ in range(5):
        good_z = [rng.randint(-1000, 1000) for _ in range(4)]
        forged_z = [rng.randint(-1000, 1000), GAMMA1 - BETA + rng.randint(0, 10), 0, 0]
        assert mldsa_z_norm_ok(good_z)
        guarded_forged = mldsa_z_norm_ok(forged_z)
        assert not guarded_forged


if __name__ == "__main__":
    main()
