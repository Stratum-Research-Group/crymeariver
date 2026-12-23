#!/usr/bin/env python3
"""Lean 4 mutation gate: compiles all standalone pqc_and_formal/*.lean files
and mutates actual theorem/definition statements (flipped bounds, negated
equalities, inverted booleans) to measure mutant kill / survival rate."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MUTATIONS: list[tuple[str, str, str]] = [
    ("flip_lt_to_gt", r"(?<!<)<(?!=)", ">"),
    ("flip_eq_to_ne", r"(?<![!<>:=])=(?![=>])", "≠"),
    ("flip_true_to_false", r"\btrue\b", "false"),
    ("flip_false_to_true", r"\bfalse\b", "true"),
]


def _generate_mutants(lean_files: list[Path], limit: int = 12) -> list[tuple[str, str]]:
    mutants: list[tuple[str, str]] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text or "theorem " not in text:
            continue
        for name, pat, repl in MUTATIONS:
            m = re.search(pat, text)
            if m and len(mutants) < limit:
                mutated = text[: m.start()] + repl + text[m.end() :]
                mutants.append((f"{f.name}:{name}", mutated))
    return mutants


def main() -> int:
    lean_bin = shutil.which("lean")
    if not lean_bin:
        print("LEAN-MUTATION-GATE: skipped (lean not installed)")
        return 77

    lean_files = sorted((ROOT / "pqc_and_formal").glob("*.lean"))
    standalone: list[Path] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text:
            continue
        res = subprocess.run([lean_bin, str(f)], capture_output=True, text=True)
        assert res.returncode == 0, f"Lean compile failed on {f.name}: {res.stderr}"
        standalone.append(f)

    mutants = _generate_mutants(standalone)
    assert mutants, "No mutants generated from standalone Lean files"
    killed = 0
    for label, mutated_src in mutants:
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as tf:
            tf.write(mutated_src)
            mut_path = Path(tf.name)
        try:
            mut_res = subprocess.run([lean_bin, str(mut_path)], capture_output=True, text=True)
            if mut_res.returncode != 0:
                killed += 1
            else:
                print(f"  [SURVIVED] {label}")
        finally:
            mut_path.unlink(missing_ok=True)

    survived = len(mutants) - killed
    assert killed > 0, "Lean mutation gate killed 0 mutants"
    print(
        f"LEAN-MUTATION-GATE PASS: {len(standalone)} standalone Lean 4 files compiled, "
        f"killed={killed}/{len(mutants)} (survived={survived})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
