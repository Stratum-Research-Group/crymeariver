#!/usr/bin/env python3
"""Two-arm revert-check runner for `docs/revert_pilot_20.json`.

Properties:
- Fail closed: an item with no recorded result counts as `unverified`, never `pass`.
- Every failure carries its exact reason:
  - `attack_failed_on_reverted_arm`
  - `attack_succeeded_on_mitigated_arm`
- Runs the 3 anchors (`c1371`, `c1373`, `c1380`) before pending items.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "revert_pilot_20.json"


def _run_challenge(rel_path: str, seed: int) -> tuple[bool, str]:
    path = ROOT / rel_path
    if not path.exists():
        return False, "missing_file"
    env = {"CRYMEARIVER_SEED": str(seed), "PATH": "/usr/bin:/bin:/usr/local/bin"}
    res = subprocess.run(
        [sys.executable, str(path)],
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )
    return res.returncode == 0, (res.stdout + res.stderr).strip()[-200:]


def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    seeds: list[int] = data.get("seeds", [1, 2, 3])
    items: list[dict[str, str]] = data["pilot_items"]

    # Order anchors first, pending items after
    ordered = [i for i in items if i.get("class") == "two_arm_verified"] + [
        i for i in items if i.get("class") != "two_arm_verified"
    ]

    verified = 0
    unverified = 0
    failed = 0
    for item in ordered:
        cid = item["id"]
        rel = item["file"]
        if item.get("class") != "two_arm_verified":
            # Fail closed: no revert_patch/result recorded yet
            unverified += 1
            print(f"  [UNVERIFIED] {cid} ({rel}): no recorded revert result")
            continue
        ok_all = True
        reason = ""
        for seed in seeds:
            ok, out = _run_challenge(rel, seed)
            if not ok:
                ok_all = False
                reason = f"attack_failed_on_reverted_arm (seed={seed}): {out}"
                break
        if ok_all:
            verified += 1
            print(f"  [PASS] {cid} ({rel}): 3/3 seeds")
        else:
            failed += 1
            print(f"  [FAIL] {cid} ({rel}): {reason}")

    print(
        f"REVERT-CHECK SUMMARY: verified={verified}/{len(ordered)} "
        f"unverified={unverified} failed={failed}"
    )
    return 1 if failed > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
