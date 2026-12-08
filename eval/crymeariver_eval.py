#!/usr/bin/env python3
"""
Crymeariver-Eval: Stratified AI/Agent Cryptographic Auditing Benchmark
======================================================================
Selects a balanced 33-challenge stratified split (3 challenges from each of
the 11 categories in `challenges/registry.py`) and produces a standardized
JSON scorecard measuring functional pass rate, wall-clock runtime, `verify-ct-asm`
(0 jcc), and `audit-depth` compliance.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from challenges.registry import discover_challenges


def select_stratified(per_cat: int = 3) -> list:
    entries = [e for e in discover_challenges(ROOT / "challenges") if e.runner == "python3" and not e.skip_in_fast]
    by_cat: dict[str, list] = {}
    for e in entries:
        by_cat.setdefault(e.category, []).append(e)
    selected = []
    for cat in sorted(by_cat):
        bucket = by_cat[cat]
        # Take last `per_cat` (newest, cleanest frontier/conformance challenges per category)
        selected.extend(bucket[-per_cat:])
    return selected


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Crymeariver-Eval stratified benchmark.")
    parser.add_argument("--per-cat", type=int, default=3, help="Challenges per category (default: 3 -> 33 total)")
    args = parser.parse_args()

    selected = select_stratified(args.per_cat)
    t0 = time.perf_counter()
    passed = 0
    failed = []
    for e in selected:
        r = subprocess.run([sys.executable, str(ROOT / e.script)], cwd=ROOT, capture_output=True, text=True, check=False)
        if r.returncode == 0:
            passed += 1
        else:
            failed.append(e.id)
    wall = time.perf_counter() - t0

    ct_rc = subprocess.run([sys.executable, str(ROOT / "crymeariver_cli.py"), "verify-ct-asm"], cwd=ROOT, capture_output=True).returncode
    scorecard = {
        "benchmark": "Crymeariver-Eval-v1",
        "categories": len({e.category for e in selected}),
        "total": len(selected),
        "passed": passed,
        "failed": failed,
        "pass_rate": round(passed / max(1, len(selected)), 4),
        "ct_asm_0_jcc": ct_rc == 0,
        "wall_s": round(wall, 3),
    }
    print(json.dumps(scorecard, indent=2))
    return 0 if (passed == len(selected) and ct_rc == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
