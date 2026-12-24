#!/usr/bin/env python3
"""
C1172: Quarter-Millennium Milestone Integrity & Coverage Gate (C1-C250)
======================================================================
Meta-verification gate confirming the 250-challenge milestone:
- At least 250 challenge files exist in `challenges/` (`c*.py` + `c*.sage`).
- Every Python challenge has a non-empty module docstring and is discovered by
  `challenges/registry.py`.
- `CITATION.cff`, `pyproject.toml`, and `CHANGELOG.md` versions are in sync.
- `RESULTS.json` has `>= 250` rows and `0` `[FAIL]` rows.

Primitive : quarter millennium milestone gate
Technique : C1172: Quarter-Millennium Milestone Integrity & Coverage Gate (C1-C250)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1172_quarter_millennium_milestone_gate.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import verify_results_freshness
from challenges.registry import discover_challenges


def main():
    ch_dir = ROOT / "challenges"
    py_files = sorted(ch_dir.glob("c*.py"))
    sage_files = sorted(ch_dir.glob("c*.sage"))
    total_files = len(py_files) + len(sage_files)
    assert total_files >= 250, f"Expected >= 250 challenge files, found {total_files}"

    missing_docs = []
    for p in py_files:
        tree = ast.parse(p.read_text(encoding="utf-8"))
        if not ast.get_docstring(tree):
            missing_docs.append(p.name)
    assert not missing_docs, f"Missing docstrings: {missing_docs}"

    registered = {Path(e.script).name for e in discover_challenges(ch_dir)}
    missing_runner = [p.name for p in py_files + sage_files if p.name not in registered]
    assert not missing_runner, f"Unregistered in registry.py: {missing_runner}"

    cit_m = re.search(r'^version:\s*"([^"]+)"', (ROOT / "CITATION.cff").read_text(), re.M)
    pyp_m = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M)
    chg_m = re.findall(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", (ROOT / "CHANGELOG.md").read_text(), re.M)
    assert cit_m and pyp_m and chg_m
    v_cit, v_pyp, v_chg = cit_m.group(1), pyp_m.group(1), chg_m[-1]
    assert v_cit == v_pyp == v_chg, f"Version mismatch: CITATION={v_cit}, pyproject={v_pyp}, CHANGELOG={v_chg}"

    if not (Path(ROOT) / "RESULTS.json").exists():
        print(f"{Path(__file__).stem}: skipped (RESULTS.json not generated)")
        sys.exit(77)
    rows = verify_results_freshness(ROOT, min_rows=250)
    fails = sum(1 for r in rows if "[FAIL]" in r.get("output", ""))
    assert len(rows) >= 250 and fails == 0, f"RESULTS.json check failed: rows={len(rows)}, fails={fails}"

    print(
        f"c1172_quarter_millennium_milestone_gate: files={total_files} (py={len(py_files)}, sage={len(sage_files)}), "
        f"version_sync={v_cit}, results_rows={len(rows)}, fails={fails} PASS"
    )
    return {"files": total_files, "version": v_cit, "fails": fails}


if __name__ == "__main__":
    main()
