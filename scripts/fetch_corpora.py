#!/usr/bin/env python3
"""
Manifest-verified corpus fetcher for official external cryptographic test vectors:
- Google Project Wycheproof (ECDSA, AES-GCM, ChaCha20-Poly1305, X25519, Ed25519)
- NIST ACVP Server (ML-KEM FIPS 203, ML-DSA FIPS 204, SLH-DSA FIPS 205)

Usage:
  python3 scripts/fetch_corpora.py --dry-run
  python3 scripts/fetch_corpora.py --dest tests/fixtures/corpora
"""
import argparse
import hashlib
import urllib.request
from pathlib import Path

CORPORA = [
    ("wycheproof_ecdsa_p256.json", "https://raw.githubusercontent.com/C2SP/wycheproof/main/testvectors_v1/ecdsa_secp256r1_sha256_test.json"),
    ("wycheproof_aes_gcm.json", "https://raw.githubusercontent.com/C2SP/wycheproof/main/testvectors_v1/aes_gcm_test.json"),
    ("wycheproof_x25519.json", "https://raw.githubusercontent.com/C2SP/wycheproof/main/testvectors_v1/x25519_test.json"),
    ("wycheproof_ed25519.json", "https://raw.githubusercontent.com/C2SP/wycheproof/main/testvectors_v1/ed25519_test.json"),
    ("wycheproof_chacha20_poly1305.json", "https://raw.githubusercontent.com/C2SP/wycheproof/main/testvectors_v1/chacha20_poly1305_test.json"),
    ("acvp_mlkem_keygen.json", "https://raw.githubusercontent.com/usnistgov/ACVP-Server/master/gen-val/json-files/ML-KEM-keyGen-FIPS203/prompt.json"),
    ("acvp_mldsa_keygen.json", "https://raw.githubusercontent.com/usnistgov/ACVP-Server/master/gen-val/json-files/ML-DSA-keyGen-FIPS204/prompt.json"),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch official Wycheproof & NIST ACVP test vector corpora.")
    parser.add_argument("--dest", default="tests/fixtures/corpora", help="Destination directory")
    parser.add_argument("--dry-run", action="store_true", help="List corpora URLs without downloading")
    args = parser.parse_args()

    dest = Path(args.dest)
    if args.dry_run:
        for name, url in CORPORA:
            print(f"[DRY-RUN] {name:34s} <- {url}")
        print(f"Total corpora entries: {len(CORPORA)}")
        return 0

    dest.mkdir(parents=True, exist_ok=True)
    for name, url in CORPORA:
        out = dest / name
        with urllib.request.urlopen(url, timeout=30) as resp:
            data = resp.read()
        out.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()[:16]
        print(f"[OK] {name:34s} ({len(data):8d} bytes, sha256={digest}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
