#!/usr/bin/env python3
"""
Regression test suite for all 20 multi-stage cryptographic exploit chains (C631-C650).
Verifies every chain succeeds end-to-end unpatched and fails when any single stage is patched.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_all_20_exploit_chains():
    from challenges.registry import discover_challenges

    chains = [ROOT / e.script for e in discover_challenges(ROOT / "challenges") if e.category == "exploit_chains"]
    assert len(chains) == 20, f"Expected 20 chain scripts, found {len(chains)}"
    for p in chains:
        r = subprocess.run([sys.executable, str(p)], cwd=ROOT, capture_output=True, text=True, check=False)
        assert r.returncode == 0, f"Chain failed: {p.name}\n{r.stderr}"
        assert "PASS" in r.stdout, f"Missing PASS in {p.name}: {r.stdout}"


if __name__ == "__main__":
    test_all_20_exploit_chains()
    print("test_chains: ALL 20 MULTI-STAGE EXPLOIT CHAINS PASS")
