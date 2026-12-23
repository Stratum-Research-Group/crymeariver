#!/usr/bin/env python3
"""Lean 4 mutation gate: compiles all standalone pqc_and_formal/*.lean files,
mutates theorem conclusions (flipped bounds, negated equalities, inverted
booleans), and exits 1 if mutant survival exceeds MAX_SURVIVAL_RATE."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SURVIVAL_RATE = 0.25

MUTATIONS: list[tuple[str, str, str]] = [
    ("flip_lt_to_gt", r"(?<!<)<(?!=)", ">"),
    ("flip_eq_to_ne", r"(?<![!<>:=])=(?![=>])", "≠"),
    ("flip_true_to_false", r"\btrue\b", "false"),
    ("flip_false_to_true", r"\bfalse\b", "true"),
]

_THM_RE = re.compile(r"(theorem\s+\S+[\s\S]*?:\s*)([\s\S]*?)(\s*:=)")


def _generate_mutants(lean_files: list[Path], limit: int = 12) -> list[tuple[str, str]]:
    mutants: list[tuple[str, str]] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text:
            continue
        for tm in _THM_RE.finditer(text):
            stmt = tm.group(2)
            for name, pat, repl in MUTATIONS:
                m = re.search(pat, stmt)
                if m and len(mutants) < limit:
                    mut_stmt = stmt[: m.start()] + repl + stmt[m.end() :]
                    mutated = text[: tm.start(2)] + mut_stmt + text[tm.end(2) :]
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
    assert mutants, "No mutants generated from standalone Lean theorem conclusions"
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
    survival_rate = survived / len(mutants)
    status = "PASS" if survival_rate <= MAX_SURVIVAL_RATE else "FAIL"
    print(
        f"LEAN-MUTATION-GATE {status}: {len(standalone)} standalone Lean 4 files compiled, "
        f"killed={killed}/{len(mutants)}, survival={survival_rate:.1%} (max={MAX_SURVIVAL_RATE:.0%})"
    )
    return 0 if survival_rate <= MAX_SURVIVAL_RATE else 1


if __name__ == "__main__":
    sys.exit(main())
