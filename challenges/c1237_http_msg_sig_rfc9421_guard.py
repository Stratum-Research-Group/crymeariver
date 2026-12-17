#!/usr/bin/env python3
"""
C1237 [MODEL]: HTTP Message Signatures (RFC 9421) Covered-Component Guard.
Verifies that `@method`, `@target-uri`, and `content-digest` are included in
the covered-components list before signature verification.
"""

KIND = "model"
REQUIRED_COMPONENTS = {"@method", "@target-uri", "content-digest"}


def verify_covered_components(covered: list[str]) -> bool:
    return REQUIRED_COMPONENTS.issubset(set(covered))


def main() -> None:
    assert verify_covered_components(["@method", "@target-uri", "content-digest", "host"])
    assert not verify_covered_components(["@method", "host"])
    print("C1237 HTTP Message Signatures RFC 9421 Component Guard: verified PASS")


if __name__ == "__main__":
    main()
