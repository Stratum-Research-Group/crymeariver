#!/usr/bin/env python3
"""
C1301: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) Offline Cracking
========================================================================
Vulnerable behavior:
  When a Kerberos principal has `DONT_REQUIRE_PREAUTH` enabled, the KDC
  responds to any unauthenticated `AS-REQ` with an `AS-REP` whose
  encrypted part is encrypted under the user's password-derived long-term
  key `K_u = KDF(password)`. An attacker captures `AS-REP` without any
  credentials and cracks `password` offline against a wordlist.

Fix:
  Enforce Kerberos pre-authentication (`PA-ENC-TIMESTAMP` / FAST) so the
  KDC rejects any `AS-REQ` that lacks a valid encrypted timestamp proof
  of `K_u`.

Primitive : kerberos asrep roasting preauth disabled
Technique : C1301: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) Offline Cracking
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1301_kerberos_asrep_roasting_preauth_disabled.py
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


def derive_user_key(pw: bytes, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", pw, salt, 1000, dklen=32)


def encrypt_asrep(key: bytes, payload: bytes) -> tuple[bytes, bytes]:
    ct = bytes(a ^ b for a, b in zip(payload, key))
    tag = hmac.new(key, b"KRB5-ASREP|" + payload, hashlib.sha256).digest()
    return ct, tag


def kdc_as_req_vulnerable(user_key: bytes, require_preauth: bool, pa_tag: bytes | None, ts: bytes):
    if require_preauth:
        expected_pa = hmac.new(user_key, b"PA-TS|" + ts, hashlib.sha256).digest()
        if pa_tag is None or not hmac.compare_digest(pa_tag, expected_pa):
            return None  # KDC_ERR_PREAUTH_REQUIRED
    return encrypt_asrep(user_key, b"SESSION_KEY_AND_NONCE_0000000001")


def main():
    salt = b"CORP.LOCALalice"
    wordlist = [b"Summer2026!", b"Welcome123", b"Winter2026!", b"Password1!"]
    true_pw = b"Winter2026!"
    user_key = derive_user_key(true_pw, salt)
    ts = b"2026-12-07T22:45:00Z"

    # Vulnerable: DONT_REQUIRE_PREAUTH returns AS-REP without PA-ENC-TIMESTAMP
    asrep = kdc_as_req_vulnerable(user_key, require_preauth=False, pa_tag=None, ts=ts)
    assert asrep is not None
    ct, tag = asrep

    # Attack: offline dictionary cracking of AS-REP
    cracked = None
    for cand in wordlist:
        k_cand = derive_user_key(cand, salt)
        pt_cand = bytes(a ^ b for a, b in zip(ct, k_cand))
        if hmac.compare_digest(hmac.new(k_cand, b"KRB5-ASREP|" + pt_cand, hashlib.sha256).digest(), tag):
            cracked = cand
            break
    assert cracked == true_pw

    # Fix: require_preauth=True rejects unauthenticated AS-REQ
    assert kdc_as_req_vulnerable(user_key, require_preauth=True, pa_tag=None, ts=ts) is None
    # Legitimate client with valid PA-ENC-TIMESTAMP succeeds
    valid_pa = hmac.new(user_key, b"PA-TS|" + ts, hashlib.sha256).digest()
    assert kdc_as_req_vulnerable(user_key, require_preauth=True, pa_tag=valid_pa, ts=ts) is not None

    print("c1301_kerberos_asrep_roasting_preauth_disabled: unauthenticated AS-REP cracked offline, PA-ENC-TIMESTAMP preauth fix blocks PASS")
    return {"asrep_cracked_vuln": True, "preauth_blocked": True}


if __name__ == "__main__":
    main()
