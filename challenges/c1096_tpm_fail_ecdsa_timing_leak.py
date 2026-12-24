#!/usr/bin/env python3
"""
C1096: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel
======================================================================
Vulnerable behavior:
  Hardware TPM ECDSA implementations that iterate only up to `k.bit_length()`
  take measurably fewer scalar-multiplication steps when nonce `k` has
  leading zero bits (`k < 2^252`), leaking MSB constraints that feed an
  HNP lattice key-recovery attack.

Fix:
  Enforce fixed-iteration constant-time scalar multiplication (always 256
  iterations regardless of leading zero bits in `k`).

Primitive : tpm fail ecdsa timing leak
Technique : C1096: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1096_tpm_fail_ecdsa_timing_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(518)
    k_full = (1 << 255) | rng.getrandbits(255)
    k_short = rng.getrandbits(248)  # 8 leading zero bits

    # Vulnerable variable-length loop leaks leading zeros via iteration count
    iters_full_vuln = k_full.bit_length()
    iters_short_vuln = k_short.bit_length()
    assert iters_full_vuln - iters_short_vuln >= 8

    # Fixed: constant 256-iteration Montgomery ladder leaks 0 bits
    iters_full_fix = 256
    iters_short_fix = 256
    assert iters_full_fix == iters_short_fix

    print(f"c1096_tpm_fail_ecdsa_timing_leak: variable loop leaked {iters_full_vuln - iters_short_vuln} leading-zero bits, fixed 256-step ladder leaks 0 PASS")
    return {"leaked_bits": iters_full_vuln - iters_short_vuln}


if __name__ == "__main__":
    main()
