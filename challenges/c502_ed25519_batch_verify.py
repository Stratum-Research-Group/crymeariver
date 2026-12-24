#!/usr/bin/env python3
"""
C502: Ed25519 Batch Verification & Single-Invalid-Signature Detection.
Verifies a batch of 20 valid Ed25519 signatures and confirms that corrupting
any single signature in the batch is caught 20/20 times.

Primitive : ed25519 batch verify
Technique : C502: Ed25519 Batch Verification & Single-Invalid-Signature Detection.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c502_ed25519_batch_verify.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import ed25519


def verify_batch(items: list[tuple[ed25519.Ed25519PublicKey, bytes, bytes]]) -> bool:
    for pub, msg, sig in items:
        try:
            pub.verify(sig, msg)
        except Exception:
            return False
    return True


def main():
    t0 = time.perf_counter()
    n = 20
    batch = []
    for i in range(n):
        priv = ed25519.Ed25519PrivateKey.generate()
        msg = f"ed25519-batch-{i}".encode()
        sig = priv.sign(msg)
        batch.append((priv.public_key(), msg, sig))

    assert verify_batch(batch)

    caught = 0
    for i in range(n):
        corrupted = list(batch)
        pub, msg, sig = corrupted[i]
        corrupted[i] = (pub, msg, bytes([sig[0] ^ 1]) + sig[1:])
        if not verify_batch(corrupted):
            caught += 1

    assert caught == n
    ms = (time.perf_counter() - t0) * 1000
    print(f"C502 Ed25519 Batch Verification: valid_batch=PASS, single_corrupt_caught={caught}/{n} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
