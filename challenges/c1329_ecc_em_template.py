#!/usr/bin/env python3
"""
C1329: ECC EM Multivariate Gaussian Template Attack & Coron Scalar Blinding Control.
1. Profiles a 16-class (4-bit scalar window w in 0..15) multivariate Gaussian EM
   template (mean + covariance over 5 leakage samples per window) on an
   independent profiling trace set.
2. Attacks unseen secret SECP256K1 scalars across 5 seeds (200 unseen scalars/seed)
   via maximum-likelihood template classification without prior knowledge of the
   target scalar window.
3. Negative control: applies the exact same 16-class template classifier to
   Coron-blinded scalars k' = k + r * SECP256K1_N (verified equivalent on
   secp256k1 via cryptography), asserting accuracy sits inside the 1/16 uniform
   chance band [0.01, 0.15] rather than structurally impossible 0.
Seeds: [1, 2, 3, 4, 5].

Primitive : ecc em template
Technique : C1329: ECC EM Multivariate Gaussian Template Attack & Coron Scalar Blinding Control.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1329_ecc_em_template.py
Control   : see negative-control assertion in main()
"""

import numpy as np
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"
SEEDS = (1, 2, 3, 4, 5)
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
NUM_CLASSES = 16
TRIALS_PER_SEED = 200


def _capture_window_em_trace(window_val: int, rng: np.random.Generator, sigma: float = 0.40) -> np.ndarray:
    """5-point simulated EM trace of a 4-bit windowed scalar step (4 bit-slots + window HW)."""
    assert 0 <= window_val < NUM_CLASSES
    deterministic = np.array(
        [
            float((window_val >> 0) & 1),
            float((window_val >> 1) & 1),
            float((window_val >> 2) & 1),
            float((window_val >> 3) & 1),
            float(window_val.bit_count()),
        ],
        dtype=np.float64,
    )
    return deterministic + rng.normal(0.0, sigma, size=5)


def build_gaussian_templates(
    rng: np.random.Generator, traces_per_class: int = 50
) -> list[tuple[np.ndarray, np.ndarray, float]]:
    """Estimate (mean, inv_cov, log_det) over an independent profiling set."""
    templates: list[tuple[np.ndarray, np.ndarray, float]] = []
    for cls in range(NUM_CLASSES):
        samples = np.vstack([_capture_window_em_trace(cls, rng) for _ in range(traces_per_class)])
        mean = samples.mean(axis=0)
        cov = np.cov(samples, rowvar=False) + np.eye(5) * 1e-4
        inv_cov = np.linalg.inv(cov)
        _, log_det = np.linalg.slogdet(cov)
        templates.append((mean, inv_cov, float(log_det)))
    return templates


def classify_trace(trace: np.ndarray, templates: list[tuple[np.ndarray, np.ndarray, float]]) -> int:
    """Maximum-likelihood Gaussian template classifier returning predicted nibble in 0..15."""
    best_cls = 0
    best_ll = -1e18
    for cls, (mean, inv_cov, log_det) in enumerate(templates):
        diff = trace - mean
        ll = -0.5 * (float(diff @ inv_cov @ diff) + log_det)
        if ll > best_ll:
            best_ll = ll
            best_cls = cls
    return best_cls


def main() -> None:
    unblinded_rates: list[float] = []
    blinded_rates: list[float] = []

    for seed in SEEDS:
        prof_rng = np.random.default_rng(seed * 1009 + 17)
        atk_rng = np.random.default_rng(seed * 2003 + 91)
        templates = build_gaussian_templates(prof_rng, traces_per_class=50)

        # Verify Coron scalar blinding algebraic equivalence on real SECP256K1 public key
        k_check = int(atk_rng.integers(1, 1 << 62))
        r_check = int(atk_rng.integers(1, 1 << 32))
        k_blinded_mod = (k_check + r_check * SECP256K1_N) % SECP256K1_N
        pk_orig = ec.derive_private_key(k_check, ec.SECP256K1()).public_key().public_numbers()
        pk_blind = ec.derive_private_key(k_blinded_mod, ec.SECP256K1()).public_key().public_numbers()
        assert pk_orig == pk_blind

        hits_unblinded = 0
        hits_blinded = 0
        for _ in range(TRIALS_PER_SEED):
            # Unseen secret scalar on target device
            k_secret = int(atk_rng.integers(1, 1 << 62))
            true_nibble = k_secret & 0xF

            trace_unblinded = _capture_window_em_trace(true_nibble, atk_rng)
            if classify_trace(trace_unblinded, templates) == true_nibble:
                hits_unblinded += 1

            # Coron blinding: k' = k_secret + r * SECP256K1_N (same 4-bit window hardware!)
            r_blind = int(atk_rng.integers(0, 1 << 32))
            k_blinded = k_secret + r_blind * SECP256K1_N
            blinded_nibble = k_blinded & 0xF
            trace_blinded = _capture_window_em_trace(blinded_nibble, atk_rng)
            if classify_trace(trace_blinded, templates) == true_nibble:
                hits_blinded += 1

        u_rate = hits_unblinded / TRIALS_PER_SEED
        b_rate = hits_blinded / TRIALS_PER_SEED
        assert u_rate >= 0.60, f"Seed {seed}: expected unblinded accuracy >= 0.60, got {u_rate:.3f}"
        assert 0.01 <= b_rate <= 0.15, (
            f"Seed {seed}: expected blinded accuracy near 1/16=0.0625 chance band [0.01, 0.15], got {b_rate:.3f}"
        )
        unblinded_rates.append(u_rate)
        blinded_rates.append(b_rate)

    mean_u = sum(unblinded_rates) / len(unblinded_rates)
    mean_b = sum(blinded_rates) / len(blinded_rates)
    assert mean_u > 0.70
    assert 0.02 <= mean_b <= 0.12
    print(
        f"C1329 ECC EM Template (16-class ML, 5 seeds x {TRIALS_PER_SEED}): "
        f"unblinded={mean_u:.1%}, blinded_chance={mean_b:.1%} (expected ~6.2%) PASS"
    )


if __name__ == "__main__":
    main()
