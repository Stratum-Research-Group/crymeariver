#!/usr/bin/env python3
"""
C1326: C2PA Cryptographic Media Provenance Stripping & Asset-Hash Rebinding
==========================================================================
Content Credentials (C2PA) bind a signed manifest to media bytes via a
cryptographic hard-binding hash (`c2pa.hash.data`). If a verifier checks only
the manifest signature without recomputing the SHA-256 hash over the actual
media payload, an attacker can transplant a genuine camera-signed manifest onto
a deepfake/edited image!
Fix: always recompute the asset hard-binding SHA-256 hash and verify it matches
the signed C2PA manifest assertion.

Primitive : provenance c2pa metadata stripping rebinding
Technique : C1326: C2PA Cryptographic Media Provenance Stripping & Asset-Hash Rebinding
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1326_provenance_c2pa_metadata_stripping_rebinding.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def verify_c2pa_vuln(manifest: dict, asset: bytes, cam_key: bytes) -> bool:
    # Bug: checks manifest signature only, ignores asset bytes!
    exp = hmac.new(cam_key, manifest["asset_hash"] + manifest["camera"].encode(), hashlib.sha256).digest()
    return hmac.compare_digest(exp, manifest["sig"])


def verify_c2pa_strict(manifest: dict, asset: bytes, cam_key: bytes) -> bool:
    if not verify_c2pa_vuln(manifest, asset, cam_key):
        return False
    actual_hash = hashlib.sha256(asset).digest()
    return hmac.compare_digest(actual_hash, manifest["asset_hash"])


def main():
    cam_key = b"leica-m11p-c2pa-hw-key-32bytes!!"
    real_photo = b"RAW_AUTHENTIC_PHOTO_BYTES_2026"
    deepfake_photo = b"MANIPULATED_DEEPFAKE_IMAGE_BYTES"

    h_real = hashlib.sha256(real_photo).digest()
    manifest = {
        "camera": "Camera-Pro-C2PA",
        "asset_hash": h_real,
        "sig": hmac.new(cam_key, h_real + b"Camera-Pro-C2PA", hashlib.sha256).digest(),
    }

    assert verify_c2pa_vuln(manifest, deepfake_photo, cam_key)  # Transplanted manifest accepted!
    assert not verify_c2pa_strict(manifest, deepfake_photo, cam_key)  # Hard-binding hash rejects!
    assert verify_c2pa_strict(manifest, real_photo, cam_key)

    print(
        "c1326_provenance_c2pa_metadata_stripping_rebinding: transplanted C2PA manifest bypassed "
        "sig-only verifier; hard-binding SHA-256 asset check rejects PASS"
    )
    return {"challenge": "C1016", "status": "PASS"}


if __name__ == "__main__":
    main()
