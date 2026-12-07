#!/usr/bin/env python3
"""Installable CLI entrypoint for Crymeariver."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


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

    if args.command == "doctor":
        print("=== Crymeariver Doctor ===")
        print(f"Python : {sys.version.split()[0]}")
        for tool in ("g++", "sage", "nvcc", "ruff", "pytest"):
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
