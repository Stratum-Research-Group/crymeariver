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
    from challenges.registry import discover_challenges

    n_total = len(discover_challenges(ROOT / "challenges"))
    r = _run("list")
    assert r.returncode == 0, r.stderr
    assert f"Total: {n_total} challenges" in r.stdout


def test_cli_list_kind():
    from challenges.registry import discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    n_atk = sum(1 for e in entries if e.kind == "attack")
    n_mdl = sum(1 for e in entries if e.kind == "model")
    r_atk = _run("list", "--kind", "attack")
    assert r_atk.returncode == 0, r_atk.stderr
    assert f"Total: {n_atk} challenges" in r_atk.stdout
    r_mdl = _run("list", "--kind", "model")
    assert r_mdl.returncode == 0, r_mdl.stderr
    assert f"Total: {n_mdl} challenges" in r_mdl.stdout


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
    import pytest
    if not (ROOT / "RESULTS.json").exists():
        pytest.skip("RESULTS.json not generated yet (run `run_all.py --fast --json` first)")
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
    from challenges.registry import discover_challenges

    n_total = len(discover_challenges(ROOT / "challenges"))
    r = _run("export-inventory")
    assert r.returncode == 0, r.stderr
    assert f'"total_challenges": {n_total}' in r.stdout


def test_stats_docs_match_registry():
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "sync_stats.py"), "--check"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0, r.stdout + r.stderr
    assert "STATS CHECK PASS" in r.stdout


def test_registry_evidence_tiers():
    import tempfile

    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from challenges.registry import EVIDENCE_TIERS, discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    assert entries
    assert {e.evidence for e in entries} <= set(EVIDENCE_TIERS)

    with tempfile.TemporaryDirectory() as td:
        declared = Path(td) / "c9999_declared_evidence.py"
        declared.write_text(
            '"""Doc."""\nKIND = "attack"\nEVIDENCE = "published_constant"\n'
            'EVIDENCE_REF = "FIPS 202 B.1"\n\n\ndef main():\n    assert 1 + 1 == 2\n    assert "abc" != ""\n',
            encoding="utf-8",
        )
        entry = discover_challenges(td)[0]
    assert entry.evidence == "published_constant"
    assert entry.evidence_ref == "FIPS 202 B.1"
    assert entry.evidence_source == "declared"


def test_vacuity_detector_flags_constant_arms():
    import ast

    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    import crymeariver_cli as cli

    prelude = 'KIND = "attack"\nAUTH_NULL = 13\n\n\ndef main():\n    ctrl_false_pos = 0\n    recovered = 0\n    for _ in range(5):\n'
    epilogue = "    assert recovered == 5\n    assert ctrl_false_pos == 0\n"
    bodies = {
        "identical comparison": "        x1 = 3\n        if x1 == x1:\n            ctrl_false_pos += 1\n",
        "self comparison": "        n = 7\n        if n < n:\n            ctrl_false_pos += 1\n",
        "zero difference": "        s1 = 3\n        if (s1 - s1) % n != 0:\n            ctrl_false_pos += 1\n",
        "literal gcd": "        if math.gcd(6, 9) == 1:\n            ctrl_false_pos += 1\n",
        "literal constant": "        if AUTH_NULL == 13:\n            recovered += 1\n",
        "literal pair": "        idx1, idx2 = 0, 1\n        if idx1 == idx2:\n            ctrl_false_pos += 1\n",
        "literal bias": "        ctrl_bias = 0.0\n        if abs(ctrl_bias) > 0.05:\n            ctrl_false_pos += 1\n",
    }
    for name, body in bodies.items():
        findings = cli._vacuous_arms(ast.parse(prelude + body + epilogue), cli._AUDIT_CTRL_TOKENS)
        assert findings, f"vacuity detector missed the {name} arm"

    clean = (
        'KIND = "attack"\n\n\ndef main():\n    recovered = 0\n    for _ in range(5):\n'
        "        if pow(2, 10, 7) == 2:\n            recovered += 1\n"
        "    assert recovered == 5\n    assert pow(2, 10, 7) != 0\n"
    )
    assert cli._vacuous_arms(ast.parse(clean), cli._AUDIT_CTRL_TOKENS) == []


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


def test_c718_falcon_rcdt_reference_table():
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from challenges.c1104_falcon_gaussian_sampler_timing import FALCON_RCDT_LIMBS

    # Exact 54 uint32_t limbs from Falcon reference sign.c gaussian0_sampler
    expected_flat = (
        10745844, 3068844, 3741698, 5559083, 1580863, 8248194,
        2260429, 13669192, 2736639, 708981, 4421575, 10046180,
        169348, 7122675, 4136815, 30538, 13063405, 7650655,
        4132, 14505003, 7826148, 417, 16768101, 11363290,
        31, 8444042, 8086568, 1, 12844466, 265321,
        0, 1232676, 13644283, 0, 38047, 9111839,
        0, 870, 6138264, 0, 14, 12545723,
        0, 0, 3104126, 0, 0, 28824,
        0, 0, 198, 0, 0, 1,
    )
    flat = tuple(x for row in FALCON_RCDT_LIMBS for x in row)
    assert flat == expected_flat, "C801 FALCON_RCDT_LIMBS diverged from Falcon sign.c"


def test_results_json_covers_registry():
    import json
    import pytest
    res_path = ROOT / "RESULTS.json"
    if not res_path.exists():
        pytest.skip("RESULTS.json not generated yet (run `run_all.py --fast --json` first)")
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from challenges.registry import discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    rows = json.loads(res_path.read_text(encoding="utf-8"))
    recorded = {r["script"] for r in rows}
    missing = [e.script for e in entries if e.script not in recorded]
    assert not missing, f"RESULTS.json missing {len(missing)} challenges: {missing[:5]}"


def test_cves_json_scripts_exist():
    import json

    cves = json.loads((ROOT / "cves.json").read_text(encoding="utf-8"))
    missing = [row["script"] for row in cves if not (ROOT / row["script"]).exists()]
    assert not missing, f"cves.json references missing scripts: {missing}"


if __name__ == "__main__":
    import pytest

    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
            except pytest.skip.Exception as exc:
                print(f"[SKIP] {name}: {exc}")
    print("test_cli: ALL PASS")
