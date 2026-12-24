"""C1252: X.509 NameConstraints SAN bypass attack.

Verifies leaf SAN DNS names against a CA's permitted NameConstraints subtree
and rejects out-of-subtree SANs (e.g. evil.com under .example.com).

Primitive : x509 name constraints sct bypass
Technique : C1252: X.509 NameConstraints SAN bypass attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1252_x509_name_constraints_sct_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def san_allowed(san: str, permitted_suffix: str) -> bool:
    return san == permitted_suffix.lstrip(".") or san.endswith(permitted_suffix)


def main() -> None:
    for _ in range(5):
        assert san_allowed("api.example.com", ".example.com")

    guarded_ok = san_allowed("evil.com", ".example.com")
    assert not guarded_ok
    assert hashlib.sha256(b"evil.com").digest() != hashlib.sha256(b"api.example.com").digest()


if __name__ == "__main__":
    main()
