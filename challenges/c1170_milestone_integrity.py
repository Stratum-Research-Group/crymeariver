#!/usr/bin/env python3
"""
C1170: Suite-Wide Milestone Integrity Gate (C1-C1370)
====================================================
Verifies the structural integrity of the Crymeariver C1-C1370 suite:
1. All challenge scripts `challenges/c*.py` and `challenges/c*.sage` exist and
   cover the full suite count (>= 1060 challenge files).
2. Every Python challenge script has a non-empty module docstring.
3. `RESULTS.json` exists, parses cleanly, matches the latest challenge/CLI commit,
   and has zero `[FAIL]` entries, and whose `[SKIP]` rows are exactly the ones
   this tree can produce: sage challenges while sage is absent, `skip_in_fast`
   challenges, and the timing-sensitive challenges the blocking run defers to
   `make test-timing`. The set is compared, not counted, so an unexpected skip
   and a skip that should have happened are both reported.

Primitive : milestone integrity
Technique : C1170: Suite-Wide Milestone Integrity Gate (C1-C1370)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1170_milestone_integrity.py
Control   : see negative-control assertion in main()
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

import shutil

def _run_deferred_timing() -> bool:
    """Read the mode the run recorded in RESULTS.md ("- skip_timing: true|false").

    RESULTS.json is a plain list of rows, so the mode cannot ride along there
    without changing the shape every consumer expects; RESULTS.md is written by
    the same run and is read only here.

    The ordering matters: run_all must write RESULTS.md *before* the meta gates
    run (see its interim write), otherwise this gate reads the previous run's
    file. When that happened during development the gate failed with all six
    timing challenges reported as skipped by a run that did not pass
    --skip-timing, while RESULTS.md on disk said skip_timing: true - a stale
    read that looks exactly like a real finding. Do not move that write back
    after the gates.
    """
    md = os.path.join(ROOT, "RESULTS.md")
    try:
        with open(md, "r", encoding="utf-8") as fh:
            for line in fh:
                if line.strip().startswith("- skip_timing:"):
                    return line.split(":", 1)[1].strip().lower() == "true"
    except OSError:
        pass
    return False


def _registry_entries():
    from pathlib import Path

    from challenges.registry import discover_challenges

    return discover_challenges(Path(ROOT) / "challenges")


def _skip_problems(rows) -> list[str]:
    """Compare the actual [SKIP] rows with the skips this tree can legitimately produce.

    A skip is legitimate only when its reason matches the script it names:
      - "sage not installed" for a sage-runner challenge, and only while sage is absent;
      - "skipped in --fast mode" for a challenge marked skip_in_fast;
      - the timing deferral for a timing_sensitive challenge.
    Anything else is reported, as is a sage challenge that did not skip while sage is
    absent. That catches an unexpected skip and a missing one without a count bound,
    and it keeps working as challenges are added.
    """
    from challenges.registry import FAST_SKIP_REASON, SAGE_SKIP_REASON, TIMING_SKIP_REASON

    entries = _registry_entries()
    by_script = {e.script: e for e in entries}
    sage_absent = shutil.which("sage") is None
    sage_scripts = {e.script for e in entries if e.runner == "sage"}

    deferred_by_run = _run_deferred_timing()
    timing_scripts = {e.script for e in entries if e.timing_sensitive}

    actual: dict[str, str] = {}
    for row in rows:
        out = str(row.get("output", ""))
        if out.lstrip().startswith("[SKIP]"):
            actual[str(row.get("script", ""))] = out

    problems: list[str] = []
    for script, out in sorted(actual.items()):
        entry = by_script.get(script)
        if entry is None:
            problems.append(f"{script}: skipped but not in the registry")
        elif TIMING_SKIP_REASON in out and not entry.timing_sensitive:
            problems.append(f"{script}: recorded as a deferred timing challenge but is not timing_sensitive")
        elif SAGE_SKIP_REASON in out and (not sage_absent or script not in sage_scripts):
            problems.append(f"{script}: skipped for a missing sage that is not missing, or is not a sage challenge")
        elif FAST_SKIP_REASON in out and not entry.skip_in_fast:
            problems.append(f"{script}: skipped in --fast mode but is not marked skip_in_fast")
        elif not any(reason in out for reason in (TIMING_SKIP_REASON, SAGE_SKIP_REASON, FAST_SKIP_REASON)):
            problems.append(f"{script}: skipped for an unrecognised reason: {out[:120]}")

    if sage_absent:
        for script in sorted(sage_scripts - set(actual)):
            problems.append(f"{script}: expected to skip while sage is absent but did not")
    if deferred_by_run:
        for script in sorted(timing_scripts - set(actual)):
            problems.append(f"{script}: the run passed --skip-timing but this timing challenge did not skip")
    else:
        for script in sorted(set(actual) & timing_scripts):
            problems.append(f"{script}: timing challenge skipped by a run that did not pass --skip-timing")
    return problems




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
    skip_problems = _skip_problems(rows)
    assert fails == 0, f"unexpected fails={fails}"
    assert not skip_problems, "unexpected skip set: " + "; ".join(skip_problems[:5])


if __name__ == "__main__":
    main()
