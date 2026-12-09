#!/usr/bin/env python3
"""
Unit/smoke tests for crymeariver_cli.py subcommands.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = [sys.executable, str(ROOT / "crymeariver_cli.py")]


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(CLI + list(args), cwd=ROOT, capture_output=True, text=True, check=False)


def test_cli_list():
    r = _run("list")
    assert r.returncode == 0, r.stderr
    assert "Total: 810 challenges" in r.stdout


def test_cli_list_kind():
    r_atk = _run("list", "--kind", "attack")
    assert r_atk.returncode == 0, r_atk.stderr
    assert "Total: 324 challenges" in r_atk.stdout
    r_mdl = _run("list", "--kind", "model")
    assert r_mdl.returncode == 0, r_mdl.stderr
    assert "Total: 486 challenges" in r_mdl.stdout


def test_cli_doctor():
    r = _run("doctor")
    assert r.returncode == 0, r.stderr
    assert "Crymeariver Doctor" in r.stdout


def test_cli_check_docs():
    r = _run("check-docs")
    assert r.returncode == 0, r.stderr
    assert "CHECK-DOCS PASS" in r.stdout


def test_cli_audit_repo():
    r = _run("audit-repo")
    assert r.returncode == 0, r.stderr
    assert "AUDIT-REPO PASS" in r.stdout


def test_cli_verify_ct_asm():
    r = _run("verify-ct-asm")
    assert r.returncode == 0, r.stderr
    assert "CT ASM GATE PASS" in r.stdout


def test_cli_profile():
    r = _run("profile", "--top", "5")
    assert r.returncode == 0, r.stderr
    assert "Crymeariver Profile" in r.stdout


def test_cli_build_dashboard():
    r = _run("build-dashboard")
    assert r.returncode == 0, r.stderr
    assert (ROOT / "dashboard.html").exists()


def test_cli_audit_depth():
    r = _run("audit-depth")
    assert r.returncode == 0, r.stderr
    assert "AUDIT-DEPTH PASS" in r.stdout


def test_cli_export_inventory():
    r = _run("export-inventory")
    assert r.returncode == 0, r.stderr
    assert '"total_challenges": 810' in r.stdout


def test_registry_requires_kind():
    import tempfile

    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from challenges.registry import discover_challenges

    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "c999_missing_kind.py"
        p.write_text('"""Doc."""\ndef main():\n    assert 1 + 1 == 2\n', encoding="utf-8")
        failed = False
        try:
            discover_challenges(td)
        except ValueError:
            failed = True
        assert failed, "discover_challenges must raise ValueError when KIND is missing"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("test_cli: ALL PASS")
