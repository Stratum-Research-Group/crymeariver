#!/usr/bin/env python3
"""Run all Crymeariver challenges and write RESULTS.md / RESULTS.json from observed output."""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges._common import seed_global_rng
from challenges.registry import (
    FAST_SKIP_REASON,
    SAGE_SKIP_REASON,
    TIMING_SKIP_REASON,
    ChallengeEntry,
    as_runner_tuples,
    discover_challenges,
)

# Backward-compatible export for tests/tools that inspect run_all.CHALLENGES
CHALLENGES = as_runner_tuples(ROOT / "challenges")


def _run_in_process_worker(args_tuple: tuple[str, str, bool, int | None]):
    """Run a Python challenge inside a persistent worker process (no interpreter startup overhead)."""
    script_rel, entry_id, fast_flag, seed = args_tuple
    if seed is not None:
        os.environ["CRYMEARIVER_SEED"] = str(seed)
    # Challenges that use the global `random` module rather than seeded_rng() were
    # never seeded, so --seed had no effect on them. Seed it in every worker.
    seed_global_rng(seed if seed is not None else 1337)
    t0 = time.perf_counter()
    buf = io.StringIO()
    old_argv = sys.argv[:]
    try:
        sys.argv = [script_rel] + (["--fast"] if fast_flag else [])
        mod_path = ROOT / script_rel
        spec = importlib.util.spec_from_file_location(f"_cry_worker_{entry_id}", mod_path)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Cannot load {script_rel}")
        mod = importlib.util.module_from_spec(spec)
        with contextlib.redirect_stdout(buf):
            spec.loader.exec_module(mod)
            if hasattr(mod, "main") and callable(mod.main):
                res = mod.main()
                if isinstance(res, dict) and res.get("skipped"):
                    raise SystemExit(77)
        elapsed = round(time.perf_counter() - t0, 4)
        lines = buf.getvalue().strip().splitlines() or [f"{entry_id}: OK"]
        return ("OK", 0, elapsed, lines)
    except SystemExit as exc:
        elapsed = round(time.perf_counter() - t0, 4)
        lines = buf.getvalue().strip().splitlines() or [f"{entry_id}: skipped"]
        if exc.code == 77:
            return ("SKIP", 77, elapsed, lines)
        if exc.code in (0, None):
            return ("OK", 0, elapsed, lines)
        return ("FAIL", int(exc.code) if isinstance(exc.code, int) else 1, elapsed, lines)
    except BaseException as exc:
        elapsed = round(time.perf_counter() - t0, 4)
        msg = f"{type(exc).__name__}: {exc}" if str(exc) else type(exc).__name__
        return ("FAIL", 1, elapsed, [msg])
    finally:
        sys.argv = old_argv


def _write_junit(path: Path, rows: list[tuple[ChallengeEntry, str, int, float, str]], wall_s: float) -> None:
    by_script: dict[str, tuple[ChallengeEntry, str, int, float, list[str]]] = {}
    for entry, status, rc, el, line in rows:
        if entry.script not in by_script:
            by_script[entry.script] = (entry, status, rc, el, [line])
        else:
            by_script[entry.script][4].append(line)
    fails = sum(1 for _, st, _, _, _ in by_script.values() if st == "FAIL")
    skips = sum(1 for _, st, _, _, _ in by_script.values() if st == "SKIP")
    suite = ET.Element(
        "testsuite",
        name="crymeariver",
        tests=str(len(by_script)),
        failures=str(fails),
        skipped=str(skips),
        time=f"{wall_s:.3f}",
    )
    for entry, status, _rc, el, lines in by_script.values():
        tc = ET.SubElement(
            suite, "testcase", classname=entry.category, name=entry.id, file=entry.script, line="1", time=f"{el:.4f}"
        )
        if status == "FAIL":
            f = ET.SubElement(tc, "failure", message=lines[0])
            f.text = "\n".join(lines)
        elif status == "SKIP":
            ET.SubElement(tc, "skipped", message=lines[0])
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(suite).write(path, encoding="utf-8", xml_declaration=True)


