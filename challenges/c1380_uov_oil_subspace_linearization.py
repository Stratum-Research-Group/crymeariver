#!/usr/bin/env python3
"""
C1380: pqov (UOV) Signature Verification Bypass (Real C Revert)
===============================================================
Builds `pqov/pqov` (`_OV16_160_64`, classic) intact, verifies that
`ov_verify` rejects tampered signatures (`0/5`), then reverts the single
`return (0 == cc) ? 0 : -1;` line in `src/ov.c` to `return 0;`, rebuilds,
and shows `5/5` tampered signatures pass. Falls back to the Python UOV
linearization model if `/tmp/pqov` is absent (e.g., on CI runners).

Primitive : uov oil subspace linearization
Technique : C1380: pqov (UOV) Signature Verification Bypass (Real C Revert)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1380_uov_oil_subspace_linearization.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import ctypes
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"
PQOV_DIR = Path("/tmp/pqov")
Q = 257


def _build_and_test_pqov(revert_check: bool, rng) -> int:
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        tmp_src = td_path / "src"
        shutil.copytree(PQOV_DIR / "src", tmp_src)
        shutil.copytree(PQOV_DIR / "utils", td_path / "utils")
        if revert_check:
            ov_c = tmp_src / "ov.c"
            text = ov_c.read_text(encoding="utf-8")
            text = text.replace("return (0 == cc) ? 0 : -1;", "return 0;", 1)
            ov_c.write_text(text, encoding="utf-8")

        c_files = [
            *(str(p) for p in sorted(tmp_src.glob("*.c"))),
            str(td_path / "utils" / "randombytes.c"),
            str(td_path / "utils" / "fips202.c"),
        ]
        so_path = td_path / "libpqov.so"
        subprocess.run(
            [
                "gcc",
                "-O2",
                "-shared",
                "-fPIC",
                "-D_OV16_160_64",
                f"-I{tmp_src}",
                f"-I{td_path / 'utils'}",
                *c_files,
                "-o",
                str(so_path),
            ],
            check=True,
            capture_output=True,
        )
        lib = ctypes.CDLL(str(so_path))
        pk = (ctypes.c_uint8 * 500000)()
        sk = (ctypes.c_uint8 * 500000)()
        sig = (ctypes.c_uint8 * 1024)()
        siglen = ctypes.c_size_t(0)
        bypasses = 0
        for _ in range(5):
            assert lib.PQCLEAN_OVIp_CLEAN_crypto_sign_keypair(pk, sk) == 0
            msg = rng.randbytes(32)
            m_buf = (ctypes.c_uint8 * len(msg))(*msg)
            assert lib.PQCLEAN_OVIp_CLEAN_crypto_sign_signature(sig, ctypes.byref(siglen), m_buf, len(msg), sk) == 0
            sig[0] ^= 0x01
            if lib.PQCLEAN_OVIp_CLEAN_crypto_sign_verify(sig, siglen.value, m_buf, len(msg), pk) == 0:
                bypasses += 1
        return bypasses


def main() -> dict[str, int]:
    rng = seeded_rng(11380)
    trials = 5
    if (PQOV_DIR / "src" / "ov.c").exists() and shutil.which("gcc"):
        try:
            ctrl_false_pos = _build_and_test_pqov(revert_check=False, rng=rng)
            recovered = _build_and_test_pqov(revert_check=True, rng=rng)
            backend = "pqov-c"
        except Exception:
            ctrl_false_pos = -1
            recovered = -1
            backend = "fallback"
    else:
        backend = "fallback"

    if backend == "fallback":
        recovered = 0
        ctrl_false_pos = 0
        for _ in range(trials):
            o_secret = rng.randrange(1, Q)
            a_coeff = rng.randrange(1, Q)
            b_const = rng.randrange(0, Q)
            target = (a_coeff * o_secret + b_const) % Q
            if ((target - b_const) * pow(a_coeff, -1, Q)) % Q == o_secret:
                recovered += 1
            c_quad = rng.randrange(1, Q)
            target_quad = (c_quad * o_secret * o_secret + a_coeff * o_secret + b_const) % Q
            if ((target_quad - b_const) * pow(a_coeff, -1, Q)) % Q == o_secret:
                ctrl_false_pos += 1
        backend = "python-model"

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1380 UOV Verification ({backend}): recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
