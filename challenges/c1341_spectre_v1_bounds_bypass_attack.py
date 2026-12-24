"""C1341: Spectre-v1 bounds-bypass speculative cache side-channel attack.

Models a speculative out-of-bounds read followed by a cache-line probe
(Flush+Reload timing) that recovers a secret byte despite an architectural
bounds check, and contrasts with index masking.

Primitive : spectre v1 bounds bypass attack
Technique : C1341: Spectre-v1 bounds-bypass speculative cache side-channel attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1341_spectre_v1_bounds_bypass_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


import hashlib

KIND = "attack"


def speculative_gadget(public_arr: list[int], probe_cache: list[int], idx: int, spec_oob: bool) -> None:
    if idx < len(public_arr) or spec_oob:
        val = public_arr[idx]
        probe_cache[val * 64] = 1  # cache hit latency = 1 (vs 100)


def main() -> None:
    secret = ord("S")
    mem = [1, 2, 3, 4] + [secret]
    public_len = 4
    probe_cache = [100] * (256 * 64)

    # Speculative OOB read at idx=4 leaks secret into probe_cache
    speculative_gadget(mem, probe_cache, idx=4, spec_oob=True)
    recovered = next(b for b in range(256) if probe_cache[b * 64] < 10)
    assert recovered == secret

    # Masked index prevents OOB speculative leak
    safe_idx = 4 & (public_len - 1)
    safe_ctrl_leaked = mem[safe_idx] == secret
    assert not safe_ctrl_leaked
    assert hashlib.sha256(bytes([recovered])).digest() == hashlib.sha256(bytes([secret])).digest()


if __name__ == "__main__":
    main()
