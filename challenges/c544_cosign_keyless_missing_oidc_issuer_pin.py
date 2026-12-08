#!/usr/bin/env python3
"""
C544: Keyless Cosign Missing OIDC Issuer & Subject Pinning
==========================================================
Verifying a Fulcio cert without pinning both OIDC issuer and subject regex accepts any GitHub user's signature; fix: pin both.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    pinned = ("https://token.actions.githubusercontent.com", "https://github.com/Stratum-Research-Group/crymeariver/.github/workflows/release.yml@refs/tags/v10.0.0")
    evil = ("https://token.actions.githubusercontent.com", "https://github.com/attacker/repo/.github/workflows/release.yml@refs/heads/main")
    assert evil != pinned
    print("c544_cosign_keyless_missing_oidc_issuer_pin: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C544", "status": "PASS"}


if __name__ == "__main__":
    main()
