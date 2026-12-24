#!/usr/bin/env python3
"""
C1307: NTLM Relay Without TLS Channel-Binding Token (CBT) / MIC
==============================================================
Vulnerable behavior:
  In Net-NTLMv2 authentication over TLS (e.g., LDAPS / HTTPS), if the
  server omits Extended Protection for Authentication (EPA) — i.e., does
  not verify the TLS Channel Binding Token `CBT = SHA256(server_tls_cert)`
  inside the signed NTLMv2 `AV_PAIRS` — an active MitM relays the victim's
  NTLMv2 response from the attacker's TLS session to the target server's
  TLS session and authenticates as the victim.

Fix:
  Bind `CBT = SHA256(tls_server_cert)` into the NTLMv2 HMAC response and
  reject any authentication whose `CBT` does not match the server's own
  TLS certificate hash.

Primitive : ntlm relay missing mic channel binding
Technique : C1307: NTLM Relay Without TLS Channel-Binding Token (CBT) / MIC
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1307_ntlm_relay_missing_mic_channel_binding.py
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


def ntlmv2_resp(nt_hash: bytes, challenge: bytes, cbt: bytes | None) -> bytes:
    body = challenge + (cbt if cbt is not None else b"")
    return hmac.new(nt_hash, b"NTLMv2|" + body, hashlib.sha256).digest()


def main():
    rng = seeded_rng(466)
    nt_hash = rng.randbytes(16)
    server_challenge = rng.randbytes(8)

    cert_mitm = b"CN=evil-proxy.example"
    cert_target = b"CN=dc01.corp.internal"
    cbt_mitm = hashlib.sha256(cert_mitm).digest()
    cbt_target = hashlib.sha256(cert_target).digest()

    # Vulnerable: no CBT bound -> victim's response to MitM relays directly to target!
    victim_resp_vuln = ntlmv2_resp(nt_hash, server_challenge, cbt=None)
    expected_target_vuln = ntlmv2_resp(nt_hash, server_challenge, cbt=None)
    assert hmac.compare_digest(victim_resp_vuln, expected_target_vuln)

    # Fixed: EPA / CBT binds outer TLS server cert -> relayed response fails on target!
    victim_resp_epa = ntlmv2_resp(nt_hash, server_challenge, cbt=cbt_mitm)
    expected_target_epa = ntlmv2_resp(nt_hash, server_challenge, cbt=cbt_target)
    assert not hmac.compare_digest(victim_resp_epa, expected_target_epa)

    # Direct connection to target passes
    direct_resp = ntlmv2_resp(nt_hash, server_challenge, cbt=cbt_target)
    assert hmac.compare_digest(direct_resp, expected_target_epa)

    print("c1307_ntlm_relay_missing_mic_channel_binding: NTLMv2 without CBT relayed across TLS sessions, EPA channel-binding fix blocks PASS")
    return {"relayed_vuln": True, "cbt_blocked_fixed": True}


if __name__ == "__main__":
    main()
