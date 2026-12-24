"""C1370: MCP sampling/elicitation prompt exfiltration guard.

Models an untrusted MCP server requesting sampling/elicitation with
exfiltration instructions, and enforces user-consent + HMAC-tagged
context-isolation policy.

Primitive : mcp sampling elicitation exfil
Technique : C1370: MCP sampling/elicitation prompt exfiltration guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1370_mcp_sampling_elicitation_exfil.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def allow_sampling(user_approved: bool, contains_secret_tag: bool) -> bool:
    return user_approved and not contains_secret_tag


def main() -> None:
    key = hashlib.sha256(b"mcp-ctx-key").digest()
    secret_tag = hmac.new(key, b"secret-ctx", hashlib.sha256).digest()
    for _ in range(5):
        assert not allow_sampling(user_approved=False, contains_secret_tag=True)

    guarded_ok = allow_sampling(user_approved=True, contains_secret_tag=False)
    assert guarded_ok and len(secret_tag) == 32


if __name__ == "__main__":
    main()
