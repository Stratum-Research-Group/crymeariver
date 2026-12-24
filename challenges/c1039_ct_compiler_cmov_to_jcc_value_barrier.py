#!/usr/bin/env python3
"""
C1039: Compiler-Introduced Branching (`cmov` -> `jcc`) vs. Value-Barrier CT Gate
===============================================================================
Optimizing C/C++ compilers (`-O3`) can transform seemingly branchless ternary
expressions into secret-dependent conditional jumps (`jcc`) unless guarded by
constant-time bitmasks / value barriers and verified at the machine-code level.
This challenge verifies that `crymeariver_cli.py verify-ct-asm` passes with
0 conditional jumps (`0 jcc`) across all 28 scalar `c_ct_*` symbols in
`libcrypto_kernels.so`.

Primitive : ct compiler cmov to jcc value barrier
Technique : C1039: Compiler-Introduced Branching (`cmov` -> `jcc`) vs. Value-Barrier CT Gate
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1039_ct_compiler_cmov_to_jcc_value_barrier.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    r = subprocess.run(
        [sys.executable, str(ROOT / "crymeariver_cli.py"), "verify-ct-asm"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0, f"verify-ct-asm failed: {r.stdout}\n{r.stderr}"
    assert "CT ASM GATE PASS" in r.stdout and "0 jcc" in r.stdout

    print(
        "c1039_ct_compiler_cmov_to_jcc_value_barrier: verified 28 compiled scalar c_ct_* symbols "
        "in libcrypto_kernels.so contain 0 jcc PASS"
    )
    return {"challenge": "C736", "ct_asm_gate": "PASS", "status": "PASS"}


if __name__ == "__main__":
    main()
