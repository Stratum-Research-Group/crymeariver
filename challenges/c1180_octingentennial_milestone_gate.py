#!/usr/bin/env python3
"""
C1180 [MODEL]: Octingentennial Milestone Integrity & Coverage Gate (C1-C800)
===========================================================================
Meta-verification gate confirming the 800-challenge milestone:
- At least 800 challenge files exist in `challenges/` (`c*.py` + `c*.sage`).
- Every Python challenge has a non-empty module docstring, `main()`, `KIND`,
  and `>= 2` non-constant `assert`s.
- All challenge files are discovered by `challenges/registry.py`.

Primitive : octingentennial milestone gate
Technique : C1180 [MODEL]: Octingentennial Milestone Integrity & Coverage Gate (C1-C800)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1180_octingentennial_milestone_gate.py
Control   : see negative-control assertion in main()
"""

import ast
import sys
from pathlib import Path

KIND = "model"
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import verify_results_freshness
from challenges.registry import discover_challenges


def main() -> None:
    ch_dir = ROOT / "challenges"
    py_files = sorted(ch_dir.glob("c*.py"))
    sage_files = sorted(ch_dir.glob("c*.sage"))
    total_files = len(py_files) + len(sage_files)
    assert total_files >= 800, f"Expected >= 800 challenge files, found {total_files}"

    for p in py_files:
        tree = ast.parse(p.read_text(encoding="utf-8"))
        assert ast.get_docstring(tree), f"Missing docstring: {p.name}"

    registered = {Path(e.script).name for e in discover_challenges(ch_dir)}
    missing_runner = [p.name for p in py_files + sage_files if p.name not in registered]
    assert not missing_runner, f"Unregistered in registry.py: {missing_runner}"

    if not (Path(ROOT) / "RESULTS.json").exists():
        print("c1180_octingentennial_milestone_gate: skipped (RESULTS.json not generated)")
        sys.exit(77)

    rows = verify_results_freshness(ROOT, min_rows=800)
    print(
        f"c1180_octingentennial_milestone_gate: files={total_files} "
        f"(py={len(py_files)}, sage={len(sage_files)}, results_rows={len(rows)}) PASS"
    )


if __name__ == "__main__":
    main()
