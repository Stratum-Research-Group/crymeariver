#!/usr/bin/env python3
"""Installable CLI entrypoint for Crymeariver."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _verify_ct_asm() -> int:
    so_path = ROOT / "libcrypto_kernels.so"
    if not so_path.exists():
        subprocess.run(["make", "libcrypto_kernels.so"], cwd=ROOT, check=True)
    syms = [
        "c_ct_select_u64",
        "c_ct_eq_u64",
        "c_ct_lt_u64",
        "c_ct_zero_u64",
        "c_ct_nonzero_u64",
        "c_ct_min_u64",
        "c_ct_max_u64",
        "c_ct_abs_diff_u64",
        "c_ct_sat_sub_u64",
    ]
    jcc = re.compile(r"\t(j[a-z]{1,3})\s")
    bad = []
    for sym in syms:
        out = subprocess.check_output(
            ["objdump", "-d", f"--disassemble={sym}", str(so_path)],
            text=True,
        )
        jumps = [
            m.group(1)
            for line in out.splitlines()
            for m in [jcc.search(line)]
            if m and m.group(1) != "jmp"
        ]
        if jumps:
            bad.append((sym, jumps))
    if bad:
        print(f"CT ASM GATE FAIL: conditional jumps found in {bad}", file=sys.stderr)
        return 1
    print(f"CT ASM GATE PASS: {len(syms)} scalar c_ct_* symbols verified branchless (0 jcc)")
    return 0


def _profile(top: int = 15, max_s: float | None = None) -> int:
    res_path = ROOT / "RESULTS.json"
    if not res_path.exists():
        print("RESULTS.json not found. Run `crymeariver run --fast --json` first.", file=sys.stderr)
        return 1
    rows = json.loads(res_path.read_text(encoding="utf-8"))
    # Deduplicate by script (some challenges emit multiple output lines with the same elapsed_s)
    by_script: dict[str, dict] = {}
    for r in rows:
        s = r.get("script", "")
        if s not in by_script:
            by_script[s] = r
    unique = list(by_script.values())
    times = [float(r.get("elapsed_s", 0.0)) for r in unique]
    if not times:
        print("No timing data in RESULTS.json.", file=sys.stderr)
        return 1
    ranked = sorted(unique, key=lambda r: float(r.get("elapsed_s", 0.0)), reverse=True)
    total_cpu = sum(times)
    p50 = statistics.median(times)
    p95 = sorted(times)[min(len(times) - 1, int(0.95 * len(times)))]
    print(f"=== Crymeariver Profile ({len(unique)} scripts, total_cpu={total_cpu:.2f}s, p50={p50:.3f}s, p95={p95:.3f}s) ===")
    for r in ranked[:top]:
        print(f"  {float(r.get('elapsed_s', 0.0)):7.3f}s  [{r.get('category', 'general'):14s}]  {r.get('script')}")
    if max_s is not None and ranked and float(ranked[0].get("elapsed_s", 0.0)) > max_s:
        print(f"FAIL: slowest challenge {ranked[0]['script']} exceeded {max_s}s budget.", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="crymeariver",
        description="Crymeariver cryptographic attack, mitigation, and constant-time verification suite.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Run challenges via challenges/run_all.py")
    p_run.add_argument("run_args", nargs=argparse.REMAINDER, help="Arguments forwarded to challenges/run_all.py")

    p_list = sub.add_parser("list", help="List discovered challenges by category")
    p_list.add_argument("--category", default=None, help="Filter by category")

    p_prof = sub.add_parser("profile", help="Show slowest challenges from RESULTS.json")
    p_prof.add_argument("--top", type=int, default=15, help="Number of slowest challenges to display")
    p_prof.add_argument("--max-s", type=float, default=None, help="Fail if slowest challenge exceeds this many seconds")

    sub.add_parser("verify-ct-asm", help="Verify scalar c_ct_* symbols in libcrypto_kernels.so are branchless (0 jcc)")
    sub.add_parser("doctor", help="Check Python, C++, SageMath, and CUDA toolchain availability")
    sub.add_parser("bench-kernels", help="Build and run C++20 constant-time + dudect kernels")

    args = parser.parse_args(argv)

    if args.command == "run":
        from challenges.run_all import main as run_all_main
        return run_all_main(args.run_args)

    if args.command == "list":
        from challenges.registry import discover_challenges
        entries = discover_challenges(ROOT / "challenges")
        if args.category:
            entries = [e for e in entries if e.category == args.category]
        for e in entries:
            print(f"{e.id:6s} [{e.category:14s}] {e.script}")
        print(f"\nTotal: {len(entries)} challenges")
        return 0

    if args.command == "profile":
        return _profile(top=args.top, max_s=args.max_s)

    if args.command == "verify-ct-asm":
        return _verify_ct_asm()

    if args.command == "doctor":
        print("=== Crymeariver Doctor ===")
        print(f"Python : {sys.version.split()[0]}")
        for tool in ("g++", "sage", "nvcc", "objdump", "ruff", "pytest"):
            path = shutil.which(tool)
            print(f"{tool:7s}: {path or 'not installed'}")
        return 0

    if args.command == "bench-kernels":
        subprocess.run(["make", "all"], cwd=ROOT, check=True)
        subprocess.run(["./crypto_kernels"], cwd=ROOT, check=True)
        subprocess.run([sys.executable, "kernels_ctypes.py"], cwd=ROOT, check=True)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
