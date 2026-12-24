#!/usr/bin/env python3
"""
C40: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle (CPNI-2008)
===============================================================================
Vulnerable behavior:
  In legacy SSH-CBC (Encrypt-and-MAC), the 4-byte packet length is
  encrypted in CBC mode without authenticating the length field first.
  Feeding a target ciphertext block `C_i` as the first block causes the
  server to decrypt `P_i ^ IV_prev` as a 32-bit length and immediately
  disconnect if the length exceeds `MAX_PKT_LEN`, leaking 32 bits of
  plaintext!

Fix:
  Use Encrypt-then-MAC (`etm@openssh.com`) or AEAD (`aes256-gcm@openssh.com`,
  `chacha20-poly1305@openssh.com`) which authenticates the packet length
  before decryption.

Primitive : ssh cbc plaintext recovery cpni 2008
Technique : C40: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle (CPNI-2008)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c40_ssh_cbc_plaintext_recovery_cpni_2008.py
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
    rng = seeded_rng(514)
    key = rng.randbytes(32)
    iv = rng.randbytes(16)
    # Model CBC decrypt of a single block: P_dec = raw_dec(C) ^ iv
    secret_pt = (512).to_bytes(4, "big") + rng.randbytes(12)
    raw_block = bytes(a ^ b for a, b in zip(secret_pt, iv))

    # Vulnerable SSH-CBC length oracle: checks decoded 32-bit length before MAC
    def ssh_cbc_length_oracle(prev_iv: bytes) -> bool:
        dec = bytes(a ^ b for a, b in zip(raw_block, prev_iv))
        pkt_len = int.from_bytes(dec[:4], "big")
        return pkt_len <= 35000  # True => server waits for more bytes; False => immediate disconnect!

    assert ssh_cbc_length_oracle(iv) is True
    # Flip MSB of iv[0] -> pkt_len jumps by 2^31 -> immediate disconnect leaks bit 31!
    bad_iv = bytes([iv[0] ^ 0x80]) + iv[1:]
    assert ssh_cbc_length_oracle(bad_iv) is False

    # Fix: AEAD authenticates (iv, raw_block) BEFORE interpreting length
    tag = hmac.new(key, iv + raw_block, hashlib.sha256).digest()
    assert not hmac.compare_digest(hmac.new(key, bad_iv + raw_block, hashlib.sha256).digest(), tag)

    print("c40_ssh_cbc_plaintext_recovery_cpni_2008: SSH-CBC length oracle leaked MSB via disconnect distinguisher, AEAD/EtM fix rejects PASS")
    return {"oracle_leaked": True, "aead_blocked": True}


if __name__ == "__main__":
    main()
