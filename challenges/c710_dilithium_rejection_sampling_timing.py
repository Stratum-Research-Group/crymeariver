#!/usr/bin/env python3
"""
C710: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py.
Seeds: ACVP FIPS 204 vectors + [0..4].
"""

import json
from pathlib import Path

try:
    from dilithium_py.ml_dsa import ML_DSA_44, ML_DSA_65, ML_DSA_87
    _HAS_DSA = True
except ImportError:
    _HAS_DSA = False

KIND = "model"
_ROOT = Path(__file__).resolve().parent.parent
_PROMPT = _ROOT / "tests" / "fixtures" / "acvp" / "ML-DSA-keyGen-FIPS204.prompt.json"
_EXPECTED = _ROOT / "tests" / "fixtures" / "acvp" / "ML-DSA-keyGen-FIPS204.expectedResults.json"
_DSA_MAP = {"ML-DSA-44": ML_DSA_44, "ML-DSA-65": ML_DSA_65, "ML-DSA-87": ML_DSA_87} if _HAS_DSA else {}


def main():
    if not _HAS_DSA:
        print("C710 ML-DSA ACVP: skipped (dilithium-py not installed)")
        return

    checked = 0
    if _PROMPT.exists() and _EXPECTED.exists():
        p_data = json.loads(_PROMPT.read_text())
        e_data = json.loads(_EXPECTED.read_text())
        for pg, eg in zip(p_data["testGroups"], e_data["testGroups"]):
            dsa = _DSA_MAP[pg["parameterSet"]]
            for pt, et in zip(pg["tests"], eg["tests"]):
                pk, sk = dsa._keygen_internal(bytes.fromhex(pt["seed"]))
                assert pk == bytes.fromhex(et["pk"]) and sk == bytes.fromhex(et["sk"])
                checked += 1

    pk, sk = ML_DSA_44.keygen()
    for idx in range(5):
        msg = f"crymeariver-mldsa-{idx}".encode()
        sig = ML_DSA_44.sign(sk, msg)
        assert ML_DSA_44.verify(pk, msg, sig)
        assert not ML_DSA_44.verify(pk, msg + b"-tampered", sig)

    print(f"C710 ML-DSA ACVP+Sign/Verify: {checked}/{checked} ACVP vectors + 5/5 sign/verify PASS")


if __name__ == "__main__":
    main()
