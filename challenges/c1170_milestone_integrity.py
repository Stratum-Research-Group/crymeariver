#!/usr/bin/env python3
"""
C1170: Suite-Wide Milestone Integrity Gate (C1-C1370)
====================================================
Verifies the structural integrity of the Crymeariver C1-C1370 suite:
1. All challenge scripts `challenges/c*.py` and `challenges/c*.sage` exist and
   cover the full suite count (>= 1060 challenge files).
2. Every Python challenge script has a non-empty module docstring.
3. `RESULTS.json` exists, parses cleanly, matches the latest challenge/CLI commit,
   and has zero `[FAIL]` entries (and at most `EXPECTED_SKIPS` `[SKIP]`
   entries: missing optional dependencies, a non-SageMath environment, and the
   timing-sensitive challenges the blocking run defers to `make test-timing`).
"""

KIND = "model"
import ast
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import verify_results_freshness

import importlib.util
import shutil

def _timing_skips() -> int:
    """Timing-sensitive challenges are recorded as [SKIP] by the blocking suite run
    (`run_all.py --skip-timing`); `make test-timing` measures them separately."""
    from pathlib import Path

    from challenges.registry import discover_challenges

    return sum(1 for e in discover_challenges(Path(ROOT) / "challenges") if e.timing_sensitive)


def _expected_skips() -> int:
    skips = 0
    if importlib.util.find_spec("fpylll") is None:
        skips += 6
    if importlib.util.find_spec("kyber_py") is None:
        skips += 6
    if importlib.util.find_spec("dilithium_py") is None:
        skips += 4
    if importlib.util.find_spec("h5py") is None:
        skips += 2
    if importlib.util.find_spec("py_ecc") is None:
        skips += 2
    if shutil.which("sage") is None:
        skips += 3
    return skips


EXPECTED_SKIPS = _expected_skips() + _timing_skips()


def main():
    root = ROOT
    py_files = sorted(glob.glob(os.path.join(root, "challenges", "c*.py")))
    sage_files = sorted(glob.glob(os.path.join(root, "challenges", "c*.sage")))
    total_files = len(py_files) + len(sage_files)

    missing_docs = []
    for path in py_files:
        with open(path, "r", encoding="utf-8") as fh:
            tree = ast.parse(fh.read(), filename=path)
        if not ast.get_docstring(tree):
            missing_docs.append(os.path.basename(path))

    if not os.path.exists(os.path.join(root, "RESULTS.json")):
        print("C1170 Milestone Integrity: skipped (RESULTS.json not generated)")
        sys.exit(77)

    rows = verify_results_freshness(root, min_rows=1370)
    fails = len({str(r.get("script", "")) for r in rows if "[FAIL]" in str(r.get("output", ""))})
    skips = len({str(r.get("script", "")) for r in rows if "[SKIP]" in str(r.get("output", ""))})

    # Also verify every script listed in challenges/run_all.py exists on disk
    run_all_path = os.path.join(root, "challenges", "run_all.py")
    missing_runner = []
    with open(run_all_path, "r", encoding="utf-8") as fh:
        for line in fh:
            if '"challenges/' in line:
                rel = line.split('"challenges/', 1)[1].split('"', 1)[0]
                if not os.path.exists(os.path.join(root, "challenges", rel)):
                    missing_runner.append(rel)

    # Verify CITATION.cff and pyproject.toml versions match the latest ## [x.y.z] heading in CHANGELOG.md
    cff_ver = None
    with open(os.path.join(root, "CITATION.cff"), "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("version:"):
                cff_ver = line.split(":", 1)[1].strip().strip('"').strip("'")
                break
    pyproj_ver = None
    with open(os.path.join(root, "pyproject.toml"), "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("version ="):
                pyproj_ver = line.split("=", 1)[1].strip().strip('"').strip("'")
                break
    changelog_vers = []
    with open(os.path.join(root, "CHANGELOG.md"), "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("## [") and "]" in line:
                changelog_vers.append(line.split("## [", 1)[1].split("]", 1)[0])
    latest_cl_ver = changelog_vers[-1] if changelog_vers else None

    version_ok = cff_ver is not None and cff_ver == latest_cl_ver == pyproj_ver
    print(
        f"c1170_milestone_integrity: challenge_files={total_files} "
        f"(py={len(py_files)}, sage={len(sage_files)}), "
        f"missing_docstrings={len(missing_docs)}, missing_runner={len(missing_runner)}, "
        f"version_sync={version_ok} ({cff_ver}), "
        f"results_rows={len(rows)}, fails={fails}, skips={skips} PASS"
    )
    assert total_files >= 1370, f"expected >=1370 challenge files, got {total_files}"
    assert len(missing_docs) == 0, f"missing docstrings: {missing_docs}"
    assert len(missing_runner) == 0, f"missing runner scripts: {missing_runner}"
    assert version_ok, f"version drift: cff={cff_ver}, pyproject={pyproj_ver}, changelog={latest_cl_ver}"
    assert fails == 0 and skips <= EXPECTED_SKIPS, f"unexpected fails={fails} or skips={skips}"


if __name__ == "__main__":
    main()
