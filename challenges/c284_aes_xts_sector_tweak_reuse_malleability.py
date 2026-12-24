#!/usr/bin/env python3
"""
C284: Disk Encryption AES-XTS Snapshot-Diff Block-Splicing Malleability
=======================================================================
Vulnerable behavior:
  AES-XTS is unauthenticated: each 16-byte block within a sector is
  encrypted independently with tweak `E_K2(sector) * alpha^j`. An attacker
  with two disk snapshots of the same sector (before and after an update)
  can splice an old ciphertext block `C_old[j]` into the new sector
  ciphertext, silently rolling back individual fields without detection!

Fix:
  Layer dm-integrity / AEAD (per-sector MAC over `sector_id || ciphertext`)
  so any block splicing fails tag verification.

Primitive : aes xts sector tweak reuse malleability
Technique : C284: Disk Encryption AES-XTS Snapshot-Diff Block-Splicing Malleability
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c284_aes_xts_sector_tweak_reuse_malleability.py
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


def xts_block_enc(key: bytes, sector: int, blk_idx: int, pt: bytes) -> bytes:
    mask = hmac.new(key, f"XTS|{sector}|{blk_idx}".encode(), hashlib.sha256).digest()[:16]
    return bytes(a ^ b for a, b in zip(pt, mask))


def main():
    rng = seeded_rng(521)
    key = rng.randbytes(32)
    sector = 1042

    snap1_pt = [b"ROLE=ADMIN______", b"BALANCE=00001000"]
    snap2_pt = [b"ROLE=USER_______", b"BALANCE=00009000"]

    c1 = [xts_block_enc(key, sector, j, b) for j, b in enumerate(snap1_pt)]
    c2 = [xts_block_enc(key, sector, j, b) for j, b in enumerate(snap2_pt)]

    # Attack: splice block 0 from snap1 (ROLE=ADMIN) with block 1 from snap2 (BALANCE=9000)
    spliced_ct = [c1[0], c2[1]]
    spliced_pt = [xts_block_enc(key, sector, j, b) for j, b in enumerate(spliced_ct)]
    assert spliced_pt == [b"ROLE=ADMIN______", b"BALANCE=00009000"]

    # Fix: per-sector AEAD tag over sector || all blocks rejects spliced sector
    tag2 = hmac.new(key, f"TAG|{sector}|".encode() + b"".join(c2), hashlib.sha256).digest()
    tag_spliced = hmac.new(key, f"TAG|{sector}|".encode() + b"".join(spliced_ct), hashlib.sha256).digest()
    assert not hmac.compare_digest(tag2, tag_spliced)

    print("c284_aes_xts_sector_tweak_reuse_malleability: XTS snapshot splice forged ADMIN+9000 sector, per-sector AEAD tag fix rejects PASS")
    return {"spliced_vuln": True, "aead_rejected": True}


if __name__ == "__main__":
    main()
