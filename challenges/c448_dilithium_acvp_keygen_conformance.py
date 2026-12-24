#!/usr/bin/env python3
"""
C448 [MODEL]: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py.
Verifies official NIST ACVP FIPS 204 ML-DSA-44/65/87 internal keygen vectors
and 5 round-trip sign/verify + tampered-message rejection checks.

Primitive : dilithium acvp keygen conformance
Technique : C448 [MODEL]: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c448_dilithium_acvp_keygen_conformance.py
Control   : see negative-control assertion in main()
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
        print("C448 ML-DSA ACVP Conformance: skipped (dilithium-py not installed)")
        return {'skipped': True}

    assert _PROMPT.exists() and _EXPECTED.exists(), f"Missing ACVP fixtures: {_PROMPT}"
    p_data = json.loads(_PROMPT.read_text(encoding="utf-8"))
    e_data = json.loads(_EXPECTED.read_text(encoding="utf-8"))

    checked = 0
    for pg, eg in zip(p_data["testGroups"], e_data["testGroups"]):
        dsa = _DSA_MAP[pg["parameterSet"]]
        for pt, et in zip(pg["tests"], eg["tests"]):
            pk, sk = dsa._keygen_internal(bytes.fromhex(pt["seed"]))
            assert pk == bytes.fromhex(et["pk"]), f"PK mismatch on tcId={pt.get('tcId')}"
            assert sk == bytes.fromhex(et["sk"]), f"SK mismatch on tcId={pt.get('tcId')}"
            checked += 1

    assert checked > 0, "Expected > 0 ACVP ML-DSA keyGen vectors to be verified"

    pk, sk = ML_DSA_44.keygen()
    for idx in range(5):
        msg = f"crymeariver-mldsa-{idx}".encode()
        sig = ML_DSA_44.sign(sk, msg)
        assert ML_DSA_44.verify(pk, msg, sig)
        assert not ML_DSA_44.verify(pk, msg + b"-tampered", sig)

    print(f"C448 ML-DSA ACVP+Sign/Verify: {checked}/{checked} ACVP vectors + 5/5 sign/verify PASS")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
