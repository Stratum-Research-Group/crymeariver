#!/usr/bin/env python3
"""
C100: Suite-Wide Milestone Integrity Gate (C1-C100)
===================================================
Verifies the structural integrity of the Crymeariver C1-C100 suite:
1. All challenge scripts `challenges/c*.py` and `challenges/c*.sage` exist and
   cover the milestone count (>= 100 challenge files).
2. Every Python challenge script has a non-empty module docstring.
3. `RESULTS.json` exists, parses cleanly, and has zero `[FAIL]` and zero `[SKIP]`
   entries.
"""
import ast
import glob
import json
import os


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    py_files = sorted(glob.glob(os.path.join(root, "challenges", "c*.py")))
    sage_files = sorted(glob.glob(os.path.join(root, "challenges", "c*.sage")))
    total_files = len(py_files) + len(sage_files)

    missing_docs = []
    for path in py_files:
        with open(path, "r", encoding="utf-8") as fh:
            tree = ast.parse(fh.read(), filename=path)
        if not ast.get_docstring(tree):
            missing_docs.append(os.path.basename(path))

    results_path = os.path.join(root, "RESULTS.json")
    with open(results_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    rows = data.get("results", data) if isinstance(data, dict) else data
    fails = sum(1 for r in rows if "[FAIL]" in str(r.get("status", "")))
    skips = sum(1 for r in rows if "[SKIP]" in str(r.get("status", "")))

    print(
        f"c100_milestone_integrity: challenge_files={total_files} "
        f"(py={len(py_files)}, sage={len(sage_files)}), "
        f"missing_docstrings={len(missing_docs)}, "
        f"results_rows={len(rows)}, fails={fails}, skips={skips}"
    )
    assert total_files >= 100, f"expected >=100 challenge files, got {total_files}"
    assert len(missing_docs) == 0, f"missing docstrings: {missing_docs}"
    assert fails == 0 and skips == 0


if __name__ == "__main__":
    main()
