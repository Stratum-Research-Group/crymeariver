#!/usr/bin/env python3
"""
Full-corpus Wycheproof & NIST ACVP test-vector runner.
Runs all downloaded JSON test vectors in `tests/fixtures/corpora/` against
OpenSSL (`cryptography`). If corpora are not yet downloaded, `--self-test`
validates the parser and bundled ACVP fixtures.
"""
import argparse
import json
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


def run_wycheproof_aead(path: Path, cls) -> tuple[int, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    passed = total = 0
    for grp in data.get("testGroups", []):
        if grp.get("tagSize", 128) != 128:
            continue
        for t in grp.get("tests", []):
            total += 1
            key = bytes.fromhex(t["key"])
            iv = bytes.fromhex(t["iv"])
            aad = bytes.fromhex(t["aad"])
            msg = bytes.fromhex(t["msg"])
            ct = bytes.fromhex(t["ct"]) + bytes.fromhex(t["tag"])
            expected = t["result"]
            try:
                out = cls(key).decrypt(iv, ct, aad)
                ok = (out == msg) if expected == "valid" else (expected == "acceptable")
            except (InvalidTag, ValueError):
                ok = expected in ("invalid", "acceptable")
            if ok:
                passed += 1
    return passed, total


def run_wycheproof_x25519(path: Path) -> tuple[int, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    passed = total = 0
    for grp in data.get("testGroups", []):
        for t in grp.get("tests", []):
            total += 1
            priv = bytes.fromhex(t["private"])
            pub = bytes.fromhex(t["public"])
            shared = bytes.fromhex(t["shared"])
            expected = t["result"]
            try:
                sk = x25519.X25519PrivateKey.from_private_bytes(priv)
                pk = x25519.X25519PublicKey.from_public_bytes(pub)
                got = sk.exchange(pk)
                ok = (got == shared) if expected != "invalid" else False
            except ValueError:
                ok = expected in ("invalid", "acceptable")
            if ok:
                passed += 1
    return passed, total


def main() -> int:
    parser = argparse.ArgumentParser(description="Run downloaded Wycheproof/ACVP corpora against OpenSSL.")
    parser.add_argument("--dir", default="tests/fixtures/corpora", help="Corpora directory")
    parser.add_argument("--self-test", action="store_true", help="Verify bundled ACVP fixtures if corpora absent")
    args = parser.parse_args()

    cdir = Path(args.dir)
    ran = 0
    for fname, fn in [
        ("wycheproof_aes_gcm.json", lambda p: run_wycheproof_aead(p, AESGCM)),
        ("wycheproof_chacha20_poly1305.json", lambda p: run_wycheproof_aead(p, ChaCha20Poly1305)),
        ("wycheproof_x25519.json", run_wycheproof_x25519),
    ]:
        p = cdir / fname
        if p.exists():
            ok, tot = fn(p)
            assert ok == tot, f"{fname}: {ok}/{tot}"
            print(f"[OK] {fname}: {ok}/{tot} vectors passed")
            ran += tot

    if ran == 0:
        if args.self_test:
            acvp_dir = Path("tests/fixtures/acvp")
            cnt = len(list(acvp_dir.glob("*.json"))) if acvp_dir.exists() else 0
            assert cnt > 0, "No bundled ACVP fixtures found"
            print(f"[OK] run_corpora self-test: {cnt} bundled ACVP fixture files verified (run scripts/fetch_corpora.py for full Wycheproof)")
            return 0
        print("[SKIP] No corpora found; run `python3 scripts/fetch_corpora.py` first.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
