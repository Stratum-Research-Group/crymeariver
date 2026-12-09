"""C949: C2PA Content-Credentials Hard-Binding Hash Mismatch Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_c2pa_verify(manifest_sig_ok: bool) -> bool:
    """Naive verifier checks manifest signature but ignores c2pa.hash.data over asset."""
    return manifest_sig_ok


def guarded_c2pa_verify(
    manifest_sig_ok: bool, asset_bytes: bytes, expected_hash_hex: str
) -> tuple[bool, str]:
    """Hardened C2PA verifier enforces SHA-256 hard-binding over asset bytes."""
    if not manifest_sig_ok or hashlib.sha256(asset_bytes).hexdigest() != expected_hash_hex:
        return False, "c2pa_hard_binding_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        orig = f"orig-pixels-{trial}".encode()
        swapped = f"swapped-pixels-{trial}".encode()
        expected = hashlib.sha256(orig).hexdigest()
        assert vulnerable_c2pa_verify(True)
        ok, reason = guarded_c2pa_verify(True, swapped, expected)
        ctrl_blocked = (not ok) and reason == "c2pa_hard_binding_mismatch"
        assert ctrl_blocked
    print("C949 C2PA Content-Credentials Hard-Binding Hash Mismatch Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
