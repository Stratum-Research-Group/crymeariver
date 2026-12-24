#!/usr/bin/env python3
"""
C1328 [MODEL]: OAuth2 DPoP (RFC 9449) Sender-Constrained Proof Verification & Binding.
Parses and cryptographically verifies the official RFC 9449 Section 4.1 Figure 2
DPoP ES256 proof JWT against its embedded P-256 JWK, checks the RFC 9449 Section 6.1
RFC 7638 SHA-256 JWK Thumbprint (jkt = 0ZcOCORZNYy-DWpqq30jZyJGHTN0d2HglBV3uiguA4I),
and enforces htm, htu, jkt, and single-use jti replay guards.

Primitive : oauth2 dpop token binding
Technique : C1328 [MODEL]: OAuth2 DPoP (RFC 9449) Sender-Constrained Proof Verification & Binding.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1328_oauth2_dpop_token_binding.py
Control   : see negative-control assertion in main()
"""

import base64
import hashlib
import json
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils

KIND = "model"
SCALE = "library"

# Official RFC 9449 Section 4.1 Figure 2 DPoP Proof JWT & Section 6.1 JWK Thumbprint
RFC9449_FIG2_DPOP_JWT = (
    "eyJ0eXAiOiJkcG9wK2p3dCIsImFsZyI6IkVTMjU2IiwiandrIjp7Imt0eSI6Ik"
    "VDIiwieCI6Imw4dEZyaHgtMzR0VjNoUklDUkRZOXpDa0RscEJoRjQyVVFVZldWQVdCR"
    "nMiLCJ5IjoiOVZFNGpmX09rX282NHpiVFRsY3VOSmFqSG10NnY5VERWclUwQ2R2R1JE"
    "QSIsImNydiI6IlAtMjU2In19."
    "eyJqdGkiOiItQndDM0VTYzZhY2MybFRjIiwiaHRtIjoiUE9TVCIsImh0dSI6Imh0dHBz"
    "Oi8vc2VydmVyLmV4YW1wbGUuY29tL3Rva2VuIiwiaWF0IjoxNTYyMjYyNjE2fQ."
    "2-GxA6T8lP4vfrg8v-FdWP0A0zdrj8igiMLvqRMUvwnQg4PtFLbdLXiOSsX0x7NVY-FN"
    "yJK70nfbV37xRZT3Lg"
)
RFC9449_SEC61_JKT = "0ZcOCORZNYy-DWpqq30jZyJGHTN0d2HglBV3uiguA4I"


def _b64u_decode(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * ((4 - len(s) % 4) % 4))


def jwk_thumbprint_rfc7638(jwk: dict[str, str]) -> str:
    canonical = json.dumps(
        {"crv": jwk["crv"], "kty": jwk["kty"], "x": jwk["x"], "y": jwk["y"]},
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    return base64.urlsafe_b64encode(hashlib.sha256(canonical).digest()).rstrip(b"=").decode("ascii")


def verify_dpop_jwt(
    token: str,
    expected_htm: str,
    expected_htu: str,
    expected_jkt: str,
    seen_jtis: set[str],
) -> bool:
    parts = token.split(".")
    if len(parts) != 3:
        return False
    h_b64, p_b64, s_b64 = parts
    hdr = json.loads(_b64u_decode(h_b64))
    pay = json.loads(_b64u_decode(p_b64))
    sig = _b64u_decode(s_b64)
    if hdr.get("typ") != "dpop+jwt" or hdr.get("alg") != "ES256" or len(sig) != 64:
        return False
    jwk = hdr.get("jwk", {})
    if "d" in jwk or jwk.get("kty") != "EC" or jwk.get("crv") != "P-256":
        return False
    if jwk_thumbprint_rfc7638(jwk) != expected_jkt:
        return False
    if pay.get("htm") != expected_htm or pay.get("htu") != expected_htu:
        return False
    jti = pay.get("jti")
    if not isinstance(jti, str) or jti in seen_jtis:
        return False

    x = int.from_bytes(_b64u_decode(jwk["x"]), "big")
    y = int.from_bytes(_b64u_decode(jwk["y"]), "big")
    pub = ec.EllipticCurvePublicNumbers(x, y, ec.SECP256R1()).public_key()
    der_sig = utils.encode_dss_signature(
        int.from_bytes(sig[:32], "big"),
        int.from_bytes(sig[32:], "big"),
    )
    try:
        pub.verify(der_sig, f"{h_b64}.{p_b64}".encode("ascii"), ec.ECDSA(hashes.SHA256()))
    except InvalidSignature:
        return False
    seen_jtis.add(jti)
    return True


def main() -> None:
    seen: set[str] = set()
    htu = "https://server.example.com/token"
    assert verify_dpop_jwt(RFC9449_FIG2_DPOP_JWT, "POST", htu, RFC9449_SEC61_JKT, seen)
    # Replay of same jti rejected
    assert not verify_dpop_jwt(RFC9449_FIG2_DPOP_JWT, "POST", htu, RFC9449_SEC61_JKT, seen)
    # Method, URI, JKT mismatch, and tampered signature rejected
    assert not verify_dpop_jwt(RFC9449_FIG2_DPOP_JWT, "GET", htu, RFC9449_SEC61_JKT, set())
    assert not verify_dpop_jwt(RFC9449_FIG2_DPOP_JWT, "POST", htu + "/admin", RFC9449_SEC61_JKT, set())
    assert not verify_dpop_jwt(RFC9449_FIG2_DPOP_JWT, "POST", htu, "wrong-jkt", set())
    tampered = RFC9449_FIG2_DPOP_JWT[:-2] + ("AA" if not RFC9449_FIG2_DPOP_JWT.endswith("AA") else "BB")
    assert not verify_dpop_jwt(tampered, "POST", htu, RFC9449_SEC61_JKT, set())
    print("C1328 OAuth2 DPoP (RFC 9449 Fig.2 ES256 + Sec.6.1 jkt): verified & replay/binding guards PASS")


if __name__ == "__main__":
    main()
