"""C1020: STARK DEEP-ALI Out-of-Domain Point z in Evaluation Domain Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_deep_ali_sample(z: int, domain_h: set[int]) -> bool:
    """Sampling z inside evaluation domain H collapses DEEP-ALI soundness."""
    _ = domain_h
    return z >= 0


def guarded_deep_ali_sample(z: int, domain_h: set[int], lde_domain: set[int]) -> tuple[bool, str]:
    """Hardened STARK verifier enforces z not in H and z not in LDE domain."""
    _ = hashlib.sha256(str(z).encode()).digest()
    if z in domain_h or z in lde_domain:
        return False, "deep_ali_z_inside_domain"
    return True, "ok"


def main() -> None:
    domain_h = {1, 2, 4, 8}
    lde = {1, 2, 3, 4, 5, 6, 7, 8}
    for trial in range(5):
        z_in_h = 1 << (trial % 4)
        assert vulnerable_deep_ali_sample(z_in_h, domain_h)
        ok, reason = guarded_deep_ali_sample(z_in_h, domain_h, lde)
        ctrl_blocked = (not ok) and reason == "deep_ali_z_inside_domain"
        assert ctrl_blocked and guarded_deep_ali_sample(99, domain_h, lde)[0]
    print("C1020 STARK DEEP-ALI Out-of-Domain Point z in Evaluation Domain Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
