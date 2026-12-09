"""C902: SLSA Provenance Materials Digest-Substitution Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_slsa_verify(subject_digest: str, expected_subject: str) -> bool:
    """Naive verifier checks only output subject digest, ignoring materials."""
    return subject_digest == expected_subject


def guarded_slsa_verify(
    subject_digest: str, expected_subject: str, material_digest: str, expected_material: str
) -> tuple[bool, str]:
    """Hardened SLSA verifier pins both subject and all resolvedDependencies/materials."""
    if subject_digest != expected_subject:
        return False, "subject_mismatch"
    if material_digest != expected_material:
        return False, "material_digest_substituted"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        subj = hashlib.sha256(f"bin-{trial}".encode()).hexdigest()
        good_mat = hashlib.sha256(f"src-{trial}".encode()).hexdigest()
        evil_mat = hashlib.sha256(f"evil-{trial}".encode()).hexdigest()
        assert vulnerable_slsa_verify(subj, subj)
        ok, reason = guarded_slsa_verify(subj, subj, evil_mat, good_mat)
        ctrl_blocked = (not ok) and reason == "material_digest_substituted"
        assert ctrl_blocked
    print("C902 SLSA Provenance Materials Digest-Substitution Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
