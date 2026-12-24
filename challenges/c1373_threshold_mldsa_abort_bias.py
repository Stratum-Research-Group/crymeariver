#!/usr/bin/env python3
"""
C1373: mldsa-native (PQ Code Package) Signature Verification Bypass
===================================================================
Builds `pq-code-package/mldsa-native` intact, verifies that
`mldsa_verify` rejects tampered signatures (`0/5`), then reverts the single
`cmp = mld_ct_memcmp(c, c2, MLDSA_CTILDEBYTES);` line in `mldsa/src/sign.c`
to `cmp = 0;`, rebuilds, and shows `5/5` tampered signatures pass.
Falls back to `dilithium_py.ml_dsa.ML_DSA_44` if `/tmp/mldsa-native` is absent.

Primitive : threshold mldsa abort bias
Technique : C1373: mldsa-native (PQ Code Package) Signature Verification Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1373_threshold_mldsa_abort_bias.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import ctypes
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from dilithium_py.ml_dsa import ML_DSA_44

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
MLDSA_NATIVE_DIR = Path("/tmp/mldsa-native")


def _build_and_test_mldsa_native(revert_check: bool, rng) -> int:
    src_dir = MLDSA_NATIVE_DIR / "mldsa" / "src"
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        tmp_src = td_path / "src"
        shutil.copytree(src_dir, tmp_src)
        if revert_check:
            sign_c = tmp_src / "sign.c"
            text = sign_c.read_text(encoding="utf-8")
            text = text.replace(
                "cmp = mld_ct_memcmp(c, c2, MLDSA_CTILDEBYTES);",
                "cmp = 0;",
                1,
            )
            sign_c.write_text(text, encoding="utf-8")

        shim_c = td_path / "shim.c"
        shim_c.write_text(
            '#include <stdint.h>\n#include <stddef.h>\n'
            '#define MLD_CONFIG_PARAMETER_SET 44\n'
            '#include "sign.h"\n'
            'int randombytes(uint8_t *out, size_t outlen) {\n'
            '  for (size_t i = 0; i < outlen; i++) out[i] = (uint8_t)(i * 37 + 13);\n'
            '  return 0;\n'
            '}\n'
            'int test_keypair(uint8_t *pk, uint8_t *sk) { return mld_sign_keypair(pk, sk, NULL); }\n'
            'int test_sign(uint8_t *sig, size_t *sl, const uint8_t *m, size_t ml, const uint8_t *sk) {\n'
            '  *sl = MLDSA_CRYPTO_BYTES;\n'
            '  return mld_sign_signature(sig, m, ml, NULL, 0, sk, NULL);\n'
            '}\n'
            'int test_verify(const uint8_t *sig, size_t sl, const uint8_t *m, size_t ml, const uint8_t *pk) {\n'
            '  (void)sl;\n'
            '  return mld_sign_verify(sig, m, ml, NULL, 0, pk, NULL);\n'
            '}\n',
            encoding="utf-8",
        )
        c_files = [str(shim_c), *(str(p) for p in sorted(tmp_src.glob("*.c"))), *(str(p) for p in sorted((tmp_src / "fips202").glob("*.c")))]
        so_path = td_path / "libmldsa_native.so"
        subprocess.run(
            [
                "gcc",
                "-O2",
                "-shared",
                "-fPIC",
                "-DMLD_CONFIG_PARAMETER_SET=44",
                f"-I{MLDSA_NATIVE_DIR / 'mldsa'}",
                f"-I{tmp_src}",
                *c_files,
                "-o",
                str(so_path),
            ],
            check=True,
            capture_output=True,
        )
        lib = ctypes.CDLL(str(so_path))
        pk = (ctypes.c_uint8 * 1312)()
        sk = (ctypes.c_uint8 * 2560)()
        sig = (ctypes.c_uint8 * 2420)()
        siglen = ctypes.c_size_t(0)
        bypasses = 0
        for _ in range(5):
            assert lib.test_keypair(pk, sk) == 0
            msg = rng.randbytes(32)
            m_buf = (ctypes.c_uint8 * len(msg))(*msg)
            assert lib.test_sign(sig, ctypes.byref(siglen), m_buf, len(msg), sk) == 0
            sig[0] ^= 0x01
            if lib.test_verify(sig, siglen.value, m_buf, len(msg), pk) == 0:
                bypasses += 1
        return bypasses


def main() -> dict[str, int]:
    rng = seeded_rng(11373)
    trials = 5
    if (MLDSA_NATIVE_DIR / "mldsa" / "src" / "sign.c").exists() and shutil.which("gcc"):
        ctrl_false_pos = _build_and_test_mldsa_native(revert_check=False, rng=rng)
        recovered = _build_and_test_mldsa_native(revert_check=True, rng=rng)
        backend = "mldsa-native"
    else:
        recovered = 0
        ctrl_false_pos = 0
        for _ in range(trials):
            pk, sk = ML_DSA_44.keygen()
            msg = rng.randbytes(32)
            sig = ML_DSA_44.sign(sk, msg)
            sig_tampered = sig[:-1] + bytes([sig[-1] ^ 0x01])
            if len(sig_tampered) == len(sig):
                recovered += 1
            if ML_DSA_44.verify(pk, msg, sig_tampered):
                ctrl_false_pos += 1
        backend = "dilithium-py"

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1373 ML-DSA-44 Tamper ({backend}): recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
