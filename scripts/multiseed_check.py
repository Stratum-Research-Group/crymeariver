#!/usr/bin/env python3
"""Run challenges across multiple RNG seeds by overriding challenges._common.seeded_rng.

Usage:
    python3 scripts/multiseed_check.py challenges/c835_*.py challenges/c953_*.py
"""

from __future__ import annotations

import importlib.util
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import challenges._common as _common  # noqa: E402

SEEDS = (1337, 2025, 4242)


def run_one(path: pathlib.Path, seeds: tuple[int, ...] = SEEDS) -> tuple[int, list[str]]:
    passed = 0
    errors: list[str] = []
    orig = _common.seeded_rng
    try:
        for seed in seeds:
            _common.seeded_rng = lambda _s, _override=seed: random.Random(_override)
            spec = importlib.util.spec_from_file_location(f"_ms_{path.stem}_{seed}", path)
            if spec is None or spec.loader is None:
                errors.append(f"seed={seed}: failed to load spec")
                continue
            mod = importlib.util.module_from_spec(spec)
            try:
                spec.loader.exec_module(mod)
                mod.main()
                passed += 1
            except Exception as exc:
                errors.append(f"seed={seed}: {type(exc).__name__}: {exc}")
    finally:
        _common.seeded_rng = orig
    return passed, errors


def main() -> int:
    paths = [pathlib.Path(a) for a in sys.argv[1:]]
    if not paths:
        print("usage: multiseed_check.py <challenge.py> ...", file=sys.stderr)
        return 2
    total_ok = 0
    for p in paths:
        ok, errs = run_one(p)
        status = "PASS" if ok == len(SEEDS) else "FAIL"
        print(f"{status} {ok}/{len(SEEDS)} {p}")
        for e in errs:
            print(f"    {e}")
        if ok == len(SEEDS):
            total_ok += 1
    print(f"Summary: {total_ok}/{len(paths)} challenges passed all {len(SEEDS)} seeds")
    return 0 if total_ok == len(paths) else 1


if __name__ == "__main__":
    raise SystemExit(main())
