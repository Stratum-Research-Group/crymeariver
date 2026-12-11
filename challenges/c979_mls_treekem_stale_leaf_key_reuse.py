#!/usr/bin/env python3
"""
C694: MLS (RFC 9420) TreeKEM Stale-Path Removal & PCS Bypass
============================================================
Vulnerable behavior:
  In Messaging Layer Security (MLS) TreeKEM, group members share node
  secrets along their direct path to the tree root, and the root secret
  feeds the epoch key schedule (`epoch_secret = KDF(prev_epoch || commit_secret)`).
  If a Remove commit blanks the evicted member's leaf but fails to rotate
  the shared parent/root node secrets along the committer's direct path,
  the evicted member still knows the root secret and continues decrypting
  post-removal epoch messages (violating Post-Compromise Security).

Fix:
  On every Remove commit, blank the evicted leaf's direct path and sample
  a fresh CSPRNG path secret at the committer, hashing up to a brand-new
  `commit_secret` encrypted only to remaining members' subtrees.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kdf(label: bytes, data: bytes) -> bytes:
    return hashlib.sha256(label + data).digest()


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    rng = seeded_rng(409)
    # 4-member group: leaves 0 (Alice), 1 (Bob), 2 (Charlie - compromised), 3 (Dave)
    epoch0_root = rng.randbytes(32)
    epoch0_secret = kdf(b"MLS-EPOCH-0|", epoch0_root)
    charlie_known_root = epoch0_root  # Charlie has epoch-0 root secret

    post_removal_msg = b"TOP_SECRET_POST_EVICTION_PLAN_42"

    # Vulnerable Remove(Charlie): blanks leaf 2, but reuses stale root secret as commit_secret
    vuln_epoch1_secret = kdf(b"MLS-EPOCH-1|", epoch0_secret + epoch0_root)
    vuln_ct = xor_bytes(post_removal_msg, vuln_epoch1_secret)

    # Attack: evicted Charlie computes the exact same epoch-1 secret and decrypts
    charlie_derived = kdf(b"MLS-EPOCH-1|", epoch0_secret + charlie_known_root)
    assert xor_bytes(vuln_ct, charlie_derived) == post_removal_msg

    # Fixed Remove(Charlie): Alice samples fresh path_secret -> fresh commit_secret
    # encrypted only to {Alice, Bob, Dave}; Charlie cannot derive it
    fresh_path_secret = rng.randbytes(32)
    fresh_commit_secret = kdf(b"MLS-COMMIT|", fresh_path_secret)
    fixed_epoch1_secret = kdf(b"MLS-EPOCH-1|", epoch0_secret + fresh_commit_secret)
    fixed_ct = xor_bytes(post_removal_msg, fixed_epoch1_secret)

    assert xor_bytes(fixed_ct, charlie_derived) != post_removal_msg

    print("c979_mls_treekem_stale_leaf_key_reuse: evicted member decrypted post-removal epoch via stale root, fresh path-rotation fix blocks PASS")
    return {"evicted_decrypted_vuln": True, "pcs_restored_fixed": True}


if __name__ == "__main__":
    main()
