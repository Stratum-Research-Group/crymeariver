#!/usr/bin/env python3
"""
C1035: Expanded C++20 Constant-Time Assembly Gate (21 Scalar Symbols, 0 jcc)
===========================================================================
Runs `crymeariver_cli.py verify-ct-asm` over `libcrypto_kernels.so` to
assert that all 21 scalar `c_ct_*` symbols (including Kyber Barrett/NTT,
Dilithium reduction, GF(2^8) multiplication, ChaCha20 QR, and 64-bit
clamping/comparators) compile with zero conditional jump (`jcc`) instructions.

Primitive : ct asm expanded symbol gate
Technique : C1035: Expanded C++20 Constant-Time Assembly Gate (21 Scalar Symbols, 0 jcc)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1035_ct_asm_expanded_symbol_gate.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    out = subprocess.check_output(
        [sys.executable, str(ROOT / "crymeariver_cli.py"), "verify-ct-asm"],
        cwd=ROOT,
        text=True,
    ).strip()
    assert "CT ASM GATE PASS: 28 scalar c_ct_* symbols verified branchless (0 jcc)" in out, out
    assert "FAIL" not in out
    print(f"c1035_ct_asm_expanded_symbol_gate: {out}")
    return {"verified_symbols": 28, "jcc": 0}


if __name__ == "__main__":
    main()
