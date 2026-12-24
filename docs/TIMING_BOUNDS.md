# Timing Bounds & Container Scope (`TIMING_SENSITIVE_PREFIXES`)

Shared CI runners cannot reliably measure CPU cycles or establish the *absence* of a timing leak, because co-scheduled processes add noise to Welch t-tests.

## Policy
- **Detection gates (leaky arm):** run in CI (`assert leaky_t > 25.0`, etc.).
- **Absence-of-leak gates (constant-time arm):** gated behind `CRYMEARIVER_STRICT_TIMING=1` for dedicated hardware runs.
- **Container smoke runs (`Dockerfile`, `.github/workflows/ci.yml`):** pass `--skip-timing` alongside `--fast` because a shared container runner cannot measure cycles.

## Timing-Sensitive Challenge Prefixes
- `c1060` (`c1060_ct_sbox_lookup.py`)
- `c1062` (`c1062_ct_cswap_u64.py`)
- `c1109` (`c1109_kocher_timing.py`)
- `c1110` (`c1110_hmac_timing.py`)
- `c1111` (`c1111_ct_memcmp.py`)
- `c1379` (`c1379_fast_hash_to_group_non_ct_swu.py`)
