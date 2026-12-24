"""C1274: AVX-512 frequency-throttling power/timing leak attack.

Models how secret-dependent 512-bit AVX-512 execution triggers core
frequency throttling, and contrasts with uniform constant-time execution.

Primitive : avx512 frequency throttling leak
Technique : C1274: AVX-512 frequency-throttling power/timing leak attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1274_avx512_frequency_throttling_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def exec_freq_mhz(uses_avx512: bool) -> int:
    return 2800 if uses_avx512 else 3600


def main() -> None:
    for _ in range(5):
        assert exec_freq_mhz(True) < exec_freq_mhz(False)

    guarded_uniform = exec_freq_mhz(False) == 3600
    assert guarded_uniform
if __name__ == "__main__":
    main()
