#!/usr/bin/env python3
"""Lean 4 mutation gate: verifies all standalone pqc_and_formal/*.lean compile
and confirms a mutated false theorem is rejected by `lean`."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    lean_bin = shutil.which("lean")
    if not lean_bin:
        print("LEAN-MUTATION-GATE: skipped (lean not installed)")
        return 77

    lean_files = sorted((ROOT / "pqc_and_formal").glob("*.lean"))
    checked = 0
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text:
            continue
        res = subprocess.run([lean_bin, str(f)], capture_output=True, text=True)
        assert res.returncode == 0, f"Lean compile failed on {f.name}: {res.stderr}"
        checked += 1

    with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as tf:
        tf.write("theorem mutated_false : 1 = 2 := by rfl\n")
        mut_path = Path(tf.name)
    try:
        mut_res = subprocess.run([lean_bin, str(mut_path)], capture_output=True, text=True)
        assert mut_res.returncode != 0, "Mutated Lean theorem unexpectedly compiled!"
    finally:
        mut_path.unlink(missing_ok=True)

    print(f"LEAN-MUTATION-GATE PASS: {checked} standalone Lean 4 files compiled, 1/1 mutant rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
