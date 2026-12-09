"""C942: Mutable Git Tag Hijack Attack & Signed-Tag / Commit-SHA Pinning Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_checkout_tag(tag_name: str) -> bool:
    """Naive CI checks out mutable tag name without signature or SHA pinning."""
    _ = tag_name
    return True


def guarded_checkout_commit(
    commit_sha: str, pinned_sha: str, tag_sig_valid: bool
) -> tuple[bool, str]:
    """Hardened CI verifies tag signature and pins immutable commit SHA."""
    if not tag_sig_valid or commit_sha != pinned_sha:
        return False, "git_tag_hijack_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        good_sha = hashlib.sha256(f"good-{trial}".encode()).hexdigest()
        evil_sha = hashlib.sha256(f"evil-{trial}".encode()).hexdigest()
        assert vulnerable_checkout_tag("v1.0.0")
        ok, reason = guarded_checkout_commit(evil_sha, good_sha, tag_sig_valid=False)
        ctrl_blocked = (not ok) and reason == "git_tag_hijack_rejected"
        assert ctrl_blocked
    print("C942 Mutable Git Tag Hijack Attack & Signed-Tag / Commit-SHA Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
