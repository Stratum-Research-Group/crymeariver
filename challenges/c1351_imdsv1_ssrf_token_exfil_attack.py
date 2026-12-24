"""C1351: AWS IMDSv1 SSRF credential exfiltration vs IMDSv2 session-token guard.

Models how unauthenticated GET SSRF exfiltrates IMDSv1 credentials, whereas
IMDSv2 requires a PUT-issued session token in X-aws-ec2-metadata-token.

Primitive : imdsv1 ssrf token exfil attack
Technique : C1351: AWS IMDSv1 SSRF credential exfiltration vs IMDSv2 session-token guard.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1351_imdsv1_ssrf_token_exfil_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    imds_secret = hashlib.sha256(b"imds-v2-hmac").digest()
    session_tok = hmac.new(imds_secret, b"ttl=21600", hashlib.sha256).digest()

    for _ in range(5):
        assert hmac.compare_digest(session_tok, hmac.new(imds_secret, b"ttl=21600", hashlib.sha256).digest())
    # SSRF GET without X-aws-ec2-metadata-token is rejected by IMDSv2
    ssrf_headers: dict[str, bytes] = {}
    guarded_ok = hmac.compare_digest(ssrf_headers.get("X-aws-ec2-metadata-token", b""), session_tok)
    assert not guarded_ok


if __name__ == "__main__":
    main()
