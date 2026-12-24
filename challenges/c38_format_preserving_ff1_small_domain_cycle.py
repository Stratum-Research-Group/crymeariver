#!/usr/bin/env python3
"""
C38: Format-Preserving Encryption (FF1/Feistel) Small-Domain Codebook Attack
=============================================================================
Vulnerable behavior:
  Applying Format-Preserving Encryption (FPE) to a tiny domain (e.g.,
  4-digit PINs in `[0, 9999]`) with a static or empty tweak turns the
  cipher into a deterministic bijection over 10,000 values. An attacker
  with oracle access (or known-plaintext pairs) builds a full codebook
  and recovers every target PIN deterministically, while identical PINs
  across records leak equality.

Fix:
  Bind a unique per-record high-entropy tweak (e.g., 128-bit record ID +
  random salt) to every FPE invocation so identical PINs encrypt to
  independent ciphertexts and a codebook built on one tweak fails on all
  other records.

Primitive : format preserving ff1 small domain cycle
Technique : C38: Format-Preserving Encryption (FF1/Feistel) Small-Domain Codebook Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c38_format_preserving_ff1_small_domain_cycle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def feistel_fpe_encrypt(key: bytes, tweak: bytes, x: int, modulus: int = 10000, rounds: int = 8) -> int:
    # Balanced 2-digit + 2-digit Feistel FPE over Z_100 x Z_100
    a, b = divmod(x, 100)
    for r in range(rounds):
        prf = hmac.new(key, tweak + bytes([r, b]), hashlib.sha256).digest()
        f_val = int.from_bytes(prf[:4], "big") % 100
        a, b = b, (a + f_val) % 100
    return a * 100 + b


def main():
    rng = seeded_rng(404)
    key = rng.randbytes(32)
    static_tweak = b"STATIC-PIN-TWEAK"

    # Victim records
    victim_pins = [rng.randrange(10000) for _ in range(20)]
    vuln_cts = [feistel_fpe_encrypt(key, static_tweak, p) for p in victim_pins]

    # Attack: build complete 10,000-entry codebook under static tweak
    codebook = {feistel_fpe_encrypt(key, static_tweak, x): x for x in range(10000)}
    recovered = [codebook[c] for c in vuln_cts]
    assert recovered == victim_pins

    # Fix: unique per-record 16-byte tweak invalidates the codebook
    tweaks = [rng.randbytes(16) for _ in range(20)]
    fixed_cts = [feistel_fpe_encrypt(key, tw, p) for tw, p in zip(tweaks, victim_pins)]
    hits = sum(1 for c, p in zip(fixed_cts, victim_pins) if codebook.get(c) == p)
    assert hits <= 1, f"Per-record tweak should invalidate codebook, got {hits}/20"

    print(f"c38_format_preserving_ff1_small_domain_cycle: static_tweak_recovered={len(recovered)}/20, per_record_tweak_ctrl={hits}/20 PASS")
    return {"vuln_recovered": len(recovered), "fixed_hits": hits}


if __name__ == "__main__":
    main()
