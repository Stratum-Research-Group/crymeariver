#!/usr/bin/env python3
"""Canary tests proving scripts/vacuous_tautology_gate.py fails on known-bad inputs."""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.vacuous_tautology_gate import scan_file  # noqa: E402


def test_canary_constant_assert_true(tmp_path: pathlib.Path) -> None:
    bad = tmp_path / "c9999_const_true.py"
    bad.write_text("def run():\n    assert True\n", encoding="utf-8")
    issues = scan_file(str(bad))
    assert any("constant assert True" in msg for msg in issues), issues


def test_canary_negation_of_asserted_condition(tmp_path: pathlib.Path) -> None:
    bad = tmp_path / "c9999_neg_assert.py"
    bad.write_text(
        "def run(x):\n"
        "    rejected = not (x == 1)\n"
        "    assert x == 1\n"
        "    return rejected\n",
        encoding="utf-8",
    )
    issues = scan_file(str(bad))
    assert any("negation of asserted condition" in msg for msg in issues), issues


def test_canary_forged_eq_neq_pair(tmp_path: pathlib.Path) -> None:
    bad = tmp_path / "c9999_pair.py"
    bad.write_text(
        "def run(forged_tag, expected_tag):\n"
        "    a = forged_tag != expected_tag\n"
        "    b = forged_tag == expected_tag\n"
        "    return a or b\n",
        encoding="utf-8",
    )
    issues = scan_file(str(bad))
    assert any("vacuous pair" in msg for msg in issues), issues


def test_clean_file_passes(tmp_path: pathlib.Path) -> None:
    good = tmp_path / "c9999_clean.py"
    good.write_text(
        "def run(verify, msg, sig):\n"
        "    assert verify(msg, sig)\n",
        encoding="utf-8",
    )
    assert scan_file(str(good)) == []
