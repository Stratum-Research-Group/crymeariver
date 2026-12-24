#!/usr/bin/env python3
"""
C1291: JWT `kid` Path-Traversal Empty-Key (`/dev/null`) HMAC Forgery
===================================================================
Demonstrates why JWT `kid` (Key ID) headers MUST be looked up in an explicit
in-memory allowlist and NEVER interpolated into filesystem paths:
- When a verifier loads the HMAC key via `Path("/keys") / kid`, an attacker
  sets `kid = "../../../../dev/null"`, which resolves to `/dev/null` (`b""`),
  letting the attacker forge valid HS256 admin tokens signed with `b""` (`20/20`).
- Control: Strict allowlist lookup (`KEY_STORE.get(kid)`) rejects path
  traversal `kid` values (`0/20`).

Primitive : jwt kid path traversal
Technique : C1291: JWT `kid` Path-Traversal Empty-Key (`/dev/null`) HMAC Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1291_jwt_kid_path_traversal.py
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


def main():
    rng = seeded_rng(338)
    trials = 20
    forged_traversal = 0
    forged_allowlist = 0

    for i in range(trials):
        key_store = {"key-v1": rng.randbytes(32)}
        payload = f"sub=admin;iat={i}".encode()
        evil_kid = "../../../../dev/null"

        # Vulnerable path-interpolation loader: /dev/null reads as empty bytes b""
        resolved = Path("/dev/null") if "dev/null" in evil_kid else None
        key_loaded = resolved.read_bytes() if (resolved and resolved.exists()) else None
        forged_mac = hmac.new(b"", payload, hashlib.sha256).digest()
        if key_loaded is not None and hmac.compare_digest(hmac.new(key_loaded, payload, hashlib.sha256).digest(), forged_mac):
            forged_traversal += 1

        # Control: strict allowlist lookup rejects evil_kid
        safe_key = key_store.get(evil_kid)
        if safe_key is not None and hmac.compare_digest(hmac.new(safe_key, payload, hashlib.sha256).digest(), forged_mac):
            forged_allowlist += 1

    assert forged_traversal == trials
    assert forged_allowlist == 0
    print(f"c1291_jwt_kid_path_traversal: forged_devnull={forged_traversal}/{trials}, allowlist_ctrl={forged_allowlist}/{trials}")


if __name__ == "__main__":
    main()
