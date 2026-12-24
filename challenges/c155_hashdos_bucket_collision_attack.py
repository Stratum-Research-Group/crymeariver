"""C155: HashDoS bucket collision attack vs keyed HMAC-SHA256 hashing.

Demonstrates that an unkeyed hash (sum(bytes) % 16) allows crafting colliding
keys all landing in bucket 0, whereas keyed HMAC-SHA256(seed, k) % 16
distributes them across buckets.

Primitive : hashdos bucket collision attack
Technique : C155: HashDoS bucket collision attack vs keyed HMAC-SHA256 hashing.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c155_hashdos_bucket_collision_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    # Unkeyed collisions: multiples of 16 bytes of 0x01 all sum to 0 mod 16
    colliding_keys = [bytes([16] * (i + 1)) for i in range(8)]
    unkeyed_buckets = {sum(k) % 16 for k in colliding_keys}
    assert len(unkeyed_buckets) == 1

    seed = hashlib.sha256(b"hashdos-siphash-seed").digest()
    guarded_buckets = {
        int.from_bytes(hmac.new(seed, k, hashlib.sha256).digest()[:4], "big") % 16
        for k in colliding_keys
    }
    guarded_all_collided = len(guarded_buckets) == 1
    assert not guarded_all_collided


if __name__ == "__main__":
    main()
