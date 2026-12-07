#!/usr/bin/env python3
"""Run all Crymeariver challenges and write RESULTS.md / RESULTS.json from observed output."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges.registry import ChallengeEntry, as_runner_tuples, discover_challenges

# Backward-compatible export for tests/tools that inspect run_all.CHALLENGES
CHALLENGES = as_runner_tuples(ROOT / "challenges")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run Crymeariver cryptographic challenges and generate RESULTS.md / RESULTS.json."
    )
    parser.add_argument("--fast", action="store_true", help="Skip slow Sage/GCD challenges and pass --fast where supported.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any challenge is skipped.")
    parser.add_argument("--json", action="store_true", help="Write structured RESULTS.json.")
    parser.add_argument("--summary", action="store_true", help="Print pass/ok/skip/fail summary and total elapsed time.")
    parser.add_argument(
        "--jobs",
        "-j",
        type=int,
        default=min(8, os.cpu_count() or 4),
        help="Number of parallel worker threads (default: min(8, cpu_count)).",
    )
    parser.add_argument("--filter", "-k", dest="pattern", default=None, help="Regex/substring filter on challenge script path or ID.")
    parser.add_argument("--category", default=None, help="Filter by challenge category (e.g. rsa_factoring, ecc_dlog, pqc_lattice).")
    parser.add_argument("--seed", type=int, default=None, help="Propagate deterministic CRYMEARIVER_SEED to all challenge subprocesses.")
    parser.add_argument("--fail-fast", action="store_true", help="Stop printing/recording after first failure (still exits non-zero).")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite RESULTS.md or RESULTS.json (auto-enabled when filtering).")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    entries: list[ChallengeEntry] = discover_challenges(ROOT / "challenges")

    filtered = False
    if args.category:
        filtered = True
        entries = [e for e in entries if e.category == args.category]
    if args.pattern:
        filtered = True
        rx = re.compile(args.pattern, re.IGNORECASE)
        entries = [e for e in entries if rx.search(e.script) or rx.search(e.id)]

    if not entries:
        print("No challenges matched the given filter/category.", file=sys.stderr)
        return 1

    env = os.environ.copy()
    if args.seed is not None:
        env["CRYMEARIVER_SEED"] = str(args.seed)

    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        commit = "unknown"

    def run_one(entry: ChallengeEntry):
        t0 = time.perf_counter()
        if args.fast and entry.skip_in_fast:
            elapsed = round(time.perf_counter() - t0, 4)
            line = f"[SKIP] {entry.script}: skipped in --fast mode"
            return [(entry, "SKIP", 0, elapsed, line)], False, True
        if entry.runner == "sage" and shutil.which("sage") is None:
            elapsed = round(time.perf_counter() - t0, 4)
            line = f"[SKIP] {entry.script}: sage not installed"
            return [(entry, "SKIP", 0, elapsed, line)], False, True

        cmd = [sys.executable if entry.runner == "python3" else entry.runner, entry.script]
        if args.fast and entry.supports_fast_flag:
            cmd.append("--fast")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, check=True, cwd=ROOT, env=env)
            elapsed = round(time.perf_counter() - t0, 4)
            out_rows = []
            had_skip = False
            lines = proc.stdout.strip().splitlines() or [f"{entry.id}: OK"]
            for line in lines:
                if "skipped" in line.lower():
                    tag = "SKIP"
                    had_skip = True
                else:
                    tag = "OK"
                out_rows.append((entry, tag, 0, elapsed, f"[{tag}] {line}"))
            return out_rows, False, had_skip
        except subprocess.CalledProcessError as exc:
            elapsed = round(time.perf_counter() - t0, 4)
            err = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1:] or ["error"]
            return [(entry, "FAIL", exc.returncode, elapsed, f"[FAIL] {err[0]}")], True, False

    rows: list[tuple[ChallengeEntry, str, int, float, str]] = []
    failed = False
    skipped_any = False
    wall_t0 = time.perf_counter()

    workers = max(1, args.jobs)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for out_rows, is_fail, is_skip in pool.map(run_one, entries):
            if is_fail:
                failed = True
            if is_skip:
                skipped_any = True
            for rec in out_rows:
                rows.append(rec)
                print(rec[4])
            if args.fail_fast and failed:
                break

    wall_elapsed = round(time.perf_counter() - wall_t0, 2)

    should_write = not args.no_write and not filtered
    if should_write:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        md = [
            "# Proper Challenges Results",
            "",
            f"Generated automatically by `challenges/run_all.py` at `{commit}` ({stamp}).",
            "",
            "| Script | Observed Output |",
            "| :--- | :--- |",
        ]
        for entry, _status, _rc, _el, line in rows:
            md.append(f"| `{entry.script}` | `{line}` |")

        (ROOT / "RESULTS.md").write_text("\n".join(md) + "\n")
        print("\nWrote RESULTS.md")

    if args.summary:
        counts = {"PASS": 0, "OK": 0, "SKIP": 0, "FAIL": 0}
        for _entry, _status, _rc, _el, line in rows:
            for k in counts:
                if line.startswith(f"[{k}]"):
                    counts[k] += 1
                    break
        print(
            f"Summary: PASS={counts['PASS']} OK={counts['OK']} SKIP={counts['SKIP']} "
            f"FAIL={counts['FAIL']} (total={len(rows)}, wall={wall_elapsed}s, jobs={workers})"
        )

    if args.json and should_write:
        json_rows = [
            {
                "id": entry.id,
                "script": entry.script,
                "category": entry.category,
                "status": status,
                "returncode": rc,
                "elapsed_s": el,
                "commit": commit,
                "seed": args.seed,
                "output": line,
            }
            for entry, status, rc, el, line in rows
        ]
        (ROOT / "RESULTS.json").write_text(json.dumps(json_rows, indent=2) + "\n")
        print("Wrote RESULTS.json")

    if failed or (args.strict and skipped_any):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
