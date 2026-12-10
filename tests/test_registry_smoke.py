#!/usr/bin/env python3
"""
Parametrized registry smoke suite covering every discovered challenge (C1-C1060).

Runs one subprocess per ChallengeEntry (`--fast` when supported), marks
`entry.timing_sensitive` items with `@pytest.mark.timing_sensitive`, maps exit
code 77 to `pytest.skip`, and requires `returncode == 0` for all runnable items.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges.registry import ChallengeEntry, discover_challenges  # noqa: E402


def _build_params():
    params = []
    for entry in discover_challenges(ROOT / "challenges"):
        marks = [pytest.mark.timing_sensitive] if entry.timing_sensitive else []
        params.append(pytest.param(entry, id=Path(entry.script).stem, marks=marks))
    return params


@pytest.mark.parametrize("entry", _build_params())
def test_registry_challenge_smoke(entry: ChallengeEntry) -> None:
    script_path = ROOT / entry.script
    assert script_path.exists(), f"Missing script: {script_path}"

    if entry.is_meta_gate and not (ROOT / "RESULTS.json").exists():
        pytest.skip("RESULTS.json not generated yet (run `run_all.py --fast --json` first)")

    if entry.runner == "sage":
        sage_bin = shutil.which("sage")
        if sage_bin is None:
            pytest.skip("sage not installed")
        cmd = [sage_bin, str(script_path)]
    else:
        cmd = [sys.executable, str(script_path)]

    if entry.supports_fast_flag:
        cmd.append("--fast")

    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    env.setdefault("CRYMEARIVER_SEED", "1337")

    proc = subprocess.run(
        cmd,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if proc.returncode == 77:
        first_line = (proc.stdout.strip().splitlines() or ["optional dependency missing"])[0]
        pytest.skip(first_line)

    assert proc.returncode == 0, (
        f"{entry.script} exited {proc.returncode}\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
