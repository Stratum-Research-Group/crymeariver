# Contributing to Crymeariver

Thank you for contributing to **Crymeariver** (**Stratum Research Group**). This guide covers environment setup, challenge authoring standards, C++20 constant-time kernel rules, and required CI verification gates.

---

## 1. Environment Setup

Ensure **Python 3.10+**, `g++` (C++20 + OpenMP), and `objdump` are installed:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Optional lattice extras (for C5, C24):
# pip install -r requirements-extras.txt

# Build C++20 kernels & check environment health
make all
python3 crymeariver_cli.py doctor
```

---

## 2. Adding a New Challenge (`C<N>`)

Challenges are **auto-discovered** by [challenges/registry.py](challenges/registry.py) from `challenges/c<N>_<slug>.py` (or `.sage`) — you do **not** need to hand-edit `run_all.py`.

Every new challenge must satisfy all of the following:

1. **Deterministic & Self-Contained:** Use `seeded_rng(<N>)` from `challenges/_common.py` so results are reproducible under `--seed`.
2. **Docstring & Structured Return:** Include a clear module docstring (describing **Vulnerable behavior** and **Fix**) and a `main()` function returning a structured dict.
3. **Asserted Attack + Negative Control:** Assert both that the vulnerability succeeds on the weak construction and that the standard mitigation blocks it.
4. **No Accidental `[SKIP]` Trigger:** Avoid printing the literal uppercase token `SKIP` in your success line (which `run_all.py` parses as a skipped test).
5. **Documentation & Metadata:** Add a concise entry for `C<N>` in [CHALLENGE_WEAKNESSES.md](CHALLENGE_WEAKNESSES.md) (and [CHANGELOG.md](CHANGELOG.md) when cutting a release).

---

## 3. Adding or Modifying C++20 Constant-Time Kernels

When editing [crypto_kernels.cpp](crypto_kernels.cpp) or [kernels_ctypes.py](kernels_ctypes.py):

1. Compile with zero warnings under `-O3 -march=native -std=c++20 -fopenmp -Wall -Wextra` (`make all`).
2. Mark scalar constant-time exports `__attribute__((noinline))` inside `extern "C"` and register them in `crymeariver_cli.py verify-ct-asm`.
3. Verify `0 jcc` (zero conditional jumps) via `python3 crymeariver_cli.py verify-ct-asm`.
4. Run AddressSanitizer + UndefinedBehaviorSanitizer via `make test-sanitizers`.

---

## 4. Pre-PR Verification Checklist

Run all gates before opening a pull request:

```bash
# 1. Full parallel fast challenge sweep (regenerates RESULTS.md + RESULTS.json verbatim)
python3 challenges/run_all.py --fast --json --summary --jobs 8 --seed 1337

# 2. Verify 0 FAIL in RESULTS.json
make check-results

# 3. Verify all 28 scalar c_ct_* symbols are branchless (0 jcc)
python3 crymeariver_cli.py verify-ct-asm

# 4. Repo secret scan & 100% docs coverage
python3 crymeariver_cli.py audit-repo
python3 crymeariver_cli.py check-docs

# 5. Kernel unit tests & linting
pytest -q tests/test_kernels.py
ruff check .
```

> **Note:** Never hand-edit `RESULTS.md` or `RESULTS.json` — always regenerate them verbatim with `challenges/run_all.py`.
