# Contributing

1. Ensure **Python 3.10+**, `g++` (C++20 + OpenMP), and `pip install -r requirements.txt -r requirements-extras.txt` are installed (check with `make doctor`).
2. Run `make test` and `pytest -q tests/test_kernels.py` before opening a pull request.
3. Keep all cryptographic demos clearly labeled as educational/weakened-key demonstrations.

## Adding a New Challenge
Every new challenge (`challenges/cNN_<name>.py` or `.sage`) must include:
1. A module docstring and clear `main()` returning a structured dict of numeric results.
2. Explicit `assert` checks verifying both the attack and a **negative control** (hardened/mitigated case).
3. Registration in `challenges/run_all.py`, `tests/test_all.py`, `README.md`, and `CHALLENGE_WEAKNESSES.md`.
4. Verbatim `RESULTS.md` / `RESULTS.json` regeneration via `python3 challenges/run_all.py --fast --json --summary` and zero lint errors under `ruff check .`.
