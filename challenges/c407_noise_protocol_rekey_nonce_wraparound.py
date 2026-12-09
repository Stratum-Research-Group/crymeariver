#!/usr/bin/env python3
"""
C407: Noise Protocol Nonce-Counter Wraparound Keystream Reuse
=============================================================
Vulnerable behavior:
  A Noise `CipherState` encrypts transport messages with `(k, n)` and
  increments `n` after each message. If an implementation wraps `n`
  modulo `2^16` (or `2^64`) instead of enforcing the Noise spec's strict
  nonce ceiling and invoking `Rekey()`, two messages encrypt under the
  exact same `(k, n)` keystream, leaking `P1 ^ P2` directly.

Fix:
  Enforce a strict nonce ceiling (`n < MAX_NONCE`) and perform a one-way
  `Rekey(k)` ratchet before nonce exhaustion so no `(k, n)` pair is ever
  reused.
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def keystream(key: bytes, nonce: int, length: int) -> bytes:
    out = b""
    blk = 0
    while len(out) < length:
        out += hashlib.sha256(key + nonce.to_bytes(8, "big") + blk.to_bytes(4, "big")).digest()
        blk += 1
    return out[:length]


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


class VulnerableCipherState:
    def __init__(self, key: bytes, wrap_mod: int = 16):
        self.key = key
        self.n = 0
        self.wrap_mod = wrap_mod

    def encrypt(self, pt: bytes) -> bytes:
        ks = keystream(self.key, self.n, len(pt))
        self.n = (self.n + 1) % self.wrap_mod  # Bug: silent wraparound!
        return xor_bytes(pt, ks)


class FixedCipherState:
    def __init__(self, key: bytes, rekey_limit: int = 16):
        self.key = key
        self.n = 0
        self.rekey_limit = rekey_limit

    def rekey(self) -> None:
        self.key = hashlib.sha256(b"NOISE-REKEY|" + self.key).digest()
        self.n = 0

    def encrypt(self, pt: bytes) -> bytes:
        if self.n >= self.rekey_limit:
            self.rekey()
        ks = keystream(self.key, self.n, len(pt))
        self.n += 1
        return xor_bytes(pt, ks)


def main():
    rng = seeded_rng(407)
    key = rng.randbytes(32)
    p_secret = b"SECRET_TRANSFER_AUTH_TOKEN_99881"
    p_known = b"HEARTBEAT_PING_STATUS_OK_0000001"
    assert len(p_secret) == len(p_known)

    # Vulnerable: wraparound after 16 messages reuses nonce 0 with the same key
    v_state = VulnerableCipherState(key, wrap_mod=16)
    c0 = v_state.encrypt(p_secret)
    for _ in range(15):
        v_state.encrypt(b"dummy")
    c16 = v_state.encrypt(p_known)

    # Attack: recover p_secret from c0 ^ c16 ^ p_known
    recovered = xor_bytes(xor_bytes(c0, c16), p_known)
    assert recovered == p_secret

    # Fix: automatic Rekey() before wraparound produces independent keystreams
    f_state = FixedCipherState(key, rekey_limit=16)
    fc0 = f_state.encrypt(p_secret)
    for _ in range(15):
        f_state.encrypt(b"dummy")
    fc16 = f_state.encrypt(p_known)
    assert xor_bytes(xor_bytes(fc0, fc16), p_known) != p_secret

    print("c407_noise_protocol_rekey_nonce_wraparound: nonce wraparound leaked full plaintext, automatic Rekey() ratchet fix prevents reuse PASS")
    return {"vuln_recovered": True, "rekey_protected": True}


if __name__ == "__main__":
    main()