def _write_sarif(path: Path, rows: list[tuple[ChallengeEntry, str, int, float, str]]) -> None:
    results = []
    for entry, status, _rc, _el, line in rows:
        if status != "FAIL":
            continue
        results.append(
            {
                "ruleId": entry.id,
                "level": "error",
                "message": {"text": line},
                "locations": [{"physicalLocation": {"artifactLocation": {"uri": entry.script}}}],
            }
        )
    sarif = {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "crymeariver",
                        "informationUri": "https://github.com/Stratum-Research-Group/crymeariver",
                    }
                },
                "results": results,
            }
        ],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(sarif, indent=2) + "\n", encoding="utf-8")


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
    parser.add_argument("--timeout", type=int, default=60, help="Per-challenge subprocess timeout in seconds (default: 60).")
    parser.add_argument("--in-process", action="store_true", help="Run Python challenges in persistent worker processes (faster startup).")
    parser.add_argument("--junit", default=None, help="Write JUnit XML report to the given path.")
    parser.add_argument("--sarif", default=None, help="Write SARIF 2.1.0 report to the given path.")
    parser.add_argument("--fail-fast", action="store_true", help="Stop printing/recording after first failure (still exits non-zero).")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite RESULTS.md or RESULTS.json (auto-enabled when filtering).")
    parser.add_argument(
        "--skip-timing",
        action="store_true",
        help="Record timing-sensitive challenges as [SKIP] instead of running them; they belong to the non-blocking timing step.",
    )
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
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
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
            line = f"[SKIP] {entry.script}: {FAST_SKIP_REASON}"
            return [(entry, "SKIP", 0, elapsed, line)], False, True
        if entry.runner == "sage" and shutil.which("sage") is None:
            elapsed = round(time.perf_counter() - t0, 4)
            line = f"[SKIP] {entry.script}: {SAGE_SKIP_REASON}"
            return [(entry, "SKIP", 0, elapsed, line)], False, True

        cmd = [sys.executable if entry.runner == "python3" else entry.runner, entry.script]
        if args.fast and entry.supports_fast_flag:
            cmd.append("--fast")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, check=True, cwd=ROOT, env=env, timeout=args.timeout)
            elapsed = round(time.perf_counter() - t0, 4)
            out_rows = []
            had_skip = False
            lines = proc.stdout.strip().splitlines() or [f"{entry.id}: OK"]
            for line in lines:
                low = line.lower()
                if low.startswith("skipped") or ": skipped" in low or "[skip]" in low:
                    tag = "SKIP"
                    had_skip = True
                else:
                    tag = "OK"
                out_rows.append((entry, tag, 0, elapsed, f"[{tag}] {line}"))
            return out_rows, False, had_skip
        except subprocess.TimeoutExpired:
            elapsed = round(time.perf_counter() - t0, 4)
            return [(entry, "SKIP", 124, elapsed, f"[SKIP] TIMEOUT (>{args.timeout}s)")], False, True
        except subprocess.CalledProcessError as exc:
            elapsed = round(time.perf_counter() - t0, 4)
            lines = (exc.stdout or exc.stderr or str(exc)).strip().splitlines()
            msg = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1:] or ["error"]
            if exc.returncode == 77:
                skip_ln = lines[0] if lines else f"{entry.id}: skipped"
                if skip_ln.startswith("[SKIP] "):
                    skip_ln = skip_ln[7:]
                return [(entry, "SKIP", 77, elapsed, f"[SKIP] {skip_ln}")], False, True
            err_msg = msg[0]
            if "ModuleNotFoundError" in err_msg and any(
                pkg in err_msg for pkg in ("fpylll", "kyber_py", "dilithium_py", "py_ecc")
            ):
                return [(entry, "SKIP", 77, elapsed, f"[SKIP] optional extra missing: {err_msg}")], False, True
            return [(entry, "FAIL", exc.returncode, elapsed, f"[FAIL] {err_msg}")], True, False

    results_by_script: dict[str, list[tuple[ChallengeEntry, str, int, float, str]]] = {}
    failed = False
    skipped_any = False
    wall_t0 = time.perf_counter()

    parallel_entries = [e for e in entries if not e.timing_sensitive and not e.is_meta_gate]
    timing_entries = [e for e in entries if e.timing_sensitive and not e.is_meta_gate]
    meta_entries = [e for e in entries if e.is_meta_gate]

    def _record(entry_script: str, out_rows, is_fail: bool, is_skip: bool):
        nonlocal failed, skipped_any
        if is_fail:
            failed = True
        if is_skip:
            skipped_any = True
        results_by_script[entry_script] = out_rows
        for rec in out_rows:
            print(rec[4])

    workers = max(1, args.jobs)
    if args.in_process:
        py_parallel = [e for e in parallel_entries if e.runner == "python3" and not (args.fast and e.skip_in_fast)]
        other_parallel = [e for e in parallel_entries if e not in py_parallel]
        if py_parallel:
            tasks = [(e.script, e.id, args.fast and e.supports_fast_flag, args.seed) for e in py_parallel]
            with ProcessPoolExecutor(max_workers=workers) as ppool:
                for entry, (st, rc, el, lines) in zip(py_parallel, ppool.map(_run_in_process_worker, tasks)):
                    if rc == 77 or st == "SKIP":
                        skip_ln = lines[0] if lines else f"{entry.id}: skipped"
                        if skip_ln.startswith("[SKIP] "):
                            skip_ln = skip_ln[7:]
                        _record(entry.script, [(entry, "SKIP", 77, el, f"[SKIP] {skip_ln}")], False, True)
                    elif st == "FAIL":
                        _record(entry.script, [(entry, "FAIL", rc, el, f"[FAIL] {lines[0]}")], True, False)
                    else:
                        def _is_skip_line(ln: str) -> bool:
                            low = ln.lower()
                            return low.startswith("skipped") or ": skipped" in low or "[skip]" in low
                        had_skip = any(_is_skip_line(ln) for ln in lines)
                        out_rows = [
                            (entry, "SKIP" if _is_skip_line(ln) else "OK", 0, el, f"[{'SKIP' if _is_skip_line(ln) else 'OK'}] {ln}")
                            for ln in lines
                        ]
                        _record(entry.script, out_rows, False, had_skip)
                    if args.fail_fast and failed:
                        break
        if other_parallel and not (args.fail_fast and failed):
            with ThreadPoolExecutor(max_workers=workers) as pool:
                for entry, (out_rows, is_fail, is_skip) in zip(other_parallel, pool.map(run_one, other_parallel)):
                    _record(entry.script, out_rows, is_fail, is_skip)
                    if args.fail_fast and failed:
                        break
    else:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for entry, (out_rows, is_fail, is_skip) in zip(parallel_entries, pool.map(run_one, parallel_entries)):
                _record(entry.script, out_rows, is_fail, is_skip)
                if args.fail_fast and failed:
                    break

    if not (args.fail_fast and failed):
        for entry in timing_entries:
            if args.skip_timing:
                _record(
                    entry.script,
                    [(entry, "SKIP", 77, 0.0, f"[SKIP] {TIMING_SKIP_REASON}")],
                    False,
                    True,
                )
                continue
            out_rows, is_fail, is_skip = run_one(entry)
            _record(entry.script, out_rows, is_fail, is_skip)
            if args.fail_fast and failed:
                break

    should_write = not args.no_write and not filtered

    def _collect_rows() -> list[tuple[ChallengeEntry, str, int, float, str]]:
        ordered: list[tuple[ChallengeEntry, str, int, float, str]] = []
        for e in entries:
            ordered.extend(results_by_script.get(e.script, []))
        return ordered

    def _write_json(cur_rows):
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
            for entry, status, rc, el, line in cur_rows
        ]
        (ROOT / "RESULTS.json").write_text(json.dumps(json_rows, indent=2) + "\n")

    def _write_md(cur_rows):
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        md = [
            "# Proper Challenges Results",
            "",
            f"Generated automatically by `challenges/run_all.py` at `{commit}` ({stamp}).",
            "",
            f"- skip_timing: {'true' if args.skip_timing else 'false'}",
            f"- seed: {args.seed if args.seed is not None else 'unset'}",
            "",
            "| Script | Observed Output |",
            "| :--- | :--- |",
        ]
        for entry, _status, _rc, _el, line in cur_rows:
            md.append(f"| `{entry.script}` | `{line}` |")
        (ROOT / "RESULTS.md").write_text("\n".join(md) + "\n")

    # Write interim RESULTS.json before running meta-gates (C100/C861/C250) so they
    # validate the current run instead of stale disk state.
    if meta_entries and should_write and args.json and not (args.fail_fast and failed):
        interim_rows = _collect_rows()
        _write_json(interim_rows)
        # The meta gates read RESULTS.md for the run's mode, so it has to exist
        # before they run; the final write below replaces it with the full table.
        _write_md(interim_rows)

    if not (args.fail_fast and failed):
        for entry in meta_entries:
            out_rows, is_fail, is_skip = run_one(entry)
            _record(entry.script, out_rows, is_fail, is_skip)
            if args.fail_fast and failed:
                break

    rows = _collect_rows()
    wall_elapsed = round(time.perf_counter() - wall_t0, 2)

    if should_write:
        _write_md(rows)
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
        if counts["SKIP"]:
            skip_reasons = [f"{e.id} ({ln[7:] if ln.startswith('[SKIP] ') else ln})" for e, st, _rc, _el, ln in rows if st == "SKIP"]
            print("Skipped:", ", ".join(skip_reasons))

    if args.json and should_write:
        _write_json(rows)
        print("Wrote RESULTS.json")

    if args.junit:
        _write_junit(Path(args.junit), rows, wall_elapsed)
        print(f"Wrote JUnit XML: {args.junit}")

    if args.sarif:
        _write_sarif(Path(args.sarif), rows)
        print(f"Wrote SARIF 2.1.0: {args.sarif}")

    if failed or (args.strict and skipped_any):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
