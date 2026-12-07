# Contributing

1. Ensure **Python 3.10+**, `g++` (C++20 + OpenMP), and `pip install -r requirements.txt` are installed.
2. Run `make test` before opening a pull request.
3. Keep all cryptographic demos clearly labeled as educational/weakened-key demonstrations.

## Adding a New Challenge
Every new challenge (`challenges/cNN_<name>.py` or `.sage`) must include:
1. A deterministic seeded RNG (`random.Random(2026)` / `np.random.default_rng(2026)`).
2. Explicit `assert` checks verifying both the attack and a **negative control** (hardened/mitigated case).
3. Registration in `challenges/run_all.py`, `tests/test_all.py`, and `README.md`.
4. Zero lint errors under `ruff check .`.
