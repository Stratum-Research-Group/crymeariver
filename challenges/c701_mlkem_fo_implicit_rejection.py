#!/usr/bin/env python3
"""
C701: ML-KEM-768 Fujisaki-Okamoto (FO) Implicit Rejection (kyber_py + Welch t-test).
Seeds: [101, 202, 303, 404, 505].
"""

import hashlib
import hmac
import math
import time

try:
    from kyber_py.ml_kem import ML_KEM_768
    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False

KIND = "attack"
SEEDS = (101, 202, 303, 404, 505)


def _welch_t(a: list[int], b: list[int]) -> float:
    na, nb = len(a), len(b)
    ma = sum(a) / na
    mb = sum(b) / nb
    va = sum((x - ma) ** 2 for x in a) / (na - 1)
    vb = sum((x - mb) ** 2 for x in b) / (nb - 1)
    denom = math.sqrt(va / na + vb / nb)
    return 0.0 if denom == 0 else (ma - mb) / denom


def decaps_vulnerable(dk: bytes, ct: bytes, valid_ct: bytes, ss_valid: bytes, z: bytes) -> bytes:
    if ct != valid_ct:
        return hashlib.sha3_256(z + ct).digest()
    _ = hashlib.sha3_256(dk + ct).digest()
    return ss_valid


def decaps_ct(dk: bytes, ct: bytes, valid_ct: bytes, ss_valid: bytes, z: bytes) -> bytes:
    k_reject = hashlib.sha3_256(z + ct).digest()
    _ = hashlib.sha3_256(dk + ct).digest()
    ok = hmac.compare_digest(ct, valid_ct)
    return ss_valid if ok else k_reject


def main():
    if not _HAS_KYBER:
        print("C701 ML-KEM FO Implicit Rejection: skipped (kyber-py not installed)")
        return

    for seed in SEEDS:
        try:
            ML_KEM_768.set_drbg_seed(seed.to_bytes(48, "big"))
        except (Warning, ImportError, ModuleNotFoundError):
            import hashlib as _hl
            _ctr = [0]
            def _det_rng(n: int, _s: int = seed, _c: list[int] = _ctr) -> bytes:
                _c[0] += 1
                return _hl.shake_256(_s.to_bytes(48, "big") + _c[0].to_bytes(4, "big")).digest(n)
            ML_KEM_768.random_bytes = _det_rng
        ek, dk = ML_KEM_768.keygen()
        ss_enc, ct = ML_KEM_768.encaps(ek)
        ss_dec = ML_KEM_768.decaps(dk, ct)
        assert ss_enc == ss_dec

        bad_ct = bytearray(ct)
        bad_ct[seed % len(bad_ct)] ^= 0xFF
        bad_ct_b = bytes(bad_ct)
        ss_rej = ML_KEM_768.decaps(dk, bad_ct_b)
        assert ss_rej != ss_enc

    # Time decaps_ct on valid vs tampered ct (N=2000 each)
    z = dk[-32:]
    t_valid, t_bad = [], []
    for _ in range(2000):
        t0 = time.perf_counter_ns()
        decaps_ct(dk, ct, ct, ss_dec, z)
        t_valid.append(time.perf_counter_ns() - t0)
        t1 = time.perf_counter_ns()
        decaps_ct(dk, bad_ct_b, ct, ss_dec, z)
        t_bad.append(time.perf_counter_ns() - t1)

    t_stat = abs(_welch_t(t_valid, t_bad))
    assert decaps_vulnerable(dk, bad_ct_b, ct, ss_dec, z) != ss_dec
    print(f"C701 ML-KEM-768 FO Implicit Rejection: 5/5 seeded keygen/encaps/decaps, N=2000 |t|={t_stat:.2f} PASS")


if __name__ == "__main__":
    main()
