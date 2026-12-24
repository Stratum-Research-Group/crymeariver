#!/usr/bin/env python3
"""
C499: Ed25519 Deterministic Signing & Domain-Separation Context Check.
Demonstrates RFC 8032 Ed25519 deterministic signing (identical signatures for
identical messages without nonce-reuse vulnerability) and cross-context
domain-separation rejection control.

Primitive : ed25519 context sep
Technique : C499: Ed25519 Deterministic Signing & Domain-Separation Context Check.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c499_ed25519_context_sep.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import ed25519


def main():
    t0 = time.perf_counter()
    priv = ed25519.Ed25519PrivateKey.generate()
    pub = priv.public_key()

    # Deterministic signing: two signatures of same message are bit-identical
    msg = b"ctx:prod|crymeariver-ed25519"
    sig1 = priv.sign(msg)
    sig2 = priv.sign(msg)
    assert sig1 == sig2 and len(sig1) == 64
    pub.verify(sig1, msg)

    # Negative control: cross-context message rejected
    ctx_ctrl = 0
    try:
        pub.verify(sig1, b"ctx:staging|crymeariver-ed25519")
        ctx_ctrl = 1
    except Exception:
        pass
    assert ctx_ctrl == 0

    ms = (time.perf_counter() - t0) * 1000
    print(f"C499 Ed25519 Deterministic + Context-Sep: det_match=1/1 PASS, cross_ctx_ctrl={ctx_ctrl}/1 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
