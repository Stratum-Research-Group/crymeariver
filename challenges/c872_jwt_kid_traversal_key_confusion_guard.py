"""C872: JWT kid Path-Traversal & Key-Confusion Chain Guard."""

from __future__ import annotations

import re

KIND = "model"

_VALID_KID = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


def verify_jwt_header(
    *,
    header: dict[str, str],
    allowed_algs: frozenset[str],
    keyring: dict[str, str],
) -> tuple[bool, str]:
    alg = header.get("alg", "")
    kid = header.get("kid", "")
    if alg not in allowed_algs:
        return False, "alg_not_allowed"
    if not _VALID_KID.match(kid):
        return False, "invalid_kid_format"
    if kid not in keyring:
        return False, "unknown_kid"
    if keyring[kid] != alg:
        return False, "kid_alg_mismatch"
    return True, "ok"


def main() -> None:
    keyring = {"key-2026-01": "EdDSA"}
    allowed = frozenset({"EdDSA"})

    ok, reason = verify_jwt_header(
        header={"alg": "EdDSA", "kid": "key-2026-01"},
        allowed_algs=allowed,
        keyring=keyring,
    )
    assert ok and reason == "ok"

    ok2, reason2 = verify_jwt_header(
        header={"alg": "EdDSA", "kid": "../../etc/passwd"},
        allowed_algs=allowed,
        keyring=keyring,
    )
    assert not ok2 and reason2 == "invalid_kid_format"

    ok3, reason3 = verify_jwt_header(
        header={"alg": "HS256", "kid": "key-2026-01"},
        allowed_algs=allowed,
        keyring=keyring,
    )
    assert not ok3 and reason3 == "alg_not_allowed"
    print("C872 JWT kid Path-Traversal & Key-Confusion Chain Guard: verified PASS")


if __name__ == "__main__":
    main()
