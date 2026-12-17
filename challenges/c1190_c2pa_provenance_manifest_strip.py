#!/usr/bin/env python3
"""C1190 [MODEL]: C2PA Content-Credentials Manifest Stripping & Hard-Binding Check."""

KIND = "model"

import hashlib


def verify_c2pa_hard_binding(asset_bytes: bytes, manifest: dict | None) -> bool:
    if manifest is None:
        return False
    return manifest.get("asset_sha256") == hashlib.sha256(asset_bytes).hexdigest()


def main():
    asset = b"authentic-media-frame"
    manifest = {"asset_sha256": hashlib.sha256(asset).hexdigest()}
    assert verify_c2pa_hard_binding(asset, manifest)
    assert not verify_c2pa_hard_binding(asset, None)
    assert not verify_c2pa_hard_binding(b"tampered-media-frame", manifest)
    print("C1190 C2PA Hard-Binding: stripped manifest & tampered asset rejected PASS")


if __name__ == "__main__":
    main()
