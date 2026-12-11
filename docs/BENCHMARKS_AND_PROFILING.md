# Benchmarks, Profiling & Parallel Runner Architecture Deep Dive

> **Scope:** Parallel challenge-runner phasing (`challenges/run_all.py`), runtime profiling & regression diffing (`crymeariver_cli.py`), CPU/CUDA (`sm_120`) throughput benchmarks, and interactive dashboard generation.

---

## 1. Three-Phase Master Runner (`challenges/run_all.py`)
To prevent CPU contention from corrupting timing-sensitive side-channel tests or milestone gates, `run_all.py` executes all 650 auto-discovered challenges (`challenges/registry.py`) in three deterministic phases:
1. **Parallel Worker Pool (`--jobs N`):** Runs all compute, lattice, PQC, ZK, protocol, and exploit-chain challenges concurrently with deterministic `--seed`.
2. **Serial Timing Phase:** Runs microsecond-sensitive timing challenges (`C806`, `C807`, `C757`, `C808`, `C759`) serially on an idle CPU so timing ratios stay stable (`~1.01x–1.13x` for CT controls vs. `3.5x–32x` for leaky code).
3. **Serial Milestone Meta-Gates:** Runs `C100`–`C600` after `RESULTS.json` is populated, verifying file counts, docstrings, registry coverage, version sync (`CITATION.cff` / `pyproject.toml` / `CHANGELOG.md`), and `0 FAIL`.

---

## 2. Observed Suite & Hardware Benchmarks (Ryzen 5 7600X + RTX 5060 Ti)
- **Full 650-Challenge `--fast` Sweep (`--jobs 8 --seed 1337`):** `671` result rows (`OK=669, SKIP=2, FAIL=0`), `438.85 s` total CPU time completed in **`85.37 s`** wall-clock (`5.14x` parallel speedup; median `p50 = 100.2 ms`, `p95 = 1300.2 ms`).
- **C++20 CPU Kernels (`crypto_kernels.cpp`):** `200,000` 64-bit CT `pow_mod` in `68.64 ms`; 1M-element OpenMP+SIMD sieve in `2.49–9.04 ms`.
- **CUDA `sm_120` GPU Kernels:**
  - `crymeariver_turbo_challenges.cu`: `1,048,576` 64-bit CT `pow_mod` in **`4.98 ms`** (~`210M ops/sec`); 60-bit parallel Pollard's rho in **`44.23 ms`**.
  - `nist_seed_bench.cu` / `crymeariver_turbo_sha1.cu` (`LOP3.B32`): `4.29B` SHA-1 hashes in **`0.342–0.352 s`** (**`12.19–12.55 GH/s`**).

---

## 3. Profiling, Regression Diffing & Dashboard Commands

```bash
# Profile top-15 slowest challenges (and optionally fail CI if max exceeds threshold)
python3 crymeariver_cli.py profile --top 15

# Compare two RESULTS.json snapshots for status or >= 2.0x timing regressions
python3 crymeariver_cli.py diff-results baseline.json RESULTS.json --slowdown 2.0

# Regenerate interactive dark-mode dashboard.html (published to GitHub Pages)
python3 crymeariver_cli.py build-dashboard
```
