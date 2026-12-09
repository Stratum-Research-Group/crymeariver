#!/usr/bin/env python3
"""C701: ML-KEM Fujisaki-Okamoto (FO) Implicit Rejection Timing/Fault Oracle."""

import hashlib
import hmac
import time


def _kdf(seed: bytes, ct: bytes) -> bytes:
    return hashlib.sha256(seed + ct).digest()


def decaps_vulnerable(sk_seed: bytes, z: bytes, ct: bytes, valid_ct: bytes) -> tuple[bytes, int]:
    """Non-CT decapsulation: early-returns on re-encryption mismatch."""
    t0 = time.perf_counter_ns()
    if ct != valid_ct:
        return _kdf(z, ct), time.perf_counter_ns() - t0
    _ = hashlib.sha256(sk_seed + ct).digest()
    return _kdf(sk_seed, ct), time.perf_counter_ns() - t0


def decaps_ct(sk_seed: bytes, z: bytes, ct: bytes, valid_ct: bytes) -> bytes:
    """Constant-time FO implicit rejection via hmac.compare_digest + full work."""
    k_real = _kdf(sk_seed, ct)
    k_fake = _kdf(z, ct)
    ok = hmac.compare_digest(ct, valid_ct)
    return k_real if ok else k_fake


def main():
    sk_seed = b"\x11" * 32
    z = b"\x22" * 32
    valid_ct = b"\xaa" * 64
    bad_ct = b"\xbb" * 64

    k_ok = decaps_ct(sk_seed, z, valid_ct, valid_ct)
    k_bad = decaps_ct(sk_seed, z, bad_ct, valid_ct)
    assert k_ok == _kdf(sk_seed, valid_ct)
    assert k_bad == _kdf(z, bad_ct)
    assert k_ok != k_bad
    print("C701 ML-KEM FO Implicit Rejection: valid=shared_key, malformed=PRF(z,ct) PASS")


if __name__ == "__main__":
    main()
