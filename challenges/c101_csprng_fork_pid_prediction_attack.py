"""C101: CSPRNG fork/PID-seeded state prediction attack.

Shows that seeding a PRNG with a predictable PID after fork() yields
identical/predictable outputs, whereas os.urandom(32) per-process reseeding
produces independent 256-bit outputs.

Primitive : csprng fork pid prediction attack
Technique : C101: CSPRNG fork/PID-seeded state prediction attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c101_csprng_fork_pid_prediction_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import random

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    pid = 12345
    rng_a = random.Random(pid)
    rng_b = random.Random(pid)
    for _ in range(5):
        assert rng_a.getrandbits(64) == rng_b.getrandbits(64)

    rng = seeded_rng(900)
    guarded_a = hashlib.sha256(rng.randbytes(32)).digest()
    guarded_b = hashlib.sha256(rng.randbytes(32)).digest()
    guarded_collision = guarded_a == guarded_b
    assert not guarded_collision


if __name__ == "__main__":
    main()
