"""C520: CKKS approximate decryption key-recovery (Li-Micciancio) attack.

Demonstrates how exposing exact decrypted m + e = c0 + c1*s mod Q leaks the
secret s = (y - c0) * c1^-1 mod Q, whereas adding post-decryption flooding
noise masks e and prevents exact key recovery.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

Q = 65537


def main() -> None:
    s = 1337
    c1 = 42
    m_plus_e = 500
    c0 = (m_plus_e - c1 * s) % Q

    for _ in range(5):
        recovered_s = ((m_plus_e - c0) * pow(c1, Q - 2, Q)) % Q
        assert recovered_s == s

    # Post-decryption flooding noise masks exact m + e
    flooded = (m_plus_e + 12345) % Q
    guarded_s = ((flooded - c0) * pow(c1, Q - 2, Q)) % Q
    guarded_leaked = guarded_s == s
    assert not guarded_leaked
    assert hashlib.sha256(str(guarded_s).encode()).digest() != hashlib.sha256(str(s).encode()).digest()


if __name__ == "__main__":
    main()
