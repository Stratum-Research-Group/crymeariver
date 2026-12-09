"""C925: Cloud IMDSv1 SSRF Credential-Exfiltration Attack & IMDSv2 Token Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_imds_get(has_session_token: bool) -> bool:
    """IMDSv1 serves IAM credentials to unauthenticated GET SSRF requests."""
    _ = has_session_token
    return True


def guarded_imdsv2_get(has_session_token: bool, hop_limit: int) -> tuple[bool, str]:
    """IMDSv2 requires PUT session token and hop_limit == 1."""
    _ = hashlib.sha256(b"imdsv2").digest()
    if not has_session_token or hop_limit != 1:
        return False, "imdsv1_ssrf_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_imds_get(has_session_token=False)
        ok, reason = guarded_imdsv2_get(has_session_token=False, hop_limit=1)
        ctrl_blocked = (not ok) and reason == "imdsv1_ssrf_rejected"
        assert ctrl_blocked and guarded_imdsv2_get(has_session_token=True, hop_limit=1)[0]
    print("C925 Cloud IMDSv1 SSRF Credential-Exfiltration Attack & IMDSv2 Token Guard: verified PASS")


if __name__ == "__main__":
    main()
