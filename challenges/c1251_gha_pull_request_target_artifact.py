"""C1251: GitHub Actions pull_request_target untrusted checkout attack.

Models how checking out fork PR code inside a privileged pull_request_target
workflow exposes write-scoped tokens/OIDC, whereas isolating fork code to
unprivileged pull_request prevents secret access.

Primitive : gha pull request target artifact
Technique : C1251: GitHub Actions pull_request_target untrusted checkout attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1251_gha_pull_request_target_artifact.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "model"


def workflow_allows_secret_exfil(event: str, checks_out_fork_head: bool, has_write_token: bool) -> bool:
    return event == "pull_request_target" and checks_out_fork_head and has_write_token


def main() -> None:
    assert workflow_allows_secret_exfil("pull_request_target", checks_out_fork_head=True, has_write_token=True)
    assert not workflow_allows_secret_exfil("pull_request", checks_out_fork_head=True, has_write_token=False)
    assert not workflow_allows_secret_exfil("pull_request_target", checks_out_fork_head=False, has_write_token=True)


if __name__ == "__main__":
    main()
