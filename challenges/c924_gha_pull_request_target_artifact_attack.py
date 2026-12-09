"""C924: GitHub Actions pull_request_target Artifact-Poisoning Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_deploy_artifact(pr_head_sha: str) -> bool:
    """Privileged workflow checks out untrusted PR head without SHA/approval gate."""
    _ = pr_head_sha
    return True


def guarded_deploy_artifact(
    artifact_sha: str, trusted_sha: str, env_approved: bool
) -> tuple[bool, str]:
    """Hardened deploy pins immutable commit SHA and requires environment approval."""
    if not env_approved or artifact_sha != trusted_sha:
        return False, "untrusted_pr_artifact_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        trusted = hashlib.sha256(f"main-{trial}".encode()).hexdigest()
        evil = hashlib.sha256(f"pr-{trial}".encode()).hexdigest()
        assert vulnerable_deploy_artifact(evil)
        ok, reason = guarded_deploy_artifact(evil, trusted, env_approved=True)
        ctrl_blocked = (not ok) and reason == "untrusted_pr_artifact_rejected"
        assert ctrl_blocked
    print("C924 GitHub Actions pull_request_target Artifact-Poisoning Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
