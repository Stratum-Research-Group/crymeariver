#!/usr/bin/env python3
"""
C1309: JWT `kid` Header Path-Traversal / SQLi Key Confusion
==========================================================
Passing an unsanitized JWT `kid` header (`../../dev/null` or SQLi `' UNION SELECT 'secret'--`)
forces HMAC verification with an attacker-controlled key, forging admin tokens.
Fix: strict allowlist lookup of `kid` in an in-memory key registry.

Primitive : jwt kid sql injection key confusion
Technique : C1309: JWT `kid` Header Path-Traversal / SQLi Key Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1309_jwt_kid_sql_injection_key_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import base64
import hashlib
import hmac
import json


def _b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64u_dec(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def sign_jwt(header: dict, payload: dict, key: bytes) -> str:
    signing_input = f"{_b64u(json.dumps(header).encode())}.{_b64u(json.dumps(payload).encode())}"
    sig = hmac.new(key, signing_input.encode(), hashlib.sha256).digest()
    return f"{signing_input}.{_b64u(sig)}"


def verify_vuln(token: str, fs: dict[str, bytes]) -> dict | None:
    h_b64, p_b64, s_b64 = token.split(".")
    hdr = json.loads(_b64u_dec(h_b64))
    key = fs.get(hdr["kid"], b"")
    expected = hmac.new(key, f"{h_b64}.{p_b64}".encode(), hashlib.sha256).digest()
    if hmac.compare_digest(expected, _b64u_dec(s_b64)):
        return json.loads(_b64u_dec(p_b64))
    return None


def verify_fixed(token: str, allowlist: dict[str, bytes]) -> dict | None:
    h_b64, p_b64, s_b64 = token.split(".")
    hdr = json.loads(_b64u_dec(h_b64))
    kid = hdr.get("kid")
    if not isinstance(kid, str) or kid not in allowlist:
        return None
    expected = hmac.new(allowlist[kid], f"{h_b64}.{p_b64}".encode(), hashlib.sha256).digest()
    if hmac.compare_digest(expected, _b64u_dec(s_b64)):
        return json.loads(_b64u_dec(p_b64))
    return None


def main():
    allowlist = {"k1": b"super-secret-prod-hmac-key-32bytes"}
    virtual_fs = {"k1": allowlist["k1"], "../../dev/null": b""}

    forged = sign_jwt({"alg": "HS256", "kid": "../../dev/null"}, {"sub": "root", "role": "admin"}, b"")
    vuln_claims = verify_vuln(forged, virtual_fs)
    fixed_claims = verify_fixed(forged, allowlist)
    assert vuln_claims is not None and vuln_claims["role"] == "admin"
    assert fixed_claims is None

    legit = sign_jwt({"alg": "HS256", "kid": "k1"}, {"sub": "alice", "role": "user"}, allowlist["k1"])
    assert verify_fixed(legit, allowlist) == {"sub": "alice", "role": "user"}

    print("c1309_jwt_kid_sql_injection_key_confusion: forged HS256 admin JWT via ../../dev/null kid; allowlist rejects PASS")
    return {"challenge": "C999", "vuln_forged": True, "fixed_rejected": True, "status": "PASS"}


if __name__ == "__main__":
    main()
