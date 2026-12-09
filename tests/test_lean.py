"""Tests for standalone Lean 4 formalization modules in pqc_and_formal/."""

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LEAN_DIR = ROOT / "pqc_and_formal"
STANDALONE_FILES = [
    "LatticeCryptoDefs.lean",
    "QuantumFactoringSpec.lean",
    "WordRAMComplexity.lean",
    "AnalyticNumberTheorySpec.lean",
    "ConstantTimePrimitives.lean",
]


def test_no_sorry_admit_or_axiom():
    pattern = re.compile(r"\b(sorry|admit)\b|^\s*axiom\s", re.MULTILINE)
    for path in sorted(LEAN_DIR.glob("*.lean")):
        text = path.read_text(encoding="utf-8")
        assert not pattern.search(text), f"Forbidden sorry/admit/axiom in {path.name}"


@pytest.mark.parametrize("filename", STANDALONE_FILES)
def test_lean_standalone_compiles(filename):
    if shutil.which("lean") is None:
        pytest.skip("lean not installed")
    res = subprocess.run(
        ["lean", str(LEAN_DIR / filename)],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert res.returncode == 0, f"lean failed on {filename}:\n{res.stdout}\n{res.stderr}"
