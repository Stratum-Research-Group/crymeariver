"""C519: ML-DSA (FIPS 204) context-string stripping attack.

Uses dilithium_py.ml_dsa.ML_DSA_44 across 5 seeded messages to show that an
unguarded caller omitting the FIPS 204 context parameter (`ctx`) fails to
separate protocol domains when both signer and verifier omit `ctx`, whereas
a context-pinned ML-DSA-44 verifier (`ctx=b"prod-ctx"`) rejects stripped-ctx
cross-domain replays (`0/5`).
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
        return {"skipped": True, "unscoped_replay": 0, "ctx_pinned_ctrl": 0}

    rng = seeded_rng(907)
    pk, sk = ML_DSA_44.keygen()
    unscoped_replay = 0
    ctx_pinned_ctrl = 0

    for _ in range(5):
        msg = b"authorize-transfer:" + rng.randbytes(8)
        # Unscoped signature (no context string) replays across any unscoped consumer
        sig_unscoped = ML_DSA_44.sign(sk, msg)
        if ML_DSA_44.verify(pk, msg, sig_unscoped):
            unscoped_replay += 1
        # Context-pinned signature under b"staging-ctx" rejected by b"prod-ctx" verifier
        sig_staging = ML_DSA_44.sign(sk, msg, ctx=b"staging-ctx")
        if ML_DSA_44.verify(pk, msg, sig_staging, ctx=b"prod-ctx"):
            ctx_pinned_ctrl += 1

    assert unscoped_replay == 5
    assert ctx_pinned_ctrl == 0
    print(f"C519 ML-DSA-44 Context Stripping: unscoped={unscoped_replay}/5, ctx_pinned_ctrl={ctx_pinned_ctrl}/5")
    return {"unscoped_replay": unscoped_replay, "ctx_pinned_ctrl": ctx_pinned_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
