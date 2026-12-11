#!/usr/bin/env python3
"""
C527: ML-KEM-768 Fujisaki-Okamoto (FO) Early-Abort Timing Attack vs Constant-Time Decaps.
Uses real kyber_py ML_KEM_768 across 5 deterministic seeds [101, 202, 303, 404, 505].
Inside each seed:
  - Vulnerable arm (decaps_fo_early_abort): runs real ML_KEM_768._k_pke_decrypt and
    aborts before FO re-encryption (_k_pke_encrypt) when the decrypted envelope header
    fails validation, creating an observable Welch t-statistic leak (|t| > 4.5).
  - Constant-time control arm (ML_KEM_768.decaps): runs full FIPS 203 Algorithm 21
    re-encryption and implicit rejection J(z || c) unconditionally (|t| < 4.5).
"""

import gc
import hashlib
import math
import sys
import time

try:
    from kyber_py.ml_kem import ML_KEM_768
    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False

KIND = "attack"
SEEDS = (101, 202, 303, 404, 505)
DUDECT_THRESHOLD = 4.5


def _trimmed_welch_t(a: list[int], b: list[int]) -> float:
    """Welch t-statistic with 5% upper-tail OS-interrupt outlier trimming (dudect style)."""
    sa = sorted(a)[: max(4, int(len(a) * 0.95))]
    sb = sorted(b)[: max(4, int(len(b) * 0.95))]
    na, nb = len(sa), len(sb)
    ma = sum(sa) / na
    mb = sum(sb) / nb
    va = sum((x - ma) ** 2 for x in sa) / (na - 1)
    vb = sum((x - mb) ** 2 for x in sb) / (nb - 1)
    denom = math.sqrt(va / na + vb / nb)
    return 0.0 if denom == 0.0 else (ma - mb) / denom


def decaps_fo_early_abort(dk: bytes, c: bytes) -> bytes:
    """Vulnerable ML-KEM-768 decapsulation that short-circuits FO re-encryption on header mismatch."""
    k = ML_KEM_768.k
    dk_pke = dk[0 : 384 * k]
    ek_pke = dk[384 * k : 768 * k + 32]
    h = dk[768 * k + 32 : 768 * k + 64]
    z = dk[768 * k + 64 :]
    m_prime = ML_KEM_768._k_pke_decrypt(dk_pke, c)
    if m_prime[:4] != b"KEM1":
        return ML_KEM_768._J(z + c)
    k_prime, r_prime = ML_KEM_768._G(m_prime + h)
    c_prime = ML_KEM_768._k_pke_encrypt(ek_pke, m_prime, r_prime)
    return k_prime if c == c_prime else ML_KEM_768._J(z + c)


def _seed_mlkem(seed: int):
    ctr = [0]

    def _det_rng(n: int) -> bytes:
        ctr[0] += 1
        return hashlib.shake_256(seed.to_bytes(48, "big") + ctr[0].to_bytes(4, "big")).digest(n)

    ML_KEM_768.random_bytes = _det_rng
    return _det_rng


def main():
    if not _HAS_KYBER:
        print("C527 ML-KEM-768 FO Implicit Rejection: skipped (kyber-py not installed)")
        return {'skipped': True}

    n_pairs = 28 if "--fast" in sys.argv else 40
    vuln_t_stats: list[float] = []
    ct_t_stats: list[float] = []

    for seed in SEEDS:
        det_rng = _seed_mlkem(seed)
        ek, dk = ML_KEM_768.keygen()
        m_env = b"KEM1" + det_rng(28)
        ss_enc, ct = ML_KEM_768._encaps_internal(ek, m_env)
        ss_dec = ML_KEM_768.decaps(dk, ct)
        assert ss_enc == ss_dec
        assert decaps_fo_early_abort(dk, ct) == ss_enc

        # Shift 4-bit Compress_4 nibbles by +8 mod 16 (+q/2) via ^= 0x88 to deterministically flip m_prime[:4]
        bad_ct = bytearray(ct)
        bad_ct[960 + (seed % 16)] ^= 0x88
        bad_ct_b = bytes(bad_ct)
        assert ML_KEM_768.decaps(dk, bad_ct_b) != ss_enc
        assert decaps_fo_early_abort(dk, bad_ct_b) == ML_KEM_768.decaps(dk, bad_ct_b)

        # Warmup
        decaps_fo_early_abort(dk, ct)
        decaps_fo_early_abort(dk, bad_ct_b)
        ML_KEM_768.decaps(dk, ct)
        ML_KEM_768.decaps(dk, bad_ct_b)

        tv_valid: list[int] = []
        tv_bad: list[int] = []
        tct_valid: list[int] = []
        tct_bad: list[int] = []

        gc.collect()
        gc.disable()
        try:
            for idx in range(n_pairs):
                if idx % 2 == 0:
                    t0 = time.perf_counter_ns()
                    decaps_fo_early_abort(dk, ct)
                    tv_valid.append(time.perf_counter_ns() - t0)
                    t0 = time.perf_counter_ns()
                    decaps_fo_early_abort(dk, bad_ct_b)
                    tv_bad.append(time.perf_counter_ns() - t0)

                    t0 = time.perf_counter_ns()
                    ML_KEM_768.decaps(dk, ct)
                    tct_valid.append(time.perf_counter_ns() - t0)
                    t0 = time.perf_counter_ns()
                    ML_KEM_768.decaps(dk, bad_ct_b)
                    tct_bad.append(time.perf_counter_ns() - t0)
                else:
                    t0 = time.perf_counter_ns()
                    decaps_fo_early_abort(dk, bad_ct_b)
                    tv_bad.append(time.perf_counter_ns() - t0)
                    t0 = time.perf_counter_ns()
                    decaps_fo_early_abort(dk, ct)
                    tv_valid.append(time.perf_counter_ns() - t0)

                    t0 = time.perf_counter_ns()
                    ML_KEM_768.decaps(dk, bad_ct_b)
                    tct_bad.append(time.perf_counter_ns() - t0)
                    t0 = time.perf_counter_ns()
                    ML_KEM_768.decaps(dk, ct)
                    tct_valid.append(time.perf_counter_ns() - t0)
        finally:
            gc.enable()

        t_vuln = abs(_trimmed_welch_t(tv_valid, tv_bad))
        t_ct = abs(_trimmed_welch_t(tct_valid, tct_bad))
        ct_ctrl_leaked = t_ct >= DUDECT_THRESHOLD
        assert t_vuln > DUDECT_THRESHOLD, f"Seed {seed}: vulnerable FO |t|={t_vuln:.2f} <= {DUDECT_THRESHOLD}"
        assert not ct_ctrl_leaked, f"Seed {seed}: CT ML_KEM_768.decaps |t|={t_ct:.2f} >= {DUDECT_THRESHOLD}"
        vuln_t_stats.append(t_vuln)
        ct_t_stats.append(t_ct)

    print(
        f"C527 ML-KEM-768 FO Timing (5/5 seeds, N={n_pairs}): "
        f"min|t_vuln|={min(vuln_t_stats):.2f} (>{DUDECT_THRESHOLD}), "
        f"max|t_ct|={max(ct_t_stats):.2f} (<{DUDECT_THRESHOLD}) PASS"
    )


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
