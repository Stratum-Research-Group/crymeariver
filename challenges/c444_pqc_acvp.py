#!/usr/bin/env python3
"""
C444: Post-Quantum Cryptography (FIPS 203 ML-KEM & FIPS 204 ML-DSA) ACVP Verification.
Computes ML-KEM and ML-DSA keyGen from ACVP seeds (d, z and xi) via kyber-py & dilithium-py
and compares ek/dk and pk/sk byte-for-byte against NIST ACVP expectedResults.

Primitive : pqc acvp
Technique : C444: Post-Quantum Cryptography (FIPS 203 ML-KEM & FIPS 204 ML-DSA) ACVP Verification.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c444_pqc_acvp.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import json
import shutil
import subprocess
import time
from pathlib import Path

try:
    from kyber_py.ml_kem import ML_KEM_512, ML_KEM_768, ML_KEM_1024
    from dilithium_py.ml_dsa import ML_DSA_44, ML_DSA_65, ML_DSA_87
    _HAS_PQC = True
except ImportError:
    _HAS_PQC = False

_ROOT = Path(__file__).resolve().parent.parent
A_DIR = _ROOT / "tests" / "fixtures" / "acvp"

ML_KEM_MAP = {
    "ML-KEM-512": ML_KEM_512 if _HAS_PQC else None,
    "ML-KEM-768": ML_KEM_768 if _HAS_PQC else None,
    "ML-KEM-1024": ML_KEM_1024 if _HAS_PQC else None,
}

ML_DSA_MAP = {
    "ML-DSA-44": ML_DSA_44 if _HAS_PQC else None,
    "ML-DSA-65": ML_DSA_65 if _HAS_PQC else None,
    "ML-DSA-87": ML_DSA_87 if _HAS_PQC else None,
}


def check_ml_kem():
    t0 = time.perf_counter()
    prompt = json.loads((A_DIR / "ML-KEM-keyGen-FIPS203.prompt.json").read_text())
    expected = json.loads((A_DIR / "ML-KEM-keyGen-FIPS203.expectedResults.json").read_text())
    count = 0
    for pg, eg in zip(prompt["testGroups"], expected["testGroups"]):
        kem = ML_KEM_MAP[pg["parameterSet"]]
        for pt, et in zip(pg["tests"], eg["tests"]):
            assert pt["tcId"] == et["tcId"]
            d = bytes.fromhex(pt["d"])
            z = bytes.fromhex(pt["z"])
            ek, dk = kem._keygen_internal(d, z)
            assert ek == bytes.fromhex(et["ek"]) and dk == bytes.fromhex(et["dk"])
            count += 1
    ms = (time.perf_counter() - t0) * 1000
    src = A_DIR.relative_to(_ROOT)
    print(f"C444 ML-KEM (FIPS 203 keyGen ACVP, src={src}): {count}/{count} computed-and-matched ({ms:.1f} ms)")


def check_ml_dsa():
    t0 = time.perf_counter()
    prompt = json.loads((A_DIR / "ML-DSA-keyGen-FIPS204.prompt.json").read_text())
    expected = json.loads((A_DIR / "ML-DSA-keyGen-FIPS204.expectedResults.json").read_text())
    count = 0
    for pg, eg in zip(prompt["testGroups"], expected["testGroups"]):
        dsa = ML_DSA_MAP[pg["parameterSet"]]
        for pt, et in zip(pg["tests"], eg["tests"]):
            assert pt["tcId"] == et["tcId"]
            xi = bytes.fromhex(pt["seed"])
            pk, sk = dsa._keygen_internal(xi)
            assert pk == bytes.fromhex(et["pk"]) and sk == bytes.fromhex(et["sk"])
            count += 1
    ms = (time.perf_counter() - t0) * 1000
    src = A_DIR.relative_to(_ROOT)
    print(f"C444 ML-DSA (FIPS 204 keyGen ACVP, src={src}): {count}/{count} computed-and-matched ({ms:.1f} ms)")


def check_slh_dsa():
    import sys
    if str(_ROOT) not in sys.path:
        sys.path.insert(0, str(_ROOT))
    from pqc_and_formal.slh_dsa_ref import SLH_DSA
    t0 = time.perf_counter()
    slh = SLH_DSA("SLH-DSA-SHA2-128f")
    pk, sk = slh.keygen_internal(b"\x01" * 16, b"\x02" * 16, b"\x03" * 16)
    sig = slh.sign_internal(b"crymeariver-fips205", sk, addrnd=b"\x04" * 16)
    assert slh.verify_internal(b"crymeariver-fips205", sig, pk)
    assert not slh.verify_internal(b"tampered", sig, pk)
    ms = (time.perf_counter() - t0) * 1000
    print(f"C444 SLH-DSA (FIPS 205 SHA2-128f): keyGen+sign+verify PASS, tampered_ctrl=rejected ({ms:.1f} ms)")


def check_lean_lattice_defs():
    lean_bin = shutil.which("lean")
    lean_file = _ROOT / "pqc_and_formal" / "LatticeCryptoDefs.lean"
    if lean_bin is None or not lean_file.exists():
        return
    t0 = time.perf_counter()
    res = subprocess.run([lean_bin, str(lean_file)], capture_output=True, text=True, timeout=60)
    assert res.returncode == 0, f"Lean check failed:\n{res.stdout}\n{res.stderr}"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C444 Lean 4 (LatticeCryptoDefs.lean): verified ({ms:.1f} ms)")


def main():
    check_lean_lattice_defs()
    if not _HAS_PQC:
        print("C444 PQC ACVP: skipped (kyber-py / dilithium-py not installed)")
        return {'skipped': True}
    if not (A_DIR / "ML-KEM-keyGen-FIPS203.prompt.json").exists():
        print("C444 PQC ACVP: skipped (a/ ACVP vectors not present)")
        return {'skipped': True}
    check_ml_kem()
    check_ml_dsa()
    check_slh_dsa()


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
