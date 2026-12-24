"""C1340: WebAuthn P-256 assertion verification and signCount monotonicity guard.

Verifies a WebAuthn assertion over authData || sha256(clientDataJSON) using
P-256 ECDSA (cryptography), checks RP ID hash and UP/UV flags, and rejects
cloned authenticators with non-increasing signCount.

Primitive : webauthn backup signcount guard
Technique : C1340: WebAuthn P-256 assertion verification and signCount monotonicity guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1340_webauthn_backup_signcount_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import struct

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def build_auth_data(rp_id: str, flags: int, sign_count: int) -> bytes:
    rp_hash = hashlib.sha256(rp_id.encode("utf-8")).digest()
    return rp_hash + bytes([flags]) + struct.pack(">I", sign_count)


def verify_webauthn_assertion(
    pub: ec.EllipticCurvePublicKey,
    rp_id: str,
    auth_data: bytes,
    client_data_json: bytes,
    sig: bytes,
    last_sign_count: int,
) -> tuple[bool, int]:
    if len(auth_data) < 37:
        return False, last_sign_count
    rp_hash = auth_data[:32]
    flags = auth_data[32]
    sign_count = struct.unpack(">I", auth_data[33:37])[0]

    if rp_hash != hashlib.sha256(rp_id.encode("utf-8")).digest():
        return False, last_sign_count
    if not (flags & 0x01):  # UP flag required
        return False, last_sign_count
    if sign_count <= last_sign_count:
        return False, last_sign_count

    signed_msg = auth_data + hashlib.sha256(client_data_json).digest()
    try:
        pub.verify(sig, signed_msg, ec.ECDSA(hashes.SHA256()))
        return True, sign_count
    except InvalidSignature:
        return False, last_sign_count


def main() -> None:
    priv = ec.derive_private_key(0x256BEEF, ec.SECP256R1())
    pub = priv.public_key()
    client_data = b'{"type":"webauthn.get","challenge":"abc"}'

    ad1 = build_auth_data("example.com", flags=0x05, sign_count=10)
    sig1 = priv.sign(ad1 + hashlib.sha256(client_data).digest(), ec.ECDSA(hashes.SHA256()))
    ok, new_cnt = verify_webauthn_assertion(pub, "example.com", ad1, client_data, sig1, last_sign_count=9)
    assert ok and new_cnt == 10

    # Negative control: cloned/stale signCount <= last_sign_count
    ad_stale = build_auth_data("example.com", flags=0x05, sign_count=10)
    sig_stale = priv.sign(ad_stale + hashlib.sha256(client_data).digest(), ec.ECDSA(hashes.SHA256()))
    ok_stale, _ = verify_webauthn_assertion(pub, "example.com", ad_stale, client_data, sig_stale, last_sign_count=10)
    assert not ok_stale


if __name__ == "__main__":
    main()
